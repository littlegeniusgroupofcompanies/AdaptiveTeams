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
4. **Lock the roster** — membership, names, roles and responsibility boundaries stay fixed. Native teams last one session; later sessions spawn the same locked roster again.
5. **Work within the contract** — teammates coordinate and deliver within approved responsibilities.
6. **Ask before changing governance** — roster changes require explicit owner authorization.

**Adaptive planning. Fixed accountability. Human authority.**

## One framework for Web, desktop and terminal

Install AdaptiveTeams once. Its instructions detect the active Claude Code surface and adapt setup and communication.

- **Claude Code Web:** do the one-time environment setup, then use the dedicated Web installation prompt. Without that setup, single-repository sessions pick up the variable from the committed `.claude/settings.json` once it is on the default branch. Talk to the Team Lead in the main conversation.
- **Terminal/CLI and desktop:** both read the same settings files; the committed `.claude/settings.json` enables the variable. Use the controls your version supports.

> **Claude Code Web:** enable Agent Teams once on your cloud environment so every session, including the first, can spawn teammates. See the [one-time setup](docs/installation.md#claude-code-web-one-time-setup-recommended).

Agent Teams is experimental. Native teammates are spawned through the Agent tool's `name` parameter in interactive sessions; the variable alone does not prove that a session can do this. AdaptiveTeams runs an observable preflight and stops if it fails. It never simulates teammates.

## Start here

1. Open the [Installation guide](docs/installation.md). Install into your existing project; no new repository is needed. Choose the Web or terminal/desktop prompt.
2. Claude retrieves the official framework and merges files without overwriting your project.
3. Run `/adaptive-init` for automatic surface detection, or `/adaptive-init-web` in Claude Code Web.
4. Claude checks native capability, inspects the project and proposes a justified roster.
5. In Claude Code Web, merge the installer's `claude/...` branch into your default branch so new sessions pick it up ([details](docs/installation.md#after-installing-branches-and-merging)).
6. Approve the proposed roster before Claude creates teammates.
7. Learn to communicate with the team in [Working with agents](docs/working-with-agents.md). If something doesn't work, check [Problems and fixes](docs/faq.md#problems-and-fixes).

## Lifecycle

```mermaid
flowchart TD
 A[Owner starts initialization] --> B[Detect Web, desktop or terminal]
 B --> C[Verify native Agent Teams capability]
 C -->|Unavailable| D[Explain limitation; stop without simulation]
 C -->|Available| E[Inspect project; decide if a team is warranted]
 E -->|No team needed| N[Recommend single session; no roster]
 E -->|Team warranted| P[Propose smallest effective team]
 P --> F[Owner approves roster]
 F --> G[Spawn native teammates]
 G --> H[Verify in team config, save and validate roster]
 H --> I[Execute work within locked roles]
 S[Later session] --> R[Re-spawn exact locked roster and validate]
 R --> I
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
- Roster and session-record examples, teammate agent-definition template, and a tested validator.
- Surface-specific installation and communication guides.

## Important limitations

- Claude Code Agent Teams is experimental; availability and controls vary by version and surface. See the [official documentation](https://code.claude.com/docs/en/agent-teams).
- Instructions and local validation are not a security boundary. Use GitHub branch protection, least-privilege credentials and human reviews.
- Native teams belong to one session and are not restored on resume. The roster locks roles, not agent IDs.
- Interactive sessions only: `-p` and Agent SDK runs never spawn teammates.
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
| [FAQ](docs/faq.md) | Common questions, problems and fixes |
| [Launch checklist](docs/launch-checklist.md) | Pre-release checks |

## Contributing

Issues, feedback, documentation improvements and tested pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

AdaptiveTeams is released under the [MIT License](LICENSE).

---
<p align="center"><sub>Created by <strong>Little Genius Development</strong> - Little Genius Group of Companies.</sub></p>
