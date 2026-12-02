"""Shared plumbing: vault paths, byte-faithful I/O, hashing, locks, run log, output modes."""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import socket
import sys
import time
import uuid
from pathlib import Path
from typing import Any

from . import VERSION

# The engine always operates on the vault that contains this scripts/ folder.
# Fixtures copy scripts/ into a temp vault, so tests never touch the live vault.
ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
RUNTIME = ROOT / ".ppe"  # machine-local runtime data (git-ignored): cache, index, logs, locks, transactions
PROJECTS = ROOT / "03_Projects"
REGISTRY = PROJECTS / "_Registry"
CANVAS_DIR = PROJECTS / "_Canvas"
SNAPSHOT_JSON = REGISTRY / "Portfolio_Snapshots" / "PPJ_PORTFOLIO_SNAPSHOT_20260918.json"
SNAPSHOT_MD = REGISTRY / "PPJ_PORTFOLIO_CURRENT_SNAPSHOT.md"
CONFIG_DIR = Path(__file__).resolve().parent / "config"
TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


class PPEError(Exception):
    """An expected, reportable engine failure (bad input, conflict, unsafe state)."""


def now_iso() -> str:
    return _dt.datetime.now().replace(microsecond=0).isoformat()


def today() -> str:
    return _dt.date.today().isoformat()


def new_run_id(op: str) -> str:
    return f"{_dt.datetime.now().strftime('%Y%m%d_%H%M%S')}_{op}_{uuid.uuid4().hex[:6]}"


# ---------------------------------------------------------------- hashing
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str | None:
    try:
        return sha256_bytes(path.read_bytes())
    except FileNotFoundError:
        return None


def sha256_json(value: Any) -> str:
    return sha256_bytes(json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8"))


# ---------------------------------------------------------------- text I/O
class TextFile:
    """A text file read so that it can be written back byte-identically.

    Keeps the BOM and the dominant line ending. ``text`` always uses LF; ``encode``
    converts back. Mixed-EOL files are flagged so callers can choose byte-level edits.
    """

    def __init__(self, path: Path, raw: bytes | None):
        self.path = path
        self.exists = raw is not None
        raw = raw or b""
        self.bom = raw.startswith(b"\xef\xbb\xbf")
        body = raw[3:] if self.bom else raw
        crlf = body.count(b"\r\n")
        lf = body.count(b"\n") - crlf
        self.eol = "\r\n" if crlf > lf else "\n"
        self.mixed = crlf > 0 and lf > 0
        self.original = raw
        self.text = body.decode("utf-8").replace("\r\n", "\n")

    @classmethod
    def read(cls, path: Path) -> "TextFile":
        try:
            return cls(path, path.read_bytes())
        except FileNotFoundError:
            return cls(path, None)

    def encode(self, text: str | None = None) -> bytes:
        text = self.text if text is None else text
        data = text.replace("\n", self.eol).encode("utf-8") if self.eol == "\r\n" else text.encode("utf-8")
        return (b"\xef\xbb\xbf" if self.bom else b"") + data


def write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + f".ppe-tmp-{os.getpid()}")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path)


# ---------------------------------------------------------------- markdown helpers
def md_cell(value: Any) -> str:
    """Escape a value for a Markdown table cell (pipes inside wikilinks become \\|)."""
    s = "" if value is None else str(value)
    s = s.replace("\r", " ").replace("\n", " ").strip()
    out, i, depth = [], 0, 0
    while i < len(s):
        if s.startswith("[[", i):
            depth += 1; out.append("[["); i += 2; continue
        if s.startswith("]]", i) and depth:
            depth -= 1; out.append("]]"); i += 2; continue
        ch = s[i]
        if ch == "|" and (i == 0 or s[i - 1] != "\\"):
            out.append("\\|")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def split_table_row(line: str) -> list[str]:
    """Split a Markdown table row, honouring escaped pipes and pipes inside wikilinks."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, i, depth = [], [], 0, 0
    while i < len(s):
        if s.startswith("[[", i):
            depth += 1; cur.append("[["); i += 2; continue
        if s.startswith("]]", i) and depth:
            depth -= 1; cur.append("]]"); i += 2; continue
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("|"); i += 2; continue
        if ch == "|" and depth == 0:
            cells.append("".join(cur).strip()); cur = []; i += 1; continue
        cur.append(ch); i += 1
    cells.append("".join(cur).strip())
    return cells


def frontmatter(text: str) -> tuple[dict | None, str]:
    import yaml
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    data = yaml.safe_load(text[4:end]) or {}
    return (data if isinstance(data, dict) else None), text[end + 4:].lstrip("\n")


# ---------------------------------------------------------------- locks
class Lock:
    """Cross-process lock file with stale detection (dead pid on this host, or age)."""

    STALE_SECONDS = 1800

    def __init__(self, name: str):
        self.path = RUNTIME / "locks" / f"{name}.lock"
        self.held = False

    def _stale(self) -> bool:
        try:
            info = json.loads(self.path.read_text(encoding="utf-8"))
        except Exception:
            return True
        if time.time() - info.get("t", 0) > self.STALE_SECONDS:
            return True
        if info.get("host") == socket.gethostname():
            return not _pid_alive(int(info.get("pid", 0)))
        return False

    def acquire(self) -> "Lock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        for _ in range(2):
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    json.dump({"pid": os.getpid(), "host": socket.gethostname(), "t": time.time()}, fh)
                self.held = True
                return self
            except FileExistsError:
                if self._stale():
                    self.path.unlink(missing_ok=True)
                    continue
                raise PPEError(f"lock busy: {rel(self.path)} (another PPE operation is running)")
        raise PPEError(f"cannot acquire lock {rel(self.path)}")

    def release(self) -> None:
        if self.held:
            self.path.unlink(missing_ok=True)
            self.held = False

    def __enter__(self):
        return self.acquire()

    def __exit__(self, *exc):
        self.release()


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    if os.name == "nt":
        import ctypes
        handle = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid)
        if handle:
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        return False
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


# ---------------------------------------------------------------- run log / output
class Run:
    """Collects telemetry for one engine invocation and appends it to .ppe/logs/runs.jsonl."""

    def __init__(self, op: str, project: str | None = None):
        self.id = new_run_id(op)
        self.op = op
        self.project = project
        self.t0 = time.perf_counter()
        self.m: dict[str, Any] = {"files_read": 0, "source_bytes_read": 0, "files_written": 0,
                                  "files_unchanged": 0, "cache_hits": 0, "cache_misses": 0,
                                  "warnings": [], "errors": []}

    def count(self, key: str, n: int = 1) -> None:
        self.m[key] = self.m.get(key, 0) + n

    def finish(self, result: str, **extra: Any) -> dict:
        rec = {"run_id": self.id, "engine_version": VERSION, "operation": self.op, "project_id": self.project,
               "result": result, "duration_s": round(time.perf_counter() - self.t0, 3), "llm_calls": 0,
               "at": now_iso(), **self.m, **extra}
        log = RUNTIME / "logs" / "runs.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return rec


def write_detail(name: str, data: Any) -> Path:
    p = RUNTIME / "logs" / f"{_dt.datetime.now().strftime('%Y%m%d_%H%M%S')}_{name}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return p


def emit(data: dict, mode: str = "quiet", title: str = "PPE") -> None:
    """Print a result. quiet = compact key lines; json = machine output; verbose = everything."""
    if mode == "json":
        print(json.dumps(data, ensure_ascii=False, indent=1, default=str))
        return
    print(title)
    for k, v in data.items():
        if mode == "quiet" and isinstance(v, (list, dict)):
            n = len(v)
            if n == 0:
                print(f"{k}: 0")
            elif isinstance(v, dict) and n <= 16 and all(isinstance(x, (str, int, float)) and len(str(x)) < 160 for x in v.values()):
                print(f"{k}:")
                for kk, vv in v.items():
                    print(f"  {kk}: {vv}")
            elif isinstance(v, list) and n <= 6 and all(isinstance(x, str) and len(x) < 140 for x in v):
                print(f"{k}: " + "; ".join(v))
            else:
                print(f"{k}: {n} item(s)")
        else:
            print(f"{k}: {v}")
