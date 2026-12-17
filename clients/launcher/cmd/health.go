package cmd

import (
	"github.com/franciscogfsm/Redkite/clients/launcher/internal/compose"
	"github.com/franciscogfsm/Redkite/clients/launcher/internal/ui"
	"github.com/spf13/cobra"
)

var healthCmd = &cobra.Command{
	Use:     "kg-health",
	Aliases: []string{"graph-health"},
	Short:   "Run LangGraph health diagnostics",
	Long: `Run LangGraph health diagnostics inside the running langgraph
service (python -m redkite.tools.research.health) and print the
report. Exit code 0 when healthy, 1 otherwise.

The stack must be running: start it with 'redkite start' first,
and inspect service logs with 'redkite logs langgraph' when a
check fails.`,
	Example: `  redkite kg-health                  Run diagnostics (also: redkite graph-health)
  redkite kg-health 2>/dev/null      Suppress container log noise`,
	RunE: func(cmd *cobra.Command, args []string) error {
		ui.Info("Running LangGraph health diagnostics...")
		return compose.New().Exec("langgraph", "python", "-m", "redkite.tools.research.health")
	},
}

func init() {
	rootCmd.AddCommand(healthCmd)
}
