---
description: Detect Claude Code surface, inspect this repository and propose its first AdaptiveTeams roster
---

Initialize AdaptiveTeams for this repository. Follow `CLAUDE.md` (sections "Mandatory capability preflight" and "First initialization only"). It is authoritative where this command is shorter.

1. **Existing roster:** if `.claude/team-roster.json` exists, do not initialize. Run `python3 scripts/validate-roster.py .claude/team-roster.json`, report the result and point the owner to `/adaptive-status`. Stop.
2. **Surface:** detect Web/cloud, desktop or terminal/CLI from runtime evidence and say what the evidence was.
3. **Preflight steps 1–3:** check the variable (print only that variable), interactive session, and Agent tool `name` parameter. Report each as pass, fail or unknown.
   - **Web, no `name` parameter:** explain the cause as described in `CLAUDE.md` ("When step 3 fails"). Either the setting reached this session after it started, or it was never present. Say that new sessions get teammates automatically once `.claude/settings.json` is on the default branch (single-repository sessions), or immediately with the one-time cloud environment variable. Give those steps. Do not ask the owner to retry this session.
   - Variable missing on **terminal/desktop**: point to `.claude/settings.json` `env`, `.claude/settings.local.json` or a shell export, then restart.
   - **Terminal/desktop, variable `1` but no `name` parameter:** the session is probably non-interactive (`-p`) or started before the variable was set. Restart it interactively, and update Claude Code if the problem persists.
   - **Interactive status unknown, but variable and `name` present:** continue. The team config check after spawning (preflight step 4) decides.
   - On any failure or unknown: stop. Spawn nothing, write no roster, simulate nothing.
4. **Analyze** the repository: mission, structure, languages, architecture, tests, dependencies, deployment, risks and requested outcome.
5. **Decide:** if a single session or ordinary subagents fit better, recommend that with reasons and stop without a roster.
6. **Propose** the smallest effective team: names, roles, responsibilities, allowed paths, dependencies, deliverables and why each role is needed. Do not ask the owner to choose size or roles. Wait for explicit approval of the complete proposal.
7. **After approval:**
   1. Create `.claude/agents/<name>.md` per teammate from `templates/teammate-agent.md`.
   2. Spawn each teammate with a named Agent call using that agent type.
   3. Confirm the team `config.json` lists them (preflight step 4).
   4. Write `.claude/team-roster.json` (schema 2.0, status `locked`, no agent IDs) and `.claude/team-session.json`.
   5. Run `python3 scripts/validate-roster.py .claude/team-roster.json --session .claude/team-session.json --live`.
8. **Report separately:** surface, variable, interactive, spawn primitive, proposal, approval, spawn, membership verification and validator result. If any step failed, say so, do not call the roster locked, and remove a roster you wrote in this run.

Never pass `name` to the Agent tool except to spawn approved teammates.
