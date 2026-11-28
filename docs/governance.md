# Governance and roster lock

## Initial formation

The owner delegates initial analysis, design and formation through the explicit `/adaptive-init` command. Claude independently chooses team size, teammate names and specialist roles after inspecting the project, then creates the initial team without asking the owner to select roles or approve a second time. Claude reports the roster and rationale after creation.

This separates autonomous design from human authorization.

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
