---
description: Detect Claude Code surface, inspect this repository and propose its first AdaptiveTeams roster
---

Initialize AdaptiveTeams for this repository. Follow `CLAUDE.md` (sections "Mandatory capability preflight" and "First initialization only"). It is authoritative where this command is shorter.

1. **Existing roster:** if `.claude/team-roster.json` exists, do not initialize. Run `python3 scripts/validate-roster.py .claude/team-roster.json`, report the result and point the owner to `/adaptive-status`. Stop.
2. **Surface:** detect Web/cloud, desktop or terminal/CLI from runtime evidence and say what the evidence was.
3. **Preflight steps 1–3:** check the variable (print only that variable), interactive session, and Agent tool `name` parameter. Report each as pass, fail or unknown.
   - Variable missing on **Web**: if this session has several repositories or is a project thread, the repo's `.claude/settings.json` is not applied. Tell the owner to add `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` to the cloud environment's environment variables, or to use a single-repository session, then start a new session.
   - Variable missing on **terminal/desktop**: point to `.claude/settings.json` `env`, `.claude/settings.local.json` or a shell export, then restart.
   - Variable is `1` but the Agent tool has no `name` parameter: on Web, the session cannot host native teams (see the known limitation in `CLAUDE.md`). Direct the owner to an interactive terminal or local desktop session. On terminal/desktop, check that the session is interactive (not `-p`) and that Claude Code is up to date.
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
