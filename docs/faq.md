# FAQ

Short answers first, then a list of problems people actually run into, with fixes.

## General questions

### Do I need to create a new repository?
No. Install AdaptiveTeams into the project you already have. It adds a few files and leaves your code alone. A new, empty repository works for trying it out, but Claude will tell you a team isn't needed until there is real work in it. See [new repository or existing project](installation.md#before-you-start-new-repository-or-existing-project).

### Will the installation create a new branch?
In Claude Code Web, yes. Every Web session works on its own `claude/...` branch, so the installation lands there first. Merge it into your default branch so that new sessions pick it up. See [branches and merging](installation.md#after-installing-branches-and-merging).

### Does it work in Claude Code Web?
Yes, as long as Agent Teams is switched on when the session starts. Do the [one-time Web setup](installation.md#claude-code-web-one-time-setup-recommended) and every new session is ready, including the one where you install.

### Which prompt do I use?
Use the [Claude Code Web prompt](installation.md#claude-code-web-prompt) in the browser, or the [terminal and desktop prompt](installation.md#terminal-and-desktop-prompt) everywhere else. After installing, run `/adaptive-init-web` (Web) or `/adaptive-init` (anywhere).

### Does Claude decide the team size?
Yes. Claude reads the project, decides whether a team is worth it, and proposes the smallest team that fits. Nobody is spawned until you approve the full proposal.

### Does every project need a team?
No. A team costs noticeably more tokens than a single session and only pays off when work can be split into independent parts. For small or sequential work, Claude will recommend a single session.

### Are teammates the same as subagents?
No. A teammate is a separate Claude Code session that shares a task list and messages the others directly. A subagent only reports back to whoever started it. AdaptiveTeams never passes subagents off as teammates.

### Can the team change itself later?
No. Names, roles, responsibilities, allowed paths and agent definitions are locked once you approve them. Any change needs your explicit go-ahead and is written to `.claude/team-change-log.md`.

### Why is my team gone in a new session?
A team only lives as long as the session that created it. The roster keeps the approved roles, and `/adaptive-work` or `/adaptive-review` spawns exactly that roster again in the next session. That doesn't count as a roster change.

### Does the roster file create the team?
No. Claude Code creates the team. The roster records what you approved, and the validator compares the two.

### Is this a security boundary?
No. Instructions in `CLAUDE.md` guide Claude but don't enforce anything. Protect your main branch, use least-privilege tokens, require CI and review pull requests.

### Does it work the same on Web, desktop and terminal?
Mostly, but controls differ. Split panes need tmux or iTerm2 in the terminal. See Anthropic's [Agent Teams guide](https://code.claude.com/docs/en/agent-teams).

## Problems and fixes

### The variable is empty: `printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` prints nothing
**Why:** the session didn't get the setting when it started. Common reasons:
- The cloud environment doesn't have the variable.
- The session has several repositories attached, or runs inside a project; both ignore the repository's `.claude/settings.json`.
- `.claude/settings.json` isn't on the branch the session started from.

**Fix:** do the [one-time Web setup](installation.md#claude-code-web-one-time-setup-recommended) and start a new session. On terminal or desktop, check that `.claude/settings.json` is in the folder you opened, or run `export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` before `claude`.

### The variable is `1`, but the Agent tool has no `name` parameter
**Why:** the setting reached the session after it started. A session's tools are fixed at start, so this session can't spawn teammates however often the variable is set. It happens in the session that just installed AdaptiveTeams, and in any chat that is older than the installation.

**Fix:** with the [one-time Web setup](installation.md#claude-code-web-one-time-setup-recommended) done, every session started afterwards works. Without it, sessions started after the installation is merged into your default branch work.

### Why can't the session that just installed AdaptiveTeams spawn teammates?
Same cause as above. The installer writes `.claude/settings.json` while the session is already running, which is too late for that session. The installation itself is complete and nothing is wrong with it. If you did the one-time Web setup before installing, the installing session can spawn teammates too.

### I want teammates in a chat that holds my project history
A chat that started before AdaptiveTeams was installed can never spawn teammates. Your options:

1. **Move the chat to your terminal and keep its history.**
   1. Install the [Claude Code CLI](https://code.claude.com/docs/en/quickstart) and run `claude auth login` with the same account.
   2. Clone your repository and check out the chat's branch.
   3. Run `claude --teleport <session-id>`. Typing `/teleport` in the chat shows the exact command.
   4. Run `/adaptive-init`. The terminal session reads `.claude/settings.json` from the start, so teammates work.
   5. Note: very long chats arrive as a summary, and new work in the terminal doesn't flow back to the Web chat.
2. **Keep using the chat without teammates.** It still works for normal single-session work, and AdaptiveTeams' rules still apply.
3. **Start a new session and hand over the knowledge.** Ask the old chat to write `docs/PROJECT-BRIEF.md` from `templates/mission-brief.md`, commit it, then start a new session on the same branch and run `/adaptive-init-web`. Teammates never see chat history anyway; they learn the project from files like this one.

### New sessions don't have AdaptiveTeams at all (commands missing, no `CLAUDE.md`)
**Why:** the installation is still on the installer's `claude/...` branch, and new sessions start from your default branch.

**Fix:** merge that branch into your default branch. See [branches and merging](installation.md#after-installing-branches-and-merging).

### `/adaptive-init` or `/adaptive-init-web` is not recognized
**Why:** `.claude/commands/` isn't on the branch this session started from, or the session started before the files were added.

**Fix:** merge the installation into your default branch and start a new session.

### My default branch is an old feature branch
**Why:** GitHub uses whatever branch was set as default, sometimes a branch that was pushed first.

**Fix:** in your repository on GitHub, go to **Settings → General → Default branch** and pick your main branch. Then merge the installation into it.

### Claude didn't push or merge the installation
**Why:** this is deliberate. AdaptiveTeams asks for your approval before pushing to or merging into your main branch. Some cloud environments still push the session's own `claude/...` branch automatically; that branch is harmless until you merge it.

**Fix:** reply "push" or "merge it", or open the pull request yourself on GitHub.

### Claude says no team is needed
**Why:** the project is small, or the work can't be split without people editing the same files. A team would cost more without finishing faster.

**Fix:** nothing to fix. If the project grows, run the init command again. If you have specific parallel workstreams in mind, describe them and Claude will propose a roster for your approval.

### Claude spawned a teammate I didn't ask for
**Why:** while Agent Teams is on, any subagent Claude gives a name starts as a teammate. AdaptiveTeams tells Claude not to do that outside an approved roster, but other projects in the same environment have no such rule.

**Fix:** stop the teammate. For projects that should never use teams, set the variable to `0` in their `.claude/settings.json`, or use a separate cloud environment for AdaptiveTeams work.

### Teammates don't appear in my terminal
**Why:** usually the session is non-interactive (`claude -p ...`), Claude Code is out of date, or the variable is missing.

**Fix:** run plain `claude`, update Claude Code, and check `printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`. Teammates show in the panel below the prompt; use the arrow keys and Enter to open one.

### Too many permission prompts
**Why:** teammates ask through the lead session, and they start in the lead's permission mode.

**Fix:** pre-approve routine commands such as tests and linters in your permission settings before starting team work.

### Validator: `roster not found: .claude/team-roster.json` (exit code 2)
**Why:** no team has been initialized yet.

**Fix:** run the init command. A roster is only written after you approve a team and it has been spawned.

### Validator: `status must be 'locked' (got 'example')` or `contains template placeholder text` (exit code 1)
**Why:** the file is a copy of the example roster.

**Fix:** don't copy the example. Let the init command write the real roster.

### Validator: `unknown field 'agent_id'` (exit code 1)
**Why:** agent IDs only last one session, so they belong in `.claude/team-session.json`, not in the roster.

**Fix:** remove `agent_id` from the roster.

### Validator: `roster_sha256 does not match the current roster file` (exit code 3)
**Why:** the roster changed after the team was spawned.

**Fix:** if you authorized the change, record it in the change log and spawn the team again. If you didn't, restore the roster from git.

### Validator: `team config not found` (exit code 2)
**Why:** the session that created the team has ended, so Claude Code deleted its team config.

**Fix:** nothing is broken. Run `/adaptive-work` in your current session to spawn the roster again.

### Validator: `unrecognized team config format` (exit code 2)
**Why:** a newer Claude Code version changed how it stores team membership.

**Fix:** check the members by hand in the agent panel and [open an issue](https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/issues) with your Claude Code version.
