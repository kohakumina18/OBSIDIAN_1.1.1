"""PPE V2.0 test suite. Run: python -m unittest discover -s scripts/ppe/tests -t scripts

Destructive and failure-injection tests run ONLY inside temp fixture vaults (ppe.fixture).
"""
from __future__ import annotations

import difflib
import json
import os
import shutil
import socket
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ppe import core  # noqa: E402
from ppe.fixture import AVERY_SOW, MER_SOURCE, avery_manifest, engine, make  # noqa: E402
from ppe.sow_parser import parse_markdown  # noqa: E402

LIVE = core.ROOT
CODE = "TST_AveryFixture_v1.0.0"


def foreign_changes(before: Path, after: Path, rel: str, allow: tuple[str, ...]) -> list[str]:
    a = before.joinpath(rel).read_bytes().decode("utf-8").replace("\r\n", "\n").splitlines()
    b = after.joinpath(rel).read_bytes().decode("utf-8").replace("\r\n", "\n").splitlines()
    added, removed = [], []
    for l in difflib.unified_diff(a, b, n=0, lineterm=""):
        if l.startswith(("+++", "---")):
            continue
        if l[:1] == "+":
            added.append(l[1:])
        elif l[:1] == "-":
            removed.append(l[1:])
    moved = set(added) & set(removed)  # pure re-ordering by a generator is not a content change
    return [("+" if l in added else "-") + l[:140] for l in set(added) ^ set(removed)
            if l not in moved and not any(x in l for x in allow)]


class Unit(unittest.TestCase):
    def test_table_cell_roundtrip(self):
        v = "see [[A/B|alias]] and a | pipe"
        cell = core.md_cell(v)
        self.assertIn("[[A/B\\|alias]]", cell)
        row = f"| X | {cell} | z |"
        self.assertEqual(core.split_table_row(row), ["X", "see [[A/B|alias]] and a | pipe", "z"])

    def test_textfile_preserves_crlf_and_bom(self):
        tmp = Path(core.RUNTIME / "test_tmp"); tmp.mkdir(parents=True, exist_ok=True)
        p = tmp / "crlf.md"
        raw = b"\xef\xbb\xbfa\r\nb\r\n"
        p.write_bytes(raw)
        tf = core.TextFile.read(p)
        self.assertEqual(tf.text, "a\nb\n")
        self.assertEqual(tf.encode(), raw)
        self.assertEqual(tf.encode(tf.text + "c\n"), raw + b"c\r\n")

    def test_keep_previous_sync_dates(self):
        import upgrade_ppj_project_workspaces as u
        prev = "| A | x | 2026-10-01 |\n| B | y | 2026-10-01 |\n| A | x | 1 | 2 | 2026-01-01 |"
        new = "| A | x | 2026-12-03 |\n| B | z | 2026-12-03 |"
        self.assertEqual(u.keep_previous_sync_dates(new, prev), "| A | x | 2026-10-01 |\n| B | z | 2026-12-03 |")

    def test_compact_warnings(self):
        import sync_ppj_project_boards as s
        w = s.compact_warnings(["Task priority normalized to TBD: a", "Task priority normalized to TBD: b", "other"])
        self.assertEqual(len(w), 2)
        self.assertIn("2 existing task(s)", w[1])

    def test_avery_golden_counts(self):
        r = parse_markdown(LIVE / AVERY_SOW)["coverage"]["records_by_type"]
        for k, n in {"functional_requirement": 19, "non_functional_requirement": 9, "business_rule": 20, "test_case": 20,
                     "question": 24, "decision": 12, "use_case": 5}.items():
            self.assertEqual(r.get(k), n, k)

    def test_cross_domain_mer_shipping(self):
        c = parse_markdown(LIVE / MER_SOURCE)["coverage"]
        self.assertEqual(c["records_by_type"].get("business_rule"), 18)
        self.assertEqual(c["records_by_type"].get("test_case"), 20)
        self.assertEqual(c["records_by_type"].get("question"), 70)
        self.assertEqual(c["duplicate_ids"], ["UC01", "UC02", "UC03", "UC04"])  # heading + table in the source: reported

    def test_cross_domain_finance_and_costing(self):
        for f in ("03_Projects/FIN.AI.FINANCE.MANAGEMENT.v1.1/05_Requirements/Functional_Requirements.md",
                  "03_Projects/PPJ.COSTING.AGENT.PLATFORM.v1.1/05_Requirements/Functional_Requirements.md"):
            self.assertGreater(parse_markdown(LIVE / f)["coverage"]["records_by_type"].get("functional_requirement", 0), 0, f)

    def test_manifest_validation_errors(self):
        from ppe import manifest as M
        snap = M.load_snapshot()
        bad = {"schema_version": "2.0", "project": {"code": "bad-code", "name": "x", "domain": "Nope", "outcome": "o",
               "business_problem": "b", "target_users": "u", "next_action": "n", "aliases": ["Avery B2B Integration"]}}
        _, errs, _ = M.normalize(bad, snap)
        joined = " ".join(errs)
        self.assertIn("does not follow", joined)
        self.assertIn("not in the portfolio domain model", joined)
        self.assertIn("already belongs to PUR_AveryOrderAutomation_v1.0.0", joined)


class Fixture(unittest.TestCase):
    """End-to-end on one fixture, in order (names sorted)."""

    @classmethod
    def setUpClass(cls):
        cls.fx = make()
        cls.ref = make()  # untouched copy for cross-project comparison
        (cls.fx / "m.yaml").write_text(avery_manifest(CODE), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        if not os.environ.get("PPE_KEEP_FIXTURE"):
            shutil.rmtree(cls.fx, ignore_errors=True); shutil.rmtree(cls.ref, ignore_errors=True)

    def ev(self, name: str, body: str, apply: bool = True):
        p = self.fx / f"{name}.yaml"
        p.write_text(body, encoding="utf-8")
        return engine(self.fx, "update", "--event", p.name, "--apply" if apply else "--dry-run")

    def test_01_prepare_and_dry_run_write_nothing(self):
        before = {f: (self.fx / f).read_bytes() for f in ("03_Projects/_Registry/PPJ_PROJECT_REGISTRY.md",
                                                           "03_Projects/_Canvas/PPJ_Executive_Board_v2.canvas")}
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--prepare")
        self.assertEqual(rc, 0, out)
        self.assertEqual(out["records_by_type"]["functional_requirement"], 19)
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--dry-run")
        self.assertEqual((rc, out["result"]), (0, "PLANNED"), out)
        for f, b in before.items():
            self.assertEqual((self.fx / f).read_bytes(), b, f)
        self.assertFalse((self.fx / "03_Projects" / CODE).exists())

    def test_02_apply_registers_and_validates(self):
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        self.assertEqual((rc, out.get("result")), (0, "APPLIED"), out)
        self.assertEqual(out["validation"], "PASS")
        self.assertEqual(out["tasks_created"], 2)

    def test_03_no_cross_project_changes(self):
        allow = (CODE, "TST-AveryFixture", "Registered: ", "INTERNAL SUMMARY", "REGISTERED PROJECTS",
                 "Registered project cards", '"type":"group"', "source_event", "Source Event", "PPJ_PROJECT_PROCESS_MAP",
                 "last_verified", "Generated", "Backup", "TST_AveryFixture")
        checks = {
            "03_Projects/_Registry/PPJ_PROJECT_REGISTRY.md": allow,
            "03_Projects/_Registry/PPJ_PROJECT_ALIAS_MAP.md": allow,
            "03_Projects/_Registry/PPJ_PROJECT_DOMAIN_ASSIGNMENT_MATRIX.md": allow,
            "03_Projects/_Registry/PPJ_PORTFOLIO_CURRENT_SNAPSHOT.md": allow,
            "07_Decision_Log/Decision_Log.md": allow,
        }
        for rel, al in checks.items():
            self.assertEqual(foreign_changes(self.ref, self.fx, rel, al), [], rel)
        # command center: only row order of pre-existing rows may differ (generator sort); content set must match
        a = set((self.ref / "03_Projects/PROJECT_COMMAND_CENTER.md").read_text(encoding="utf-8").splitlines())
        b = set((self.fx / "03_Projects/PROJECT_COMMAND_CENTER.md").read_text(encoding="utf-8").splitlines())
        self.assertEqual({l[:120] for l in b - a if CODE not in l}, set())

    def test_04_second_apply_is_noop(self):
        snap = {p: p.read_bytes() for p in (self.fx / "03_Projects").rglob("*.md")}
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        self.assertEqual(out["result"], "NO_OP", out)
        changed = [str(p) for p, b in snap.items() if p.read_bytes() != b]
        self.assertEqual(changed, [])

    def test_05_blocker_event_idempotent(self):
        body = (f'schema_version: "2.0"\nevent:\n  type: blocker_added\n  project_id: {CODE}\nchanges:\n  blocker:\n'
                f'    category: external_dependency\n    description: "Avery template not received (fixture)"\n')
        rc, out = self.ev("blk", body)
        self.assertEqual(out["result"], "APPLIED", out)
        self.assertIn("10_Governance/Risks_Issues.md", " ".join(out["files"]))
        rc, out = self.ev("blk", body)
        self.assertEqual(out["result"], "NO_OP")
        st = json.loads((self.fx / "03_Projects" / CODE / ".ppe/state.json").read_text(encoding="utf-8"))
        self.assertEqual(len(st["blockers"]), 1)
        cp = (self.fx / "03_Projects" / CODE / ".ppe/checkpoint.yaml").read_text(encoding="utf-8")
        self.assertIn("BLK-01", cp)

    def test_06_status_change_updates_card_and_snapshot(self):
        body = (f'schema_version: "2.0"\nevent:\n  type: status_changed\n  project_id: {CODE}\nchanges:\n  status: Pending Decision\n'
                f'  gate: "Waiting for template (fixture)"\nevidence:\n  verification_status: verbal\n')
        rc, out = self.ev("st", body)
        self.assertEqual(out["result"], "APPLIED", out)
        snap = json.loads((self.fx / "03_Projects/_Registry/Portfolio_Snapshots/PPJ_PORTFOLIO_SNAPSHOT_20260918.json").read_text(encoding="utf-8"))
        item = next(p for p in snap["projects"] if p["code"] == CODE)
        self.assertEqual(item["status"], "Pending Decision")
        board = (self.fx / "03_Projects/_Canvas/PPJ_Executive_Board_v2.canvas").read_text(encoding="utf-8")
        self.assertIn("Waiting for template (fixture)", board)
        rc, v = engine(self.fx, "validate", "--project", CODE)
        self.assertEqual(v["status"], "PASS", v)

    def test_07_guarded_events_rejected(self):
        rc, out = self.ev("dec", f'schema_version: "2.0"\nevent:\n  type: decision_approved\n  project_id: {CODE}\nchanges:\n  decision_id: D04\n')
        self.assertEqual(out["result"], "INVALID_EVENT")
        rc, out = self.ev("req", f'schema_version: "2.0"\nevent:\n  type: requirement_added\n  project_id: {CODE}\nchanges:\n'
                                 f'  requirement: {{id: FR-90, title: x}}\n')
        self.assertEqual(out["result"], "INVALID_EVENT")
        rc, out = self.ev("unk", 'schema_version: "2.0"\nevent:\n  type: status_changed\n  project_id: NOPE_X_v1.0.0\nchanges:\n  status: Active\n')
        self.assertEqual(out["result"], "INVALID_EVENT")

    def test_08_manual_edit_is_protected(self):
        f = self.fx / "03_Projects" / CODE / "10_Governance/Risks_Issues.md"
        t = f.read_text(encoding="utf-8").replace("Avery template not received (fixture)", "EDITED BY HAND")
        f.write_text(t, encoding="utf-8")
        rc, out = self.ev("risk", f'schema_version: "2.0"\nevent:\n  type: risk_added\n  project_id: {CODE}\nchanges:\n'
                                  f'  risk: {{description: "Fixture risk", severity: High}}\n')
        self.assertEqual(out["result"], "APPLIED", out)
        self.assertTrue(any("edited by hand" in w for w in out["warnings"]), out)
        self.assertIn("EDITED BY HAND", f.read_text(encoding="utf-8"))
        rc, v = engine(self.fx, "validate", "--project", CODE)
        self.assertIn("WARN", v["checks"]["managed_blocks"])

    def test_09_source_update_invalidates_cache(self):
        src = self.fx / AVERY_SOW
        t = src.read_text(encoding="utf-8").replace("| FR-19 |", "| FR-20 | Fixture added requirement | P1 | test |\n| FR-19 |", 1)
        src.write_text(t, encoding="utf-8")
        rc, v = engine(self.fx, "validate", "--project", CODE)
        self.assertIn("stale sources 1;", v["checks"]["facts"])
        rc, out = self.ev("src", f'schema_version: "2.0"\nevent:\n  type: source_updated\n  project_id: {CODE}\nchanges: {{}}\n')
        self.assertEqual(out["result"], "APPLIED", out)
        self.assertIn("FR-20", out["changed_records"])
        fr = (self.fx / "03_Projects" / CODE / "05_Requirements/Functional_Requirements.md").read_text(encoding="utf-8")
        self.assertIn("Functional requirements (20)", fr)

    def test_10_context_packets_grow_by_level(self):
        sizes = []
        for lvl in ("L0", "L1", "L2", "L3"):
            proc = __import__("subprocess").run([sys.executable, str(self.fx / "scripts/ppj_engine.py"), "context", "--project", CODE,
                                                 "--purpose", "requirements_change", "--level", lvl], capture_output=True, text=True, encoding="utf-8", cwd=self.fx)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            sizes.append(len(proc.stdout))
        self.assertTrue(sizes[0] < sizes[1] < sizes[2] < sizes[3], sizes)
        self.assertLess(sizes[0], 2500)

    def test_11_project_closed_moves_card(self):
        body = (f'schema_version: "2.0"\nevent:\n  type: project_closed\n  project_id: {CODE}\nchanges:\n  reason: "Fixture closed"\n'
                f'evidence:\n  source_path: 07_Decision_Log/Decision_Log.md\n  verification_status: document\n')
        rc, out = self.ev("close", body)
        self.assertEqual(out["result"], "APPLIED", out)
        rc, v = engine(self.fx, "validate", "--project", CODE)
        self.assertEqual(v["checks"]["executive_card"][:4], "PASS", v)


class Safety(unittest.TestCase):
    def setUp(self):
        self.fx = make()
        (self.fx / "m.yaml").write_text(avery_manifest("TST_RollbackFixture_v1.0.0", tasks=1, process=False), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.fx, ignore_errors=True)

    def _hashes(self):
        return {p: core.sha256_file(p) for p in (self.fx / "03_Projects").rglob("*") if p.is_file() and ".ppe" not in p.parts
                and "99_Attachments" not in p.parts} | {p: core.sha256_file(p) for p in (self.fx / "07_Decision_Log").glob("*.md")}

    def test_rollback_restores_exact_state(self):
        before = self._hashes()
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        self.assertEqual(out["result"], "APPLIED", out)
        run_id = Path(out["journal"]).parent.name
        rc, rb = engine(self.fx, "transaction", "rollback", "--run-id", run_id)
        self.assertEqual(rc, 0, rb)
        self.assertEqual(rb["skipped"], [], rb)
        after = self._hashes()
        self.assertEqual({str(k) for k in after.keys() - before.keys()}, set())
        self.assertEqual([str(k) for k in before if after.get(k) != before[k]], [])

    def test_rollback_never_overwrites_later_edits(self):
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        run_id = Path(out["journal"]).parent.name
        alias = self.fx / "03_Projects/_Registry/PPJ_PROJECT_ALIAS_MAP.md"
        alias.write_bytes(alias.read_bytes() + b"\r\n<!-- later user edit -->\r\n")
        rc, rb = engine(self.fx, "transaction", "rollback", "--run-id", run_id)
        self.assertTrue(any("PPJ_PROJECT_ALIAS_MAP" in s for s in rb["skipped"]), rb)
        self.assertIn(b"later user edit", alias.read_bytes())

    def test_lock_blocks_concurrent_apply(self):
        lock = self.fx / ".ppe/locks/registry.lock"
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text(json.dumps({"pid": os.getpid(), "host": socket.gethostname(), "t": time.time()}), encoding="utf-8")
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        self.assertEqual(rc, 2, out)
        self.assertIn("lock busy", out["error"])
        self.assertFalse((self.fx / "03_Projects/TST_RollbackFixture_v1.0.0").exists())

    def test_stale_lock_recovered(self):
        lock = self.fx / ".ppe/locks/registry.lock"
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text(json.dumps({"pid": 999999, "host": socket.gethostname(), "t": time.time()}), encoding="utf-8")
        rc, out = engine(self.fx, "onboard", "--manifest", "m.yaml", "--apply")
        self.assertEqual(out.get("result"), "APPLIED", out)

    def test_revision_conflict_aborts(self):
        sys.path.insert(0, str(self.fx / "scripts"))
        code = (f"import sys; sys.path.insert(0, r'{self.fx / 'scripts'}')\n"
                "from ppe.txn import Transaction\nfrom ppe.core import ROOT, PPEError\n"
                "p = ROOT / '03_Projects/_Registry/PPJ_PROJECT_ALIAS_MAP.md'\n"
                "tx = Transaction('t_conflict', 'test', None)\n"
                "tx.stage(p, p.read_bytes() + b'x')\n"
                "p.write_bytes(p.read_bytes() + b'concurrent')\n"
                "try:\n    tx.apply()\n    print('APPLIED')\nexcept PPEError as e:\n    print('ABORT', e)\n")
        import subprocess
        out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=self.fx).stdout
        self.assertIn("ABORT", out)

    def test_invalid_source_path(self):
        (self.fx / "bad.yaml").write_text(avery_manifest("TST_BadSource_v1.0.0").replace(AVERY_SOW, "03_Projects/nope.md"), encoding="utf-8")
        rc, out = engine(self.fx, "onboard", "--manifest", "bad.yaml", "--apply")
        self.assertEqual(out["result"], "INVALID_MANIFEST")
        self.assertTrue(any("not found" in e for e in out["errors"]))


if __name__ == "__main__":
    unittest.main()
