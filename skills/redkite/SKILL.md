---
name: redkite
description: Operate the Redkite security platform through its CLI when the user asks to set up, diagnose, run, resume, or inspect a Redkite engagement or local Blue Cell. Use for Redkite operations, not general security advice or standalone scanner commands.
license: Apache-2.0
metadata:
  homepage: "https://github.com/franciscogfsm/Redkite"
---

# Redkite CLI

Wrap the installed `redkite` command. Check its version and help before
choosing commands; installed releases may differ from repository `main`.

```bash
redkite --version
redkite --help
redkite status --json
redkite doctor --json
```

If the command is missing, use the project's
[installation guide](https://github.com/franciscogfsm/Redkite#quick-start).
Do not install a similarly named Python package as a launcher replacement.
For first-time configuration use `redkite onboard`; it needs an interactive
terminal and provider input. Never include credentials in a report.

## Run and resume

`redkite start` starts services and opens an interactive terminal UI. Run it
in a persistent PTY when the host agent supports terminal interaction. Read the
screen, enter the requested input, and inspect the resulting screen before
sending another action. Without interactive terminal access, hand the exact
command to the operator. Do not claim that a background shell launch completed
an engagement.

```bash
redkite start
redkite --resume             # choose a saved session
redkite --resume=<thread-id> # resume a known session
redkite --continue           # continue the latest session
```

New engagements prompt for a name, in-scope targets and exclusions, then show
the normalized scope for review. Optional discovery suggestions are included
only when selected. Use the user's authorization; ask only for missing scope
information. Saved scopes are retained. There is no separate
`/mode red approve` command or approval marker. Plan is optional. Enter `/help` inside
the terminal for commands supported by that running version.

Slash commands such as `/status`, `/sessions`, `/mode`, `/blue`, and
`/export` are terminal input, not shell subcommands. Do not invent shell forms
like `redkite scan`, `redkite blue up`, or `redkite start --target`.
See [examples.md](examples.md) for terminal, service, and result workflows.

## Inspect and report

Use `redkite status --json` for service state and `redkite doctor --json`
for diagnostics. Use `redkite engagements` to list local workspaces and
`redkite logs --engagement <name-or-thread-id> --limit 20` to replay recent
conversation messages. `redkite logs langgraph` follows service logs; bound
the observation with the host terminal timeout or interrupt it after the needed
sample. Consult `logs --help` first.
A running container does not establish engagement progress or completion.

Read the conversation and actual workspace `findings/FIND-*.md` and `report/`
artifacts when available. Report observed state, evidence paths, verification
status, and remaining work. Missing artifacts do not establish a clean result.
Exiting the UI leaves services running; use `redkite stop` when the user
requests stack shutdown. `update`, `onboard --reset`, and `remove` change the
installation: use them only when the requested operation calls for them.

`redkite cancel <name-or-thread-id>` requests cancellation of an active
agent run and leaves services running. Use it when the user requests a run stop,
then inspect the transcript to report the observed outcome.

## Optional MCP integration

The CLI workflow does not require MCP. If the user already has Redkite MCP
tools and asks for programmatic background control or observation, use
[reference.md](reference.md) for their arguments, cursors, workspace constraints,
and findings limitations. Registering MCP is documented in the
[integration guide](https://github.com/franciscogfsm/Redkite/blob/main/docs/integrations/external-agents.md).
Do not run `redkite mcp serve` as a one-shot shell query; it is a persistent
stdio server. MCP tools and skill retrieval do not grant target authorization.
