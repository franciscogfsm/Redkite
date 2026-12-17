package cmd

import (
	"fmt"
	"os"
	"path/filepath"

	"github.com/franciscogfsm/Redkite/clients/launcher/internal/compose"
	"github.com/franciscogfsm/Redkite/clients/launcher/internal/config"
	"github.com/spf13/cobra"
)

var mcpCmd = &cobra.Command{
	Use:   "mcp",
	Short: "Connect coding agents to a running Redkite instance",
	Long: `Expose Redkite's MCP tools to coding agents over the Model
Context Protocol (MCP).

Start Redkite first ('redkite start'), then point your coding
agent at this MCP server so it can drive a running Redkite
instance: check status and health, read logs, and follow engagement
workflows.`,
	Example: `  redkite mcp serve             Serve Redkite MCP tools over stdio

  # Register with Claude Code (run after 'redkite start'):
  claude mcp add redkite -- redkite mcp serve`,
}

var mcpServeCmd = &cobra.Command{
	Use:   "serve",
	Short: "Serve Redkite MCP tools over stdio",
	Long:  "Serve Redkite MCP tools over stdio for Claude Code, Codex, or another MCP client. Start Redkite first.",
	Args:  cobra.NoArgs,
	RunE: func(cmd *cobra.Command, args []string) error {
		home := config.RedkiteHome()
		for _, name := range []string{"docker-compose.yml", ".env"} {
			if _, err := os.Stat(filepath.Join(home, name)); err != nil {
				return fmt.Errorf("Redkite is not installed at %s; run redkite onboard first: %w", home, err)
			}
		}
		return compose.New().RunMCPStdio()
	},
}

func init() {
	mcpCmd.AddCommand(mcpServeCmd)
	rootCmd.AddCommand(mcpCmd)
}
