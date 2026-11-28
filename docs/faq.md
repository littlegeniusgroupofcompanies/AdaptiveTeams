# FAQ

## Does AdaptiveTeams support Claude Code Web?
Yes. AdaptiveTeams is one framework for Claude Code Web/cloud, desktop and terminal/CLI. Agent Teams is experimental, so each session must pass the capability preflight before initialization or instantiation.

## What prompt should I use in Claude Code Web?
Use the [Web prompt](installation.md#claude-code-web-prompt) to install, then run `/adaptive-init-web`.

## I added the variable to `.claude/settings.json`, but it isn't set in my cloud session. Why?
A cloud session reads the repository's `.claude/settings.json` `env` only when the session has **one** repository and is not a project thread. Sessions with several repositories, and project threads, ignore it. Add `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` to the cloud environment's environment variables and start a new session. See [Settings in cloud sessions](https://code.claude.com/docs/en/settings#settings-in-cloud-sessions).

## The variable is set, but Claude says it cannot create a team. Why?
Usually the variable arrived after the session started; see [why the installing session can't spawn teammates](#why-cant-the-session-that-just-installed-adaptiveteams-spawn-teammates).

Claude spawns native teammates through the Agent tool's `name` parameter in an **interactive** session. There is no separate team-creation tool. If the Agent tool has no `name` parameter, or the session is non-interactive (`-p`, Agent SDK), teammates cannot be spawned. AdaptiveTeams then stops without simulating a team or writing a roster.

## Does Agent Teams work in Claude Code Web?
Yes. A fresh Web session that has the variable when it starts shows the Agent tool's `name` parameter. The [one-time setup](installation.md#claude-code-web-one-time-setup-recommended) makes every session ready, including the one where you install AdaptiveTeams.

## Why can't the session that just installed AdaptiveTeams spawn teammates?
Claude Code fixes a session's tools when the session starts. The `.claude/settings.json` written during installation sets the variable, but too late for that session's Agent tool. Sessions started afterwards have teammates, once the files are on the default branch. With the one-time environment variable, even the installing session has them. The same applies to sessions that are older than the installation.

## Why is my team gone in a new session?
Native teams belong to one session. Claude Code deletes the team config when the session ends and does not restore teammates on resume. The locked roster keeps the approved roles. `/adaptive-work` or `/adaptive-review` spawns exactly that roster again and records the new agent IDs in `.claude/team-session.json`. That is instantiation, not a roster change.

## Does Claude decide team size?
Yes. Claude inspects the project, decides whether a team is warranted, chooses the smallest effective team, presents it and waits for explicit owner approval before spawning.

## Does every project need a team?
No. Teams cost significantly more tokens and suit parallel, independent work. For small or sequential tasks Claude should recommend a single session or ordinary subagents and create no roster.

## Can the team change itself later?
No. Membership, names, roles, responsibilities, allowed paths and agent definitions are locked. Changes require explicit owner authorization and a change-log entry.

## Are these ordinary subagents?
No. A teammate is a separate Claude Code session that shares a task list and messages other teammates directly. Ordinary subagents only report back to the caller. AdaptiveTeams never presents subagents as teammates.

## Could Claude start a team without my approval?
With the variable enabled, any **named** Agent call starts a teammate without confirmation. AdaptiveTeams' `CLAUDE.md` forbids named calls except for approved teammates, but that is an instruction, not enforcement. If you want no teams at all in a project, set the variable to `0`.

## Does the roster file create the team?
No. Claude Code creates the team. The roster records the approved roles. The validator's `--live` option compares the roster with the team config Claude Code writes.

## Does this guarantee agents cannot violate rules?
No. Prompt files are not security controls. Agent-definition tool limits narrow what a teammate can do but are not a sandbox. Use GitHub permissions, protected branches, CI and human review.

## Does it work identically on terminal, desktop and Web?
No. Controls and capabilities vary by version and surface. Split-pane mode needs tmux or iTerm2. See Anthropic's [Web guide](https://code.claude.com/docs/en/claude-code-on-the-web) and [Agent Teams guide](https://code.claude.com/docs/en/agent-teams).
