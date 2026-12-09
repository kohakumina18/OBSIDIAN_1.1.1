"""Planning module tests. Every command runs inside a throwaway fixture vault (scripts/ppe/fixture.py)."""
from __future__ import annotations

import json
import shutil
import unittest
from pathlib import Path

from ppe import fixture, planning as P

HTML = """<!doctype html><title>PPJ | Roadmap 2099</title><p>V9.1</p><script>
const BASE=[{"id": 1, "name": "Alpha / Platform", "g": 0, "p": "P0", "q": ["Q1 work", "", "", ""], "dep": "dep A",
 "parts": {"Kế hoạch gốc": "origin A"}, "original": ["Q1 work", "", "", ""]},
 {"id": 2, "name": "Beta", "g": 1, "p": "P2", "q": ["", "", "", ""], "dep": "", "parts": {}, "original": ["", "", "", ""]}],
 PEOPLE={"Team A": ["Người Một", "Người Hai"]}, ANSWERS=["Ans 1"], LETTERS=["A"];
</script>"""


class Planning(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = fixture.make()
        cls.html = cls.fx / "roadmap.html"
        cls.html.write_text(HTML, encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.fx, ignore_errors=True)

    def run_ok(self, *args):
        code, out = fixture.engine(self.fx, "plan", *args)
        self.assertIsInstance(out, dict, out)
        return code, out

    def test_1_import_dry_run_writes_nothing(self):
        code, out = self.run_ok("import", "--html", str(self.html), "--year", "2099", "--as-of", "2098-12-01")
        self.assertEqual(out["result"], "DRY_RUN")
        self.assertFalse((self.fx / "03_Projects/_Planning/2099").exists())

    def test_2_import_apply_and_views(self):
        code, out = self.run_ok("import", "--html", str(self.html), "--year", "2099", "--as-of", "2098-12-01", "--apply")
        self.assertEqual(out["result"], "APPLIED")
        items = sorted((self.fx / "03_Projects/_Planning/2099/Items").glob("*.md"))
        self.assertEqual([p.name for p in items], ["R99-01 Alpha Platform.md", "R99-02 Beta.md"])
        canvas = self.fx / "03_Projects/_Canvas/PPJ_Roadmap_2099.canvas"
        doc = json.loads(canvas.read_text(encoding="utf-8"))
        ids = [n["id"] for n in doc["nodes"]]
        self.assertEqual(len(ids), len(set(ids)))
        for n in doc["nodes"]:
            if n["type"] == "group":
                self.assertTrue(n["label"].isascii(), n["label"])
        # second import is a no-op
        code, out = self.run_ok("import", "--html", str(self.html), "--year", "2099", "--apply")
        self.assertTrue(any("exists - kept" in c for c in out["changes"]))

    def test_3_assign_schedule_overload(self):
        self.run_ok("schedule", "--year", "2099", "--item", "R99-02", "--quarter", "Q2", "--text", "Beta Q2",
                    "--start", "2099-04-10", "--end", "2099-05-20")
        self.run_ok("assign", "--year", "2099", "--item", "1", "--person", "nguoi mot", "--alloc", "70")
        self.run_ok("assign", "--year", "2099", "--item", "R99-02", "--person", "Người Một", "--alloc", "50",
                    "--from", "2099-01-01", "--to", "2099-02-28")
        code, out = self.run_ok("check", "--year", "2099")
        self.assertEqual(code, 0)
        self.assertIn("quá tải T01=120%, T02=120%", out["issues_2099"])
        code, out = self.run_ok("show", "--year", "2099", "--person", "Người Một")
        self.assertEqual(out["load_by_month"]["T03"], 70)
        self.assertEqual(out["load_by_month"]["T04"], 0)

    def test_4_rejects_bad_input(self):
        code, out = self.run_ok("schedule", "--year", "2099", "--item", "R99-01", "--quarter", "Q1", "--start", "2099-05-01")
        self.assertEqual(out["result"], "ERROR")
        code, out = self.run_ok("assign", "--year", "2099", "--item", "R99-01", "--person", "Nobody")
        self.assertEqual(out["result"], "ERROR")

    def test_5_render_is_idempotent_and_hand_edit_is_read(self):
        code, out = self.run_ok("render", "--year", "2099")
        self.assertTrue(all(v == "unchanged" for v in out["files"].values()), out["files"])
        item = self.fx / "03_Projects/_Planning/2099/Items/R99-02 Beta.md"
        text = item.read_text(encoding="utf-8").replace('q4: ""', "q4: Tay sửa").replace("q4:\n", "q4: Tay sửa\n")
        item.write_text(text, encoding="utf-8")
        code, out = self.run_ok("render", "--year", "2099")
        road = (self.fx / "03_Projects/_Planning/2099/Views/00_ROADMAP_2099.md").read_text(encoding="utf-8")
        self.assertIn("Tay sửa", road)
        code, out = self.run_ok("check", "--year", "2099")
        self.assertEqual(out["result"], "PASS")


class Pure(unittest.TestCase):
    def test_staff_roundtrip(self):
        s = P.parse_staff("A B | 40% | BA | 2027-01-01")
        self.assertEqual((s["alloc"], s["role"], s["from"], s["to"]), (40, "BA", "2027-01-01", ""))
        self.assertEqual(P.format_staff(s), "A B | 40 | BA | 2027-01-01")
        self.assertIsNone(P.parse_staff("A B")["alloc"])

    def test_ascii_label(self):
        self.assertEqual(P.ascii_label("G4 Dệt Phú Thọ & MES"), "G4 DET PHU THO AND MES")

    def test_months(self):
        self.assertEqual(P.months_between("2027-02-15", "2027-04-01", 2027), {2, 3, 4})
        self.assertEqual(P.quarter_bounds(2027, 4), ("2027-10-01", "2027-12-31"))


if __name__ == "__main__":
    unittest.main()
