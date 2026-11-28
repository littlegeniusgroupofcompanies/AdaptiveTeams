# AdaptiveTeams

<p align="center"><img src="assets/adaptive-teams-banner.svg" alt="AdaptiveTeams — adaptive AI agent teams with owner-controlled governance" width="100%"></p>

<p align="center">
  <strong>Let Claude build the team. Keep the owner in control.</strong>
</p>

<p align="center">
  A project-aware governance framework for Claude Code Agent Teams.
</p>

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
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/docs/commands.md">Commands</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/SECURITY.md">Security</a> ·
  <a href="https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/CONTRIBUTING.md">Contributing</a>
</p>

---

## The idea

Most agent-team setups make you decide the team before the AI understands the project. AdaptiveTeams reverses that:

1. **Understand first** — Claude inspects the repository, its mission, architecture, risks and requested outcome.
2. **Design the team** — Claude independently proposes the smallest effective set of specialist teammates and clear responsibilities.
3. **Initialize once** — `/adaptive-init` asks Claude to choose the initial native team; you approve the proposed roster before anyone is spawned.
4. **Lock the roster** — names, membership, roles and responsibility boundaries stay fixed.
5. **Work within the contract** — teammates coordinate, review and deliver within their assigned responsibilities.
6. **Ask before changing governance** — adding, removing, replacing, renaming or materially reassigning a teammate requires explicit owner approval.

**Adaptive planning. Fixed accountability. Human authority.**

## Why AdaptiveTeams?

| Typical setup | AdaptiveTeams |
|---|---|
| Pick roles before inspecting the project | Discover project needs before proposing roles |
| Team size is guessed by the user | Claude chooses a justified team size |
| Roles drift during a task | Roster and responsibility boundaries are locked |
| Scope growth silently changes the team | Claude reports capacity gaps and asks the owner |
| AI actions can blur into owner decisions | Approval gates for sensitive operations |

## Start here

> AdaptiveTeams is a set of project instructions, policies, templates and validation helpers. It uses Claude Code's **native Agent Teams** feature; it does not pretend that ordinary subagents are teammates.

1. Open the [Installation guide](docs/installation.md) and use its one-prompt installer from inside your target project.
2. Claude retrieves the framework from this GitHub repository and merges the integration files without overwriting your project README or source files.
3. Claude inspects the project and proposes a justified initial roster.
4. Review and approve the proposed roster before Claude creates teammates.
5. Learn how to communicate with the team in [Working with agents](docs/working-with-agents.md).

The first-run command is `/adaptive-init`; see [commands](docs/commands.md).

## The lifecycle

```mermaid
flowchart TD
    A[Owner starts first-run initialization] --> B[Claude inspects project mission and repository]
    B --> C[Claude proposes team size, names, roles and boundaries]
    C --> F[Create native Agent Team]
    F --> G[Persist and validate roster]
    G --> H[Lock roster]
    H --> I[Execute tasks within assigned responsibilities]
    I --> J{Need a roster change?}
    J -- No --> I
    J -- Yes --> K[Explain reason, impact and alternatives]
    K --> L{Explicit owner authorization?}
    L -- No --> M[Keep roster unchanged; report limitation]
    L -- Yes --> N[Record authorized change and audit it]
    N --> H
```

## What is included

- **Project instructions:** a root `CLAUDE.md` that Claude reads as the working contract.
- **Governance policy:** a clear distinction between initial autonomous team design and later owner-authorized changes.
- **Native team workflow:** instructions for using Claude Code Agent Teams, not simulated parallel agents.
- **Commands:** copy-ready prompts for initialization, execution, status, review and change requests.
- **Roster template:** a machine-readable example of the locked roster.
- **Validation helper:** checks the roster structure and duplicate teammate IDs/names.
- **GitHub community files:** security policy, contribution guide, code of conduct, support guide and issue/PR templates.
- **Documentation website:** MkDocs Material navigation with separate tabs.

## Important limitations

- Claude Code Agent Teams is an experimental Claude Code capability. Availability, controls and behavior can vary by Claude Code version and surface. See the [official Agent Teams documentation](https://code.claude.com/docs/en/agent-teams).
- Instructions and local validation reduce accidental drift; they are **not a security boundary**. A process with filesystem or GitHub write access can still modify files. Use GitHub branch protection, least-privilege credentials and required human reviews for enforcement.
- The framework does not guarantee that Claude will always choose an optimal team or that every task benefits from multiple agents. The team should be as small as the work allows.
- Claude must not claim a roster is locked until the real team exists and the roster has been saved and checked.

## Documentation

| Tab | What you'll find |
|---|---|
| [Overview](docs/index.md) | Project purpose and core principles |
| [Quick start](docs/quick-start.md) | Get running in a project |
| [Installation](docs/installation.md) | One-prompt installer and native Agent Teams setup |
| [Working with agents](docs/working-with-agents.md) | How to talk to, direct and coordinate teammates |
| [Commands](docs/commands.md) | Copy-ready prompts |
| [Architecture](docs/architecture.md) | Team lifecycle and files |
| [Governance](docs/governance.md) | Locked-roster rules and approval gates |
| [GitHub workflow](docs/github-workflow.md) | Branches, PRs and owner approvals |
| [Security](docs/security.md) | Threat model and reporting |
| [FAQ](docs/faq.md) | Common questions |
| [Launch checklist](docs/launch-checklist.md) | Public release preparation |

## Contributing

Issues, thoughtful feedback, documentation improvements and tested pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Please do not submit secrets, private repository data or unredacted logs.

## License

AdaptiveTeams is released under the [MIT License](LICENSE).

---

<p align="center"><sub>Created by <strong>Little Genius Development</strong> - Little Genius Group of Companies.</sub></p>
