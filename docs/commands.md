# Agent commands

For installation, see the [Installation guide](installation.md). To learn how to talk to teammates, see [Working with agents](working-with-agents.md).

| Command | Purpose | Spawns teammates? | Changes roster? |
|---|---|---|---|
| `/adaptive-init` | First initialization on any surface | Only after your approval | Creates it once |
| `/adaptive-init-web` | Same, with Claude Code Web checks | Only after your approval | Creates it once |
| `/adaptive-work <task>` | Do work with the locked roster | Re-spawns the exact roster if this session has no team | Never |
| `/adaptive-review [scope]` | Review changes with the locked roster | Re-spawns the exact roster if needed | Never |
| `/adaptive-status` | Report roster, live team and progress | Never | Never |

Each command stops and reports if the preflight fails, the roster is invalid or the live team differs from the roster. None of them substitute ordinary subagents for teammates.

The prompts below are equivalents for sessions without the command files.

## Initialize

```text
Initialize AdaptiveTeams for this repository following CLAUDE.md. Detect the surface. Run the preflight and report each item as pass, fail or unknown: printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS prints 1; this is an interactive session; your Agent tool exposes a name parameter. If any check fails, explain how to fix it and stop without simulating teammates or writing a roster. Otherwise inspect the project and decide whether a team is warranted. If it is, propose the smallest effective team with names, roles, responsibilities, allowed paths, dependencies, deliverables and reasons, and wait for my explicit approval. After approval, write agent definitions, spawn the teammates, confirm them in the team config.json, save .claude/team-roster.json and .claude/team-session.json, and run the validator with --session and --live.
```

## Work with the locked team

```text
Read CLAUDE.md and validate .claude/team-roster.json. If this session has no verified team, spawn exactly the roster's teammates (same names, roles and agent types), record .claude/team-session.json and validate with --session and --live. Then plan and execute this task within the roster: [describe task]. Do not change the roster. Ask me before any approval-gated action.
```

## Status

```text
Without spawning or changing anything, validate .claude/team-roster.json, list the locked roster, check .claude/team-session.json against the live team with --live, and report each teammate's task, progress, blockers and next deliverable. Report any mismatch without repairing it.
```

## Review

```text
Using the locked roster (instantiate it exactly if this session has no team), review the current changes against requirements, tests, security and conventions. Split the review by roster responsibilities. Report findings with file paths, severity and evidence, and mark each check as passed, failed, not run or blocked.
```

## Request a roster change

```text
I am explicitly authorizing the following one-time change to the locked AdaptiveTeams roster: [exact addition/removal/replacement/rename/role/responsibility/path change]. Explain the impact, update the agent definitions, roster and change log, validate, and report the resulting roster. Make no other roster changes.
```

Only use this prompt when you genuinely intend to authorize a roster change.
