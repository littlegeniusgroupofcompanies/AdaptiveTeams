# Quick start

## 1. Requirements

- Claude Code installed and authenticated.
- A project repository with a clear mission or task description.
- A Claude Code version and execution surface that supports native Agent Teams, in an **interactive** session (`-p` and Agent SDK runs never spawn teammates).
- Python 3 to run the validator (optional but recommended).
- Git access if you intend to version the roster and policy files.

## 2. Install the framework

Use the [Installation guide](installation.md). Choose the Web/cloud prompt when working in Claude Code Web, or the terminal/desktop prompt for those surfaces. Merge the framework into the target project; do not overwrite existing instructions or settings blindly.

## 3. Enable native Agent Teams

Set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` for your surface. The committed `.claude/settings.json` covers terminal, desktop and single-repository cloud sessions. Cloud sessions with several repositories, and project threads, need the variable in the cloud environment's settings, followed by a new session. See [Enable native Agent Teams](installation.md#enable-native-agent-teams).

## 4. Initialize

Run `/adaptive-init` for automatic surface detection, or `/adaptive-init-web` in Web. Claude first runs the preflight: the variable, an interactive session, and an Agent tool `name` parameter. If any check fails, initialization stops; no simulated team or roster is created.

When native capability is available, Claude analyzes the repository, independently chooses the team size and specialist roles, and presents the roster for your approval. You do not choose roles or team size. Only after approval does Claude create the native team, verify it, save and validate the roster.

## 5. Verify the lock

Confirm that `.claude/team-roster.json` exists with `"status": "locked"`, and that it matches the live team:

```bash
python3 scripts/validate-roster.py .claude/team-roster.json --session .claude/team-session.json --live
```

Exit code `0` means the roster, this session's record and the live team config agree. `3` means a membership mismatch. Review the roster and the `.claude/agents/` definitions, then commit them.

## 6. Later sessions

Teams last one session. Use `/adaptive-work <task>`: it spawns exactly the locked roster again, records it and validates it before working. `/adaptive-status` reports without spawning.

## Important

Do not run initialization again over an existing locked roster. Use `/adaptive-status` to inspect it. A new roster or any membership/role change requires your explicit authorization.
