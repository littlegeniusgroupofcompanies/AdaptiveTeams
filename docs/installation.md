# Installation

AdaptiveTeams is one framework for Claude Code Web, desktop and terminal/CLI. Install it once; the project instructions detect the active surface and adapt the workflow.

## Choose your installation prompt

### Claude Code Web / cloud — dedicated prompt

Open a Claude Code Web session for the target GitHub repository and paste:

```text
Install AdaptiveTeams into the currently connected target repository from its official source:
https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams

You are running in Claude Code Web/cloud. Use the connected repository capabilities actually available in this session. Inspect the source README, installation guide, CLAUDE.md, .claude configuration, commands, scripts and docs before installing.

INSTALL:
1. Retrieve the official source. Merge AdaptiveTeams instructions into the target root CLAUDE.md; merge .claude/settings.json and .claude/commands without overwriting unrelated settings, commands or project instructions. Copy team policy, roster example, team change log, validator, useful templates and relevant docs. If the target has its own docs, place framework docs in docs/adaptiveteams/.
2. Preserve target README, LICENSE, source files, workflows, existing docs, environment files and unrelated configuration. Do not copy source-repository-specific CI, branding, license or metadata. Resolve conflicts safely or ask me. Never copy secrets.
3. Verify installed files and parse/check JSON and validator scripts where this session has the required runtime.

WEB ENVIRONMENT:
4. Explain that native Agent Teams is experimental and requires CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 in the Claude Code Web environment's environment-variable settings. Editing .claude/settings.json alone does not configure the cloud environment.
5. Check whether the connected Web environment has that variable. Do not dump the environment or expose secrets.
6. If missing and you cannot configure it through an explicitly available supported UI, stop before initialization. Give me exact UI steps to add CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS with value 1, save the environment and start a fresh Web session. Do not claim the current session inherited a later change.
7. In the fresh session, verify that native Agent Teams creation and coordination are actually exposed. An ordinary Agent/subagent tool is NOT sufficient. The variable alone does not prove capability.
8. If native operations are unavailable or ambiguous, finish/report installation but STOP before spawning teammates or creating .claude/team-roster.json. Explain the missing capability. Never simulate teammates.

INITIALIZE ONLY AFTER PREFLIGHT:
9. Inspect the project's mission, architecture, languages, tests, dependencies, risks and delivery goals.
10. Independently choose the smallest effective native team. Propose names, roles, responsibilities, boundaries, dependencies and deliverables with reasons.
11. Wait for my explicit approval of the complete initial roster before spawning anyone. Do not ask me to choose team size or roles.
12. After approval, create the actual native team, verify membership, save .claude/team-roster.json, run the validator and lock the roster only after successful verification.
13. Report separate statuses: files installed, Web variable configured, native capability detected, roster proposed, owner approval received, team spawned, membership verified and roster saved. Never conflate these states.

Use the main Web conversation to communicate with the Team Lead. Do not give me terminal-only keyboard shortcuts as Web instructions.
```

**Web setup notes**
- Add the variable in Claude Code Web's **environment settings**, not just the repository's `.claude/settings.json`.
- Start a **new cloud session** after saving an environment-variable change.
- Agent Teams is experimental. A set variable is not proof that a particular Web session can create a native team.
- If only ordinary subagents are exposed, installation may finish, but initialization must stop without a fake team or roster.

See Anthropic's [Claude Code on the web guide](https://code.claude.com/docs/en/claude-code-on-the-web) and [Agent Teams guide](https://code.claude.com/docs/en/agent-teams).

### Claude Code terminal / desktop — installation prompt

Open Claude Code inside the target project and paste:

```text
Install AdaptiveTeams into this repository from:
https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams

Inspect the source README, installation guide, CLAUDE.md, .claude configuration, commands, scripts and docs. Merge AdaptiveTeams instructions into this project's CLAUDE.md; merge .claude/settings.json and .claude/commands without overwriting unrelated settings or commands. Copy the team policy, roster example, change log, validator, useful templates and relevant docs. Preserve my README, LICENSE, source files, workflows, environment files and existing configuration. Ask me about conflicts you cannot safely merge. Do not copy secrets or source-project-specific metadata.

Enable native Claude Code Agent Teams using CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 in the supported settings/environment for this surface. Detect the surface and verify this session exposes real native team creation and coordination; an ordinary Agent/subagent tool is insufficient. If native capability is unavailable or ambiguous, finish installation, explain the limitation and stop before writing a roster. Never simulate teammates.

If native capability is available, inspect the project and independently choose the smallest effective team. Present teammate names, roles, responsibilities, boundaries and deliverables. Wait for my explicit approval before spawning anyone. After approval, create the real team, verify actual membership, save .claude/team-roster.json, run the validator and lock the roster. Do not claim success unless verified.
```

## Manual installation
1. Open [AdaptiveTeams on GitHub](https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams).
2. Select **Code → Download ZIP**, or clone it:
   ```bash
   git clone https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams.git
   ```
3. Merge `CLAUDE.md`, `.claude/settings.json`, `.claude/team-policy.json`, `.claude/commands/`, `scripts/validate-roster.py`, roster example, change log and relevant docs into the target project.
4. Preserve existing project instructions, settings and commands; do not overwrite blindly.
5. Configure the Agent Teams variable for the current surface. Start a fresh session after changing cloud environment settings.
6. Run `/adaptive-init` for automatic surface detection, or `/adaptive-init-web` in Web.

## Enable native Agent Teams

The documented experimental variable is:

```text
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

**Web/cloud:** add it in the Claude Code Web environment's environment-variable settings, save, then start a new session. A project `.claude/settings.json` entry alone does not configure the cloud environment.

**Windows PowerShell:**
```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS = "1"
claude
```

**macOS / Linux:**
```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
claude
```

See Anthropic's [Agent Teams documentation](https://code.claude.com/docs/en/agent-teams) for current requirements.

## Initial roster approval

Claude detects the surface and checks native capability. If available, it inspects the project, chooses the smallest effective team, presents the roster and waits for your explicit approval before spawning. You do not design the team yourself. After approval, Claude creates the real team, verifies membership, writes `.claude/team-roster.json` and runs the validator. A proposal is not an active team.

## Verify installation

```bash
python scripts/validate-roster.py .claude/team-roster.json
```

This validates roster structure and approval record; Claude must separately verify live team membership.

## Compatibility and limitations

Agent Teams is experimental; availability and controls vary by version and surface. The environment variable is necessary where documented but is not sufficient evidence that a session exposes native team operations. If native capability is missing or ambiguous, stop before spawning or writing a roster. Never substitute ordinary subagents.
