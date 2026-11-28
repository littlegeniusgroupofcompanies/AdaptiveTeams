# Contributing

Thanks for helping improve AdaptiveTeams.

## Before opening an issue

Search existing issues and discussions. For a bug report, include the Claude Code version, operating system, whether native Agent Teams is enabled, expected behavior and a minimal reproduction. Redact private paths, repository names, logs and credentials.

## Pull requests

1. Open an issue for substantial changes so the design can be discussed.
2. Create a focused branch from the default branch.
3. Keep changes small and explain the problem they solve.
4. Update documentation and examples when behavior changes.
5. Run the roster validator and any relevant checks.
6. Describe manual testing honestly; do not claim tests that were not run.
7. Never include API keys, access tokens, private customer data or confidential repository content.

## Design principles

- Native Claude Code Agent Teams; do not describe ordinary subagents as teammates.
- Claude analyzes the project before proposing its initial team.
- The initial team is project-specific and minimal, not a fixed preset.
- After approval and creation, membership and core roles remain locked until the owner explicitly authorizes a change.
- Human approval remains mandatory for sensitive or irreversible actions.
- Be transparent about Claude Code version and surface limitations.

By contributing, you agree that your contributions may be distributed under the repository's MIT license.
