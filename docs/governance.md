# Governance and roster lock

## Initial formation

The owner starts the process through the explicit `/adaptive-init` command. Claude independently chooses the smallest effective team size, teammate names and specialist roles after inspecting the project. It then presents the complete roster proposal and waits for the owner's explicit approval before creating any teammates. The owner does not have to choose the team size or roles.

This separates autonomous team design from human authorization to create the team.

## What becomes locked?

After the real native team has been created, verified and recorded:

- Membership
- Teammate names/identities
- Roles
- Core responsibilities and authority boundaries

The Team Lead may plan and allocate tasks inside those approved boundaries. Breaking work into tasks does not itself constitute a role change.

## What requires explicit authorization?

Adding, removing, replacing or renaming a teammate; changing a role or core responsibility; merging/splitting roles; or replacing the team.

A broad task request is not consent. If work exceeds capacity, the Team Lead must report the gap and preserve the roster while awaiting direction.

## Sensitive actions

Require owner approval before remote pushes, merges, releases, deployments, permission/secret changes, protected branch changes, destructive operations or production data changes.

## Audit trail

For every approved roster change, append date, owner authorization summary, previous roster, exact change, reason and validation result to `.claude/team-change-log.md`. Do not record secrets or private approval details.

## Enforcement reality

Claude instructions are not an access-control system. Use GitHub branch rules, least-privilege credentials, required reviews and CI to enforce repository-level controls.
