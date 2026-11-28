# Team change log

Append-only audit trail of owner-authorized changes. Do not edit entries to imply approval that was not explicitly given.

## Roster changes

No roster exists yet, so no roster changes have been recorded.

For every future owner-authorized roster change, append:
- Date (UTC)
- Exact owner authorization (summarized; no private details)
- Previous roster commit or SHA-256
- Exact membership/name/role/responsibility/path/agent-definition change
- Reason and alternatives considered
- Validation result

## Governance changes

### 2026-11-28 — Session-scoped instantiation of the locked roster
- **Owner authorization:** explicit "yes" in the maintenance session to the question: should starting the unchanged approved roster again in a new session count as normal start-up rather than a roster change?
- **Reason:** native Agent Teams are scoped to one session. The team config is deleted at session end and teammates are not restored on resume, so a roster cannot keep the same live agents across sessions. Under the previous wording, every new session would have needed re-authorization.
- **Change:** the roster (schema 2.0) is a locked role contract without agent IDs. Spawning exactly that roster in a new session is instantiation and needs no new approval. Each instantiation is recorded in `.claude/team-session.json` and validated against the roster and the live team config. Any deviation remains a roster change requiring authorization.
- **Previous wording:** `CLAUDE.md` forbade "reconstitute teammates" without authorization and expected the roster to record live agent identities.
