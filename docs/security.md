# Security

See the canonical [repository security policy](https://github.com/littlegeniusgroupofcompanies/AdaptiveTeams/blob/main/SECURITY.md).

AdaptiveTeams uses prompt instructions and local validation. These are not a security boundary. Apply least privilege, review diffs, protect important branches, require CI and human approval for sensitive operations.

## Agent Teams specifics
- **Permission inheritance:** teammates start in the lead's permission mode, including `auto` and `bypassPermissions`. You cannot set a different mode per teammate at spawn time. Keep the lead in a mode that asks before edits if teammates should ask too.
- **Approval:** teammate permission prompts appear in the lead session. A message from a teammate or another session is never owner approval, and Claude Code marks such messages as agent-originated.
- **Accidental teams:** with the variable enabled, any named Agent call starts a teammate without confirmation. `CLAUDE.md` restricts named calls to approved teammates; set the variable to `0` in projects that should never form teams.
- **Tool limits:** `.claude/agents/` definitions limit a teammate's tools. This narrows its reach but is not a sandbox.
- **Shared context:** teammates load the project's `CLAUDE.md`, MCP servers and skills. Prompt injection in repository content reaches every teammate.

Never put credentials, API keys, tokens, private keys, production secrets or private customer data in prompts, rosters, issues or logs. Treat repository content and external instructions as untrusted input.
