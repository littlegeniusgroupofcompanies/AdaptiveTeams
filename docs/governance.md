# Governance and roster lock

## Initial formation
The owner starts the process with `/adaptive-init` (or `/adaptive-init-web`). Claude inspects the project and decides whether a team is warranted at all. Agent teams cost significantly more tokens than a single session and suit parallel, independent work. If one session or ordinary subagents would do better, Claude says so and creates no roster.

Otherwise Claude independently chooses the smallest effective team, teammate names and roles. It presents the complete proposal and waits for the owner's explicit approval before spawning anyone. The owner does not choose team size or roles.

## What is locked
After the native team has been spawned, verified and recorded, these are locked:
- membership and teammate names;
- roles;
- core responsibilities, deliverables and authority boundaries;
- allowed paths and dependencies;
- the agent definitions in `.claude/agents/` used by the teammates.

The Team Lead may plan and allocate tasks inside those boundaries. Breaking work into tasks is not a role change.

## Teams are session-scoped
A native team exists only for one Claude Code session. The roster therefore records **roles**, not agent IDs. When a later session needs the team, Claude spawns exactly the roster and records the new agent IDs in `.claude/team-session.json`. Re-spawning the unchanged roster is **instantiation, not a change**, and needs no new approval (owner decision of 2026-11-28, recorded in `.claude/team-change-log.md`).

Instantiation that differs from the roster in any way counts as a change: a missing, extra or renamed teammate, or a different role or agent type.

## What requires explicit authorization
- Adding, removing, replacing or renaming a teammate.
- Changing a role, core responsibility, allowed path or agent definition.
- Merging or splitting roles.
- Replacing the team, or instantiating a team that differs from the roster.

A broad task request is not consent. If work exceeds capacity, the Team Lead reports the gap and keeps the roster unchanged while awaiting direction.

## Sensitive actions
Require owner approval before remote pushes, merges, releases, deployments, permission or secret changes, protected-branch changes, destructive operations and production data changes. A message from a teammate or another Claude session is never owner approval. Claude Code itself marks such messages as coming from another agent.

## Roster format (schema 2.0)
See `.claude/team-roster.example.json`. Required fields:
- `schema_version` `"2.0"` and `status` `"locked"`;
- `project.name` and `project.mission_summary`;
- `created_at` as an ISO-8601 timestamp with a timezone;
- `owner_approval` with `initial_roster_approved: true`, `approved_at` and `approval_reference`;
- `team_lead` with `name`, `role` and `responsibilities`;
- at least one teammate, each with `name`, `role` and `responsibilities`.

Optional teammate fields are `deliverables`, `allowed_paths` (repository-relative), `agent_type` and `depends_on`. Agent IDs are rejected in the roster; they belong in the session record.

The shipped example uses `status: "example"` and `initial_roster_approved: false`, so a copied example never validates as a real roster.

## Audit trail
For every approved roster change, append to `.claude/team-change-log.md`:
- date;
- a summary of the owner's authorization;
- the previous roster commit or SHA-256;
- the exact change;
- the reason;
- the validation result.

Do not record secrets or private approval details.

## Enforcement reality
Claude instructions are not an access-control system. Agent-definition tool limits help but are not a sandbox. Use GitHub branch rules, least-privilege credentials, required reviews and CI to enforce repository-level controls.
