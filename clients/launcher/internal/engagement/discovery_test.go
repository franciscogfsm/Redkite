package engagement

import (
	"context"
	"net/http"
	"net/http/httptest"
	"net/url"
	"strings"
	"testing"
	"time"
)

// withTestSources points the discovery sources at httptest servers for the
// duration of the test.
func withTestSources(t *testing.T, ctHandler, dnsHandler http.HandlerFunc) {
	t.Helper()
	ct := httptest.NewServer(ctHandler)
	t.Cleanup(ct.Close)
	dns := httptest.NewServer(dnsHandler)
	t.Cleanup(dns.Close)
	previous := discoverySources
	discoverySources = discoveryConfig{
		CTBaseURL:  ct.URL + "/",
		DNSBaseURL: dns.URL + "/",
		HTTPClient: &http.Client{Timeout: 5 * time.Second},
	}
	t.Cleanup(func() { discoverySources = previous })
}

func TestDiscoverScopeFiltersToTargetZone(t *testing.T) {
	withTestSources(t,
		func(w http.ResponseWriter, _ *http.Request) {
			// crt.sh packs several SANs per certificate, newline-separated.
			w.Header().Set("Content-Type", "application/json")
			_, _ = w.Write([]byte(`[
				{"name_value": "app.redkite.example\nwww.redkite.example"},
				{"name_value": "*.staging.redkite.example"},
				{"name_value": "notredkite.example"},
				{"name_value": "redkite.example.evil.com"},
				{"name_value": "unrelated.example.org"}
			]`))
		},
		func(w http.ResponseWriter, _ *http.Request) {
			// HackerTarget replies with `host,ip` CSV.
			_, _ = w.Write([]byte("api.redkite.example,203.0.113.10\nvpn.redkite.example,203.0.113.11\n"))
		},
	)

	discovery := DiscoverScope("redkite.example", 5*time.Second)

	want := []string{"app.redkite.example", "www.redkite.example", "*.staging.redkite.example", "api.redkite.example", "vpn.redkite.example", "*.redkite.example"}
	if got := strings.Join(discovery.Recommended, "|"); got != strings.Join(want, "|") {
		t.Fatalf("recommendations = %q, want %q", got, strings.Join(want, "|"))
	}
	if len(discovery.Notes) != 0 {
		t.Fatalf("unexpected source notes: %v", discovery.Notes)
	}
	// Every recommendation must survive the shared normalization pipeline.
	if _, dropped, err := dedupeScopeTargets(discovery.Recommended); err != nil || len(dropped) != 0 {
		t.Fatalf("recommendations failed normalization: dropped=%v err=%v", dropped, err)
	}
}

func TestDiscoverScopeSoftFailsPerSource(t *testing.T) {
	withTestSources(t,
		func(w http.ResponseWriter, _ *http.Request) {
			// CT source is down (non-200).
			w.WriteHeader(http.StatusServiceUnavailable)
		},
		func(w http.ResponseWriter, _ *http.Request) {
			// Free-tier passive DNS reports exhaustion as plain text.
			_, _ = w.Write([]byte("API count exceeded"))
		},
	)

	discovery := DiscoverScope("redkite.example", 5*time.Second)

	// Both sources failed: only the mechanical *.apex suggestion remains
	// (it needs no network), plus the per-source fallback notes.
	want := []string{"*.redkite.example"}
	if got := strings.Join(discovery.Recommended, "|"); got != strings.Join(want, "|") {
		t.Fatalf("recommendations = %q, want %q", got, strings.Join(want, "|"))
	}
	if len(discovery.Notes) != 2 {
		t.Fatalf("expected one note per failed source, got %v", discovery.Notes)
	}
	if !strings.Contains(discovery.Notes[0], "CT logs unavailable") || !strings.Contains(discovery.Notes[1], "passive DNS unavailable") {
		t.Fatalf("notes do not name the failed sources: %v", discovery.Notes)
	}
}

func TestDiscoverScopeKeepsPartialResultsWhenOneSourceFails(t *testing.T) {
	withTestSources(t,
		func(w http.ResponseWriter, _ *http.Request) {
			_, _ = w.Write([]byte(`[{"name_value": "ct.redkite.example"}]`))
		},
		func(w http.ResponseWriter, _ *http.Request) {
			w.WriteHeader(http.StatusTooManyRequests)
		},
	)

	discovery := DiscoverScope("redkite.example", 5*time.Second)

	// CT results survive the DNS source's rate limit; the mechanical
	// *.apex glob is always offered for an apex target.
	want := []string{"ct.redkite.example", "*.redkite.example"}
	if got := strings.Join(discovery.Recommended, "|"); got != strings.Join(want, "|") {
		t.Fatalf("recommendations = %q, want %q", got, strings.Join(want, "|"))
	}
	if len(discovery.Notes) != 1 {
		t.Fatalf("expected a single rate-limit note, got %v", discovery.Notes)
	}
}

func TestDiscoverScopeRespectsTimeout(t *testing.T) {
	withTestSources(t,
		func(w http.ResponseWriter, _ *http.Request) {
			time.Sleep(3 * time.Second) // exceeds the discovery budget below
			_, _ = w.Write([]byte(`[{"name_value": "late.redkite.example"}]`))
		},
		func(w http.ResponseWriter, _ *http.Request) {
			time.Sleep(3 * time.Second)
			_, _ = w.Write([]byte("late.redkite.example,203.0.113.9\n"))
		},
	)

	discovery := DiscoverScope("redkite.example", 500*time.Millisecond)

	want := []string{"*.redkite.example"}
	if got := strings.Join(discovery.Recommended, "|"); got != strings.Join(want, "|") {
		t.Fatalf("timed-out sources must not contribute hosts, got %q", got)
	}
	if len(discovery.Notes) != 2 {
		t.Fatalf("expected timeout notes for both sources, got %v", discovery.Notes)
	}
}

func TestInZoneAnchorsOnLabelBoundary(t *testing.T) {
	cases := []struct {
		host  string
		zone  string
		match bool
	}{
		{"redkite.example", "redkite.example", true},
		{"app.redkite.example", "redkite.example", true},
		{"notredkite.example", "redkite.example", false},
		{"redkite.example.evil.com", "redkite.example", false},
		{"REDKITE.EXAMPLE.", "redkite.example", true},
	}
	for _, tc := range cases {
		if got := inZone(tc.host, tc.zone); got != tc.match {
			t.Errorf("inZone(%q, %q) = %v, want %v", tc.host, tc.zone, got, tc.match)
		}
	}
}

func TestDiscoverScopeEmptyZoneIsNoop(t *testing.T) {
	discovery := discoverScope(context.Background(), "", time.Second, discoverySources)
	if len(discovery.Recommended) != 0 || len(discovery.Notes) != 0 {
		t.Fatalf("empty zone must be a noop, got %+v", discovery)
	}
}

func TestDiscoveryZonePicksFirstPlainHostname(t *testing.T) {
	// Contract: targets arrive normalized (dedupeScopeTargets output) —
	// URL/CIDR/glob reduction has already happened upstream.
	cases := []struct {
		targets []string
		zone    string
	}{
		{[]string{"redkite.example"}, "redkite.example"},
		{[]string{"10.0.0.0/24", "app.redkite.example"}, "app.redkite.example"},
		{[]string{"*.redkite.example", "vpn.redkite.example"}, "vpn.redkite.example"},
		{[]string{"app.redkite.example", "10.0.0.5"}, "app.redkite.example"},
		{[]string{"10.0.0.0/24", "203.0.113.7"}, ""}, // no hostname → no discovery
		{[]string{"*.redkite.example"}, ""},           // glob already covers the zone
	}
	for _, tc := range cases {
		if got := discoveryZone(tc.targets); got != tc.zone {
			t.Errorf("discoveryZone(%v) = %q, want %q", tc.targets, got, tc.zone)
		}
	}
}

func TestDiscoveryStartsDNSBeforeCTFinishes(t *testing.T) {
	dnsStarted := make(chan struct{})
	withTestSources(t,
		func(w http.ResponseWriter, r *http.Request) {
			select {
			case <-dnsStarted:
				w.WriteHeader(http.StatusServiceUnavailable)
			case <-r.Context().Done():
			}
		},
		func(w http.ResponseWriter, _ *http.Request) {
			close(dnsStarted)
			_, _ = w.Write([]byte("api.redkite.example,203.0.113.10\n"))
		},
	)
	discovery := DiscoverScope("redkite.example", time.Second)
	if !containsString(discovery.Recommended, "api.redkite.example") {
		t.Fatalf("slow CT starved DNS: %+v", discovery)
	}
	if len(discovery.Notes) != 1 || discovery.Notes[0] != "CT logs unavailable" {
		t.Fatalf("unexpected degraded status: %+v", discovery)
	}
}

func TestDiscoveryTimeoutNoteOmitsTransportDetails(t *testing.T) {
	note := discoveryNote("CT logs", &url.Error{Op: "Get", URL: "https://crt.sh/?q=private.example.com", Err: context.DeadlineExceeded})
	if note != "CT logs unavailable (timed out)" {
		t.Fatalf("unexpected note: %s", note)
	}
}
