# Architecture

## One framework, surface-aware behavior
AdaptiveTeams is installed once. Root `CLAUDE.md` and commands detect Claude Code Web/cloud, desktop or terminal/CLI and adapt environment setup and communication instructions. Governance and roster rules remain the same.

## Components
- `CLAUDE.md`: operating contract, surface detection, native capability preflight and governance.
- `.claude/settings.json`: enables experimental Agent Teams for supported project/local surfaces.
- `.claude/team-policy.json`: machine-readable governance summary.
- `.claude/commands/adaptive-init.md`: automatic surface-detecting initialization.
- `.claude/commands/adaptive-init-web.md`: Web-specific initialization.
- `.claude/team-roster.json`: generated record of the actual approved roster.
- `scripts/validate-roster.py`: validates required roster fields and uniqueness.
- `docs/`: installation and operating guides for each surface.

## Surface-aware setup
1. Detect the active surface from reliable runtime evidence.
2. On Web/cloud, configure `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in Web environment settings and start a fresh session after changes.
3. On terminal/CLI, use documented environment variables and supported project/local settings.
4. On desktop, follow controls available in that version.
5. Verify native Agent Teams creation and coordination in the current session. The variable alone is not proof.
6. If capability is missing or ambiguous, stop before proposing/spawning or writing a roster. Never substitute ordinary subagents.

## Lifecycle
1. Owner invokes initialization.
2. Claude detects the surface and verifies native capability.
3. Claude inspects project evidence and chooses justified roles.
4. Owner explicitly approves the proposed initial roster.
5. Claude creates real native teammates only after approval.
6. Claude records actual membership and validates the roster.
7. Team works within fixed responsibilities.
8. Changes require explicit owner authorization and an audit entry.

## Roster data
The roster is a record, not a mechanism that creates or enforces the Agent Team. Claude Code manages the actual team. Keep the roster synchronized and store no secrets or sensitive project data in it.

## No false enforcement claims
The policy is an instruction/process control, not a security boundary. Enforce sensitive operations with repository permissions, protected branches, required checks and human review.
