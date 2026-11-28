# Quick start

## 1. Requirements

- Claude Code installed and authenticated.
- A project repository with a clear mission or task description.
- A Claude Code version and surface that supports native Agent Teams.
- Git installed if you intend to version the roster and policy files.

## 2. Install the framework

Copy `CLAUDE.md`, the `.claude/` directory and any desired templates into the root of the project you want Claude to work on. Merge with existing files; do not overwrite existing project instructions blindly.

## 3. Enable native Agent Teams

Set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in your environment or merge the provided `.claude/settings.json` into your project settings. See [Installation](installation.md).

## 4. Initialize

Open Claude Code in the target project and send the initialization prompt from [Commands](commands.md#initialize).

Claude analyzes the repository, independently chooses the team size and specialist roles, and creates the initial native team under your explicit `/adaptive-init` instruction. You do not have to choose roles or team size. Once created, it saves and validates the roster.

## 5. Verify the lock

Confirm that `.claude/team-roster.json` exists, has `"status": "locked"`, and matches the actual native Agent Team. Run:

```bash
python scripts/validate-roster.py .claude/team-roster.json
```

Copy the validator into the target project if you want to run it there.

## Important

Do not run initialization again over an existing locked roster. Use the status command to inspect the current team. A new roster or any membership/role change requires your explicit authorization.
