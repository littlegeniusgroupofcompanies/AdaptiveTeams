# AdaptiveTeams

<p align="center"><img src="assets/adaptive-teams-banner.svg" alt="AdaptiveTeams — adaptive AI agent teams with owner-controlled governance" width="100%"></p>

<p align="center"><strong>Let Claude build the team. Keep the owner in control.</strong></p>
<p align="center">A project-aware governance framework for Claude Code Agent Teams.</p>

<p align="center">
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/actions/workflows/docs.yml"><img alt="Docs" src="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/actions/workflows/docs.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <a href="https://www.anthropic.com/claude-code"><img alt="Claude Code" src="https://img.shields.io/badge/Built%20for-Claude%20Code-6f42c1"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-experimental-orange">
</p>

<p align="center">
  <a href="https://littlegeniusgroupofcompanies.github.io/AdaptiveTeams/">Documentation</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/docs/installation.md">Installation</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/docs/working-with-agents.md">Working with agents</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/docs/quick-start.md">Quick start</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/docs/commands.md">Commands</a>
</p>

## The idea

Most agent-team setups make you decide the team before the AI understands the project. AdaptiveTeams reverses that:

1. **Understand first** — Claude inspects the repository, mission, architecture, risks and requested outcome.
2. **Design the team** — Claude independently proposes the smallest effective set of specialists.
3. **Initialize once** — `/adaptive-init` detects the surface, verifies native capability and asks you to approve the roster before anyone is spawned.
4. **Lock the roster** — membership, names, roles and responsibility boundaries stay fixed.
5. **Work within the contract** — teammates coordinate and deliver within approved responsibilities.
6. **Ask before changing governance** — roster changes require explicit owner authorization.

**Adaptive planning. Fixed accountability. Human authority.**

## One framework for Web, desktop and terminal

Install AdaptiveTeams once. Its instructions detect the active Claude Code surface and adapt setup and communication.

- **Claude Code Web:** use the dedicated Web installation prompt; configure `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in Web environment settings and start a fresh session. Talk to the Team Lead in the main conversation.
- **Terminal/CLI:** use documented project/local environment setup and terminal controls supported by your version.
- **Desktop:** use controls actually available in your installed version.

Agent Teams is experimental. The environment variable alone does not prove a Web session exposes native team creation. AdaptiveTeams checks actual capability and stops if only ordinary subagents are available. It never simulates teammates.

## Start here

1. Open the [Installation guide](docs/installation.md) and choose the Web or terminal/desktop prompt.
2. Claude retrieves the official framework and merges files without overwriting your project.
3. Run `/adaptive-init` for automatic surface detection, or `/adaptive-init-web` in Claude Code Web.
4. Claude checks native capability, inspects the project and proposes a justified roster.
5. Approve the proposed roster before Claude creates teammates.
6. Learn to communicate with the team in [Working with agents](docs/working-with-agents.md).

## Lifecycle

```mermaid
flowchart TD
 A[Owner starts initialization] --> B[Detect Web, desktop or terminal]
 B --> C[Verify native Agent Teams capability]
 C -->|Unavailable| D[Explain limitation; stop without simulation]
 C -->|Available| E[Inspect project and propose smallest effective team]
 E --> F[Owner approves roster]
 F --> G[Create native Agent Team]
 G --> H[Verify membership, save and validate roster]
 H --> I[Lock roster and execute work]
 I --> J{Roster change needed?}
 J -->|No| I
 J -->|Yes| K[Explain impact and request owner authorization]
 K --> L{Authorized?}
 L -->|No| I
 L -->|Yes| M[Record change and validate]
 M --> H
```

## What is included

- Root `CLAUDE.md` with surface detection and operating contract.
- Governance policy and explicit approval gates.
- Native Agent Teams workflow, never simulated parallel agents.
- Initialization, Web initialization, execution, status and review commands.
- Roster template and validation helper.
- Surface-specific installation and communication guides.

## Important limitations

- Claude Code Agent Teams is experimental; availability and controls vary by version and surface. See the [official documentation](https://code.claude.com/docs/en/agent-teams).
- Instructions and local validation are not a security boundary. Use GitHub branch protection, least-privilege credentials and human reviews.
- Claude must not claim a roster is locked until the real team exists and the roster has been saved and checked.

## Documentation

| Guide | Contents |
|---|---|
| [Installation](docs/installation.md) | Separate Web and terminal/desktop prompts |
| [Working with agents](docs/working-with-agents.md) | Surface-specific communication |
| [Quick start](docs/quick-start.md) | Get running |
| [Commands](docs/commands.md) | Copy-ready prompts |
| [Architecture](docs/architecture.md) | Surface detection and lifecycle |
| [Governance](docs/governance.md) | Roster and approval rules |
| [GitHub workflow](docs/github-workflow.md) | Branching, protection and roster tracking |
| [Security](docs/security.md) | Security model and limits |
| [FAQ](docs/faq.md) | Common questions |
| [Launch checklist](docs/launch-checklist.md) | Pre-release checks |

## Contributing

Issues, feedback, documentation improvements and tested pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

AdaptiveTeams is released under the [MIT License](LICENSE).

---
<p align="center"><sub>Created by <strong>Little Genius Development</strong> - Little Genius Group of Companies.</sub></p>
