# Installation

## Claude Code Agent Teams

AdaptiveTeams relies on Claude Code's native Agent Teams feature. According to the official documentation, Agent Teams is experimental and must be enabled. The documented environment variable is:

```bash
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

The included `.claude/settings.json` sets this project environment variable. If you already have a settings file, merge the `env` entry instead of replacing your existing configuration.

## Windows PowerShell

For the current PowerShell session:

```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS = "1"
claude
```

To persist it for your Windows user:

```powershell
[Environment]::SetEnvironmentVariable("CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS", "1", "User")
```

Open a new terminal after setting a persistent variable.

## macOS / Linux

For the current shell:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
claude
```

To persist it, add the export line to the shell profile you use (for example, `.zshrc` or `.bashrc`).

## Surface differences

Agent Team controls and teammate visibility can differ between terminal, desktop and web surfaces and between versions. Follow the current [official Agent Teams guide](https://code.claude.com/docs/en/agent-teams). Do not assume every UI offers the same teammate-selection controls.

## Verify

Start Claude Code and confirm the feature is available in your installed version. If it is unavailable, stop and check the official documentation/version. AdaptiveTeams must not silently substitute ordinary subagents for real teammates.
