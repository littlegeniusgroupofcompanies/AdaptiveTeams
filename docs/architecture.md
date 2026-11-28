# Architecture

## One framework, surface-aware behavior
AdaptiveTeams is installed once. Root `CLAUDE.md` and the commands detect Claude Code Web/cloud, desktop or terminal/CLI and adapt setup and communication. Governance rules are the same everywhere.

AdaptiveTeams contains no runtime code that creates or controls agents. Claude Code creates and manages the native team. AdaptiveTeams supplies the instructions, the governance record and a validator.

## Components

| File | Purpose | Lifetime |
|---|---|---|
| `CLAUDE.md` | Operating contract: facts, preflight, governance | Committed |
| `.claude/settings.json` | Sets `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` for terminal, desktop and single-repository cloud sessions | Committed |
| `.claude/team-policy.json` | Machine-readable summary of the contract; no tool enforces it | Committed |
| `.claude/commands/adaptive-*.md` | `init`, `init-web`, `work`, `review`, `status` | Committed |
| `.claude/team-roster.json` | Locked role contract (schema 2.0), written after verified initialization | Committed after review |
| `.claude/agents/<name>.md` | Per-teammate agent definitions; part of the contract | Committed |
| `.claude/team-session.json` | Agent IDs spawned in one session, bound to the roster by SHA-256 | Gitignored, per session |
| `.claude/team-change-log.md` | Audit trail of owner-authorized changes | Committed |
| `scripts/validate-roster.py` | Validates roster, session record and live team config | Committed |
| `templates/` | Mission brief and teammate agent definition | Committed |

## How native Agent Teams work
From the [official documentation](https://code.claude.com/docs/en/agent-teams):
- **Spawning:** a teammate is spawned when the lead calls the Agent tool with a `name`. This works only in interactive sessions with the variable set. There is no separate team-creation tool.
- **Session state:** each session has at most one team. Claude Code stores it in `~/.claude/teams/session-<id8>/config.json` (`members` with names and agent IDs; the lead has agent type `team-lead`) and deletes it when the session ends. Tasks live in `~/.claude/tasks/session-<id8>/`.
- **Coordination:** teammates communicate with `SendMessage` and a shared task list.
- **Agent definitions:** a teammate spawned from a `.claude/agents/` definition gets that definition's `tools`, plus `disallowedTools` (in-process teammates), model and instructions. That makes role boundaries partly technical rather than purely instructional.

## Two-layer roster model
Native teams do not outlive a session, so AdaptiveTeams separates what is approved from what is running:

1. **Role contract** (`team-roster.json`): names, roles, responsibilities, deliverables, allowed paths, dependencies and agent types. Locked. Changing it requires explicit owner authorization.
2. **Instantiation** (`team-session.json`): the team actually spawned in this session, with each member's agent ID, the session team name and the SHA-256 of the roster it was spawned from.

Spawning the unchanged contract in a new session is instantiation, not a change. The owner decided this; see `.claude/team-change-log.md`. The validator flags any difference between contract, record and live team as a mismatch (exit code 3).

## Lifecycle
1. The owner invokes initialization.
2. Claude detects the surface and runs preflight steps 1–3.
3. Claude inspects the project and decides whether a team is warranted.
4. Claude proposes the smallest effective team, and the owner explicitly approves it.
5. Claude writes agent definitions, spawns the teammates and verifies them in the team config (step 4).
6. Claude writes the roster and session record and runs the validator.
7. The team works within fixed responsibilities.
8. In later sessions, `/adaptive-work` or `/adaptive-review` spawns the same roster again, records it and validates it.
9. Roster changes require explicit owner authorization and an audit entry.

## No false enforcement claims
The contract is an instruction and process control, not a security boundary. Agent-definition tool limits narrow what a teammate can do but are not a sandbox. Enforce sensitive operations with repository permissions, protected branches, required checks and human review.
