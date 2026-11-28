# Working with your agents

AdaptiveTeams supports Claude Code Web, desktop and terminal/CLI through one project framework. The Team Lead coordinates the approved team; the way you communicate depends on the active surface.

## Claude Code Web / cloud

Use the **main conversation** to talk to the Team Lead. You do not need terminal teammate-selection shortcuts.

Example task:
```text
Team Lead, implement the user login flow. Inspect the authentication architecture first. Coordinate with the relevant existing specialists. Do not change the locked roster. Add tests, run relevant checks and report changed files, test results and risks. Do not push or deploy.
```

Check progress:
```text
Give me a status update from the actual active native team. For each teammate, report their current task, progress, blockers and next deliverable. Do not change the roster.
```

Request a review:
```text
Ask the existing security specialist to review the authentication changes. Return findings with file paths, severity and evidence. Do not change anyone's role.
```

Teams belong to one session. In a new session, `/adaptive-work` spawns the locked roster again before starting work.

**Current limitation:** on Claude Code 2.1.332, cloud sessions have not exposed native teammates even with the variable set. If the preflight reports no Agent `name` parameter, run team work from an interactive local terminal or a local desktop session. See the [FAQ](faq.md#can-i-run-native-teams-in-claude-code-web-at-all).

If the Web session does not expose a real native Agent Team, ask Claude to report the missing capability. Ordinary subagents are not substitutes. Do not treat a text-only roster as an active team. If the variable is not set, add `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` to the cloud environment's environment variables (needed for sessions with several repositories) and start a new session. See the [Web installation prompt](installation.md#claude-code-web-prompt).

## Claude Code terminal / CLI

Normally talk to the Team Lead in the main conversation. In the default **in-process** display mode, the teammates are listed in the agent panel below the prompt input. Current documented controls:
- **Up/Down:** select a teammate.
- **Enter:** open its transcript and message it directly.
- **Escape:** clear the selection, or interrupt the teammate you are viewing.
- **`x`:** stop the selected teammate.
- **Ctrl+T:** toggle the shared task list.

In **split-pane** mode (tmux or iTerm2, `teammateMode` setting), click into a teammate's pane instead. Controls change between versions; check the [Agent Teams guide](https://code.claude.com/docs/en/agent-teams#talk-to-teammates-directly). When messaging a teammate directly, give bounded instructions and ask for findings to go back to the Team Lead. Stopping or replacing a teammate affects the live team: tell the Team Lead, because a team that no longer matches the roster must be reported.

## Claude Code desktop

The desktop app reads the same settings files as the terminal. Use the main conversation and the team and task controls your installed desktop version actually shows. Do not assume terminal keyboard shortcuts apply. When unsure, ask the Team Lead to coordinate through native team messaging.

## Give the Team Lead a clear task

Include:
- **Goal:** what should be delivered?
- **Context:** relevant screens, modules, APIs or business rules.
- **Constraints:** framework, compatibility, deadlines or files to avoid.
- **Acceptance criteria:** what must work?
- **Approval boundaries:** local-only work or sensitive actions requiring approval?

Ask for a specialist by role, but the Team Lead must consult the actual roster rather than assume an example role exists.

## Useful messages

**Resolve a blocker**
```text
Ask the teammate who owns this area to explain the blocker, what they tried and the smallest safe way forward. Keep their role and roster unchanged.
```

**Change priorities**
```text
Reprioritize the existing team's tasks as follows: [list priorities]. Keep every teammate's approved role and responsibility boundary unchanged. Tell me if this creates a capacity issue.
```

**Review work**
```text
Coordinate a review using the existing team. Check correctness, security, tests and regressions. Report file paths and evidence. Do not merge or push.
```

## Roster and approval rules

You can ask the team to start, pause, prioritize, explain, review and coordinate work within approved roles. You must explicitly authorize changes to membership, names, roles, core responsibilities, authority or ownership boundaries. A normal task request is not permission to restructure the team.

The team must ask before remote pushes, merges, releases, deployments, permission or secret changes, destructive operations and production-impacting changes.

**You manage the outcome. The Team Lead coordinates the agents. The approved roster stays stable.**

Official references: [Agent Teams](https://code.claude.com/docs/en/agent-teams) · [Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web).
