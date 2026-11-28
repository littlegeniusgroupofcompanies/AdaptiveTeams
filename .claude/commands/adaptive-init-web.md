---
description: Initialize AdaptiveTeams in Claude Code Web with cloud environment and native capability checks
---

Initialize AdaptiveTeams in this Claude Code Web/cloud session only if no locked `.claude/team-roster.json` exists.

1. Confirm this is Claude Code Web/cloud using reliable runtime evidence. Read `CLAUDE.md`, `.claude/team-policy.json` and `docs/installation.md`.
2. Check whether the Web environment has `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. A project `.claude/settings.json` entry does not prove the cloud environment has it. If missing, tell the owner to add the variable in Claude Code Web environment settings, save and start a fresh session. Stop initialization in this session.
3. Verify that this session exposes real native Claude Code Agent Teams creation and coordination. An ordinary Agent/subagent tool is not sufficient; the environment variable alone is not proof.
4. If native capability is unavailable or ambiguous, report the exact limitation and stop. Do not spawn ordinary subagents as substitutes, simulate teammates, or write `.claude/team-roster.json`.
5. If capability is available, inspect the repository mission, structure, languages, architecture, tests, dependencies, risks and delivery requirements. Independently choose the smallest effective native team.
6. Present names, roles, responsibilities, boundaries, dependencies and deliverables. Wait for explicit owner approval before spawning. Do not ask the owner to choose team size or roles.
7. After approval, create the real native Agent Team, verify actual membership, save `.claude/team-roster.json`, run the validator and lock the roster only after successful verification.

Use the main Web conversation to communicate with the Team Lead. Do not give terminal-only shortcuts as Web instructions. Report environment-variable, native-capability, proposal, approval, team-creation, membership-verification and roster-validation statuses separately.
