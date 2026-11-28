# Agent commands

For a one-prompt install that downloads this framework and then initializes it, follow the [Installation guide](installation.md). To learn how to communicate with teammates, see [Working with agents](working-with-agents.md).

The repository includes reusable Claude Code project commands in `.claude/commands/`. After copying them into a target project, invoke them as `/adaptive-init`, `/adaptive-work`, `/adaptive-status` and `/adaptive-review`. The prompt templates below can also be pasted directly into Claude Code.

## Initialize

Use once per project, only when no locked roster exists:

```text
Initialize AdaptiveTeams for this repository. Inspect the project mission, files, architecture, languages, tests, dependencies, risks and delivery goals before deciding the team. Independently choose the smallest effective native Claude Code Agent Team, with only the specialist roles justified by repository evidence. Explain each proposed teammate, role, responsibilities, boundaries and expected deliverables. Wait for my approval of this initial roster before spawning anyone. After approval, create the real native Agent Team, verify the actual membership, save .claude/team-roster.json, and run the roster validator. Lock membership, names, roles and responsibilities after successful verification. Do not simulate teammates or use ordinary subagents as substitutes. If native Agent Teams is unavailable, stop and explain.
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
