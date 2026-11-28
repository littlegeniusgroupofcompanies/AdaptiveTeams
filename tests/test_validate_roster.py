"""Tests for scripts/validate-roster.py (standard library only).

Run: python -m unittest discover -s tests -v
"""
import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "validate-roster.py"
EXAMPLE_ROSTER = ROOT / ".claude" / "team-roster.example.json"
EXAMPLE_SESSION = ROOT / ".claude" / "team-session.example.json"

VALID_ROSTER = {
    "schema_version": "2.0",
    "status": "locked",
    "project": {"name": "Demo", "mission_summary": "A demo service with an API and a web UI."},
    "created_at": "2026-02-01T10:00:00Z",
    "owner_approval": {
        "initial_roster_approved": True,
        "approved_at": "2026-02-01T09:55:00Z",
        "approval_reference": "Owner approved the complete proposed roster in the session.",
        "initialization_command": "/adaptive-init",
    },
    "team_lead": {"name": "team-lead", "role": "Team Lead",
                  "responsibilities": ["planning", "integration"]},
    "teammates": [
        {"name": "api-dev", "role": "Backend developer", "responsibilities": ["API endpoints"],
         "allowed_paths": ["src/api/"], "deliverables": ["Endpoint changes with tests"]},
        {"name": "qa", "role": "Test engineer", "responsibilities": ["Test coverage"],
         "depends_on": ["api-dev"]},
    ],
    "change_policy": "Changes need explicit owner authorization.",
}


def run(*args, env=None):
    proc = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                          capture_output=True, text=True, env=env, cwd=ROOT)
    return proc.returncode, proc.stdout + proc.stderr


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / ".claude").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, data, raw=None):
        path = self.dir / ".claude" / name
        path.write_text(raw if raw is not None else json.dumps(data, indent=2), encoding="utf-8")
        return path

    def roster(self, mutate=None):
        data = copy.deepcopy(VALID_ROSTER)
        if mutate:
            mutate(data)
        return self.write("team-roster.json", data)

    def session_for(self, roster_path, mutate=None):
        data = {
            "schema_version": "2.0",
            "session_team": "session-abcd1234",
            "verified_at": "2026-02-02T08:00:00Z",
            "roster_sha256": hashlib.sha256(roster_path.read_bytes()).hexdigest(),
            "members": [
                {"name": "team-lead", "agent_id": "lead-1", "role": "Team Lead"},
                {"name": "api-dev", "agent_id": "agent-a", "role": "Backend developer"},
                {"name": "qa", "agent_id": "agent-b"},
            ],
        }
        if mutate:
            mutate(data)
        return self.write("team-session.json", data)

    def assertExit(self, expected, *args, env=None):
        code, out = run(*args, env=env)
        self.assertEqual(code, expected, out)
        self.assertNotIn("Traceback", out)
        return out


class RosterTests(Base):
    def test_valid_roster(self):
        out = self.assertExit(0, self.roster())
        self.assertIn("teammates=2", out)
        self.assertIn("Live membership was not compared", out)

    def test_bom_is_accepted(self):
        path = self.write("team-roster.json", None,
                          raw="﻿" + json.dumps(VALID_ROSTER))
        self.assertExit(0, path)

    def test_missing_file_and_bad_json_are_usage_errors(self):
        self.assertExit(2, self.dir / "nope.json")
        self.assertExit(2, self.write("team-roster.json", None, raw="{not json"))

    def test_invalid_rosters_are_rejected_without_traceback(self):
        cases = {
            "top level array": lambda d: d.clear(),
            "status draft": lambda d: d.update(status="draft"),
            "old schema": lambda d: d.update(schema_version="1.0"),
            "bad timestamp": lambda d: d.update(created_at="yesterday"),
            "naive timestamp": lambda d: d.update(created_at="2026-02-01T10:00:00"),
            "approval as string": lambda d: d["owner_approval"].update(initial_roster_approved="true"),
            "missing approved_at": lambda d: d["owner_approval"].pop("approved_at"),
            "missing mission": lambda d: d["project"].pop("mission_summary"),
            "unknown top-level field": lambda d: d.update(is_admin=True),
            "agent_id in roster": lambda d: d["teammates"][0].update(agent_id="x"),
            "empty name": lambda d: d["teammates"][0].update(name=""),
            "list as name": lambda d: d["teammates"][0].update(name=["x"]),
            "name with spaces": lambda d: d["teammates"][0].update(name="api dev"),
            "case-insensitive duplicate": lambda d: d["teammates"][1].update(name="API-DEV"),
            "duplicate of lead": lambda d: d["teammates"][0].update(name="team-lead"),
            "empty responsibilities": lambda d: d["teammates"][0].update(responsibilities=[]),
            "blank responsibility": lambda d: d["teammates"][0].update(responsibilities=[""]),
            "non-string responsibility": lambda d: d["teammates"][0].update(responsibilities=[1]),
            "lead without responsibilities": lambda d: d["team_lead"].update(responsibilities=[]),
            "no teammates": lambda d: d.update(teammates=[]),
            "absolute path": lambda d: d["teammates"][0].update(allowed_paths=["/etc"]),
            "parent path": lambda d: d["teammates"][0].update(allowed_paths=["src/../.."]),
            "paths as string": lambda d: d["teammates"][0].update(allowed_paths="src/"),
            "unknown dependency": lambda d: d["teammates"][1].update(depends_on=["ghost"]),
            "self dependency": lambda d: d["teammates"][1].update(depends_on=["qa"]),
            "placeholder text": lambda d: d["project"].update(mission_summary="Replace this with text"),
            "angle placeholder": lambda d: d["teammates"][0].update(role="<role>"),
        }
        for label, mutate in cases.items():
            with self.subTest(label):
                if label == "top level array":
                    path = self.write("team-roster.json", [])
                else:
                    path = self.roster(mutate)
                self.assertExit(1, path)

    def test_all_errors_are_reported_together(self):
        def mutate(d):
            d["status"] = "draft"
            d["created_at"] = "bad"
        out = self.assertExit(1, self.roster(mutate))
        self.assertIn("roster.status", out)
        self.assertIn("roster.created_at", out)

    def test_missing_agent_definition_is_only_a_warning(self):
        out = self.assertExit(0, self.roster(
            lambda d: d["teammates"][0].update(agent_type="api-dev")))
        self.assertIn("WARNING", out)
        (self.dir / ".claude" / "agents").mkdir()
        (self.dir / ".claude" / "agents" / "api-dev.md").write_text("---\nname: api-dev\n---\n")
        out = self.assertExit(0, self.dir / ".claude" / "team-roster.json")
        self.assertNotIn("WARNING", out)


class ExampleTests(Base):
    def test_shipped_examples_validate_in_example_mode(self):
        self.assertExit(0, "--example", EXAMPLE_ROSTER, "--session", EXAMPLE_SESSION)

    def test_shipped_example_is_not_a_locked_roster(self):
        out = self.assertExit(1, EXAMPLE_ROSTER)
        self.assertIn("not an approved roster", out)

    def test_locked_roster_fails_example_mode(self):
        self.assertExit(1, "--example", self.roster())

    def test_example_cannot_claim_approval(self):
        data = json.loads(EXAMPLE_ROSTER.read_text())
        data["owner_approval"]["initial_roster_approved"] = True
        self.assertExit(1, "--example", self.write("example.json", data))

    def test_example_mode_rejects_live_comparison(self):
        self.assertExit(2, "--example", EXAMPLE_ROSTER, "--team-config", EXAMPLE_ROSTER)


class SessionTests(Base):
    def test_matching_session(self):
        roster = self.roster()
        self.assertExit(0, roster, "--session", self.session_for(roster))

    def test_membership_differences_are_mismatches(self):
        roster = self.roster()
        cases = {
            "missing member": lambda d: d["members"].pop(),
            "extra member": lambda d: d["members"].append({"name": "intruder", "agent_id": "z"}),
            "role differs": lambda d: d["members"][1].update(role="Frontend developer"),
            "stale roster hash": lambda d: d.update(roster_sha256="0" * 64),
        }
        for label, mutate in cases.items():
            with self.subTest(label):
                self.assertExit(3, roster, "--session", self.session_for(roster, mutate))

    def test_invalid_session_records(self):
        roster = self.roster()
        cases = {
            "duplicate agent id": lambda d: d["members"][2].update(agent_id="agent-a"),
            "duplicate name": lambda d: d["members"].append({"name": "qa", "agent_id": "c"}),
            "placeholder id": lambda d: d["members"][1].update(agent_id="<agent-id>"),
            "bad hash": lambda d: d.update(roster_sha256="abc"),
            "bad timestamp": lambda d: d.update(verified_at="now"),
            "no members": lambda d: d.update(members=[]),
        }
        for label, mutate in cases.items():
            with self.subTest(label):
                self.assertExit(1, roster, "--session", self.session_for(roster, mutate))

    def test_editing_the_roster_invalidates_the_session(self):
        roster = self.roster()
        session = self.session_for(roster)
        data = json.loads(roster.read_text())
        data["teammates"][0]["responsibilities"].append("Database migrations")
        roster.write_text(json.dumps(data, indent=2))
        out = self.assertExit(3, roster, "--session", session)
        self.assertIn("different roster version", out)


class TeamConfigTests(Base):
    def config(self, members):
        return self.write("config.json", {"members": members})

    LIVE = [
        {"name": "team-lead", "agentId": "lead-1", "agentType": "team-lead"},
        {"name": "api-dev", "agentId": "agent-a"},
        {"name": "qa", "agentId": "agent-b"},
    ]

    def test_matching_live_team(self):
        roster = self.roster()
        out = self.assertExit(0, roster, "--session", self.session_for(roster),
                              "--team-config", self.config(self.LIVE))
        self.assertIn("team config valid", out)

    def test_live_differences(self):
        roster = self.roster()
        session = self.session_for(roster)
        cases = {
            "teammate missing": self.LIVE[:2],
            "unauthorized teammate": self.LIVE + [{"name": "extra", "agentId": "x"}],
            "agent id differs": [self.LIVE[0], {"name": "api-dev", "agentId": "other"}, self.LIVE[2]],
        }
        for label, members in cases.items():
            with self.subTest(label):
                self.assertExit(3, roster, "--session", session,
                                "--team-config", self.config(members))

    def test_unrecognized_format_is_reported_not_guessed(self):
        roster = self.roster()
        for cfg in ({"team": []}, {"members": [{"id": "x"}]}, []):
            with self.subTest(cfg=cfg):
                self.assertExit(2, roster, "--team-config", self.write("config.json", cfg))

    def test_live_lookup_uses_claude_config_dir(self):
        roster = self.roster()
        session = self.session_for(roster)
        team_dir = self.dir / "cfg" / "teams" / "session-abcd1234"
        team_dir.mkdir(parents=True)
        (team_dir / "config.json").write_text(json.dumps({"members": self.LIVE}))
        env = dict(os.environ, CLAUDE_CONFIG_DIR=str(self.dir / "cfg"))
        self.assertExit(0, roster, "--session", session, "--live", env=env)
        (team_dir / "config.json").unlink()
        self.assertExit(2, roster, "--session", session, "--live", env=env)

    def test_live_requires_session(self):
        self.assertExit(2, self.roster(), "--live")

    def test_invalid_roster_blocks_live_comparison(self):
        roster = self.roster(lambda d: d.update(status="draft"))
        self.assertExit(2, roster, "--team-config", self.config(self.LIVE))


if __name__ == "__main__":
    unittest.main()
