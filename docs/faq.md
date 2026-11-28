# FAQ

## Does AdaptiveTeams support Claude Code Web?
Yes. AdaptiveTeams is one framework for Claude Code Web/cloud, desktop and terminal/CLI. It detects the active surface and adapts its instructions. Agent Teams is experimental, so each Web session must pass a real native capability check before initialization.

## What prompt should I use in Claude Code Web?
Use the dedicated Web/cloud prompt in the [Installation guide](installation.md#claude-code-web--cloud--dedicated-prompt). It covers connected-repository installation, cloud environment setup, fresh sessions and native capability verification. Then run `/adaptive-init-web` or the surface-detecting `/adaptive-init`.

## Why set CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 in Web?
Agent Teams is experimental and disabled by default. Configure the variable in Claude Code Web's environment-variable settings, then start a fresh session. A project `.claude/settings.json` entry alone does not prove the cloud environment inherited it.

## I set the variable, but Claude says it cannot create a team. Why?
The variable is not proof that native Agent Teams operations are exposed in that Web session/version. The session must verify real native creation and coordination. If only ordinary Agent/subagent tools are available, AdaptiveTeams stops without simulating teammates or creating a roster.

## Does Claude decide team size?
Yes. Claude inspects the project, chooses the smallest effective team and roles, presents the proposal and waits for explicit owner approval before spawning.

## Can the team change itself later?
No. Membership, names, roles and core responsibilities are locked after successful initialization. Changes require explicit owner authorization.

## Are these ordinary subagents?
No. AdaptiveTeams uses Claude Code native Agent Teams. Ordinary subagents are not substitutes.

## Does the roster file create the team?
No. Claude Code creates/manages the actual team. The roster records verified membership and governance.

## Does this guarantee agents cannot violate rules?
No. Prompt files are not security controls. Use GitHub permissions, protected branches, CI and human review.

## Does it work identically on terminal, desktop and Web?
No. The framework adapts instructions, but controls and capabilities vary by version and surface. See Anthropic's [Web guide](https://code.claude.com/docs/en/claude-code-on-the-web) and [Agent Teams guide](https://code.claude.com/docs/en/agent-teams).

## Does every project need multiple teammates?
No. Claude chooses the smallest effective team. For a small task it may recommend no additional specialists and explain why.
