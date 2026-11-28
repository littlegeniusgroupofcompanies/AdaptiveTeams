---
description: Report AdaptiveTeams roster and teammate progress without changing it
---

Report AdaptiveTeams status. This command is read-only: spawn nobody, and change no roster, agent definition or session record.

1. **Roster:** run `python3 scripts/validate-roster.py .claude/team-roster.json` and report the result. If the roster is absent or invalid, report that and stop.
2. **Contract:** list the locked roster: each member's name, role, responsibilities, allowed paths and deliverables.
3. **Live team:**
   - If `.claude/team-session.json` exists, run `python3 scripts/validate-roster.py .claude/team-roster.json --session .claude/team-session.json --live` and report the exit code and messages.
   - A missing team config means the record belongs to an earlier session. Say that no team is instantiated in this session; that is normal, because teams are session-scoped.
4. **Progress:** for a live team, report each teammate's current task, progress, blockers and next deliverable, using the shared task list and teammate messages.
5. **Discrepancies:** report any difference between the roster, the session record and the live team. Do not repair it.
