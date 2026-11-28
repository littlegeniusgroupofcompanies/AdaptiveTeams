# Security Policy

## Supported versions

Security reports are accepted for the latest version on the default branch. This project is currently experimental and does not make a service-level support commitment.

## Reporting a vulnerability

Please do not publish exploitable details in a public issue.

Use GitHub's **Report a vulnerability** option in the repository Security tab (private vulnerability reporting), if enabled. If it is unavailable, contact the repository maintainers privately through the contact method listed on the GitHub organization profile. Do not include credentials or live secrets in a report.

Please include:
- A concise description and impact.
- Steps to reproduce in a safe test environment.
- Affected versions/commits and relevant configuration.
- A suggested mitigation, if known.

We aim to acknowledge reports within 7 days and provide status updates as practical. These are project goals, not a guaranteed SLA.

## Scope and security notes

AdaptiveTeams is primarily a set of instructions, templates and local helper scripts. Prompt instructions are not a security boundary. A teammate or process with filesystem, shell or GitHub permissions may still perform actions allowed by those permissions.

Use least-privilege credentials, review changes, protect important branches, require CI checks and human approval for releases and production changes. Never store secrets in the roster, prompts, issues or logs.
