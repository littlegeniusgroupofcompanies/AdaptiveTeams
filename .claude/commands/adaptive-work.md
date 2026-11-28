---
description: Execute a task using the existing locked AdaptiveTeams roster
---

Execute the task below with the locked AdaptiveTeams roster. Follow `CLAUDE.md`, especially "Instantiating the locked roster in a later session".

1. **Validate the roster:** `python3 scripts/validate-roster.py .claude/team-roster.json`. If the roster is missing or invalid, stop and report. Do not create or repair one.
2. **Find the live team:** check whether this session already has a verified team. That means `.claude/team-session.json` names a team whose `config.json` exists now, and `python3 scripts/validate-roster.py .claude/team-roster.json --session .claude/team-session.json --live` exits 0.
3. **If there is no live team, instantiate it:**
   1. Pass preflight steps 1–3.
   2. Spawn exactly the roster's teammates by their roster names and agent types, with their roster responsibilities and the task context in each spawn prompt.
   3. Write `.claude/team-session.json` and run the validator with `--session` and `--live`.
   4. If anything fails or differs, stop and report. Do not substitute, rename or add teammates, and do not fall back to unnamed subagents posing as teammates.
4. **Plan and execute** within the roster. Assign tasks to the owners of the affected paths. Use the shared task list and `SendMessage`, avoid overlapping file edits, report blockers early and run relevant checks.
5. If the task does not fit the roster, keep the roster unchanged, explain the gap and offer alternatives. Ask before any approval-gated action in `CLAUDE.md`.
6. **Report** completed work, test results, changed files, risks, and whether the roster and live team stayed unchanged.

Task: $ARGUMENTS
