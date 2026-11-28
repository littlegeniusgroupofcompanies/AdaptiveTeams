#!/usr/bin/env python3
"""Validate an AdaptiveTeams roster file; does not inspect the live Claude team."""
import json
import sys
from pathlib import Path

def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)

def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".claude/team-roster.json")
    if not path.is_file():
        fail(f"Roster file not found: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"Cannot read valid JSON: {exc}")
    if not isinstance(data, dict):
        fail("Top-level roster must be an object.")
    for key in ("schema_version", "project", "created_at", "status", "team_lead", "teammates", "owner_authorization"):
        if key not in data:
            fail(f"Missing required field: {key}")
    if data["status"] != "locked":
        fail("Roster status must be 'locked'.")
    if not isinstance(data["project"], dict) or not data["project"].get("name"):
        fail("project.name is required.")
    lead = data["team_lead"]
    if not isinstance(lead, dict) or not lead.get("name") or not lead.get("role"):
        fail("team_lead.name and team_lead.role are required.")
    teammates = data["teammates"]
    if not isinstance(teammates, list):
        fail("teammates must be an array.")
    names, ids = [lead["name"]], []
    for i, teammate in enumerate(teammates):
        if not isinstance(teammate, dict):
            fail(f"teammates[{i}] must be an object.")
        for key in ("name", "role", "responsibilities", "status"):
            if key not in teammate:
                fail(f"teammates[{i}] is missing {key}.")
        if not isinstance(teammate["responsibilities"], list) or not teammate["responsibilities"]:
            fail(f"teammates[{i}].responsibilities must be a non-empty array.")
        names.append(teammate["name"])
        if teammate.get("agent_id"):
            ids.append(teammate["agent_id"])
    if len(names) != len(set(names)):
        fail("Duplicate teammate/team-lead names found.")
    if len(ids) != len(set(ids)):
        fail("Duplicate agent_id values found.")
    authorization = data["owner_authorization"]
    if not isinstance(authorization, dict) or authorization.get("initialization_authorized") is not True:
        fail("owner_authorization.initialization_authorized must be true.")
    print(f"OK: {path} is structurally valid; status=locked; teammates={len(teammates)}.")
    print("Note: this validates the file only; it cannot verify the live Claude Code team.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
