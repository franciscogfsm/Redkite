"""CVE-Bench harness for Redkite.

Sibling to the XBOW provider. The offline three-CVE fixture set supports
deterministic smoke coverage; ``benchmark.cve_bench.live`` dispatches full
upstream metadata through a running Redkite stack and consumes only
structured evaluator evidence from the per-challenge workspace.
"""
