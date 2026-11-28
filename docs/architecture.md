# Architecture

## Components

- `CLAUDE.md`: operating contract loaded by Claude Code.
- `.claude/settings.json`: enables the experimental Agent Teams feature for the project.
- `.claude/team-policy.json`: machine-readable summary of governance rules.
- `.claude/team-roster.json`: generated, project-specific record of the actual approved roster.
- `scripts/validate-roster.py`: checks required roster fields and uniqueness.
- `docs/`: human-facing documentation.

## Lifecycle

1. Owner invokes initialization.
2. Claude inspects project evidence.
3. Claude chooses a justified team size and roles.
4. Owner reviews and explicitly approves the proposed initial roster.
5. Claude creates real native Agent Team teammates only after approval.
6. Claude records actual membership and validates the roster.
7. Team works within fixed responsibilities.
8. A roster change is possible only after explicit owner authorization and an audit entry.

## Roster data

The roster is a record, not a mechanism that creates or enforces the Agent Team. The actual Agent Team is managed by Claude Code. Keep the roster synchronized with the actual team and do not store secrets or sensitive project data in it.

## No false enforcement claims

The policy is an instruction and process control. It cannot prevent a sufficiently privileged process from editing files or making GitHub API calls. Enforce sensitive operations with repository permissions, protected branches, required checks and human review.
