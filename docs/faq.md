# FAQ

## Does Claude decide the team size?

Yes. During first initialization, Claude inspects the project and independently selects the smallest effective team and roles. It presents the proposed roster and waits for the owner's explicit approval before spawning.

## Can the team change itself later?

No. Membership, names, roles and core responsibilities are locked after successful initialization. Any change requires explicit owner authorization.

## Are these ordinary subagents?

No. AdaptiveTeams is designed for Claude Code's native Agent Teams. If that capability is unavailable, the workflow must stop and explain rather than pretend subagents are teammates.

## Does the roster file create the team?

No. Claude Code creates and manages the actual team. The roster file records the verified team and its governance contract.

## Does this guarantee agents cannot violate the rules?

No. Prompt files are not security controls. Use GitHub permissions, protected branches, CI and human review.

## Does it work identically in terminal, desktop and web?

Not necessarily. Agent Team controls vary by Claude Code version and surface. Consult Anthropic's current documentation.

## Does every project need multiple teammates?

No. Claude should choose the smallest effective team. For a small task, it may recommend no additional specialists and explain why.
