# Agent commands

For a one-prompt install, follow the [Installation guide](installation.md). It has separate Claude Code Web and terminal/desktop prompts. To learn how to communicate with teammates, see [Working with agents](working-with-agents.md).

After copying the commands into a target project, invoke:
- `/adaptive-init` — detects Web, desktop or terminal and performs the matching capability preflight.
- `/adaptive-init-web` — explicit Web/cloud initialization, including cloud environment and fresh-session checks.
- `/adaptive-work`, `/adaptive-status` and `/adaptive-review` — use the existing locked team.

## Initialize

Use once per project, only when no locked roster exists:

```text
Initialize AdaptiveTeams for this repository. Detect whether this is Claude Code Web/cloud, desktop or terminal/CLI. Verify that this session exposes real native Claude Code Agent Teams creation and coordination; an ordinary Agent/subagent tool or an environment variable alone is not proof. On Web, ensure CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 is set in the Web environment and start a fresh session if it was changed. If native capability is unavailable or ambiguous, stop without simulation or writing a roster. If available, inspect the project and independently choose the smallest effective native team. Explain each proposed teammate, role, responsibilities, boundaries and deliverables. Wait for my explicit approval before spawning anyone. After approval, create the real native team, verify actual membership, save .claude/team-roster.json and run the roster validator. Lock membership, names, roles and responsibilities only after successful verification.
```

## Initialize specifically in Claude Code Web

Use `/adaptive-init-web` or paste:

```text
Initialize AdaptiveTeams in this Claude Code Web session. Check CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 in the Web environment settings; if missing, tell me to configure it and start a fresh session. Verify actual native Agent Teams creation and coordination capability, not just an ordinary Agent/subagent tool. If unavailable or ambiguous, stop without simulating teammates or creating a roster. If available, inspect this repository, propose the smallest effective team and wait for my explicit approval before spawning. After approval, create and verify the actual team, save .claude/team-roster.json and run the validator. Use the main Web conversation for Team Lead communication, not terminal shortcuts.
```

## Start work with the locked team

```text
Read CLAUDE.md and .claude/team-roster.json. Verify the roster against the actual active Agent Team. Keep every teammate, name, role and responsibility boundary unchanged. Plan and execute this task only within the locked team contract: [describe task]. Ask me before any approval-gated action.
```

## Status

```text
Report the actual Agent Team roster, each teammate's current task, progress, blockers and deliverables. Compare it with .claude/team-roster.json. Do not modify membership, names, roles or responsibilities. If there is a mismatch, stop and report it.
```

## Review

```text
Review the current changes against the task requirements, tests, security risks and existing project conventions. Use the existing locked team only. Do not change the roster. Report findings with file paths and evidence; do not claim checks passed unless they were run.
```

## Request a roster change

```text
I am explicitly authorizing the following one-time change to the locked AdaptiveTeams roster: [describe exact teammate addition/removal/replacement/rename/role/responsibility change]. Explain the impact, update the change log and roster, validate it, and report the resulting roster. Do not make any other roster changes.
```

Only use the final command when you genuinely intend to authorize a roster change.
