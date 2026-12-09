"""Regression coverage for private lookups and incremental indexing."""

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from . import kb


class KnowledgeIndexTest(unittest.TestCase):
    def setUp(self):
        workspace = self.enterContext(tempfile.TemporaryDirectory(prefix="ppj-kb-qa-"))
        self.root = Path(workspace).resolve()
        self.notes = self.root / "03_Projects"
        self.notes.mkdir()
        self.enterContext(patch.multiple(
            kb, ROOT=self.root, DB=self.root / ".ppe/kb/ppj_kb.sqlite",
            SNAPSHOT_JSON=self.root / "missing.json", ECO_BUILDER=self.root / "missing.py",
        ))

    def test_scope_and_refresh(self):
        edited = self.notes / "Edit.md"
        removed = self.notes / "Remove.md"
        moved = self.notes / "Move.md"
        renamed = self.notes / "Renamed.md"
        edited.write_text("# Nguồn\nTokenFixtureOld [[Move]]\npassword: ClueSecretFixture\n", encoding="utf-8")
        removed.write_text("MarkerRemoveFixture", encoding="utf-8")
        moved.write_text("MarkerMovedFixture", encoding="utf-8")
        (self.root / "DJ_Personal.md").write_text("MarkerPersonalFixture", encoding="utf-8")
        (self.notes / "Picture.canvas").write_text(json.dumps({
            "nodes": [{"id": "fixture", "type": "text", "x": 0, "y": 0,
                       "width": 200, "height": 100,
                       "text": "VisibleCanvasFixture\npassword: SecretCanvasFixture"}],
            "edges": [],
        }), encoding="utf-8")

        self.assertEqual(kb.rebuild()["errors"], 0)
        for term in ("TokenFixtureOld", "nguon", "VisibleCanvasFixture"):
            self.assertGreater(kb.search(term)["count"], 0, term)
        for term in ("MarkerPersonalFixture", "ClueSecretFixture", "SecretCanvasFixture"):
            self.assertEqual(kb.search(term)["count"], 0, term)
        self.assertIn("error", kb.open_ref("../Outside.md"))
        self.assertNotIn("SecretCanvasFixture",
                         kb.open_ref("03_Projects/Picture.canvas node:fixture")["node"]["text"])

        initial_stat = edited.stat()
        edited.write_text(edited.read_text(encoding="utf-8").replace("TokenFixtureOld", "TokenFixtureNew"),
                          encoding="utf-8")
        os.utime(edited, ns=(initial_stat.st_atime_ns, initial_stat.st_mtime_ns))
        removed.unlink()
        moved.rename(renamed)
        (self.notes / "Added.md").write_text("MarkerAddedFixture", encoding="utf-8")

        preview = kb.refresh(dry_run=True)
        self.assertEqual((preview["new"], preview["edited"], preview["deleted"], len(preview["moved"])),
                         (2, 1, 2, 1))
        self.assertGreater(kb.search("TokenFixtureOld")["count"], 0)
        self.assertEqual(kb.refresh()["action"], "incremental")
        for term in ("TokenFixtureNew", "MarkerMovedFixture", "MarkerAddedFixture"):
            self.assertGreater(kb.search(term)["count"], 0, term)
        for term in ("TokenFixtureOld", "MarkerRemoveFixture"):
            self.assertEqual(kb.search(term)["count"], 0, term)
        self.assertEqual(kb.status()["state"], "FRESH")


if __name__ == "__main__":
    unittest.main()
