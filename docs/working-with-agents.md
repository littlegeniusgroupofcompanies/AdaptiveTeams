# Working with your agents

AdaptiveTeams gives Claude a fixed team roster after you approve the initial proposal. You do not need to manage every agent manually: normally, talk to the **Team Lead** in the main Claude Code conversation. The Team Lead plans the work and coordinates teammates within their approved roles.

## 1. Give the Team Lead a clear task

Describe the result you want, the constraints and how you will judge completion. For example:

```text
Team Lead, implement the user login flow. First inspect the existing authentication architecture. Coordinate the work with the relevant existing specialists. Do not change the locked team roster. Add tests, run the relevant checks and report changed files, test results and remaining risks. Do not push or deploy.
```

Useful details to include:
- **Goal:** what should be delivered?
- **Context:** relevant screens, modules, APIs or business rules.
- **Constraints:** framework, compatibility, deadlines or files to avoid.
- **Acceptance criteria:** what must work for the task to be complete?
- **Approval boundaries:** whether the work is local-only or whether a sensitive action needs your approval.

## 2. Ask for work from a particular specialist

You can name the role or teammate in your message to the Team Lead. The Team Lead will route the request to the existing teammate whose approved responsibilities cover it.

Examples:

```text
Team Lead, ask the existing backend specialist to inspect the API design and report any security or scalability concerns. Do not change their role.
```

```text
Team Lead, have the existing testing specialist create regression tests for the checkout flow. Coordinate with the implementation owner so they do not edit the same files at the same time.
```

```text
Team Lead, ask the existing documentation specialist to update the installation guide after the implementation is complete. Keep the approved roster unchanged.
```

Do not assume a role exists just because it appears in an example. Ask the Team Lead to use the actual roster and tell you if no current teammate owns that responsibility.

## 3. Message a teammate directly (when supported)

In Claude Code's **terminal interface**, Agent Teams supports selecting teammates from the active team. Use **Shift+Down** to cycle through available teammates, select the teammate you want to address, and type your message. Use **Ctrl+T** to view the task list.

For example, after selecting the relevant teammate, send:

```text
Please review the current implementation in your assigned area. Focus on correctness, edge cases and tests. Send your findings and file references to the Team Lead. Do not edit files outside your approved responsibility.
```

The exact interaction can differ by Claude Code version and operating surface. If these shortcuts are unavailable, use the main conversation and ask the Team Lead to relay the message. See Anthropic's [Agent Teams guide](https://code.claude.com/docs/en/agent-teams).

## 4. Give instructions that agents can act on

Prefer clear, bounded requests:

| Instead of | Say |
|---|---|
| "Make it better" | "Improve the dashboard loading time; measure before and after." |
| "Check everything" | "Review authentication, authorization and input validation; report findings by severity." |
| "Fix the bugs" | "Reproduce the checkout error, identify the root cause, add a regression test and fix it." |
| "Finish quickly" | "Prioritize the blocking issue; report anything that cannot be completed safely." |
| "Do the deployment" | "Prepare deployment steps and wait for my explicit approval before deploying." |

## 5. Useful messages to the Team Lead

### Check progress

```text
Give me a status update from the actual active team. For each teammate, report their current task, progress, blockers and next deliverable. Do not change the roster.
```

### Request a review

```text
Coordinate a review of the current changes using the existing team. Check correctness, security, tests and regressions. Report findings with file paths and evidence. Do not merge or push.
```

### Resolve a blocker

```text
Ask the teammate who owns this area to explain the blocker, what they have tried and the smallest safe way forward. Keep their role and the roster unchanged.
```

### Change priorities

```text
Reprioritize the existing team's tasks as follows: [list priorities]. Keep every teammate's approved role and responsibility boundary unchanged. Tell me if this creates a capacity issue.
```

## 6. Understand what you can and cannot change

You can freely ask the team to:
- Start, pause, continue or prioritize tasks.
- Explain decisions and report progress.
- Review code, tests, architecture or documentation.
- Coordinate work across the existing approved roles.
- Produce plans, reports and recommendations.

You must explicitly authorize changes to:
- Team membership (adding, removing or replacing a teammate).
- Teammate names, roles or core responsibilities.
- The team's authority or ownership boundaries.

A normal task request is not permission to restructure the team. If the current roster cannot cover a new requirement, the Team Lead must explain the gap and ask you what to do.

## 7. Remember the approval gates

The team must ask before remote pushes, merges, releases, deployments, permission or secret changes, destructive operations and production-impacting changes. A request to prepare a deployment is not permission to execute it.

## 8. A simple daily workflow

1. Open Claude Code in your project.
2. Talk to the Team Lead in the main conversation.
3. Give one clear task with acceptance criteria.
4. Let the Team Lead coordinate the existing specialists.
5. Ask for progress when needed.
6. Request a review before accepting significant changes.
7. Approve sensitive actions yourself.

**You manage the outcome. The Team Lead coordinates the agents. The approved roster stays stable.**
