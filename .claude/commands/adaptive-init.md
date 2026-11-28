---
description: Analyze this repository and propose its first AdaptiveTeams roster
---

Initialize AdaptiveTeams only if no locked `.claude/team-roster.json` already exists.

Read `CLAUDE.md` and `.claude/team-policy.json`. Inspect this repository's mission, structure, languages, architecture, tests, dependencies, risks and delivery requirements. Independently choose the smallest effective native Claude Code Agent Team and explain each proposed teammate's role, responsibility boundaries and deliverables.

Show me the complete proposed roster, including names, roles, responsibilities, boundaries and expected deliverables. Do not spawn anyone until I explicitly approve the proposed roster. I do not need to choose team size or roles; you must decide those from repository evidence. After my approval, create the real native Agent Team, verify actual membership, save `.claude/team-roster.json`, and run `python scripts/validate-roster.py .claude/team-roster.json` if the validator exists. Do not claim success unless verified. If a locked roster already exists, stop and direct me to the status command. Never simulate teammates with subagents.
