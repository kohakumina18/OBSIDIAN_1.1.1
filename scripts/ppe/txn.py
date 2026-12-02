"""Recoverable multi-file transactions.

Multi-file writes are not atomic on a filesystem. A Transaction makes them recoverable:
PLAN (record original hashes) -> STAGE (bytes in memory) -> VALIDATE (caller) ->
ACQUIRE_LOCK -> RECHECK_REVISIONS -> APPLY (backup + atomic per-file write) -> VERIFY -> COMMIT.

Every file the transaction touches (directly or through an existing vault script run as a
step) is tracked with two facts: did it exist before the transaction (pre-transaction backup
kept), and which bytes did the transaction leave in it (`final` hash). Rollback restores or
removes a file ONLY if it still holds the transaction's final bytes, so edits made later by
Obsidian, git pull or another agent are never overwritten - they are reported as skipped.
Journal: .ppe/transactions/<run_id>/journal.json
"""
from __future__ import annotations

import contextlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable

from .core import RUNTIME, ROOT, Lock, PPEError, now_iso, rel, sha256_bytes, sha256_file, write_atomic


class Transaction:
    def __init__(self, run_id: str, operation: str, project: str | None):
        self.run_id = run_id
        self.operation = operation
        self.project = project
        self.dir = RUNTIME / "transactions" / run_id
        self.writes: dict[Path, bytes] = {}
        self.base: dict[Path, str | None] = {}   # hash when first seen (None = absent)
        self.pre: dict[Path, bool] = {}          # existed before the transaction
        self.final: dict[Path, str | None] = {}  # hash the transaction left in the file
        self.external: list[dict] = []
        self.created_by_external: list[Path] = []
        self.state = "PREPARE"
        self.applied: list[Path] = []
        self.log: list[str] = []

    # ------------------------------------------------------------ planning
    def _first_seen(self, p: Path) -> None:
        if p not in self.pre:
            self.pre[p] = p.exists()
            self._backup(p)

    def baseline(self, path: Path) -> None:
        if path not in self.base:
            self.base[path] = sha256_file(path)

    def stage(self, path: Path, data: bytes) -> bool:
        """Stage a write. Returns False (no-op) when the file already holds these bytes."""
        self.baseline(path)
        if path.exists() and path.read_bytes() == data:
            self.writes.pop(path, None)
            return False
        self.writes[path] = data
        return True

    def changed_paths(self) -> list[str]:
        return sorted(rel(p) for p in self.writes)

    def _backup(self, p: Path) -> None:
        dst = self.dir / "backup" / rel(p)
        if p.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)

    # ------------------------------------------------------------ journal
    def _journal(self, **extra) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        data = {
            "run_id": self.run_id, "operation": self.operation, "project_id": self.project, "state": self.state,
            "updated_at": now_iso(),
            "files": [{"path": rel(p), "existed_before": self.pre.get(p, self.base.get(p) is not None),
                       "original_hash": self.base.get(p), "final_hash": self.final.get(p),
                       "intended_hash": sha256_bytes(self.writes[p]) if p in self.writes else None}
                      for p in sorted(set(self.final) | set(self.writes), key=str)],
            "external_steps": [{k: v for k, v in s.items() if k != "touched_hashes"} for s in self.external],
            "created_by_external": [rel(p) for p in self.created_by_external],
            "log": self.log, **extra,
        }
        (self.dir / "journal.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    # ------------------------------------------------------------ steps
    def run_external(self, label: str, argv: list[str], touches: list[Path], creates_under: list[Path]) -> str:
        """Run an existing vault script as one step. Files under ``creates_under`` that appear
        are recorded as created; ``touches`` are backed up before the step."""
        def snapshot() -> dict[Path, str | None]:
            out = {}
            for d in creates_under:
                if d.is_file():
                    out[d] = sha256_file(d)
                elif d.is_dir():
                    for f in d.rglob("*"):
                        if f.is_file():
                            out[f] = sha256_file(f)
            return out
        for p in touches:
            self._first_seen(p)
        before = snapshot()
        for p in before:
            self._first_seen(p)
        proc = subprocess.run([sys.executable, *argv], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        after = snapshot()
        new = sorted(set(after) - set(before))
        for p in new:
            self.pre.setdefault(p, False)
        self.created_by_external.extend(new)
        for p in [*touches, *after]:
            if p in self.pre:
                self.final[p] = sha256_file(p)
        self.external.append({"label": label, "argv": argv, "returncode": proc.returncode, "created": len(new)})
        self.dir.mkdir(parents=True, exist_ok=True)
        log = self.dir / f"{label}.log"
        log.write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr, encoding="utf-8")
        self._journal()
        if proc.returncode != 0:
            raise PPEError(f"step '{label}' failed (exit {proc.returncode}); log: {rel(log)}")
        return proc.stdout

    # ------------------------------------------------------------ apply
    def recheck(self) -> list[str]:
        return [rel(p) for p, h in self.base.items() if p in self.writes and sha256_file(p) != h]

    def apply(self, verify: Callable[[], list[str]] | None = None, lock_name: str | None = "registry") -> dict:
        """Apply staged writes under a lock (None = caller already holds it). Rolls back on conflict/verify failure."""
        with (Lock(lock_name) if lock_name else contextlib.nullcontext()):
            self.state = "RECHECK_REVISIONS"
            conflicts = self.recheck()
            if conflicts:
                self.state = "ABORTED_CONFLICT"
                self._journal(conflicts=conflicts)
                raise PPEError("files changed since planning (re-run dry-run): " + ", ".join(conflicts[:5]))
            self.state = "APPLY"
            self._journal()
            try:
                for p, data in self.writes.items():
                    self._first_seen(p)
                    write_atomic(p, data)
                    self.final[p] = sha256_bytes(data)
                    self.applied.append(p)
                self.state = "VERIFY"
                problems = [f"hash mismatch after write: {rel(p)}" for p, d in self.writes.items()
                            if sha256_file(p) != sha256_bytes(d)]
                if verify:
                    problems += verify()
                if problems:
                    raise PPEError("post-apply verification failed: " + "; ".join(problems[:5]))
            except Exception as exc:
                self.state = "FAILED"
                self.log.append(str(exc))
                self._journal(rollback=self.rollback())
                raise
            self.state = "COMMITTED"
            self._journal()
            return {"state": self.state, "written": len(self.applied), "journal": rel(self.dir / "journal.json")}

    # ------------------------------------------------------------ rollback
    def rollback(self) -> dict:
        out = _restore(self.dir, [(p, self.pre.get(p, True), self.final[p]) for p in self.final])
        self.state = "ROLLED_BACK"
        return out


def _restore(txdir: Path, entries: list[tuple[Path, bool, str | None]]) -> dict:
    restored, removed, skipped = [], [], []
    for p, existed, final in entries:
        cur = sha256_file(p)
        if cur != final:
            if cur is not None or final is not None:
                skipped.append(rel(p) + " (changed after the transaction wrote it)")
            continue
        if existed:
            b = txdir / "backup" / rel(p)
            if b.exists():
                write_atomic(p, b.read_bytes()); restored.append(rel(p))
            else:
                skipped.append(rel(p) + " (no backup)")
        else:
            p.unlink(missing_ok=True); removed.append(rel(p))
    for r in removed:
        d = (ROOT / r).parent
        while d != ROOT and d.exists() and not any(d.iterdir()):
            d.rmdir(); d = d.parent
    return {"restored": sorted(restored), "removed": sorted(removed), "skipped": skipped}


def load_journal(run_id: str) -> dict:
    p = RUNTIME / "transactions" / run_id / "journal.json"
    if not p.exists():
        raise PPEError(f"no journal for {run_id}")
    return json.loads(p.read_text(encoding="utf-8"))


def list_transactions(limit: int = 10) -> list[dict]:
    root = RUNTIME / "transactions"
    if not root.exists():
        return []
    out = []
    for d in sorted(root.iterdir(), reverse=True)[:limit]:
        j = d / "journal.json"
        if j.exists():
            data = json.loads(j.read_text(encoding="utf-8"))
            out.append({"run_id": data["run_id"], "operation": data["operation"], "project": data["project_id"],
                        "state": data["state"], "files": len(data["files"]),
                        "created_by_external": len(data.get("created_by_external", []))})
    return out


def rollback_committed(run_id: str) -> dict:
    """Roll back a COMMITTED transaction from its journal (only files still holding its bytes)."""
    j = load_journal(run_id)
    if j["state"] == "ROLLED_BACK":
        raise PPEError(f"{run_id} is already rolled back")
    txdir = RUNTIME / "transactions" / run_id
    entries = [(ROOT / f["path"], f["existed_before"], f["final_hash"]) for f in j["files"] if "final_hash" in f]
    out = _restore(txdir, entries)
    j["state"] = "ROLLED_BACK"
    j["rollback"] = {**out, "at": now_iso()}
    (txdir / "journal.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    return out
