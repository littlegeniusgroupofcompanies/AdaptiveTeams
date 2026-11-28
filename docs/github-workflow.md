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

The generated `.claude/team-roster.json` may be committed if it contains no confidential project details. Review it first. Do not commit secrets, private file paths or customer information. A sanitized roster can be committed to make governance changes reviewable.
