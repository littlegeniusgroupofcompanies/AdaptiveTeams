---
description: Initialize AdaptiveTeams in Claude Code Web with cloud environment and native capability checks
---

Initialize AdaptiveTeams in this Claude Code Web/cloud session. Read `.claude/commands/adaptive-init.md` and follow it exactly, with these Web specifics:

- **Confirm the surface** from runtime evidence (a remote cloud container; `CLAUDE_CODE_REMOTE=true` is observed in current cloud sessions but is not a documented guarantee). If this is not a cloud session, say so and use `/adaptive-init` instead.
- **Variable and spawn primitive:** run `printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` and check whether your Agent tool has a `name` parameter.
  - **Both present:** pass. Whether the session counts as interactive may be unknown on Web; continue, because the team config check after spawning decides.
  - **No `name` parameter:** this session cannot spawn teammates, because its tools were fixed when it started. Explain the cause in one short message and do not ask the owner to retry:
    - Variable is `1` now: the setting arrived after this session started. AdaptiveTeams was installed during this session, or the session is older than the install.
    - Variable not set: it was not present at session start. The repo's `.claude/settings.json` is ignored in sessions with several repositories and in project threads, and is only read by sessions that start after it is on the branch they clone.
    - What happens next: if `.claude/settings.json` is committed on the default branch, every new single-repository session here has teammates automatically.
    - One-time setup that makes every session ready from its first message, in any repository: on claude.ai/code, open the environment selector under the message box (or the caret after this session's title, then **Edit cloud environment**), select **Environment variables**, add `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, and select **Save changes**.
    - Stop: spawn nothing and write no roster.
- **Communication:** use the main conversation to talk to the Team Lead. Give no terminal-only keyboard shortcuts.
- **Lifetime:** the team exists only for this cloud session. Later sessions instantiate the locked roster again with `/adaptive-work` or `/adaptive-review`.

Report the variable, interactive session, spawn primitive, proposal, approval, spawn, membership verification and validator statuses separately. Never simulate teammates or write a roster without a verified native team.
