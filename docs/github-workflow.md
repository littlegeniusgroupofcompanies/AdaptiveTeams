# GitHub workflow

## Recommended workflow

- Keep `main` as the stable default branch.
- Use short-lived feature branches for changes.
- Open pull requests for review.
- Require passing checks before merge.
- Require a human review for sensitive changes and releases.
- Use least-privilege tokens and do not expose secrets to teammates unnecessarily.

## Suggested branch protection

In GitHub repository Settings → Rules → Rulesets (or Branches, depending on the interface), create a ruleset for `main`:
- Require a pull request before merging.
- Require at least one approval if collaborators are available.
- Require status checks after CI is configured.
- Block force pushes and branch deletion.
- Restrict bypass permissions where practical.

Availability of specific rules depends on repository plan and ownership settings.

## Roster tracking

Commit `.claude/team-roster.json`, the `.claude/agents/` definitions it references, and `.claude/team-change-log.md` after reviewing them. Committing makes governance changes reviewable in pull requests, and the validator's SHA-256 binding exposes roster edits that bypassed review. Do not commit secrets, private paths or customer information.

`.claude/team-session.json` is per-session and gitignored. Its agent IDs mean nothing outside the session that created them.

Consider adding the validator to the target project's CI:

```bash
python3 scripts/validate-roster.py .claude/team-roster.json
```
