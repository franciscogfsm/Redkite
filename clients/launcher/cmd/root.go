package cmd

import (
	"bytes"
	"errors"
	"fmt"
	"os"

	"github.com/franciscogfsm/Redkite/clients/launcher/internal/ui"
	"github.com/spf13/cobra"
)

var version = "dev"

var rootCmd = &cobra.Command{
	Use:   "redkite",
	Args:  cobra.ArbitraryArgs,
	Short: "Redkite — Autonomous Hacking Agent for Red Team",
	Long: ui.RenderBanner() + "\n" + ui.Dim.Render("Autonomous Hacking Agent for Red Team") + `

Start an authorized red-team session:
  redkite                        Boot services and open the conversation
                                    (first launch runs the onboard wizard)
  redkite --continue             Continue the latest session
  redkite --resume               Open the interactive session picker
  redkite --resume=<thread-id>   Resume a specific thread

Manage the stack and installation:
  redkite status                 Show running services (--json for scripts)
  redkite logs langgraph         Follow the agent service logs
  redkite doctor                 Diagnose the installation (--json for CI)
  redkite update                 Check for updates and apply them
  redkite stop                   Stop all services (a CLI exit keeps them
                                    running so the next start is fast)

Run 'redkite <command> --help' for details on a command.`,
	CompletionOptions: cobra.CompletionOptions{
		HiddenDefaultCmd: true,
	},
	SilenceUsage:  true,
	SilenceErrors: true,
}

func Execute() {
	decorateLauncherHelp()
	defaultHelp := rootCmd.HelpFunc()
	rootCmd.SetHelpFunc(func(cmd *cobra.Command, args []string) {
		out := cmd.OutOrStdout()
		var text bytes.Buffer
		cmd.SetOut(&text)
		defer cmd.SetOut(out)
		defaultHelp(cmd, args)
		_, _ = (ui.NeutralWriter{Writer: out}).Write(text.Bytes())
	})
	command, err := rootCmd.ExecuteC()
	if err != nil {
		if errors.Is(err, errDoctorFailed) {
			os.Exit(1)
		}
		if command == mcpServeCmd {
			fmt.Fprintln(os.Stderr, err)
		} else {
			ui.Error(err.Error())
		}
		os.Exit(1)
	}
}

func init() {
	rootCmd.PersistentFlags().Bool("no-alt-screen", false, "Use native terminal scrollback instead of the fullscreen conversation")
	rootCmd.PersistentFlags().BoolVar(&ui.DisableMouse, "no-mouse", false, "Disable terminal mouse capture")
	rootCmd.Version = version
	rootCmd.SetVersionTemplate(fmt.Sprintf("Redkite %s\n", version))
}
