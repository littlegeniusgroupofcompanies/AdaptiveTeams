# Quick start

## 1. Requirements

- Claude Code installed and authenticated.
- A project repository with a clear mission or task description.
- A Claude Code version and execution surface that supports native Agent Teams.
- Git access if you intend to version the roster and policy files.

## 2. Install the framework

Use the [Installation guide](installation.md). Choose the Web/cloud prompt when working in Claude Code Web, or the terminal/desktop prompt for those surfaces. Merge the framework into the target project; do not overwrite existing instructions or settings blindly.

## 3. Enable native Agent Teams

Set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the environment supported by your surface. In Claude Code Web, configure it in the Web environment's environment-variable settings and start a fresh session. See [Installation](installation.md).

## 4. Initialize

Run `/adaptive-init` for automatic surface detection, or `/adaptive-init-web` in Web. Claude first verifies native team capability in the current session. If only ordinary subagents are available, initialization stops; no simulated team or roster is created.

When native capability is available, Claude analyzes the repository, independently chooses the team size and specialist roles, and presents the roster for your approval. You do not choose roles or team size. Only after approval does Claude create the native team, verify it, save and validate the roster.

## 5. Verify the lock

Confirm that `.claude/team-roster.json` exists, has `"status": "locked"`, and matches the actual native Agent Team. Run:

```bash
python scripts/validate-roster.py .claude/team-roster.json
```

Copy the validator into the target project if you want to run it there.

## Important

Do not run initialization again over an existing locked roster. Use the status command to inspect the current team. A new roster or any membership/role change requires your explicit authorization.
