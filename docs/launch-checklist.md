# Public launch checklist

## Repository quality

- [ ] Verify README links and spelling.
- [ ] Confirm LICENSE, SECURITY, CONTRIBUTING, CODE_OF_CONDUCT and SUPPORT files.
- [ ] Test the installation in a clean sample repository.
- [ ] Confirm the native Agent Teams instructions match the current Claude Code release.
- [ ] Run `python -m unittest discover -s tests -v`, the example validation and `mkdocs build --strict`.
- [ ] Run the capability preflight in a real interactive session with Agent Teams enabled, and record the Claude Code version tested.
- [ ] Add screenshots or a short demo only after testing the workflow.
- [ ] Publish a tagged release with concise release notes.

## GitHub settings

- [ ] Enable GitHub Pages with **Source: GitHub Actions**.
- [ ] Confirm the docs workflow deploys successfully.
- [ ] Enable private vulnerability reporting if supported and desired.
- [ ] Enable Issues and Discussions if you plan to support community questions.
- [ ] Add branch protection/rules for `main`: pull request review, required CI checks, no force pushes and no deletion.
- [ ] Replace the CODEOWNERS placeholder with the actual maintainer account/team.

## Discoverability

Suggested repository topics: `claude-code`, `agent-teams`, `multi-agent`, `ai-agents`, `agent-orchestration`, `developer-tools`, `claude`.

Share a truthful demo and installation guide with relevant developer communities. Ask for feedback; do not buy stars, automate fake engagement or spam communities. Stars are earned through usefulness and trust, not guaranteed by launch tactics.
