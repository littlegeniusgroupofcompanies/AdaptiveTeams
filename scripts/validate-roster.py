#!/usr/bin/env python3
"""Validate AdaptiveTeams governance files.

What this checks
  * The locked roster (the role contract), default .claude/team-roster.json.
  * Optionally, the per-session instantiation record (--session), which maps
    the roster to the native teammates spawned in one Claude Code session.
  * Optionally, the native Agent Teams config that Claude Code writes for the
    current session (--team-config PATH, or --live to locate it from the
    session record under $CLAUDE_CONFIG_DIR or ~/.claude/teams/).

What this cannot do
  This script reads files. It cannot by itself prove that a native team is
  running. The team config format is not formally documented, so the
  --team-config/--live comparison is best-effort: it reports an unrecognized
  format instead of guessing.

Exit codes
  0  valid
  1  roster or session record is invalid
  2  usage error, missing/unreadable file, invalid JSON or unrecognized team config
  3  membership mismatch between roster, session record and team config

Only the Python standard library is used.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

SCHEMA_VERSION = "2.0"
EXIT_OK, EXIT_INVALID, EXIT_USAGE, EXIT_MISMATCH = 0, 1, 2, 3
DEFAULT_ROSTER = Path(".claude/team-roster.json")

NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDER_RE = re.compile(
    r"replace[- ]with|replace this|lorem ipsum|changeme|<[^<>\s][^<>]*>", re.IGNORECASE
)

ROSTER_KEYS = {"schema_version", "project", "created_at", "status", "owner_approval",
               "team_lead", "teammates", "change_policy"}
ROSTER_REQUIRED = ROSTER_KEYS - {"change_policy"}
PROJECT_KEYS = {"name", "mission_summary"}
APPROVAL_KEYS = {"initial_roster_approved", "approved_at", "approval_reference",
                 "initialization_command"}
LEAD_KEYS = {"name", "role", "responsibilities"}
TEAMMATE_KEYS = {"name", "role", "responsibilities", "deliverables", "allowed_paths",
                 "agent_type", "depends_on"}
SESSION_KEYS = {"schema_version", "session_team", "verified_at", "roster_sha256", "members"}
MEMBER_KEYS = {"name", "agent_id", "role", "agent_type"}


class UsageError(Exception):
    """A problem that prevents validation (exit code 2)."""


class Report:
    def __init__(self):
        self.errors, self.mismatches, self.warnings = [], [], []

    def error(self, msg):
        self.errors.append(msg)

    def mismatch(self, msg):
        self.mismatches.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


# --------------------------------------------------------------------------- helpers

def load_json(path, label):
    path = Path(path)
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        raise UsageError(f"{label} not found: {path}")
    except OSError as exc:
        raise UsageError(f"cannot read {label} {path}: {exc}")
    try:
        return json.loads(raw.decode("utf-8-sig")), raw
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise UsageError(f"{label} {path} is not valid JSON: {exc}")


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def check_keys(rep, obj, allowed, required, where):
    for key in sorted(set(obj) - allowed):
        hint = ""
        if key == "agent_id":
            hint = (" (agent IDs are session-specific; record them in the session record"
                    " .claude/team-session.json, not in the roster)")
        rep.error(f"{where}: unknown field '{key}'{hint}")
    for key in sorted(required - set(obj)):
        rep.error(f"{where}: missing required field '{key}'")


def check_text(rep, obj, key, where):
    if key in obj and not nonempty_str(obj[key]):
        rep.error(f"{where}.{key} must be a non-empty string")


def check_text_list(rep, obj, key, where, required=True):
    if key not in obj:
        return
    value = obj[key]
    if not isinstance(value, list) or (required and not value):
        rep.error(f"{where}.{key} must be a non-empty array of strings")
        return
    for i, item in enumerate(value):
        if not nonempty_str(item):
            rep.error(f"{where}.{key}[{i}] must be a non-empty string")


def check_timestamp(rep, obj, key, where):
    if key not in obj:
        return
    value = obj[key]
    parsed = None
    if isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            parsed = None
    if parsed is None or parsed.tzinfo is None:
        rep.error(f"{where}.{key} must be an ISO-8601 timestamp with a timezone, "
                  f"e.g. 2026-01-01T00:00:00Z (got {value!r})")


def check_name(rep, value, where):
    if not isinstance(value, str) or not NAME_RE.match(value):
        rep.error(f"{where} must be 1-64 characters: letters, digits, '-' or '_', "
                  f"starting with a letter or digit (got {value!r})")
        return False
    return True


def scan_placeholders(rep, value, where):
    if isinstance(value, str):
        if PLACEHOLDER_RE.search(value):
            rep.error(f"{where} contains template placeholder text: {value!r}")
    elif isinstance(value, dict):
        for key, item in value.items():
            scan_placeholders(rep, item, f"{where}.{key}")
    elif isinstance(value, list):
        for i, item in enumerate(value):
            scan_placeholders(rep, item, f"{where}[{i}]")


def check_paths(rep, obj, where):
    if "allowed_paths" not in obj:
        return
    paths = obj["allowed_paths"]
    if not isinstance(paths, list):
        rep.error(f"{where}.allowed_paths must be an array of repository-relative paths")
        return
    for i, item in enumerate(paths):
        loc = f"{where}.allowed_paths[{i}]"
        if not nonempty_str(item):
            rep.error(f"{loc} must be a non-empty string")
        elif item.startswith(("/", "~", "\\")) or re.match(r"^[A-Za-z]:", item):
            rep.error(f"{loc} must be relative to the repository root (got {item!r})")
        elif ".." in re.split(r"[\\/]", item):
            rep.error(f"{loc} must not contain '..' (got {item!r})")


# --------------------------------------------------------------------------- roster

def validate_roster(data, example=False, repo_root=None):
    """Validate the role contract. Returns (report, {name: role} for all members)."""
    rep = Report()
    roles = {}
    if not isinstance(data, dict):
        rep.error("roster: top level must be a JSON object")
        return rep, roles

    check_keys(rep, data, ROSTER_KEYS, ROSTER_REQUIRED, "roster")

    version = data.get("schema_version")
    if "schema_version" in data and version != SCHEMA_VERSION:
        rep.error(f"roster.schema_version must be '{SCHEMA_VERSION}' (got {version!r}); "
                  "see docs/governance.md for the roster format")

    expected_status = "example" if example else "locked"
    if "status" in data and data["status"] != expected_status:
        if example:
            rep.error("roster.status must be 'example' in --example mode")
        else:
            rep.error(f"roster.status must be 'locked' (got {data['status']!r}); an example "
                      "roster is not an approved roster")

    check_timestamp(rep, data, "created_at", "roster")
    check_text(rep, data, "change_policy", "roster")

    project = data.get("project")
    if "project" in data:
        if isinstance(project, dict):
            check_keys(rep, project, PROJECT_KEYS, PROJECT_KEYS, "roster.project")
            for key in PROJECT_KEYS:
                check_text(rep, project, key, "roster.project")
        else:
            rep.error("roster.project must be an object")

    approval = data.get("owner_approval")
    if "owner_approval" in data:
        if isinstance(approval, dict):
            required = {"initial_roster_approved"}
            if not example:
                required |= {"approved_at", "approval_reference"}
            check_keys(rep, approval, APPROVAL_KEYS, required, "roster.owner_approval")
            flag = approval.get("initial_roster_approved")
            if "initial_roster_approved" in approval:
                if example and flag is not False:
                    rep.error("roster.owner_approval.initial_roster_approved must be false in "
                              "an example roster; examples must not claim owner approval")
                elif not example and flag is not True:
                    rep.error("roster.owner_approval.initial_roster_approved must be the "
                              f"boolean true (got {flag!r})")
            check_timestamp(rep, approval, "approved_at", "roster.owner_approval")
            check_text(rep, approval, "approval_reference", "roster.owner_approval")
            check_text(rep, approval, "initialization_command", "roster.owner_approval")
        else:
            rep.error("roster.owner_approval must be an object")

    seen = {}  # lower-cased name -> original name

    def register(name, role, where):
        if not check_name(rep, name, f"{where}.name"):
            return
        key = name.lower()
        if key in seen:
            rep.error(f"{where}.name {name!r} duplicates {seen[key]!r} "
                      "(names must be unique, case-insensitively)")
        else:
            seen[key] = name
            roles[name] = role if isinstance(role, str) else None

    lead = data.get("team_lead")
    if "team_lead" in data:
        if isinstance(lead, dict):
            check_keys(rep, lead, LEAD_KEYS, LEAD_KEYS, "roster.team_lead")
            check_text(rep, lead, "role", "roster.team_lead")
            check_text_list(rep, lead, "responsibilities", "roster.team_lead")
            if "name" in lead:
                register(lead["name"], lead.get("role"), "roster.team_lead")
        else:
            rep.error("roster.team_lead must be an object")

    teammates = data.get("teammates")
    if "teammates" in data:
        if not isinstance(teammates, list):
            rep.error("roster.teammates must be an array")
            teammates = []
        elif not teammates:
            rep.error("roster.teammates must list at least one teammate; if the project "
                      "needs no teammates, do not create a roster")
    else:
        teammates = []

    for i, mate in enumerate(teammates):
        where = f"roster.teammates[{i}]"
        if not isinstance(mate, dict):
            rep.error(f"{where} must be an object")
            continue
        check_keys(rep, mate, TEAMMATE_KEYS, {"name", "role", "responsibilities"}, where)
        check_text(rep, mate, "role", where)
        check_text_list(rep, mate, "responsibilities", where)
        check_text_list(rep, mate, "deliverables", where, required=False)
        check_paths(rep, mate, where)
        if "name" in mate:
            register(mate["name"], mate.get("role"), where)
        if "agent_type" in mate:
            agent_type = mate["agent_type"]
            if not nonempty_str(agent_type):
                rep.error(f"{where}.agent_type must be a non-empty string")
            elif repo_root is not None and ":" not in agent_type and not example:
                agent_file = repo_root / ".claude" / "agents" / f"{agent_type}.md"
                if not agent_file.is_file():
                    rep.warn(f"{where}.agent_type {agent_type!r}: no {agent_file.relative_to(repo_root)} "
                             "found (it may be defined elsewhere, e.g. user or plugin scope)")

    # depends_on is checked after all names are registered.
    for i, mate in enumerate(teammates):
        if not isinstance(mate, dict) or "depends_on" not in mate:
            continue
        where = f"roster.teammates[{i}].depends_on"
        deps = mate["depends_on"]
        if not isinstance(deps, list):
            rep.error(f"{where} must be an array of member names")
            continue
        for dep in deps:
            if not isinstance(dep, str) or dep not in roles:
                rep.error(f"{where} references unknown member {dep!r}")
            elif dep == mate.get("name"):
                rep.error(f"{where}: a teammate cannot depend on itself")

    if not example:
        scan_placeholders(rep, data, "roster")
    return rep, roles


# --------------------------------------------------------------------------- session

def validate_session(data, roles, roster_sha, example=False):
    """Validate the per-session record. Returns (report, {name: agent_id})."""
    rep = Report()
    ids = {}
    if not isinstance(data, dict):
        rep.error("session: top level must be a JSON object")
        return rep, ids
    check_keys(rep, data, SESSION_KEYS, SESSION_KEYS, "session")
    if "schema_version" in data and data["schema_version"] != SCHEMA_VERSION:
        rep.error(f"session.schema_version must be '{SCHEMA_VERSION}' "
                  f"(got {data['schema_version']!r})")
    check_text(rep, data, "session_team", "session")
    check_timestamp(rep, data, "verified_at", "session")

    if "roster_sha256" in data:
        sha = data["roster_sha256"]
        if not isinstance(sha, str) or not SHA256_RE.match(sha):
            rep.error("session.roster_sha256 must be a lowercase hex SHA-256 digest")
        elif not example and sha != roster_sha:
            rep.mismatch("session.roster_sha256 does not match the current roster file; the "
                         "session record was made for a different roster version")

    members = data.get("members")
    if "members" in data:
        if not isinstance(members, list) or not members:
            rep.error("session.members must be a non-empty array")
            members = []
    else:
        members = []

    seen_names, seen_ids = set(), {}
    for i, member in enumerate(members):
        where = f"session.members[{i}]"
        if not isinstance(member, dict):
            rep.error(f"{where} must be an object")
            continue
        check_keys(rep, member, MEMBER_KEYS, {"name", "agent_id"}, where)
        name, agent_id = member.get("name"), member.get("agent_id")
        if not nonempty_str(name):
            rep.error(f"{where}.name must be a non-empty string")
            continue
        if not nonempty_str(agent_id):
            rep.error(f"{where}.agent_id must be a non-empty string")
            continue
        if not example and PLACEHOLDER_RE.search(agent_id):
            rep.error(f"{where}.agent_id contains template placeholder text: {agent_id!r}")
        if name in seen_names:
            rep.error(f"{where}.name {name!r} appears more than once")
        seen_names.add(name)
        if agent_id in seen_ids:
            rep.error(f"{where}.agent_id {agent_id!r} is also used by {seen_ids[agent_id]!r}")
        else:
            seen_ids[agent_id] = name
        ids[name] = agent_id
        if name in roles and "role" in member and roles[name] is not None \
                and member["role"] != roles[name]:
            rep.mismatch(f"{where}: role {member['role']!r} differs from the roster role "
                         f"{roles[name]!r} for {name!r}")

    if roles and seen_names:
        for name in sorted(set(roles) - seen_names):
            rep.mismatch(f"session: roster member {name!r} is missing from the session record")
        for name in sorted(seen_names - set(roles)):
            rep.mismatch(f"session: member {name!r} is not in the locked roster "
                         "(unauthorized teammate?)")
    return rep, ids


# --------------------------------------------------------------------------- live team

def compare_team_config(cfg, lead_name, teammate_names, session_ids):
    """Best-effort comparison with ~/.claude/teams/<team>/config.json."""
    rep = Report()
    members = cfg.get("members") if isinstance(cfg, dict) else None
    if not isinstance(members, list):
        raise UsageError("unrecognized team config format: expected an object with a "
                         "'members' array; verify membership manually")
    live = {}
    lead_entries = 0
    for i, member in enumerate(members):
        if not isinstance(member, dict) or not nonempty_str(member.get("name")):
            raise UsageError(f"unrecognized team config format: members[{i}] has no name; "
                             "verify membership manually")
        agent_type = member.get("agentType", member.get("agent_type"))
        if agent_type == "team-lead":
            lead_entries += 1
            continue
        agent_id = member.get("agentId", member.get("agent_id", member.get("id")))
        live[member["name"]] = agent_id if isinstance(agent_id, str) else None

    if lead_entries == 0:
        rep.warn("team config: no member has agent type 'team-lead'; the lead entry could "
                 "not be identified, so every member is treated as a teammate")
        live.pop(lead_name, None)

    for name in sorted(teammate_names - set(live)):
        rep.mismatch(f"team config: roster teammate {name!r} is not a member of the live team")
    for name in sorted(set(live) - teammate_names):
        rep.mismatch(f"team config: live member {name!r} is not in the locked roster "
                     "(unauthorized teammate?)")
    for name in sorted(teammate_names & set(live)):
        recorded, actual = session_ids.get(name), live[name]
        if recorded and actual and recorded != actual:
            rep.mismatch(f"team config: {name!r} has agent ID {actual!r} but the session "
                         f"record says {recorded!r}")
        elif recorded and not actual:
            rep.warn(f"team config: no agent ID found for {name!r}; IDs not compared")
    return rep


def live_config_path(session_team):
    base = os.environ.get("CLAUDE_CONFIG_DIR")
    root = Path(base) if base else Path.home() / ".claude"
    return root / "teams" / session_team / "config.json"


# --------------------------------------------------------------------------- CLI

def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Validate an AdaptiveTeams roster, session record and live team config.",
        epilog="Exit codes: 0 valid, 1 invalid, 2 usage/IO/format error, 3 membership mismatch.")
    parser.add_argument("roster", nargs="?", default=str(DEFAULT_ROSTER),
                        help=f"roster file (default: {DEFAULT_ROSTER})")
    parser.add_argument("--example", action="store_true",
                        help="validate an example file: status must be 'example', approval must "
                             "be false, placeholders allowed, roster hash not compared")
    parser.add_argument("--session", metavar="FILE",
                        help="per-session record to check against the roster")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--team-config", metavar="FILE",
                       help="native team config.json to compare with the roster")
    group.add_argument("--live", action="store_true",
                       help="locate the team config from the session record's session_team")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.live and not args.session:
        print("ERROR: --live requires --session", file=sys.stderr)
        return EXIT_USAGE
    if args.example and (args.team_config or args.live):
        print("ERROR: --example cannot be combined with --team-config or --live",
              file=sys.stderr)
        return EXIT_USAGE

    reports = []
    try:
        roster_path = Path(args.roster)
        roster, roster_raw = load_json(roster_path, "roster")
        repo_root = roster_path.resolve().parent.parent \
            if roster_path.resolve().parent.name == ".claude" else None
        roster_rep, roles = validate_roster(roster, example=args.example, repo_root=repo_root)
        reports.append(roster_rep)

        session_ids, session_team = {}, None
        if args.session:
            session, _ = load_json(args.session, "session record")
            session_rep, session_ids = validate_session(
                session, roles, hashlib.sha256(roster_raw).hexdigest(), example=args.example)
            reports.append(session_rep)
            if isinstance(session, dict) and nonempty_str(session.get("session_team")):
                session_team = session["session_team"]

        cfg_path = None
        if args.team_config:
            cfg_path = Path(args.team_config)
        elif args.live:
            if session_team is None:
                raise UsageError("--live needs a valid session.session_team")
            cfg_path = live_config_path(session_team)
        if cfg_path is not None:
            if any(r.errors for r in reports):
                raise UsageError("fix roster/session errors before comparing with the team config")
            cfg, _ = load_json(cfg_path, "team config")
            lead = roster.get("team_lead", {}).get("name")
            teammate_names = {m["name"] for m in roster.get("teammates", [])
                              if isinstance(m, dict) and isinstance(m.get("name"), str)}
            reports.append(compare_team_config(cfg, lead, teammate_names, session_ids))
    except UsageError as exc:
        for rep in reports:
            for msg in rep.errors:
                print(f"ERROR: {msg}", file=sys.stderr)
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE

    errors = [m for r in reports for m in r.errors]
    mismatches = [m for r in reports for m in r.mismatches]
    for rep in reports:
        for msg in rep.warnings:
            print(f"WARNING: {msg}", file=sys.stderr)
    for msg in errors:
        print(f"ERROR: {msg}", file=sys.stderr)
    for msg in mismatches:
        print(f"MISMATCH: {msg}", file=sys.stderr)
    if errors:
        print(f"INVALID: {len(errors)} error(s).", file=sys.stderr)
        return EXIT_INVALID
    if mismatches:
        print(f"MISMATCH: {len(mismatches)} membership difference(s).", file=sys.stderr)
        return EXIT_MISMATCH

    kind = "example roster" if args.example else "locked roster"
    checked = [kind] + (["session record"] if args.session else []) + \
        (["team config"] if cfg_path is not None else [])
    print(f"OK: {roster_path}: {', '.join(checked)} valid; teammates={len(roles) - 1 if roles else 0}.")
    if cfg_path is None:
        print("Note: files only. Live membership was not compared "
              "(use --session with --live or --team-config).")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
