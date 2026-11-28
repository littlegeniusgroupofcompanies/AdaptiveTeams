# Installation

## One-prompt installation (recommended)

Open Claude Code **inside the project repository you want to equip**. Paste the prompt below. It includes the official AdaptiveTeams source URL, tells Claude what to copy, protects existing project files, enables native Agent Teams and then runs the initialization process.

```text
Install AdaptiveTeams into this repository from its official source:
https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams

First, inspect the source repository's README, installation guide, CLAUDE.md, .claude configuration and commands. Clone or otherwise retrieve the source into a temporary directory. Install the framework files into the root of my current project: merge the AdaptiveTeams instructions into CLAUDE.md, merge .claude/settings.json and the .claude/commands/ files without overwriting unrelated settings or commands, and copy the team policy, roster example, team change log, roster validator and useful templates/docs. Do not replace my project's README, LICENSE, source files, environment files, GitHub workflows or existing project configuration. If a target file already exists, inspect it and merge carefully; show me any conflict you cannot resolve safely. Do not copy secrets or source-project-specific data. Verify the installed files and explain what was installed.

Enable Claude Code native Agent Teams for this project using the documented setting CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1. Preserve all existing environment settings. If the current Claude Code version or surface does not support native Agent Teams, stop and explain rather than using ordinary subagents as substitutes.

Initialize AdaptiveTeams for this repository. Inspect the project mission, files, architecture, languages, tests, dependencies, risks and delivery goals before deciding the team. Independently choose the smallest effective native Claude Code Agent Team, with only the specialist roles justified by repository evidence. Explain each proposed teammate, role, responsibilities, boundaries and expected deliverables. Wait for my approval of this initial roster before spawning anyone. After approval, create the real native Agent Team, verify the actual membership, save .claude/team-roster.json, and run the roster validator. Lock membership, names, roles and responsibilities after successful verification. Do not simulate teammates or use ordinary subagents as substitutes. If native Agent Teams is unavailable, stop and explain.
```

**Important:** run this from the root of the target project in Claude Code. The GitHub URL is the source reference; without it, the initialization text alone would only describe how to form a team and would not tell Claude where to download AdaptiveTeams.

## Manual installation

If you prefer to install it yourself:

1. Open [AdaptiveTeams on GitHub](https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams).
2. Select **Code → Download ZIP**, or clone it:

   ```bash
   git clone https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams.git
   ```

3. Copy/merge these framework components into the root of your target project:
   - `CLAUDE.md`
   - `.claude/settings.json`
   - `.claude/team-policy.json`
   - `.claude/commands/`
   - `scripts/validate-roster.py`
   - `.claude/team-roster.example.json` and `.claude/team-change-log.md` as reference files
4. Do not overwrite an existing `CLAUDE.md` or `.claude/settings.json`; merge the AdaptiveTeams instructions and environment setting with your current configuration.
5. Start Claude Code in the target project and use the one-prompt installation above, or paste the initialization prompt from [Commands](commands.md#initialize).

## Enable native Agent Teams

AdaptiveTeams requires Claude Code's native Agent Teams feature. It is experimental and the documented environment variable is:

```text
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

The repository's `.claude/settings.json` includes this project-level environment setting. If you set it manually:

**Windows PowerShell (current terminal):**
```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS = "1"
claude
```

**macOS / Linux (current shell):**
```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
claude
```

Check Anthropic's [official Agent Teams documentation](https://code.claude.com/docs/en/agent-teams) for current requirements and surface-specific controls.

## Initial roster approval

Claude chooses the team size and specialist roles independently after inspecting the project. It must show you the proposed roster and wait for your explicit approval before spawning teammates. You do not have to design the team yourself.

After you approve, Claude creates the real native team, verifies membership, writes `.claude/team-roster.json` and runs the validator. Do not treat a proposed roster as an active team until these steps succeed.

## Verify installation

From the project root:

```bash
python scripts/validate-roster.py .claude/team-roster.json
```

This checks the roster file's structure and approval record. It cannot independently inspect Claude Code's live team; Claude must separately verify the actual teammates.

## Compatibility note

Agent Team controls differ across Claude Code versions and terminal, desktop and web surfaces. If the current surface does not expose a documented team operation, use a supported Claude Code surface rather than claiming the operation succeeded.
