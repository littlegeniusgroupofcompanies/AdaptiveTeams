---
description: Initialize AdaptiveTeams in Claude Code Web with cloud environment and native capability checks
---

Initialize AdaptiveTeams in this Claude Code Web/cloud session. Read `.claude/commands/adaptive-init.md` and follow it exactly, with these Web specifics:

- **Confirm the surface** from runtime evidence (a remote cloud container; `CLAUDE_CODE_REMOTE=true` is observed in current cloud sessions but is not a documented guarantee). If this is not a cloud session, say so and use `/adaptive-init` instead.
- **Variable:** run `printenv CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`. If it is not `1`:
  - A session with **one** repository (outside a project thread) applies the repo's committed `.claude/settings.json` `env`.
  - A session with **several** repositories, or a project thread, does not.
  - Tell the owner to add `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` = `1` in the cloud environment's environment-variable settings (or use a single-repository session), save, and start a **new** session. A running session does not pick up the change. Stop here.
- **Spawn primitive:** the Agent tool must expose a `name` parameter. If it does not, native Agent Teams is unavailable in this session even with the variable set. Report it and stop. If the variable is already `1`, do not tell the owner to set it again. Say that cloud sessions have not exposed native teammates in testing (observed on Claude Code 2.1.332; unconfirmed by the docs). The owner should run `/adaptive-init` from an interactive local session instead: `claude` in a terminal on a checkout of this repository, or a local session in the desktop app. The resulting roster is committed and works the same afterwards.
- **Communication:** use the main conversation to talk to the Team Lead. Give no terminal-only keyboard shortcuts.
- **Lifetime:** the team exists only for this cloud session. Later sessions instantiate the locked roster again with `/adaptive-work` or `/adaptive-review`.

Report the variable, interactive session, spawn primitive, proposal, approval, spawn, membership verification and validator statuses separately. Never simulate teammates or write a roster without a verified native team.
