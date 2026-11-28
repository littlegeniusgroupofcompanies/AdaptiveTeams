# Changelog

All notable changes to AdaptiveTeams are documented here.

## Unreleased

### Changed
- **Roster schema 2.0:** the roster is a locked role contract with no agent IDs. Per-session agent IDs go in the gitignored `.claude/team-session.json`, bound to the roster by SHA-256.
- **Owner-approved governance change:** spawning the unchanged locked roster in a new session is instantiation, not a roster change (see `.claude/team-change-log.md`).
- **Capability preflight:** now concrete and observable: the variable, an interactive session, the Agent tool `name` parameter, and the team config as proof. The previous preflight looked for a team-creation tool that does not exist.
- **Commands:** all five rewritten with explicit steps and failure behaviour. `/adaptive-review` accepts a scope; `/adaptive-status` is strictly read-only.
- **Docs:** corrected where each surface reads the variable (cloud sessions with several repositories ignore repository `env`) and the in-process teammate controls. Documented session scoping, the interactive-only limit, permission inheritance and accidental team formation.

### Added
- **Validator rewrite:** strict checks, `--example`, `--session`, `--team-config` and `--live` options, and distinct exit codes.
- **Tests and CI:** 21 unit tests, run in CI.
- **Templates:** `templates/teammate-agent.md` for per-role agent definitions.

### Fixed
- `CITATION.cff` was invalid YAML (duplicate `authors` key).
- Broken docs-site anchors. MkDocs strict builds now fail on broken anchors.
- The example roster validated as an approved locked roster.

### Earlier
- Initial public repository structure and governance framework.
