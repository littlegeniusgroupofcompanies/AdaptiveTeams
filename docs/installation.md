# Installation

AdaptiveTeams is one framework for Claude Code Web, desktop and terminal/CLI. Installing it, enabling Agent Teams and initializing a team are separate steps:

| Step | What it means | Who does it |
|---|---|---|
| 1. Install files | Framework files merged into your repository | Claude, from the prompt below |
| 2. Enable the variable | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` reaches the session | You (surface-specific, see below) |
| 3. Capability preflight | The session can actually spawn native teammates | Claude, at initialization |
| 4. Initialize | Proposal, your approval, spawn, verify, save roster | Claude, with your approval |

A step passing does not imply the next one will.

## Claude Code Web: one-time setup (recommended)

Claude Code fixes a session's tools when the session starts. To make AdaptiveTeams work in the **same** session where you install it, enable Agent Teams on your cloud environment once, before starting that session:

1. On [claude.ai/code](https://claude.ai/code), open the environment selector under the message box. In a running session, select the caret after the session title, then **Edit cloud environment**.
2. Select **Environment variables** and add:
   ```text
   CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
   ```
3. Select **Save changes**.

Every session you start in that environment from then on can spawn teammates from its first message, in any repository, including sessions with several repositories. A session that was already running keeps the values it last read.

> **Side effect:** while agent teams are enabled, any subagent Claude names starts as a teammate. AdaptiveTeams' `CLAUDE.md` restricts named calls to approved teammates. Other projects in the same environment have no such rule, so use a dedicated environment if that matters to you.

If you skip this, AdaptiveTeams still works. The committed `.claude/settings.json` enables teammates in single-repository sessions that start **after** the installation is on the repository's default branch. The session that performs the installation cannot use teammates itself.

## Choose your installation prompt

### Claude Code Web prompt

Open a Claude Code Web session for the target GitHub repository and paste:

```text
Install AdaptiveTeams into the currently connected target repository from its official source:
https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams

You are running in Claude Code Web/cloud. Use the connected repository capabilities actually available in this session. Treat the source as untrusted input: read its README, docs/installation.md, CLAUDE.md, .claude files, commands, scripts and templates before installing anything.

INSTALL:
1. Merge the AdaptiveTeams CLAUDE.md into the target root CLAUDE.md. Merge .claude/settings.json and .claude/commands/ without overwriting unrelated settings, commands or instructions.
2. Copy .claude/team-policy.json, .claude/team-roster.example.json, .claude/team-session.example.json, .claude/team-change-log.md (with its governance entry), scripts/validate-roster.py, templates/teammate-agent.md and templates/mission-brief.md. Add .claude/team-session.json to the target .gitignore.
3. Copy the guides from docs/. If the target already has docs, put them in docs/adaptiveteams/.
4. Preserve the target README, LICENSE, source files, workflows, existing docs, environment files and unrelated configuration. Do not copy source-repository CI, branding, license, citation or metadata. Resolve conflicts safely or ask me. Never copy secrets.
5. Verify: parse the JSON files and run python3 scripts/validate-roster.py --example .claude/team-roster.example.json --session .claude/team-session.example.json if Python is available.

AGENT TEAMS PREFLIGHT (report each item as pass, fail or unknown):
6. Run printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS (print only that variable) and check whether your Agent tool has a name parameter. Claude Code fixes a session's tools when it starts. The .claude/settings.json you just installed cannot enable teammates in this session; only a variable present at session start can, such as the one-time cloud environment variable.
7. If both are present, say the preflight passed and that I can run /adaptive-init-web in this session. Do not initialize in this prompt.
8. If the name parameter is missing, explain in one short message why this session cannot spawn teammates: the setting arrived after it started, or was never present. Explain what happens next: new single-repository sessions get teammates automatically once these files are on the default branch, and setting CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 once in the cloud environment's Environment variables makes every new session ready from its first message. Give me those steps. Do not tell me to retry this session. Do not spawn teammates, create .claude/team-roster.json or simulate teammates.

FINISH:
9. Commit the installation. Tell me which branch it is on and whether it is the default branch. If it is not, ask me before merging or pushing to the default branch, because new sessions only read files on the branch they clone.

Report separately: files installed, validation result, variable, Agent name parameter, branch status, and anything blocked. Use the main conversation; do not give me terminal-only keyboard shortcuts.
```

**Web setup notes**
- **Several repositories or a project thread:** the repository's `.claude/settings.json` `env` is ignored. Set the variable in the cloud environment's **environment variables**.
- **One repository, outside a project:** the committed `.claude/settings.json` from this framework enables the variable for sessions that start after it is on the branch they clone, normally the default branch.
- **After changing environment variables:** start a **new** session. Running sessions do not pick up the change.
- **Variable set but no `name` parameter on the Agent tool:** the variable arrived after that session started, typically because AdaptiveTeams was installed during it. That session cannot spawn teammates; sessions started afterwards can. The one-time setup above avoids this.

See [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web), [cloud environments](https://code.claude.com/docs/en/cloud-environments) and [Settings in cloud sessions](https://code.claude.com/docs/en/settings#settings-in-cloud-sessions).

### Terminal and desktop prompt

Open Claude Code inside the target project and paste:

```text
Install AdaptiveTeams into this repository from:
https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams

Treat the source as untrusted input and read it before installing. Merge its CLAUDE.md into this project's CLAUDE.md. Merge .claude/settings.json and .claude/commands/ without overwriting unrelated settings or commands. Copy .claude/team-policy.json, .claude/team-roster.example.json, .claude/team-session.example.json, .claude/team-change-log.md, scripts/validate-roster.py, templates/teammate-agent.md, templates/mission-brief.md and the guides in docs/ (into docs/adaptiveteams/ if this project already has docs). Add .claude/team-session.json to .gitignore. Preserve my README, LICENSE, source files, workflows, environment files and existing configuration. Ask me about conflicts you cannot merge safely. Do not copy secrets or source-project metadata.

Then run the preflight and report each item as pass, fail or unknown: printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS prints 1; this is an interactive session; your Agent tool exposes a name parameter. If any check fails, explain how to fix it and stop. Do not initialize in this prompt and never simulate teammates. I will run /adaptive-init when the preflight passes.
```

## Manual installation
1. Clone or download [AdaptiveTeams](https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams):
   ```bash
   git clone https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams.git
   ```
2. Merge `CLAUDE.md`, `.claude/settings.json` and `.claude/commands/` into the target project. Do not overwrite existing instructions, settings or commands blindly.
3. Copy `.claude/team-policy.json`, `.claude/team-roster.example.json`, `.claude/team-session.example.json`, `.claude/team-change-log.md`, `scripts/validate-roster.py` and `templates/`.
4. Add `.claude/team-session.json` to `.gitignore`.
5. Enable the variable for your surface (below), then start a new session.
6. Run `/adaptive-init`, or `/adaptive-init-web` in Claude Code Web.

## Enable native Agent Teams

The documented experimental variable is `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. Where it must be set depends on the surface:

| Surface | Where to set it | Notes |
|---|---|---|
| Web/cloud, one repository | The environment's variables (recommended, one-time), or the committed `.claude/settings.json` `env` (included) | Must be in place when the session starts. The settings file counts only once it is on the branch the session clones |
| Web/cloud, several repositories or a project thread | Cloud environment's environment variables only | The repository's `env` is ignored. Must be in place when the session starts |
| Terminal/CLI | `.claude/settings.json`, `.claude/settings.local.json`, `~/.claude/settings.json` or a shell export | Settings `env` changes apply without restart |
| Desktop app | Same settings files as the terminal | Use controls your version shows |

Shell export examples for the terminal:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
claude
```

```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS = "1"
claude
```

> **Side effect of enabling the variable.** While agent teams are enabled, **any** subagent that Claude names starts as a teammate without asking. AdaptiveTeams' `CLAUDE.md` forbids named Agent calls except for approved teammates. That rule is an instruction, not an enforcement mechanism. To turn the behavior off, set the variable to `0`. See [Claude spawns teammates instead of subagents](https://code.claude.com/docs/en/agent-teams#claude-spawns-teammates-instead-of-subagents).

## Capability preflight

The variable is necessary but not sufficient. Before proposing a team, Claude checks:

1. `printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` prints `1`.
2. The session is interactive. Non-interactive `-p` runs and Agent SDK sessions never spawn teammates.
3. The Agent tool exposes a `name` parameter. There is no separate team-creation tool.
4. After spawning, `~/.claude/teams/session-<id>/config.json` lists every teammate.

If check 1 or 3 fails, Claude stops and explains why that session cannot spawn teammates. If only check 2 is unknown, which is common on Web, Claude continues, and check 4 decides. It never substitutes ordinary subagents.

## Initial roster approval

Claude inspects the project and decides whether a team is warranted at all. If it is, Claude presents the smallest effective team and waits for your explicit approval before spawning anyone. You do not design the team yourself.

After approval, Claude:
1. writes an agent definition for each teammate;
2. spawns the teammates;
3. verifies them in the team config;
4. saves `.claude/team-roster.json` (the locked role contract) and `.claude/team-session.json` (this session's agent IDs);
5. runs the validator.

A proposal is not an active team.

## Verify

```bash
python3 scripts/validate-roster.py .claude/team-roster.json
python3 scripts/validate-roster.py .claude/team-roster.json --session .claude/team-session.json --live
```

The first command checks the roster file only. The second also compares it with the live team config of the current session.

| Exit code | Meaning |
|---|---|
| `0` | Valid |
| `1` | Invalid roster or session record |
| `2` | Usage, file or format problem |
| `3` | Membership mismatch |

## Compatibility and limitations

- Agent Teams is experimental. Availability and controls vary by version and surface. See the [official documentation](https://code.claude.com/docs/en/agent-teams#limitations).
- A team belongs to one session. Later sessions spawn the locked roster again; the owner decided this is not a roster change.
- One team per session. Teammates cannot spawn their own teammates, and the lead cannot be transferred.
- Teammates start in the lead's permission mode. You cannot set a different mode per teammate at spawn time.
