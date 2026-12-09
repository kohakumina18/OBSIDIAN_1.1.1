"""PPKB core: build / refresh / search / trace / open over the PPJ Obsidian vault.

Design rules
- The vault is the source of record. Everything here is derived and lives in .ppe/kb/ppj_kb.sqlite (git-ignored).
- Every row keeps a vault-relative path plus a locator (heading path, canvas node id, canvas edge id, table row)
  so an agent can reopen the exact evidence with `open`.
- A lineage hop records what the source says and how strongly: rel_type (DATA / INTEGRATION / PLANNED / KNOWLEDGE /
  AFFINITY / MAPPING / TEXT_FLOW / CANVAS_EDGE / CONCEPTUAL) and evidence_state (see STATES). Nothing is promoted:
  a planned or affinity line never becomes a confirmed flow, and the index never invents a hop.
- Text is folded (lowercase, accents removed, đ->d) for search so Vietnamese terms match with or without diacritics.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import time
import unicodedata
from contextlib import closing
from datetime import date, datetime
from pathlib import Path
from tempfile import NamedTemporaryFile
from .reviewed import load_rows

from .scope import EXCLUDED as EXCLUDED_ROOT_NAME, approved_path, sanitized_source, source_role, sources

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / ".ppe" / "kb" / "ppj_kb.sqlite"
SNAPSHOT_JSON = ROOT / "03_Projects" / "_Registry" / "Portfolio_Snapshots" / "PPJ_PORTFOLIO_SNAPSHOT_20260918.json"
ECO_BUILDER = ROOT / "scripts" / "build_ppj_ecosystem_canvas.py"
SCHEMA_VERSION = "4"
STALE_DAYS = 120  # a note whose last_verified is older than this is reported as a stale source

# Not indexed: runtime, VCS, trash, raw attachments, backups and exported copies (they duplicate live notes).
EXCLUDE_DIRS = {".git", ".obsidian", ".ppe", ".trash", ".smart-env", ".venv", "__pycache__", "node_modules",
                "99_Attachments", "Portfolio_Snapshots", "_doi"}
EXCLUDE_DIR_PATTERNS = re.compile(r"(backup|_bak$|^exports_|\.bak$)", re.I)
INDEXED_EXT = {".md", ".canvas"}

# Canvases whose edges are a conceptual pattern, not a documented data flow.
CONCEPTUAL_CANVASES = {"03_Projects/_Canvas/PPJ_Data_Flow.canvas", "03_Projects/Canvas/PPJ_Data_Flow.canvas"}
# Canvases generated from a typed connection matrix (label = "TYPE | qualifier | status").
TYPED_CANVASES = {"03_Projects/_Canvas/PPJ_Digital_Application_AI_Automation_Ecosystem.canvas"}
TYPED_EVIDENCE = ["08_Meeting_Notes/PPJ-PROJECTS-REPORT/BOD_REVIEW_20260924_Madame_Phuong.md",
                  "03_Projects/_Canvas/CONNECTION_CHANGELOG.md"]

REL_TYPES = ("INTEGRATION", "PLANNED", "DATA", "KNOWLEDGE", "AFFINITY")
TYPE_STATE = {"INTEGRATION": "reported_live", "PLANNED": "planned", "DATA": "data_dependency",
              "KNOWLEDGE": "knowledge_reference", "AFFINITY": "affinity_only"}
# Evidence states, strongest first. None of them means "verified live by this tool".
STATES = ["reported_live", "approved_design", "decision_record", "documented_spec", "data_dependency",
          "reported_reconciled", "planned", "proposed", "meeting_discussion", "knowledge_reference", "historical",
          "inferred", "needs_confirmation", "affinity_only", "conceptual", "diagram_line", "unclassified"]
LAYERS = ["process", "ui", "storage", "integration", "dwh", "consumption"]

SCHEMA = """
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE files(path TEXT PRIMARY KEY, kind TEXT, mtime REAL, size INT, sha1 TEXT, title TEXT, project TEXT,
  doc_class TEXT, fm TEXT, last_verified TEXT);
CREATE TABLE chunks(id INTEGER PRIMARY KEY, path TEXT, kind TEXT, locator TEXT, line INT, heading TEXT, text TEXT,
  project TEXT);
CREATE VIRTUAL TABLE chunks_fts USING fts5(norm, heading, path UNINDEXED, content='', tokenize='unicode61');
CREATE TABLE links(src_path TEXT, src_locator TEXT, raw TEXT, target TEXT, subpath TEXT, status TEXT, kind TEXT);
CREATE TABLE hops(id INTEGER PRIMARY KEY, path TEXT, locator TEXT, line INT, rel_type TEXT, state TEXT,
  qualifier TEXT, src TEXT, tgt TEXT, src_norm TEXT, tgt_norm TEXT, src_layer TEXT, tgt_layer TEXT, src_ref TEXT,
  tgt_ref TEXT, transform TEXT, gaps TEXT, direction TEXT, project TEXT, quote TEXT, corroboration TEXT,
  template INT DEFAULT 0);
CREATE TABLE idents(ident TEXT, path TEXT, locator TEXT);
CREATE INDEX ix_chunks_path ON chunks(path);
CREATE INDEX ix_links_src ON links(src_path);
CREATE INDEX ix_links_tgt ON links(target);
CREATE INDEX ix_hops_path ON hops(path);
CREATE INDEX ix_hops_src ON hops(src_norm);
CREATE INDEX ix_hops_tgt ON hops(tgt_norm);
CREATE INDEX ix_idents ON idents(ident);
CREATE INDEX ix_idents_path ON idents(path);
"""

# ------------------------------------------------------------------ text helpers

def fold(s: str) -> str:
    s = (s or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.lower()


def norm_name(s: str) -> str:
    s = re.sub(r"\s\([^)]{3,}\)", " ", s or "")  # drop glosses: "`sg_raw` (bản sao nguyên trạng)" -> sg_raw
    s = fold(re.sub(r"[`*\[\]#>]|\{.*?\}", " ", s))
    s = re.sub(r"\s+", " ", re.sub(r"[^\w./:-]+", " ", s)).strip(" .:-")
    return s


# Small bilingual expansion so English queries reach Vietnamese notes and back.
SYNONYMS = [("field", "truong"), ("screen", "man hinh"), ("table", "bang"), ("column", "cot"),
            ("report", "bao cao"), ("invoice", "hoa don"), ("inventory", "ton kho"), ("stock", "ton"),
            ("purchase order", "don mua hang"), ("receipt", "phieu nhap"), ("warehouse", "kho"),
            ("supplier", "nha cung cap"), ("customer", "khach hang"), ("cost", "chi phi"), ("price", "gia"),
            ("quantity", "so luong"), ("value", "gia tri"), ("source", "nguon"), ("rule", "quy tac"),
            ("formula", "cong thuc"), ("approval", "phe duyet"), ("payment", "thanh toan"), ("order", "don hang")]

IDENT_RE = re.compile(r"`([A-Za-z_][\w.\[\]\-]{2,80})`|\b((?:\[?[A-Za-z][\w-]*\]?\.){1,3}[A-Za-z_]\w{2,})\b|"
                      r"\b([a-z]{2,}_[a-z0-9_]{2,}|[A-Z][a-z]+(?:[A-Z][a-z0-9]+){1,}[A-Za-z0-9]*|"
                      r"(?:tbl|vw|sp|xsp|xt|dim|fact|fct)[A-Z_]\w{2,})\b")
COMMON_DOTTED = re.compile(r"^(e\.g|i\.e|v\d|\d|www\.|http|[a-z]{1,3}\.[a-z]{1,3}$)", re.I)


def idents_in(text: str) -> set[str]:
    out = set()
    for m in IDENT_RE.finditer(text or ""):
        tok = next(g for g in m.groups() if g)
        tok = tok.strip(".-")
        if len(tok) < 5 or COMMON_DOTTED.match(tok) or tok.lower().endswith((".md", ".canvas", ".png", ".jpg", ".pdf")):
            continue
        out.add(tok.lower())
    return out


def classify_layer(name: str, context: str = "") -> str:
    n = fold(name)
    c = fold(context)
    if re.search(r"\b(dwh|data ?warehouse|databricks|lakehouse|bronze|silver|gold|datamart|data ?mart|sg_raw|sg_core|"
                 r"sg_metric|clickhouse|curated|delta lake)\b", n):
        return "dwh"
    if re.search(r"\b(dbo|dw)\.|\b(table|view|column|cot|bang|database|sql server|schema|directus|collection|"
                 r"sharepoint list|stored proc|sp_\w+|tbl\w+|xt\w+|xsp\w+|vw_\w+)\b", n):
        return "storage"
    if re.search(r"\b(api|etl|export|import|n8n|pipeline|job|connector|sync|ocr|parser|upload|download|rpa|"
                 r"power automate|webhook|email parser|cdc)\b", n):
        return "integration"
    if re.search(r"\b(power ?bi|dashboard|report|bao cao|chatbot|agent|portal|app|application|bot|kpi|scorecard|"
                 r"bsc|metric|chi so|excel output|alert|canh bao)\b", n):
        return "consumption"
    if re.search(r"\b(screen|man hinh|form|module|wfx|erp|field|truong|gtas|mmsx|mmx|hris|e-office|eoffice|vnpt|"
                 r"fastreact|gerber|pick list|dropdown|tab)\b", n):
        return "ui"
    if c and c != n:
        lay = classify_layer(context)
        if lay != "process":
            return lay
    return "process"


STATE_PATTERNS = [
    ("needs_confirmation", r"\b(tbd|needs confirmation|not_confirmed|not confirmed|chua xac minh|chua co|chua ro|"
                           r"unknown|to be confirmed|can xac nhan|open question)\b"),
    ("planned", r"\b(planned|in development|to-be|to be|future|roadmap|du kien|se |ke hoach|blocked)\b"),
    ("proposed", r"\b(proposed|proposal|de xuat|option|draft|candidate|prop_)\b"),
    ("historical", r"\b(historical|legacy|deprecated|retired|cu\b)"),
    ("reported_reconciled", r"\b(reconciled|link_confirmed|verified|validated|da xac minh|da doi chieu)\b"),
    ("reported_live", r"\b(live|in production|production|dang chay|go-live|implemented|deployed)\b"),
]


def state_from_text(text: str, default: str) -> str:
    t = fold(text)
    for st, pat in STATE_PATTERNS:
        if re.search(pat, t):
            return st
    return default


def doc_class(path: str, fm: dict) -> str:
    p = path.lower()
    t = str(fm.get("type", "")).lower()
    if "07_decision_log" in p or "decision" in t:
        return "decision_record"
    if "08_meeting_notes" in p or t == "meeting":
        return "meeting_discussion"
    if any(k in p for k in ("data_spec", "/04_data/", "erd", "mapping", "data_dictionary")) or t in ("data_spec", "erd"):
        return "documented_spec"
    if "enterprise_architecture" in p:
        return "architecture_doc"
    if "/tasks/" in p or t == "task":
        return "task"
    if "_registry/" in p:
        return "registry"
    if "01_daily_notes" in p:
        return "working_note"
    name = p.rsplit("/", 1)[-1]
    if "draft" in name:
        return "draft_spec"
    if re.search(r"(^api|spec|handover|catalogue|catalog|dictionary|rule|mapping|status|brd|erd)", name):
        return "documented_spec"
    return "note"


DEFAULT_STATE = {"decision_record": "decision_record", "meeting_discussion": "meeting_discussion",
                 "documented_spec": "documented_spec", "architecture_doc": "documented_spec", "task": "proposed",
                 "registry": "documented_spec", "working_note": "inferred", "note": "inferred",
                 "draft_spec": "proposed"}

# ------------------------------------------------------------------ vault walk


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


ROOT_LINK_RE = re.compile(r'\[\[([^\]|#^/\\]+?)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]|"file"\s*:\s*"([^"/\\]+\.(?:md|canvas))"')


def walk_vault():
    """Approved sources (scope.py), plus root-level notes that an approved note or canvas links to.
    Root notes such as API.md or WS6_*.md are PPJ evidence opened from project canvases even when their file name
    does not carry a PPJ prefix; a root note nobody in scope links to stays out."""
    approved = list(sources(ROOT))
    yield from approved
    seen = {p.name.casefold() for p in approved if p.parent == ROOT}
    wanted: set[str] = set()
    for p in approved:
        try:
            txt = p.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            continue
        for m in ROOT_LINK_RE.finditer(txt):
            name = (m.group(1) or m.group(2) or "").strip()
            if name:
                wanted.add(name.casefold() if name.lower().endswith((".md", ".canvas")) else name.casefold() + ".md")
    for p in sorted(ROOT.iterdir()):
        if (p.is_file() and not p.is_symlink() and p.suffix.casefold() in {".md", ".canvas"}
                and p.name.casefold() in wanted and p.name.casefold() not in seen
                and not EXCLUDED_ROOT_NAME.search(p.name)):
            yield p


def all_names() -> dict[str, list[str]]:
    """basename (no ext, folded) and basename-with-ext -> paths, for Obsidian link resolution over indexed files only
    (so the index never stores the path of an out-of-scope file). Every other vault file name is kept, path-less,
    in OUT_OF_SCOPE_NAMES so a link to it reads 'outside_scope' instead of 'broken'."""
    names: dict[str, list[str]] = {}
    for path in walk_vault():
        for key in {path.stem.casefold(), path.name.casefold()}:
            names.setdefault(key, []).append(rel(path))
    OUT_OF_SCOPE_NAMES.clear()
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in {".git", ".ppe", ".trash", ".smart-env", ".venv", "node_modules"}]
        for f in filenames:
            OUT_OF_SCOPE_NAMES.update({f.casefold(), (f[:-3] if f.lower().endswith(".md") else f).casefold()})
    return names


OUT_OF_SCOPE_NAMES: set[str] = set()


def load_projects() -> tuple[dict, dict]:
    """workspace folder / root file / code -> canonical code (from the portfolio snapshot, same source as PPE)."""
    ws, codes = {}, {}
    try:
        snap = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))
    except Exception:
        return ws, codes
    for p in snap.get("projects", []):
        code = p["code"]
        codes[code.lower()] = code
        for a in p.get("legacy", []) or []:
            codes[a.lower()] = code
        if p.get("workspace"):
            ws[p["workspace"].lower()] = code
        if p.get("root_file"):
            ws[Path(p["root_file"]).stem.lower()] = code
    return ws, codes


def project_of(path: str, ws: dict) -> str | None:
    parts = path.split("/")
    if len(parts) >= 2 and parts[0] == "03_Projects":
        key = parts[1][:-3].lower() if parts[1].lower().endswith(".md") else parts[1].lower()
        if key in ws:
            return ws[key]
    m = re.search(r"Project_Memory/(.+?)\.memory\.md$", path)
    if m and m.group(1).lower() in ws:
        return ws[m.group(1).lower()]
    return None


# ------------------------------------------------------------------ parsers

FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK_RE = re.compile(r"(!?)\[\[([^\]|#^]*)(#\^?[^\]|]*)?(?:\|[^\]]*)?\]\]")
MDLINK_RE = re.compile(r"\[[^\]]*\]\(((?!https?:|mailto:)[^)\s]+\.(?:md|canvas))(#[^)]*)?\)")
BLOCK_RE = re.compile(r"\s\^([A-Za-z0-9-]{2,})\s*$")
ARROW_SPLIT = re.compile(r"\s*(?:->|→|⟶|=>|-->)\s*")


def parse_fm(text: str) -> tuple[dict, int]:
    m = FM_RE.match(text)
    if not m:
        return {}, 0
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"\'')
    return fm, m.group(0).count("\n")


def split_cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def clean_cell(c: str) -> str:
    c = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", c)
    return re.sub(r"\s+", " ", c.replace("**", "").replace("<br>", " ")).strip()


TBD_RE = re.compile(r"^(tbd|n/?a|needs confirmation|-|–|unknown|\?|chua co|link to source evidence|"
                    r"tbd \(.*\)|needs confirmation.*)$", re.I)


def is_tbd(c: str) -> bool:
    return not c or bool(TBD_RE.match(fold(c).strip()))


H_SRC = re.compile(r"\b(source|nguon|cot dwh|dwh col\w*|from|origin|wfx (field|column|screen)|src)\b")
H_TGT = re.compile(r"\b(target|dich|truong api|api field|output|destination|to|cell|form cell|maps? to|ad form)\b")
H_XF = re.compile(r"\b(transform\w*|rule|logic|formula|cong thuc|y nghia|meaning|handling|role|calculation|"
                  r"derivation|business definition)\b")
H_ST = re.compile(r"\b(confidence|status|trang thai|evidence|verification|xac minh)\b")
H_KEY = re.compile(r"\b(join|key|khoa)\b")


HEADER_LAYERS = [  # (rank upstream->downstream, layer, pattern) used when a table names layers, not source/target
    (0, "ui", r"\b(wfx|screen|man hinh|form|erp|field label|cms|ui)\b"),
    (1, "storage", r"\b(table|bang|column|cot|database|sql|collection)\b"),
    (2, "dwh", r"\b(dwh|warehouse|databricks|datamart|clickhouse|sg_metric)\b"),
    (3, "integration", r"\b(api|endpoint|json|export|get|post|payload|request|response)\b"),
    (4, "consumption", r"\b(dashboard|bieu do|con so|chart|report|bao cao|kpi|chi tieu|visual|measure|metric|"
                       r"su dung|usage|used for|dung de|output)\b"),
]


def header_layer(h: str):
    # check most specific first: dwh/api before generic table/column words
    for rank, layer, pat in sorted(HEADER_LAYERS, key=lambda x: {"dwh": 0, "integration": 1, "consumption": 2,
                                                                 "ui": 3, "storage": 4}[x[1]]):
        if re.search(pat, h):
            return rank, layer
    return None


def table_hops(header: list[str], row: list[str], ctx_ident: str | None) -> dict | None:
    hf = [fold(h) for h in header]
    src_i = [i for i, h in enumerate(hf) if H_SRC.search(h)]
    tgt_i = [i for i, h in enumerate(hf) if H_TGT.search(h) and i not in src_i]
    if src_i and not tgt_i:  # "Field UI | ... | Nguồn": the layer-named column is the target
        cand = [i for i, h in enumerate(hf) if i not in src_i and header_layer(h)]
        tgt_i = cand[:1]
    if not src_i or not tgt_i:
        # fallback: columns that each name a different layer -> upstream column is the source
        lay = [(header_layer(h), i) for i, h in enumerate(hf)]
        lay = [(x[0], x[1], i) for x, i in lay if x]
        if len({l for _, l, _ in lay}) < 2:
            return None
        lay.sort()
        src_i, tgt_i = [lay[0][2]], [lay[-1][2]]
    cells = [clean_cell(c) for c in row] + [""] * max(0, len(header) - len(row))
    src_parts = [cells[i] for i in src_i if i < len(cells) and not is_tbd(cells[i])]
    tgt_parts = [cells[i] for i in tgt_i if i < len(cells) and not is_tbd(cells[i])]
    gaps = [header[i] for i in src_i + tgt_i if i < len(cells) and is_tbd(cells[i])]
    if not src_parts and not tgt_parts:
        return None
    src = " / ".join(src_parts) or "(undocumented source)"
    tgt_label = header[tgt_i[0]]
    tgt = " / ".join(tgt_parts) or "(undocumented target)"
    # qualify with the section's table / API name: an API-call name goes on the API side, a table on the other
    if ctx_ident:
        api_like = re.match(r"(?i)(get|save|post|put|create|update|delete)[A-Z_]", ctx_ident)
        tl, sl = header_layer(hf[tgt_i[0]]), header_layer(hf[src_i[0]])
        on_tgt = bool(api_like) and (tl and tl[1] == "integration") and not (sl and sl[1] == "integration")
        if on_tgt and tgt_parts and ctx_ident.lower() not in fold(tgt):
            tgt = f"{ctx_ident}.{tgt}"
        elif not on_tgt and src_parts and ctx_ident.lower() not in fold(src):
            src = f"{ctx_ident}.{src}"
    tgt = f"{tgt_label}: {tgt}"
    xf = "; ".join(f"{header[i]}: {cells[i]}" for i, h in enumerate(hf)
                   if (H_XF.search(h) or H_KEY.search(h)) and i < len(cells) and cells[i] and i not in src_i + tgt_i)
    st = " ".join(cells[i] for i, h in enumerate(hf) if H_ST.search(h) and i < len(cells))
    sl, tl = header_layer(hf[src_i[0]]), header_layer(hf[tgt_i[0]])
    return {"src": src, "tgt": tgt, "transform": xf, "gaps": gaps, "status_text": st,
            "src_layer": sl[1] if sl else None, "tgt_layer": tl[1] if tl else None}


def chunk_markdown(path: str, text: str):
    """Yield (kind, locator, line, heading, text) sections and table rows; plus link / hop side records."""
    fm, fm_lines = parse_fm(text)
    lines = text.splitlines()
    stack: list[str] = []
    cur_start, cur_lines, in_code = fm_lines + 1, [], False
    sections = []
    for i, line in enumerate(lines[fm_lines:], start=fm_lines + 1):
        if line.strip().startswith("```"):
            in_code = not in_code
        m = None if in_code else HEAD_RE.match(line)
        if m:
            if any(x.strip() for x in cur_lines):
                sections.append((list(stack), cur_start, cur_lines))
            lvl = len(m.group(1))
            stack = stack[:lvl - 1] + [""] * max(0, lvl - 1 - len(stack)) + [m.group(2).strip()]
            stack = stack[:lvl]
            cur_start, cur_lines = i, [line]
        else:
            cur_lines.append(line)
    if any(x.strip() for x in cur_lines):
        sections.append((list(stack), cur_start, cur_lines))
    return fm, sections


# ------------------------------------------------------------------ builder


class Builder:
    def __init__(self, conn: sqlite3.Connection, names: dict, ws: dict, codes: dict, eco_lines: dict):
        self.c, self.names, self.ws, self.codes, self.eco_lines = conn, names, ws, codes, eco_lines
        self.indexed = {x for v in names.values() for x in v}
        self.eco_proj = {"proj-" + re.sub(r"[^a-z0-9]+", "-", code.lower()).strip("-"): code
                         for code in set(codes.values())}
        self.alias_flat = {}
        for k, code in list(ws.items()) + list(codes.items()):
            flat = re.sub(r"[^a-z0-9]", "", fold(re.sub(r"[._ -]?v\d+(\.\d+)*$", "", k)))
            if self.alias_flat.get(flat, code) != code:
                self.alias_flat[flat] = None  # shared by two projects: not distinctive
            else:
                self.alias_flat[flat] = code
        self.alias_flat = {k: v for k, v in self.alias_flat.items() if v}

    # -- link resolution (Obsidian style: path if given, else unique basename)
    def resolve(self, raw: str, src_path: str) -> tuple[str | None, str]:
        raw = raw.strip()
        if not raw:
            return src_path, "self"
        cand = raw.replace("\\", "/")
        base = cand.split("/")[-1]
        direct = [cand, cand + ".md"]
        indexed = self.indexed
        for d in direct:
            if (ROOT / d).is_file():
                return (d, "ok") if d in indexed else (None, "outside_scope")
            rp = (ROOT / Path(src_path).parent / d)
            if rp.is_file():
                try:
                    r = rel(rp.resolve())
                    return (r, "ok") if r in indexed else (None, "outside_scope")
                except ValueError:
                    pass
        hits = self.names.get(base.lower()) or self.names.get((base + ".md").lower()) or []
        if "/" in cand:
            hits2 = [h for h in hits if h.lower().endswith(cand.lower()) or h.lower().endswith((cand + ".md").lower())]
            hits = hits2 or hits
        if len(hits) > 1:  # Obsidian users mean the live note, not a backup/legacy copy of it
            live = [h for h in hits if not any(seg in EXCLUDE_DIRS or EXCLUDE_DIR_PATTERNS.search(seg)
                                               for seg in h.split("/")[:-1])]
            hits = live or hits
        if len(hits) > 1:  # then the copy nearest the linking file
            here = src_path.rsplit("/", 1)[0]
            near = [h for h in hits if h.startswith(here + "/")]
            hits = near if len(near) == 1 else hits
        if len(hits) == 1:
            return hits[0], "ok"
        if len(hits) > 1:
            return hits[0], "ambiguous"
        if base.casefold() in OUT_OF_SCOPE_NAMES or (base + ".md").casefold() in OUT_OF_SCOPE_NAMES:
            return None, "outside_scope"  # the file exists but is not indexed (attachment, backup, private note)
        return None, "broken"

    def add_links(self, path: str, locator: str, text: str):
        for m in LINK_RE.finditer(text):
            raw, sub = m.group(2), (m.group(3) or "")
            tgt, st = self.resolve(raw, path)
            self.c.execute("INSERT INTO links VALUES (?,?,?,?,?,?,?)",
                           (path, locator, m.group(0)[:200], tgt, sub, st, "embed" if m.group(1) else "wikilink"))
        for m in MDLINK_RE.finditer(text):
            from urllib.parse import unquote
            raw = unquote(m.group(1))
            tgt, st = self.resolve(raw, path)
            self.c.execute("INSERT INTO links VALUES (?,?,?,?,?,?,?)",
                           (path, locator, m.group(0)[:200], tgt, m.group(2) or "", st, "mdlink"))

    def add_chunk(self, path, kind, locator, line, heading, text, project):
        text = text.strip()
        if not text:
            return
        cur = self.c.execute("INSERT INTO chunks(path,kind,locator,line,heading,text,project) VALUES (?,?,?,?,?,?,?)",
                             (path, kind, locator, line, heading, text[:6000], project))
        rid = cur.lastrowid
        self.c.execute("INSERT INTO chunks_fts(rowid,norm,heading,path) VALUES (?,?,?,?)",
                       (rid, fold(text[:6000]) + " " + fold(path), fold(heading or ""), path))
        for ident in idents_in(text):
            self.c.execute("INSERT INTO idents VALUES (?,?,?)", (ident, path, locator))

    def add_hop(self, **h):
        h.setdefault("src_layer", classify_layer(h["src"], h.get("src_ctx", "")))
        h.setdefault("tgt_layer", classify_layer(h["tgt"], h.get("tgt_ctx", "")))
        self.c.execute(
            "INSERT INTO hops(path,locator,line,rel_type,state,qualifier,src,tgt,src_norm,tgt_norm,src_layer,tgt_layer,"
            "src_ref,tgt_ref,transform,gaps,direction,project,quote,corroboration) VALUES "
            "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (h["path"], h["locator"], h.get("line"), h["rel_type"], h["state"], h.get("qualifier", ""),
             h["src"][:300], h["tgt"][:300], norm_name(h["src"])[:300], norm_name(h["tgt"])[:300], h["src_layer"],
             h["tgt_layer"], h.get("src_ref", ""), h.get("tgt_ref", ""), h.get("transform", "")[:1500],
             json.dumps(h.get("gaps") or [], ensure_ascii=False), h.get("direction", "as_written"), h.get("project"),
             h.get("quote", "")[:400], json.dumps(h.get("corroboration") or [], ensure_ascii=False)))

    # -- markdown
    def index_md(self, path: str, text: str, project: str | None) -> dict:
        fm, sections = chunk_markdown(path, text)
        dc = doc_class(path, fm)
        dstate = DEFAULT_STATE.get(dc, "inferred")
        title = fm.get("title") or Path(path).stem
        for stack, start, body in sections:
            heading = " > ".join(x for x in stack if x) or "(top)"
            locator = "#" + heading if stack else "#(top)"
            sec_text = "\n".join(body)
            blocks = [m.group(1) for ln in body for m in [BLOCK_RE.search(ln)] if m]
            if blocks:
                locator += " ^" + ",^".join(blocks[:5])
            # long sections are split so one hit stays readable
            parts, buf, buf_start = [], [], start
            for j, ln in enumerate(body):
                buf.append(ln)
                if sum(len(x) for x in buf) > 3500:
                    parts.append((buf_start, "\n".join(buf))); buf, buf_start = [], start + j + 1
            if buf:
                parts.append((buf_start, "\n".join(buf)))
            for k, (ln0, ptxt) in enumerate(parts):
                loc = locator + (f" [part {k + 1}]" if len(parts) > 1 else "")
                self.add_chunk(path, "section", loc, ln0, heading, ptxt, project)
            self.add_links(path, locator, sec_text)
            sec_state = state_from_text(stack[-1] if stack else "", dstate) if stack else dstate
            ctx_ident = None
            if stack:  # table/API named in the heading, else in the section's lead paragraph
                mm = re.search(r"`([A-Za-z_][\w.\[\]]{3,})`", stack[-1])
                lead = next((ln for ln in body[1:6] if ln.strip() and not ln.lstrip().startswith("|")), "")
                mm = mm or re.match(r"^\s*(?:GET|POST)?\s*`([A-Za-z_][\w.\[\]]{3,})`", lead)
                ctx_ident = mm.group(1) if mm else None
            # tables -> one chunk per row + mapping hops
            i = 0
            while i < len(body):
                if body[i].lstrip().startswith("|") and i + 1 < len(body) and re.match(r"^\s*\|?\s*:?-{2,}", body[i + 1]):
                    header = [clean_cell(c) for c in split_cells(body[i])]
                    j = i + 2
                    while j < len(body) and body[j].lstrip().startswith("|"):
                        row = split_cells(body[j])
                        rowno = j - i - 1
                        line_no = start + j
                        row_txt = " | ".join(f"{h}: {clean_cell(c)}" for h, c in zip(header, row) if clean_cell(c))
                        self.add_chunk(path, "table_row", f"{locator} row {rowno} (L{line_no})", line_no, heading,
                                       row_txt, project)
                        th = table_hops(header, row, ctx_ident)
                        if th:
                            st = state_from_text(th["status_text"], sec_state) if th["status_text"] else sec_state
                            if th["gaps"] and st not in ("planned", "proposed"):
                                st = st if (th["src"] and th["tgt"] and "undocumented" not in th["src"] + th["tgt"]) \
                                    else "needs_confirmation"
                            extra = {k: th[k] for k in ("src_layer", "tgt_layer") if th[k]}
                            self.add_hop(path=path, locator=f"{locator} row {rowno} (L{line_no})", line=line_no,
                                         rel_type="MAPPING", state=st, src=th["src"], tgt=th["tgt"],
                                         transform=th["transform"], gaps=th["gaps"], project=project,
                                         quote=row_txt[:400], src_ctx=heading, tgt_ctx=heading, **extra)
                        else:  # arrows inside a mapping row are notation ("overview -> field"), not extra hops
                            for c in row:
                                self.text_chains(path, f"{locator} row {rowno} (L{line_no})", line_no, clean_cell(c),
                                                 sec_state, project)
                        j += 1
                    i = j
                    continue
                if not body[i].lstrip().startswith("|"):
                    # a prose flow may wrap: join the paragraph (stop at blank line, list item, table, heading)
                    para, k = [body[i]], i + 1
                    while (k < len(body) and body[k].strip() and not body[k].lstrip().startswith("|")
                           and not re.match(r"^\s*([-*+]|\d+[.)])\s+|^#", body[k]) and len(para) < 8):
                        para.append(body[k]); k += 1
                    self.text_chains(path, locator, start + i, " ".join(x.strip() for x in para), sec_state, project)
                    i = k
                    continue
                i += 1
        return {"title": title, "doc_class": dc, "fm": fm}

    def text_chains(self, path, locator, line_no, line, default_state, project, context=""):
        if not re.search(r"->|→|⟶|=>", line) or len(line) > 600:
            return
        s = re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", line)
        s = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", s).replace("**", "").replace("`", "")
        # mermaid: "flowchart TD W[WFX - Business Sources] --> D[SQL Server DWH]" -> node labels; drop edge labels
        s = re.sub(r"^\s*(mermaid\s+)?(flowchart|graph)\s+\w+\s*", "", s)
        s = re.sub(r"\|[^|]{0,60}\|", " ", s)
        s = re.sub(r"\b[A-Za-z]\w{0,3}[\[\(\{]+\"?([^\]\)\}\"]+)\"?[\]\)\}]+", r"\1", s)
        s = re.sub(r"(?<=[\s>])[A-Z]\d?\s+(?=[-=→])", " ", s)
        parts = []
        for p in ARROW_SPLIT.split(s):
            p = p.strip(" .:;,")
            if p.count("(") > p.count(")"):
                p += ")"
            elif p.count(")") > p.count("("):
                p = p.rstrip(")").lstrip("(").strip()
            parts.append(p)
        if len(parts) < 2:
            return
        # the first segment may carry a lead-in ("Luồng dữ liệu: DWH ..."): keep the part after the last colon
        if not re.search(r"https?:", parts[0]):
            parts[0] = re.split(r":\s|\.\s", parts[0])[-1].strip()
        parts[-1] = re.split(r"\.\s|\.$|;\s|,\s", parts[-1])[0].strip()
        parts = [p for p in parts if 1 < len(p) <= 90]
        if len(parts) < 2:
            return
        st = state_from_text(line, default_state)
        for a, b in zip(parts, parts[1:]):
            self.add_hop(path=path, locator=locator, line=line_no, rel_type="TEXT_FLOW", state=st, src=a, tgt=b,
                         project=project, quote=line.strip()[:400], src_ctx=context[:0], tgt_ctx="")

    # -- canvas
    def index_canvas(self, path: str, raw: str, project: str | None) -> dict:
        try:
            d = json.loads(raw)
        except Exception as exc:
            self.add_chunk(path, "canvas_error", "#parse", 0, "", f"canvas JSON parse error: {exc}", project)
            return {"title": Path(path).stem, "doc_class": "canvas", "fm": {"error": str(exc)}}
        nodes = {n.get("id"): n for n in d.get("nodes", []) if isinstance(n, dict)}
        groups = [n for n in nodes.values() if n.get("type") == "group"]

        def inside(n, g):
            cx, cy = n.get("x", 0) + n.get("width", 0) / 2, n.get("y", 0) + n.get("height", 0) / 2
            return g is not n and g["x"] <= cx <= g["x"] + g["width"] and g["y"] <= cy <= g["y"] + g["height"]

        def group_of(n):
            gs = [g for g in groups if inside(n, g)]
            return min(gs, key=lambda g: g.get("width", 0) * g.get("height", 0)) if gs else None

        def title_of(n):
            if not n:
                return "?"
            t = n.get("type")
            if t == "text":
                for ln in (n.get("text") or "").splitlines():
                    ln = ln.strip().lstrip("#").strip().replace("**", "")
                    ln = re.sub(r"^[^\w(\[`]+", "", ln).strip()  # coverage badges such as ◐ ● ○
                    if ln:
                        g = group_of(n)
                        sysname = re.search(r"\b(WFX|GTAS)\b", (g or {}).get("label") or "")
                        if typed and sysname and sysname.group(1).lower() not in ln.lower():
                            ln = f"{sysname.group(1)} {ln}"  # ecosystem module cards: "WFX Inventory Control"
                        return ln[:100]
                return n.get("id")
            if t == "file":
                return Path(n.get("file", "")).stem + (n.get("subpath") or "")
            if t == "link":
                return n.get("url", "")[:100]
            return n.get("label") or n.get("id")

        conceptual = path in CONCEPTUAL_CANVASES
        typed = path in TYPED_CANVASES
        for nid, n in nodes.items():
            g = group_of(n)
            gl = (g.get("label") if g else "") or ""
            t = n.get("type")
            loc = f"node:{nid}"
            head = title_of(n) + (f"  [group: {gl}]" if gl else "")
            if t == "text":
                self.add_chunk(path, "canvas_text", loc, 0, head, n.get("text", ""), project)
                self.add_links(path, loc, n.get("text", ""))
                for ln in (n.get("text") or "").splitlines():
                    self.text_chains(path, loc, 0, ln, "conceptual" if conceptual else "inferred", project)
            elif t == "file":
                f = n.get("file", "")
                tgt, st = self.resolve(f, path)
                self.c.execute("INSERT INTO links VALUES (?,?,?,?,?,?,?)",
                               (path, loc, f, tgt, n.get("subpath") or "", st, "canvas_file"))
                self.add_chunk(path, "canvas_file", loc, 0, head, f"file card -> {f}{n.get('subpath') or ''}"
                               f" (group: {gl})", project)
            elif t == "group":
                self.add_chunk(path, "canvas_group", loc, 0, n.get("label") or nid, f"group {n.get('label') or ''}",
                               project)
            elif t == "link":
                self.add_chunk(path, "canvas_link", loc, 0, head, n.get("url", ""), project)
        for e in d.get("edges", []):
            if not isinstance(e, dict):
                continue
            a, b = nodes.get(e.get("fromNode")), nodes.get(e.get("toNode"))
            label = (e.get("label") or "").strip()
            ga, gb = group_of(a) if a else None, group_of(b) if b else None
            sa, sb = title_of(a), title_of(b)
            ctx_a, ctx_b = (ga or {}).get("label", "") or "", (gb or {}).get("label", "") or ""
            directed = not (e.get("toEnd") == "none" and e.get("fromEnd", "none") == "none")
            loc = f"edge:{e.get('id')}"
            self.add_chunk(path, "canvas_edge", loc, 0, label or "(unlabelled edge)",
                           f"{sa} [{ctx_a}] --{label or 'edge'}--> {sb} [{ctx_b}]", project)
            if a is None or b is None:
                self.c.execute("INSERT INTO links VALUES (?,?,?,?,?,?,?)",
                               (path, loc, f"edge {e.get('fromNode')}->{e.get('toNode')}", None, "", "broken", "canvas_edge"))
                continue
            first = label.split("|")[0].strip().upper()
            qual = " | ".join(x.strip() for x in label.split("|")[1:])
            corro, layers, edge_project = [], {}, None
            if typed and first in REL_TYPES:
                rel_type = first
                state = TYPE_STATE[first]
                if "historical" in qual.lower():
                    state = "historical"
                elif first == "PLANNED" and "blocked" in qual.lower():
                    state = "planned"
                src, tgt, src_ref, tgt_ref, ctx_s, ctx_t = sa, sb, f"node:{a.get('id')}", f"node:{b.get('id')}", ctx_a, ctx_b
                direction = "as drawn; technical read/write direction requires supporting evidence"
                edge_project = self.eco_proj.get(str(a.get("id", "")))
                ln = self.eco_lines.get((a.get("id"), b.get("id")))
                if ln:
                    corro.append(f"scripts/build_ppj_ecosystem_canvas.py L{ln} (EDGE_SPEC)")
                corro += TYPED_EVIDENCE
            elif conceptual:
                rel_type, state = "CONCEPTUAL", "conceptual"
                src, tgt, src_ref, tgt_ref, ctx_s, ctx_t = sa, sb, f"node:{a.get('id')}", f"node:{b.get('id')}", ctx_a, ctx_b
                direction = "pattern (not a documented flow)"
            else:
                rel_type = first if first in REL_TYPES else "CANVAS_EDGE"
                state = TYPE_STATE.get(rel_type) or state_from_text(label, "diagram_line")
                src, tgt, src_ref, tgt_ref, ctx_s, ctx_t = sa, sb, f"node:{a.get('id')}", f"node:{b.get('id')}", ctx_a, ctx_b
                direction = "as_drawn" if directed else "undirected"
            self.add_hop(path=path, locator=loc, line=0, rel_type=rel_type, state=state, qualifier=qual or label,
                         src=src, tgt=tgt, src_ref=src_ref, tgt_ref=tgt_ref, direction=direction, project=edge_project or project,
                         quote=f"{sa} --{label}--> {sb}", corroboration=corro, src_ctx=ctx_s, tgt_ctx=ctx_t, **layers)
        return {"title": Path(path).stem, "doc_class": "canvas", "fm": {}}

    def index_file(self, p: Path, sha: str, st: os.stat_result):
        path = rel(p)
        project = project_of(path, self.ws)
        raw = sanitized_source(p, p.read_bytes().decode("utf-8-sig", errors="replace"))
        info = self.index_canvas(path, raw, project) if p.suffix.lower() == ".canvas" else self.index_md(path, raw, project)
        fm = info["fm"]
        if not project:  # root-level notes: a distinctive alias written in the file name (e.g. PUR_GDI_AUTOMATION_...)
            flat = re.sub(r"[^a-z0-9]", "", fold(Path(path).stem))
            hits = {code for key, code in self.alias_flat.items() if len(key) >= 8 and key in flat}
            if len(hits) == 1:
                project = hits.pop()
                self.c.execute("UPDATE chunks SET project=? WHERE path=?", (project, path))
                self.c.execute("UPDATE hops SET project=? WHERE path=?", (project, path))
        if not project and fm.get("project"):
            project = self.ws.get(str(fm["project"]).lower()) or self.codes.get(str(fm["project"]).lower())
            if project:
                self.c.execute("UPDATE chunks SET project=? WHERE path=?", (project, path))
                self.c.execute("UPDATE hops SET project=? WHERE path=?", (project, path))
        self.c.execute("INSERT OR REPLACE INTO files VALUES (?,?,?,?,?,?,?,?,?,?)",
                       (path, p.suffix.lower().lstrip("."), st.st_mtime, st.st_size, sha, info["title"], project,
                        info["doc_class"], json.dumps(fm, ensure_ascii=False)[:2000],
                        str(fm.get("last_verified") or fm.get("updated") or "")[:10]))

    def remove(self, path: str):
        # contentless FTS5 deletes need the exact indexed values: recompute them from the stored chunk
        for r in self.c.execute("SELECT id, text, heading, path FROM chunks WHERE path=?", (path,)).fetchall():
            self.c.execute("INSERT INTO chunks_fts(chunks_fts,rowid,norm,heading,path) VALUES ('delete',?,?,?,?)",
                           (r[0], fold(r[1]) + " " + fold(r[3]), fold(r[2] or ""), r[3]))
        for t in ("chunks", "links", "hops", "idents", "files"):
            col = "src_path" if t == "links" else "path"
            self.c.execute(f"DELETE FROM {t} WHERE {col}=?", (path,))


def eco_edge_lines() -> dict:
    """(project node id, target node id) -> builder line, so a typed edge can cite its EDGE_SPEC row."""
    out = {}
    if not ECO_BUILDER.exists():
        return out
    for i, ln in enumerate(ECO_BUILDER.read_text(encoding="utf-8").splitlines(), start=1):
        m = re.match(r'\s*\(S\("([^"]+)"\),\s*(?:S\("([^"]+)"\)|"([^"]+)")', ln)
        if m:
            src = "proj-" + re.sub(r"[^a-z0-9]+", "-", m.group(1).lower()).strip("-")
            tgt = m.group(3) or ("proj-" + re.sub(r"[^a-z0-9]+", "-", m.group(2).lower()).strip("-"))
            out[(src, tgt)] = i
    return out


def sha1(b: bytes) -> str:
    return hashlib.sha1(b).hexdigest()


def connect(create: bool = False) -> sqlite3.Connection:
    if not DB.exists() and not create:
        raise SystemExit("PPKB index not built: run `python scripts/ppj_kb.py rebuild`")
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def scan() -> dict[str, tuple[Path, os.stat_result]]:
    return {rel(p): (p, p.stat()) for p in walk_vault()}


def plan_changes(c: sqlite3.Connection) -> dict:
    disk = scan()
    known = {r["path"]: (r["mtime"], r["size"], r["sha1"]) for r in c.execute("SELECT path,mtime,size,sha1 FROM files")}
    new = [p for p in disk if p not in known]
    deleted = [p for p in known if p not in disk]
    edited = []
    for p, (fp, st) in disk.items():
        if p in known:
            _, size, digest = known[p]
            if st.st_size != size or sha1(fp.read_bytes()) != digest:
                edited.append(p)
    # a deleted path whose content reappears under a new path is a move
    del_sha = {known[p][2]: p for p in deleted}
    moved = []
    for p in new:
        h = sha1(disk[p][0].read_bytes())
        if h in del_sha:
            moved.append((del_sha[h], p))
    return {"disk": disk, "new": new, "edited": edited, "deleted": deleted, "moved": moved}


def _builder(c) -> Builder:
    ws, codes = load_projects()
    return Builder(c, all_names(), ws, codes, eco_edge_lines())


def _post(c: sqlite3.Connection, builder: Builder):
    c.execute("DELETE FROM hops WHERE rel_type='REVIEWED_MAPPING'")
    paths = {row[0] for row in c.execute("SELECT path FROM files")}
    for hop in load_rows(ROOT, paths):
        builder.add_hop(**hop)
    # boilerplate text chains (same pair in many files, e.g. template sentences) are flagged, not deleted
    # an unattributed note linked only from one project's files belongs to that project (e.g. root WS6_*.md
    # notes opened from the FIN AI canvases)
    for _ in range(3):  # repeat: a note attributed in pass 1 can attribute the notes it links to
        rows = c.execute("""SELECT l.target, MIN(f.project) FROM links l JOIN files f ON f.path=l.src_path
                            JOIN files t ON t.path=l.target WHERE t.project IS NULL AND l.status='ok'
                            GROUP BY l.target HAVING COUNT(DISTINCT f.project)=1""").fetchall()
        if not rows:
            break
        for target, proj in rows:
            for t in ("files", "chunks", "hops"):
                c.execute(f"UPDATE {t} SET project=? WHERE path=? AND project IS NULL", (proj, target))
    c.execute("""DELETE FROM hops WHERE id NOT IN (SELECT MIN(id) FROM hops
                 GROUP BY path, locator, src_norm, tgt_norm, rel_type)""")
    c.execute("UPDATE hops SET template=0")
    c.execute("""UPDATE hops SET template=1 WHERE rel_type='TEXT_FLOW' AND (src_norm,tgt_norm) IN (
                 SELECT src_norm,tgt_norm FROM hops WHERE rel_type='TEXT_FLOW' GROUP BY 1,2
                 HAVING COUNT(DISTINCT path) >= 8)""")
    c.execute("INSERT OR REPLACE INTO meta VALUES ('built_at', ?)", (datetime.now().isoformat(timespec="seconds"),))
    c.execute("INSERT OR REPLACE INTO meta VALUES ('schema', ?)", (SCHEMA_VERSION,))
    c.execute("INSERT OR REPLACE INTO meta VALUES ('vault_root', ?)", (str(ROOT),))
    c.execute("INSERT OR REPLACE INTO meta VALUES ('source_role', ?)", (source_role(ROOT),))
    try:
        import subprocess
        head = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%h %cI %s"], capture_output=True,
                              text=True, timeout=20).stdout.strip()
    except Exception:
        head = ""
    c.execute("INSERT OR REPLACE INTO meta VALUES ('git_head', ?)", (head,))


def rebuild() -> dict:
    t0 = time.time()
    DB.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(prefix="ppj_kb-", suffix=".building", dir=DB.parent, delete=False) as building:
        tmp = Path(building.name)
    c = sqlite3.connect(tmp)
    c.row_factory = sqlite3.Row
    c.executescript(SCHEMA)
    b = _builder(c)
    n, errors = 0, []
    for path, (p, st) in sorted(scan().items()):
        try:
            data = p.read_bytes()
            b.index_file(p, sha1(data), st)
            n += 1
        except Exception as exc:  # one bad file must not stop the build
            errors.append(f"{path}: {exc}")
    _post(c, b)
    c.execute("INSERT OR REPLACE INTO meta VALUES ('errors', ?)", (json.dumps(errors[:200], ensure_ascii=False),))
    try:
        c.execute("INSERT INTO chunks_fts(chunks_fts) VALUES ('integrity-check')")
        if c.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise RuntimeError("knowledge index failed SQLite quick_check")
        c.commit()
        c.close()
        os.replace(tmp, DB)
    finally:
        c.close()
        tmp.unlink(missing_ok=True)
    return {"indexed_files": n, "errors": len(errors), "seconds": round(time.time() - t0, 1), "db": rel(DB)}


def refresh(dry_run: bool = False) -> dict:
    if not DB.exists():
        return {"action": "rebuild (no index yet)", **({} if dry_run else rebuild())}
    with closing(connect()) as c:
        ch = plan_changes(c)
        summary = {"new": len(ch["new"]), "edited": len(ch["edited"]), "deleted": len(ch["deleted"]),
                   "moved": [f"{a} -> {b}" for a, b in ch["moved"]][:50],
                   "sample_new": ch["new"][:15], "sample_edited": ch["edited"][:15], "sample_deleted": ch["deleted"][:15]}
        if dry_run:
            return {"preview": True, **summary}
        version = c.execute("SELECT value FROM meta WHERE key='schema'").fetchone()
        if not version or version[0] != SCHEMA_VERSION:
            c.close()
            return {"action": "rebuild (index schema changed)", **summary, **rebuild()}
        todo = ch["new"] + ch["edited"]
        if len(todo) + len(ch["deleted"]) > 1500:
            c.close()
            return {"action": "rebuild (too many changes for incremental)", **summary, **rebuild()}
        b = _builder(c)
        for p in ch["deleted"] + ch["edited"]:
            b.remove(p)
        for p in todo:
            fp, st = ch["disk"][p]
            b.index_file(fp, sha1(fp.read_bytes()), st)
        # Changed names can turn an existing unique link into an ambiguous one.
        if ch["new"] or ch["deleted"]:
            from urllib.parse import unquote
            for r in c.execute("SELECT rowid,raw,src_path,kind FROM links WHERE kind != 'canvas_edge'").fetchall():
                raw = r["raw"]
                if r["kind"] == "mdlink" and (match := MDLINK_RE.search(raw)):
                    raw = unquote(match[1])
                elif r["kind"] in {"wikilink", "embed"} and (match := LINK_RE.search(raw)):
                    raw = match[2]
                tgt, st = b.resolve(raw, r["src_path"])
                c.execute("UPDATE links SET target=?, status=? WHERE rowid=?", (tgt, st, r["rowid"]))
        _post(c, b)
        c.commit(); c.close()
        return {"action": "incremental", **summary}


# FTS5 contentless tables cannot delete rows without the original text; rebuild the FTS from chunks when needed.
def _fts_resync(c: sqlite3.Connection):
    c.execute("DROP TABLE IF EXISTS chunks_fts")
    c.execute("CREATE VIRTUAL TABLE chunks_fts USING fts5(norm, heading, path UNINDEXED, content='', tokenize='unicode61')")
    for r in c.execute("SELECT id, text, heading, path FROM chunks").fetchall():
        c.execute("INSERT INTO chunks_fts(rowid,norm,heading,path) VALUES (?,?,?,?)",
                  (r["id"], fold(r["text"]) + " " + fold(r["path"]), fold(r["heading"] or ""), r["path"]))


def status() -> dict:
    if not DB.exists():
        return {"state": "MISSING", "db": rel(DB), "fix": "python scripts/ppj_kb.py rebuild"}
    with closing(connect()) as c:
        meta = {r[0]: r[1] for r in c.execute("SELECT key,value FROM meta")}
        ch = plan_changes(c)
        counts = {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("files", "chunks", "links", "hops", "idents")}
        by_kind = {r[0]: r[1] for r in c.execute("SELECT kind, COUNT(*) FROM files GROUP BY 1")}
        hop_types = {f"{r[0]}/{r[1]}": r[2] for r in c.execute(
            "SELECT rel_type, state, COUNT(*) FROM hops WHERE template=0 GROUP BY 1,2 ORDER BY 3 DESC")}
        links = {r[0]: r[1] for r in c.execute("SELECT status, COUNT(*) FROM links GROUP BY 1")}
        cutoff = date.today().toordinal() - STALE_DAYS
        stale = []
        for r in c.execute("SELECT path, last_verified FROM files WHERE last_verified GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'"):
            try:
                if date.fromisoformat(r[1]).toordinal() < cutoff:
                    stale.append(r[0])
            except ValueError:
                pass
        pending = len(ch["new"]) + len(ch["edited"]) + len(ch["deleted"])
        current_schema = meta.get("schema") == SCHEMA_VERSION
        return {"state": "FRESH" if pending == 0 and current_schema else "STALE", "db": rel(DB),
                "schema_current": current_schema, "built_at": meta.get("built_at"),
                "git_head_at_build": meta.get("git_head"), "vault_root": meta.get("vault_root"),
                "source_role": meta.get("source_role", source_role(ROOT)),
                "pending_changes": {"new": len(ch["new"]), "edited": len(ch["edited"]), "deleted": len(ch["deleted"]),
                                    "moved": len(ch["moved"])},
                "counts": counts, "files_by_kind": by_kind, "links_by_status": links,
                "hops_by_type_state": hop_types, "stale_sources_last_verified_older_than_days": STALE_DAYS,
                "stale_source_count": len(stale), "stale_sample": stale[:10],
                "build_errors": len(json.loads(meta.get("errors", "[]")))}


# ------------------------------------------------------------------ query side


def _fts_query(q: str) -> str:
    q = fold(q)
    terms = re.findall(r'"[^"]+"|[\w./-]+', q)
    out = []
    for t in terms:
        if t.startswith('"'):
            out.append(t)
            continue
        toks = [x for x in re.split(r"[^\w]+", t) if x]
        if not toks:
            continue
        piece = '"' + " ".join(toks) + '"' if len(toks) > 1 else toks[0] + ("*" if len(toks[0]) >= 4 else "")
        alts = [piece]
        for en, vi in SYNONYMS:
            if t == en:
                alts.append(f'"{vi}"')
            elif t == vi:
                alts.append(f'"{en}"')
        out.append("(" + " OR ".join(alts) + ")" if len(alts) > 1 else piece)
    # multi-word synonyms written as plain words ("man hinh")
    return " AND ".join(out) if out else '""'


def search(q: str, project: str | None = None, kind: str | None = None, path: str | None = None, limit: int = 15) -> dict:
    with closing(connect()) as c:
        fq = _fts_query(q)
        sql = ("SELECT ch.id, ch.path, ch.kind, ch.locator, ch.line, ch.heading, ch.text, ch.project, bm25(chunks_fts, 1.0, 3.0) AS score "
               "FROM chunks_fts JOIN chunks ch ON ch.id = chunks_fts.rowid WHERE chunks_fts MATCH ?")
        args: list = [fq]
        if project:
            sql += " AND ch.project = ?"; args.append(project)
        if kind:
            sql += " AND ch.kind = ?"; args.append(kind)
        if path:
            sql += " AND ch.path LIKE ?"; args.append(f"%{path}%")
        sql += " ORDER BY score LIMIT ?"; args.append(limit * 3)
        try:
            rows = []
            toks = [x for x in re.split(r"[^\w]+", fold(q)) if x]
            if len(toks) > 1 and '"' not in q:  # exact phrase first, then the looser AND query
                rows = c.execute(sql, ['"' + " ".join(toks) + '"'] + args[1:]).fetchall()
            if len(rows) < limit:
                ids = {r["id"] for r in rows}
                rows += [r for r in c.execute(sql, args).fetchall() if r["id"] not in ids]
            if len(rows) < limit and " AND " in fq:  # loose fallback: any term, bm25 ranks multi-term hits first
                ids = {r["id"] for r in rows}
                rows += [r for r in c.execute(sql, [fq.replace(" AND ", " OR ")] + args[1:]).fetchall() if r["id"] not in ids]
        except sqlite3.OperationalError as exc:
            return {"error": f"query syntax: {exc}", "fts": fq}
        seen, hits = set(), []
        words = [w for w in re.findall(r"\w+", fold(q)) if len(w) > 2]
        for r in rows:
            key = (r["path"], r["locator"].split(" row ")[0] if r["kind"] == "table_row" else r["locator"])
            if key in seen and r["kind"] != "table_row":
                continue
            seen.add(key)
            hits.append({"ref": f"{r['path']}{'' if r['locator'].startswith('#') else ' '}{r['locator']}",
                         "kind": r["kind"], "line": r["line"], "heading": r["heading"], "project": r["project"],
                         "snippet": _snippet(r["text"], words)})
            if len(hits) >= limit:
                break
        return {"query": q, "fts": fq, "count": len(hits), "hits": hits}


def _snippet(text: str, words: list[str], width: int = 260) -> str:
    f = fold(text)
    pos = min([f.find(w) for w in words if f.find(w) >= 0] or [0])
    s = max(0, pos - 80)
    return re.sub(r"\s+", " ", text[s:s + width]).strip()


def _hop_out(r) -> dict:
    return {"hop": r["id"], "from": r["src"], "from_layer": r["src_layer"], "to": r["tgt"], "to_layer": r["tgt_layer"],
            "rel_type": r["rel_type"], "evidence_state": r["state"], "qualifier": r["qualifier"],
            "transform": r["transform"], "gaps": json.loads(r["gaps"] or "[]"), "direction": r["direction"],
            "ref": f"{r['path']} {r['locator']}" + (
                f" (L{r['line']})" if r["line"] and "(L" not in r["locator"]
                and r["locator"] != f"L{r['line']}" else ""
            ),
            "endpoints": {"from": r["src_ref"], "to": r["tgt_ref"]} if r["src_ref"] else None,
            "corroboration": json.loads(r["corroboration"] or "[]"), "project": r["project"]}


def _match_hops(c, term: str, side: str, include_template: bool, rel_types: list[str] | None):
    t = norm_name(term)
    col = "src_norm" if side == "src" else "tgt_norm"
    sql = f"SELECT * FROM hops WHERE {col} LIKE ? " + ("" if include_template else "AND template=0 ")
    args = [f"%{t}%"]
    if rel_types:
        sql += "AND rel_type IN (%s) " % ",".join("?" * len(rel_types)); args += rel_types
    return c.execute(sql + "ORDER BY rel_type='REVIEWED_MAPPING' DESC, id LIMIT 400", args).fetchall()


GENERIC_ENDPOINTS = {"api", "wfx", "dwh", "erp", "data", "report", "user", "users", "email", "excel", "power bi"}
STRONG_STATES = {"reported_live", "approved_design", "decision_record", "documented_spec",
                 "reported_reconciled", "data_dependency"}


def trace(term: str, direction: str = "forward", depth: int = 6, include_template: bool = False,
          include_affinity: bool = True, project: str | None = None, limit: int = 60) -> dict:
    """Follow hops from every endpoint matching `term`. forward = term is a source; reverse = term is a target.
    Hops chain when one hop's end equals the next hop's start (folded name) or both name the same exact
    technical identifier; the latter join is shown as an inference, never as a documented hop."""
    with closing(connect()) as c:
        rel_types = None if include_affinity else [
            "INTEGRATION", "PLANNED", "DATA", "MAPPING", "TEXT_FLOW", "CANVAS_EDGE", "REVIEWED_MAPPING",
        ]
        dirs = ["forward", "reverse"] if direction == "both" else [direction]
        result = {"term": term, "direction": direction, "paths": {}, "gaps": [], "notes": []}
        for d in dirs:
            start_side = "src" if d == "forward" else "tgt"
            frontier = _match_hops(c, term, start_side, include_template, rel_types)
            if project:
                frontier = [r for r in frontier if r["project"] == project]
            reviewed = [r for r in frontier if r["rel_type"] == "REVIEWED_MAPPING"]
            if reviewed:
                frontier = reviewed
            seen: set[int] = set()
            levels = []
            for lvl in range(depth):
                uniq = {}
                for r in frontier:
                    if r["id"] not in seen:
                        uniq.setdefault(r["id"], r)
                frontier = list(uniq.values())[:limit]
                if not frontier:
                    break
                for r in frontier:
                    seen.add(r["id"])
                levels.append([_hop_out(r) for r in frontier])
                nxt = []
                for r in frontier:
                    if r["state"] not in STRONG_STATES:
                        continue
                    end = r["tgt_norm"] if d == "forward" else r["src_norm"]
                    if not end or end in GENERIC_ENDPOINTS or len(end) < 4:
                        continue
                    side = "src_norm" if d == "forward" else "tgt_norm"
                    if reviewed:
                        nxt.extend(c.execute(
                            f"""SELECT * FROM hops WHERE {side}=? AND rel_type='REVIEWED_MAPPING'
                                AND project=? ORDER BY id""",
                            (end, r["project"]),
                        ).fetchall())
                        continue
                    q = f"SELECT * FROM hops WHERE {side} = ? " + ("" if include_template else "AND template=0 ") + "LIMIT 50"
                    for h in c.execute(q, (end,)):
                        if h["id"] not in seen:
                            nxt.append(h)
                            result["notes"].append(f"candidate continuation {r['id']} → {h['id']} "
                                                   "(shared endpoint name, verify identity in original sources)")
                    # same-document join: a mapping endpoint of layer L continues through the prose flow of the same
                    # note whose generic node ("API", "DWH") has that layer
                    lay = r["tgt_layer"] if d == "forward" else r["src_layer"]
                    q2 = (f"SELECT * FROM hops WHERE path=? AND {side} IN (%s) AND {'src_layer' if d == 'forward' else 'tgt_layer'}=? "
                          "AND id<>? AND template=0 LIMIT 10") % ",".join("?" * len(GENERIC_ENDPOINTS))
                    for h in c.execute(q2, (r["path"], *sorted(GENERIC_ENDPOINTS), lay, r["id"])):
                        if h["id"] not in seen:
                            nxt.append(h)
                            result["notes"].append(f"hop {h['id']} joined to hop {r['id']} because both sit in {r['path']} "
                                                   f"and '{h[side]}' is that note's generic {lay} node (INFERENCE)")
                    for ident in idents_in(r["tgt"] if d == "forward" else r["src"]):
                        for h in c.execute(f"SELECT * FROM hops WHERE {side} LIKE ? AND template=0 LIMIT 20", (f"%{ident}%",)):
                            if h["id"] not in seen:
                                nxt.append(h)
                                result["notes"].append(f"hop {h['id']} joined to hop {r['id']} via shared identifier "
                                                       f"'{ident}' (INFERENCE: same name, not a documented link)")
                frontier = [h for h in nxt if (not project or h["project"] == project)
                            and (rel_types is None or h["rel_type"] in rel_types)]
            for lv in levels:  # a live/validated claim is shown with any caveat its own project writes about it
                for h in lv:
                    if h["evidence_state"] in ("reported_live", "reported_reconciled"):
                        ce = counter_evidence(c, h["project"])
                        if ce:
                            h["counter_evidence"] = ce
                            result["notes"].append(f"hop {h['hop']} is reported {h['evidence_state']} but its project "
                                                   f"notes carry caveats: CONFLICT TO VERIFY ({ce[0]['ref']})")
            result["paths"][d] = levels
            # gap analysis: which layers the evidence reached, which it never reached
            reached = {h["from_layer"] for lv in levels for h in lv} | {h["to_layer"] for lv in levels for h in lv}
            order = ["ui", "storage", "integration", "dwh", "consumption"]
            if levels:
                ends = levels[-1] if d == "forward" else levels[-1]
                rank = {st: i for i, st in enumerate(STATES)}
                best: dict[str, str] = {}
                for lv in levels:
                    for h in lv:
                        for L in (h["from_layer"], h["to_layer"]):
                            if L not in best or rank.get(h["evidence_state"], 99) < rank.get(best[L], 99):
                                best[L] = h["evidence_state"]
                weak = {"planned", "proposed", "meeting_discussion", "knowledge_reference", "historical", "inferred",
                        "needs_confirmation", "affinity_only", "conceptual", "diagram_line", "unclassified"}
                result["gaps"].append({
                    "direction": d, "layers_reached": [L for L in order if L in reached],
                    "strongest_evidence_per_layer": {L: best[L] for L in order if L in best},
                    "layers_only_weak_evidence": [L for L in order if L in best and best[L] in weak],
                    "layers_without_strong_evidence": [L for L in order if best.get(L) not in STRONG_STATES],
                    "trace_ends_at": sorted({(h["to"] if d == "forward" else h["from"]) for h in ends})[:12],
                    "row_level_gaps": [{"hop": h["hop"], "missing": h["gaps"], "ref": h["ref"]}
                                       for lv in levels for h in lv if h["gaps"]][:20]})
            else:
                result["gaps"].append({"direction": d, "layers_reached": [],
                                       "trace_ends_at": [], "message": f"no lineage hop names '{term}' as a "
                                       f"{'source' if d == 'forward' else 'target'}; see `search` hits for prose evidence"})
        result["notes"] = sorted(set(result["notes"]))[:30]
        # definitions / rules written about the term even where no hop exists (formula rows, prose)
        result["related_evidence"] = [{"ref": h["ref"], "kind": h["kind"], "snippet": h["snippet"][:200]}
                                      for h in search(term, project=project, limit=6).get("hits", [])]
        states = {h["evidence_state"] for lv in sum(result["paths"].values(), []) for h in lv}
        result["evidence_states_present"] = sorted(states, key=lambda s: STATES.index(s) if s in STATES else 99)
        result["legend"] = ("reported_live = the vault reports it as live/implemented (not re-verified by this tool); "
                            "planned/proposed = not built; affinity_only = business relationship, no technical integration; "
                            "conceptual = pattern diagram; inferred = taken from prose arrows in a working note.")
        return result


CAVEAT_RE = re.compile(r"not evidence|not (yet )?(confirmed|verified|live|tested|validated)|remain(s)? open|"
                       r"save safety|no uat|without uat|chua (xac nhan|xac minh|kiem chung|nghiem thu|co ket qua)|"
                       r"not assume|khong gia dinh|unverified")


def counter_evidence(c, project: str | None, limit: int = 3) -> list[dict]:
    """Passages in the same project that qualify or contradict a 'live / validated' claim."""
    if not project:
        return []
    out = []
    for r in c.execute("SELECT path, locator, text FROM chunks WHERE project=? AND kind IN ('section','table_row','canvas_text')",
                       (project,)):
        m = CAVEAT_RE.search(fold(r["text"]))
        if m and re.search(r"wfx|api|integration|tich hop|save|transaction|giao dich|live|production", fold(r["text"])):
            f = fold(r["text"])
            a = max(0, m.start() - 160)
            out.append({"ref": f"{r['path']} {r['locator']}", "quote": re.sub(r"\s+", " ", r["text"][a:a + 300])})
            if len(out) >= limit:
                break
    return out


def conflicts(project: str | None = None, limit: int = 40) -> dict:
    """(1) live/validated claims with caveats in the same project; (2) one endpoint pair, incompatible states."""
    c = connect()
    strong_live = ("reported_live", "reported_reconciled")
    q = "SELECT * FROM hops WHERE state IN (?,?) AND template=0" + (" AND project=?" if project else "")
    claims = []
    for h in c.execute(q, strong_live + ((project,) if project else ())).fetchall():
        ce = counter_evidence(c, h["project"])
        if ce and h["rel_type"] in ("INTEGRATION", "MAPPING", "DATA"):
            claims.append({"claim": _hop_out(h), "counter_evidence": ce,
                           "verify": f"is '{h['src']} -> {h['tgt']}' observed in production, or only designed/tested?"})
    pairs = []
    for r in c.execute("""SELECT src_norm, tgt_norm, GROUP_CONCAT(DISTINCT state) st, GROUP_CONCAT(DISTINCT path) ps
                          FROM hops WHERE template=0 AND length(src_norm)>3 AND length(tgt_norm)>3 GROUP BY 1,2
                          HAVING COUNT(DISTINCT path)>1 AND COUNT(DISTINCT state)>1""").fetchall():
        st = set(r["st"].split(","))
        if st & {"reported_live", "reported_reconciled", "documented_spec", "approved_design"} and \
                st & {"planned", "proposed", "needs_confirmation", "affinity_only"}:
            pairs.append({"from": r["src_norm"], "to": r["tgt_norm"], "states": sorted(st), "sources": r["ps"].split(",")[:6]})
    return {"live_claims_with_caveats": claims[:limit], "state_disagreements": pairs[:limit],
            "counts": {"live_claims_with_caveats": len(claims), "state_disagreements": len(pairs)}}


def open_ref(ref: str, context: int = 0) -> dict:
    """ref = '<path> node:<id>' | '<path> edge:<id>' | '<path>#Heading > Sub' | '<path> L<n>' | '<path>'."""
    m = re.match(r"^(.*?\.(?:md|canvas))\s*(.*)$", ref.strip())
    if not m:
        return {"error": "ref must start with a vault-relative .md or .canvas path"}
    path, loc = m.group(1), m.group(2).strip()
    p = (ROOT / path).resolve()
    if not approved_path(ROOT, p) and not (p.parent == ROOT and p.is_file() and p in walk_vault()):
        return {"error": "evidence reference falls outside the PPJ knowledge corpus"}
    if not p.is_file():
        with closing(connect()) as c:
            moved = [r[0] for r in c.execute("SELECT path FROM files WHERE path LIKE ?", (f"%{Path(path).name}",))]
            return {"error": f"not found: {path}", "candidates": moved[:10]}
    text = sanitized_source(p, p.read_bytes().decode("utf-8-sig", errors="replace"))
    if p.suffix == ".canvas":
        d = json.loads(text)
        nodes = {n["id"]: n for n in d.get("nodes", [])}
        mm = re.match(r"(node|edge):(\S+)", loc)
        if not mm:
            return {"path": path, "nodes": len(nodes), "edges": len(d.get("edges", []))}
        if mm.group(1) == "node":
            return {"path": path, "node": nodes.get(mm.group(2), "NOT FOUND")}
        e = next((e for e in d.get("edges", []) if e.get("id") == mm.group(2)), None)
        if not e:
            return {"path": path, "edge": "NOT FOUND"}
        short = lambda n: {k: (v[:800] if isinstance(v, str) else v) for k, v in (n or {}).items()
                           if k in ("id", "type", "text", "file", "label", "subpath")}
        return {"path": path, "edge": e, "from": short(nodes.get(e["fromNode"])), "to": short(nodes.get(e["toNode"]))}
    lines = text.splitlines()
    mm = re.search(r"\(?L(\d+)\)?", loc)
    if loc.startswith("#") and not mm:
        want = [x.strip() for x in re.sub(r"\s\^.*$|\s\[part \d+\]$", "", loc[1:]).split(">")]
        target = want[-1]
        for i, ln in enumerate(lines):
            h = HEAD_RE.match(ln)
            if h and h.group(2).strip() == target:
                lvl = len(h.group(1))
                j = i + 1
                while j < len(lines):
                    h2 = HEAD_RE.match(lines[j])
                    if h2 and len(h2.group(1)) <= lvl:
                        break
                    j += 1
                return {"path": path, "heading": target, "lines": f"{i + 1}-{j}", "text": "\n".join(lines[i:j])[:12000]}
        return {"path": path, "error": f"heading not found: {target}"}
    if mm:
        n = int(mm.group(1))
        a, b = max(1, n - max(context, 3)), min(len(lines), n + max(context, 3))
        return {"path": path, "lines": f"{a}-{b}", "text": "\n".join(f"{k}: {lines[k - 1]}" for k in range(a, b + 1))}
    return {"path": path, "lines": f"1-{min(len(lines), 80)}", "text": "\n".join(lines[:80])}


def lookup_identifier(ident: str, limit: int = 40) -> dict:
    with closing(connect()) as c:
        t = ident.strip("` ").lower()
        rows = c.execute("SELECT ident, path, locator FROM idents WHERE ident = ? OR ident LIKE ? LIMIT ?",
                         (t, f"%{t}%", limit)).fetchall()
        return {"identifier": ident, "count": len(rows), "occurrences": [f"{r['path']} {r['locator']}  [{r['ident']}]" for r in rows]}


def links_report(status_: str = "broken", path: str | None = None, limit: int = 50) -> dict:
    with closing(connect()) as c:
        sql = "SELECT src_path, src_locator, raw, target, status FROM links WHERE status=?"
        args: list = [status_]
        if path:
            sql += " AND src_path LIKE ?"; args.append(f"%{path}%")
        total = c.execute(sql.replace("src_path, src_locator, raw, target, status", "COUNT(*)"), args).fetchone()[0]
        rows = c.execute(sql + " LIMIT ?", args + [limit]).fetchall()
        return {"status": status_, "total": total, "items": [dict(r) for r in rows]}


def backlinks(path: str, limit: int = 60) -> dict:
    with closing(connect()) as c:
        rows = c.execute("SELECT src_path, src_locator, kind, subpath FROM links WHERE target=? LIMIT ?", (path, limit)).fetchall()
        return {"target": path, "count": len(rows), "from": [f"{r['src_path']} {r['src_locator']} ({r['kind']}{r['subpath']})" for r in rows]}


def project_view(alias: str, limit: int = 25) -> dict:
    """Resolve through PPE (canonical identity), then list this project's KB material: files, hops, gaps."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from ppe import index as ppe_index  # PPE stays the identity authority
    code = ppe_index.resolve(alias)
    if not code:
        q = ppe_index.query(alias=alias)
        return {"alias": alias, "resolved": None, "ppe": q}
    with closing(connect()) as c:
        files = c.execute("SELECT path, doc_class, last_verified FROM files WHERE project=? ORDER BY path", (code,)).fetchall()
        hops = c.execute("SELECT * FROM hops WHERE (project=? OR src LIKE ? OR tgt LIKE ?) AND template=0 "
                         "ORDER BY CASE rel_type WHEN 'MAPPING' THEN 0 WHEN 'INTEGRATION' THEN 1 WHEN 'PLANNED' THEN 2 "
                         "WHEN 'DATA' THEN 3 ELSE 4 END LIMIT ?", (code, f"%{code}%", f"%{code}%", limit)).fetchall()
        st = {f"{r[0]}/{r[1]}": r[2] for r in c.execute(
            "SELECT rel_type, state, COUNT(*) FROM hops WHERE project=? AND template=0 GROUP BY 1,2", (code,))}
        return {"alias": alias, "resolved": code, "ppe_context_cmd":
                f"python scripts/ppj_engine.py context --project {code} --purpose business_analysis --level L1",
                "files": len(files), "data_files": [f"{r['path']} [{r['doc_class']}, verified {r['last_verified'] or '-'}]"
                                                    for r in files if "/04_Data/" in r["path"] or r["path"].endswith(".canvas")][:20],
                "hop_counts": st, "hops": [_hop_out(h) for h in hops]}
