---
description: Detect Claude Code surface, inspect this repository and propose its first AdaptiveTeams roster
---

Initialize only if no locked `.claude/team-roster.json` exists.

First detect the execution surface (Claude Code Web/cloud, desktop or terminal/CLI) using reliable runtime evidence. Read `CLAUDE.md` and `.claude/team-policy.json`. Follow the matching surface workflow in `docs/installation.md` and `docs/working-with-agents.md`.

**Mandatory native capability preflight:** verify that this session exposes real native Claude Code Agent Teams creation and coordination, not merely an ordinary Agent/subagent tool. On Web, check that `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` is configured in the cloud environment and that this session actually exposes native team operations. If the variable is missing, explain how to set it in Claude Code Web environment settings and ask the owner to start a fresh session. If native capability is unavailable or ambiguous, stop. Do not propose a fake team, spawn ordinary subagents as substitutes, or write a roster.

If capability is available, inspect the repository mission, structure, languages, architecture, tests, dependencies, risks and delivery requirements. Independently choose the smallest effective native team. Present names, roles, responsibilities, boundaries and deliverables, with a reason for each role. Wait for the owner's explicit approval before spawning anyone. Do not ask the owner to choose team size or roles.

After approval, create the real native team, verify actual membership, save `.claude/team-roster.json`, and run `python scripts/validate-roster.py .claude/team-roster.json` if available. Do not claim success unless verified. If a locked roster exists, stop and direct the owner to the status command. Never simulate teammates with subagents.
