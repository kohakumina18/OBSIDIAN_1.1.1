"""PPJ portfolio planning: roadmap items, staffing and a consolidated timeline.

Source of truth (human-editable in Obsidian Properties, or through `ppj_engine.py plan ...`):

    03_Projects/_Planning/PPJ_TEAM_ROSTER.md              people, group, capacity %
    03_Projects/_Planning/<year>/PLAN_<year>.md           plan meta: groups, governance answers
    03_Projects/_Planning/<year>/Items/R27-01 <name>.md   one note per roadmap item

Generated views (never edit; rebuilt by `plan render` and by the canvas watcher):

    03_Projects/_Planning/PPJ_PLANNING_HOME.md
    03_Projects/_Planning/<year>/Views/00_ROADMAP_<year>.md     quarter table
    03_Projects/_Planning/<year>/Views/01_TIMELINE_<year>.md    Mermaid Gantt by item and by person
    03_Projects/_Planning/<year>/Views/02_RESOURCE_<year>.md    person x month load, overload, gaps
    03_Projects/_Planning/<year>/Views/PPJ_Roadmap_<year>.html  interactive dashboard (read-only)
    03_Projects/_Canvas/PPJ_Roadmap_<year>.canvas               timeline + load heat map

Rendering is deterministic from vault contents (dates come from the plan's `as_of`, never the clock),
writes LF + atomically and only when content changes, so every synced device produces identical files.
Staff line format:  "Name | alloc% or ? | role | from | to"   (only Name is required)
Milestone format:   "YYYY-MM-DD | title"
"""
from __future__ import annotations

import datetime as _dt
import html as _html
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from .core import PROJECTS, SNAPSHOT_JSON, PPEError, TextFile, frontmatter, rel, write_atomic

PLAN_DIR = PROJECTS / "_Planning"
ROSTER = PLAN_DIR / "PPJ_TEAM_ROSTER.md"
HOME = PLAN_DIR / "PPJ_PLANNING_HOME.md"
CANVAS_DIR = PROJECTS / "_Canvas"
QUARTER_MONTHS = {1: (1, 3), 2: (4, 6), 3: (7, 9), 4: (10, 12)}
STATUSES = ["Proposed", "Committed", "In Progress", "Done", "Deferred", "Dropped"]
PRIORITIES = ["P0", "P1", "P2", "P3"]
ITEM_KEYS = ["type", "plan", "id", "seq", "name", "group", "priority", "status", "projects", "project_mapping",
             "dependency", "quarter_flag",
             "q1", "q1_start", "q1_end", "q2", "q2_start", "q2_end",
             "q3", "q3_start", "q3_end", "q4", "q4_start", "q4_end",
             "staff", "milestones", "note", "tags"]
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


# ------------------------------------------------------------------ YAML (Obsidian-style) emit
def _scalar(v: Any) -> str:
    if v is None or v == "":
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, (_dt.date, _dt.datetime)):
        return str(v)[:10]
    s = str(v)
    if DATE_RE.match(s):
        return s  # unquoted so Obsidian shows a date property
    return json.dumps(s, ensure_ascii=False)


def dump_frontmatter(data: dict, order: list[str]) -> str:
    keys = [k for k in order if k in data] + [k for k in data if k not in order]
    out = ["---"]
    for k in keys:
        v = data[k]
        if isinstance(v, list):
            if not v:
                out.append(f"{k}: []")
            else:
                out.append(f"{k}:")
                out += [f"  - {_scalar(x)}" for x in v]
        else:
            sv = _scalar(v)
            out.append(f"{k}: {sv}" if sv else f"{k}:")
    out.append("---")
    return "\n".join(out) + "\n"


def _str(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, (_dt.date, _dt.datetime)):
        return str(v)[:10]
    return str(v).strip()


def _list(v: Any) -> list[str]:
    if v is None or v == "":
        return []
    if isinstance(v, list):
        return [_str(x) for x in v if _str(x)]
    return [_str(v)]


# ------------------------------------------------------------------ names / text helpers
def fold(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().strip()


def ascii_label(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s.replace("&", "AND")).strip().upper()


def safe_filename(s: str) -> str:
    s = re.sub(r'[<>:"/\\|?*#\[\]^]', " ", s)
    return re.sub(r"\s+", " ", s).strip().rstrip(".")[:80]


def link_target(s: str) -> str:
    s = s.strip()
    if s.startswith("[[") and s.endswith("]]"):
        s = s[2:-2]
    return s.split("|")[0].split("#")[0].strip()


def item_id(year: int, seq: int) -> str:
    return f"R{year % 100:02d}-{seq:02d}"


# ------------------------------------------------------------------ loading
class Plan:
    def __init__(self, year: int):
        self.year = year
        self.dir = PLAN_DIR / str(year)
        self.items_dir = self.dir / "Items"
        self.views = self.dir / "Views"
        self.meta_path = self.dir / f"PLAN_{year}.md"
        self.meta: dict = {}
        self.meta_body = ""
        self.items: list[dict] = []
        self.issues: list[dict] = []
        self.load()

    # ----- source files
    def load(self) -> None:
        if self.meta_path.exists():
            fm, body = frontmatter(TextFile.read(self.meta_path).text)
            self.meta, self.meta_body = fm or {}, body
        self.items = []
        if self.items_dir.exists():
            for p in sorted(self.items_dir.glob("*.md")):
                fm, body = frontmatter(TextFile.read(p).text)
                if not fm or fm.get("type") != "ppj_plan_item":
                    continue
                fm = dict(fm)
                fm["_path"], fm["_body"] = p, body
                self.items.append(fm)
        self.items.sort(key=lambda i: (int(i.get("seq") or 999), _str(i.get("id"))))

    @property
    def as_of(self) -> str:
        return _str(self.meta.get("as_of")) or f"{self.year - 1}-12-31"

    @property
    def title(self) -> str:
        return _str(self.meta.get("title")) or f"PPJ Roadmap {self.year}"

    def groups(self) -> dict[str, str]:
        out = {}
        for line in _list(self.meta.get("groups")):
            gid, _, label = line.partition("|")
            out[gid.strip()] = label.strip() or gid.strip()
        return out

    def find(self, ident: str) -> dict:
        ident = ident.strip()
        for it in self.items:
            if _str(it.get("id")).lower() == ident.lower() or str(it.get("seq")) == ident.lstrip("0"):
                return it
        hits = [it for it in self.items if fold(ident) in fold(_str(it.get("name")))]
        if len(hits) == 1:
            return hits[0]
        raise PPEError(f"plan item not found or ambiguous: {ident!r} ({len(hits)} name matches)")

    def next_seq(self) -> int:
        return max([int(i.get("seq") or 0) for i in self.items] + [0]) + 1

    # ----- writing
    def write_item(self, it: dict, dry: bool = False) -> str:
        data = {k: v for k, v in it.items() if not k.startswith("_")}
        body = it.get("_body") or ""
        text = dump_frontmatter(data, ITEM_KEYS) + ("\n" + body.lstrip("\n") if body else "")
        path: Path = it.get("_path") or (self.items_dir / f"{it['id']} {safe_filename(_str(it['name']))}.md")
        tf = TextFile.read(path)
        new = tf.encode(text) if tf.exists else text.encode("utf-8")
        if tf.exists and new == tf.original:
            return "unchanged"
        if not dry:
            write_atomic(path, new)
            it["_path"] = path
        return "updated" if tf.exists else "created"

    def write_meta(self, dry: bool = False) -> str:
        order = ["type", "year", "title", "version", "as_of", "source", "groups", "governance", "tags"]
        text = dump_frontmatter(self.meta, order) + ("\n" + self.meta_body.lstrip("\n") if self.meta_body else "")
        tf = TextFile.read(self.meta_path)
        new = tf.encode(text) if tf.exists else text.encode("utf-8")
        if tf.exists and new == tf.original:
            return "unchanged"
        if not dry:
            write_atomic(self.meta_path, new)
        return "updated" if tf.exists else "created"


class Roster:
    def __init__(self):
        self.meta: dict = {}
        self.body = ""
        self.people: list[dict] = []
        if ROSTER.exists():
            fm, self.body = frontmatter(TextFile.read(ROSTER).text)
            self.meta = fm or {}
        for line in _list(self.meta.get("people")):
            parts = [x.strip() for x in line.split("|")]
            name = parts[0]
            group = parts[1] if len(parts) > 1 else ""
            try:
                cap = int(float(parts[2].rstrip("%"))) if len(parts) > 2 and parts[2] else 100
            except ValueError:
                cap = 100
            self.people.append({"name": name, "group": group, "capacity": cap})

    def groups(self) -> list[str]:
        seen = _list(self.meta.get("groups"))
        for p in self.people:
            if p["group"] and p["group"] not in seen:
                seen.append(p["group"])
        return seen

    def resolve(self, name: str) -> dict | None:
        f = fold(name)
        for p in self.people:
            if fold(p["name"]) == f:
                return p
        hits = [p for p in self.people if f and f in fold(p["name"])]
        return hits[0] if len(hits) == 1 else None

    def write(self, dry: bool = False) -> str:
        self.meta["people"] = [f"{p['name']} | {p['group']} | {p['capacity']}" for p in self.people]
        order = ["type", "as_of", "groups", "people", "open_positions", "tags"]
        text = dump_frontmatter(self.meta, order) + ("\n" + self.body.lstrip("\n") if self.body else "")
        tf = TextFile.read(ROSTER)
        new = tf.encode(text) if tf.exists else text.encode("utf-8")
        if tf.exists and new == tf.original:
            return "unchanged"
        if not dry:
            write_atomic(ROSTER, new)
        return "updated" if tf.exists else "created"


def snapshot_projects() -> dict[str, dict]:
    try:
        data = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {p["code"]: p for p in data.get("projects", []) if p.get("code")}


def plan_years() -> list[int]:
    if not PLAN_DIR.exists():
        return []
    return sorted(int(p.name) for p in PLAN_DIR.iterdir() if p.is_dir() and p.name.isdigit()
                  and (p / f"PLAN_{p.name}.md").exists())


# ------------------------------------------------------------------ staff / schedule model
def parse_staff(line: str) -> dict:
    parts = [x.strip() for x in line.split("|")] + [""] * 5
    alloc_raw = parts[1].rstrip("%").strip()
    alloc: int | None
    if alloc_raw in ("", "?"):
        alloc = None
    else:
        try:
            alloc = int(float(alloc_raw))
        except ValueError:
            alloc = -1
    return {"name": parts[0], "alloc": alloc, "alloc_raw": parts[1], "role": parts[2], "from": parts[3], "to": parts[4]}


def format_staff(s: dict) -> str:
    alloc = "?" if s.get("alloc") is None else str(s["alloc"])
    cells = [s["name"], alloc, s.get("role", ""), s.get("from", ""), s.get("to", "")]
    while len(cells) > 2 and not cells[-1]:
        cells.pop()
    return " | ".join(cells)


def quarter_bounds(year: int, q: int) -> tuple[str, str]:
    a, b = QUARTER_MONTHS[q]
    last = (_dt.date(year + (b == 12), b % 12 + 1, 1) - _dt.timedelta(days=1)).day
    return f"{year}-{a:02d}-01", f"{year}-{b:02d}-{last:02d}"


def quarters(it: dict, year: int) -> list[dict]:
    out = []
    for q in range(1, 5):
        text, start, end = _str(it.get(f"q{q}")), _str(it.get(f"q{q}_start")), _str(it.get(f"q{q}_end"))
        qs, qe = quarter_bounds(year, q)
        active = bool(text or start or end)
        out.append({"q": q, "text": text, "start": start, "end": end, "active": active,
                    "bar_start": start or qs, "bar_end": end or qe, "explicit": bool(start and end)})
    return out


def months_between(a: str, b: str, year: int) -> set[int]:
    try:
        da, db = _dt.date.fromisoformat(a), _dt.date.fromisoformat(b)
    except ValueError:
        return set()
    if da > db:
        return set()
    return {m for m in range(1, 13)
            if da <= _dt.date(year, m, 28) and db >= _dt.date(year, m, 1) and da.year <= year <= db.year}


def item_months(it: dict, year: int) -> set[int]:
    ms: set[int] = set()
    for q in quarters(it, year):
        if q["active"]:
            ms |= months_between(q["bar_start"], q["bar_end"], year)
    return ms


def assignment_months(it: dict, s: dict, year: int) -> set[int]:
    if s.get("from") or s.get("to"):
        return months_between(s.get("from") or f"{year}-01-01", s.get("to") or f"{year}-12-31", year)
    return item_months(it, year)


# ------------------------------------------------------------------ analysis
def analyse(plan: Plan, roster: Roster, snap: dict[str, dict]) -> dict:
    year = plan.year
    issues: list[dict] = []
    groups = plan.groups()

    def add(level: str, ref: str, msg: str) -> None:
        issues.append({"level": level, "ref": ref, "msg": msg})

    ids = [_str(i.get("id")) for i in plan.items]
    for d in sorted({x for x in ids if ids.count(x) > 1}):
        add("ERROR", d, "ID plan item bị trùng")
    load = {p["name"]: [0] * 13 for p in roster.people}
    unsized = {p["name"]: [] for p in roster.people}
    assignments = {p["name"]: [] for p in roster.people}
    rows = []
    for it in plan.items:
        iid, name = _str(it.get("id")), _str(it.get("name"))
        ref = f"{iid} {name}"
        if _str(it.get("group")) and _str(it.get("group")) not in groups:
            add("ERROR", ref, f"group {it.get('group')!r} không có trong PLAN_{year}.md")
        if _str(it.get("priority")) and _str(it.get("priority")) not in PRIORITIES:
            add("WARN", ref, f"priority {it.get('priority')!r} ngoài {PRIORITIES}")
        if _str(it.get("status")) and _str(it.get("status")) not in STATUSES:
            add("WARN", ref, f"status {it.get('status')!r} ngoài {STATUSES}")
        qs = quarters(it, year)
        for q in qs:
            qa, qb = quarter_bounds(year, q["q"])
            for k in ("start", "end"):
                v = q[k]
                if v and (not DATE_RE.match(v) or not (qa <= v <= qb)):
                    add("ERROR", ref, f"Q{q['q']} {k}={v} phải là ngày trong {qa}..{qb}")
            if q["start"] and q["end"] and q["start"] > q["end"]:
                add("ERROR", ref, f"Q{q['q']} bắt đầu sau kết thúc")
        months = item_months(it, year)
        if not months:
            add("WARN", ref, "chưa có mốc quý / ngày (chưa lên lịch)")
        projects = []
        for p in _list(it.get("projects")):
            code = link_target(p)
            sp = snap.get(code)
            if not sp:
                add("WARN", ref, f"dự án [[{code}]] không có trong portfolio snapshot")
            elif sp.get("delivery_stage") == "CLOSED":
                add("WARN", ref, f"dự án [[{code}]] đã CLOSED")
            projects.append({"code": code, "stage": (sp or {}).get("delivery_stage", ""),
                             "status": (sp or {}).get("status", ""), "known": bool(sp)})
        staff = []
        for line in _list(it.get("staff")):
            s = parse_staff(line)
            person = roster.resolve(s["name"])
            if not person:
                add("ERROR", ref, f"nhân sự {s['name']!r} không có trong PPJ_TEAM_ROSTER")
                continue
            s["name"] = person["name"]
            if s["alloc"] == -1 or (s["alloc"] is not None and not 0 <= s["alloc"] <= 100):
                add("ERROR", ref, f"phân bổ {s['alloc_raw']!r} của {s['name']} phải là 0-100 hoặc ?")
                s["alloc"] = None
            for k in ("from", "to"):
                if s[k] and not DATE_RE.match(s[k]):
                    add("ERROR", ref, f"{s['name']} {k}={s[k]} phải là YYYY-MM-DD")
            ms = assignment_months(it, s, year)
            s["months"] = sorted(ms)
            staff.append(s)
            assignments[s["name"]].append({"item": iid, "name": name, "alloc": s["alloc"], "role": s["role"],
                                           "months": sorted(ms)})
            if s["alloc"] is None:
                unsized[s["name"]].append(iid)
            else:
                for m in ms:
                    load[s["name"]][m] += s["alloc"]
            if not ms:
                add("WARN", ref, f"{s['name']} được phân công nhưng hạng mục chưa có khung thời gian")
        if not staff:
            add("WARN", ref, "chưa phân công nhân sự")
        elif any(s["alloc"] is None for s in staff):
            add("INFO", ref, "có phân công chưa định lượng % (dùng `| 50 |` trong staff)")
        milestones = []
        for line in _list(it.get("milestones")):
            d, _, t = line.partition("|")
            d = d.strip()
            if not DATE_RE.match(d):
                add("ERROR", ref, f"milestone {line!r} phải bắt đầu bằng YYYY-MM-DD")
                continue
            milestones.append({"date": d, "title": t.strip() or "Milestone"})
        rows.append({"id": iid, "seq": int(it.get("seq") or 0), "name": name, "group": _str(it.get("group")),
                     "group_label": groups.get(_str(it.get("group")), _str(it.get("group"))),
                     "priority": _str(it.get("priority")), "status": _str(it.get("status")) or "Proposed",
                     "mapping": _str(it.get("project_mapping")), "dependency": _str(it.get("dependency")),
                     "flag": _str(it.get("quarter_flag")), "note": _str(it.get("note")),
                     "quarters": qs, "months": sorted(months), "projects": projects, "staff": staff,
                     "milestones": sorted(milestones, key=lambda x: x["date"]),
                     "file": it["_path"].stem if it.get("_path") else ""})
    people = []
    for p in roster.people:
        over = [m for m in range(1, 13) if load[p["name"]][m] > p["capacity"]]
        if over:
            add("WARN", p["name"], "quá tải " + ", ".join(f"T{m:02d}={load[p['name']][m]}%" for m in over)
                + f" (capacity {p['capacity']}%)")
        if not assignments[p["name"]]:
            add("INFO", p["name"], "chưa được phân công hạng mục nào")
        people.append({**p, "load": load[p["name"]][1:], "over": over, "unsized": unsized[p["name"]],
                       "assignments": assignments[p["name"]]})
    planned = {pr["code"] for r in rows for pr in r["projects"]}
    uncovered = [{"code": c, "stage": p.get("delivery_stage", ""), "status": p.get("status", ""),
                  "domain": p.get("domain", "")}
                 for c, p in sorted(snap.items())
                 if c not in planned and p.get("delivery_stage") not in ("CLOSED", "Candidate / Not Registered")]
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    issues.sort(key=lambda x: (order[x["level"]], x["ref"], x["msg"]))
    return {"year": year, "title": plan.title, "as_of": plan.as_of, "version": _str(plan.meta.get("version")),
            "groups": groups, "rows": rows, "people": people, "issues": issues, "uncovered": uncovered,
            "open_positions": _list(roster.meta.get("open_positions")),
            "governance": _list(plan.meta.get("governance")),
            "counts": {"items": len(rows), "staffed": sum(1 for r in rows if r["staff"]),
                       "scheduled": sum(1 for r in rows if r["months"]),
                       "dated": sum(1 for r in rows if any(q["explicit"] for q in r["quarters"])),
                       "people": len(people), "people_assigned": sum(1 for p in people if p["assignments"]),
                       "overloaded": sum(1 for p in people if p["over"]),
                       "errors": sum(1 for i in issues if i["level"] == "ERROR"),
                       "warnings": sum(1 for i in issues if i["level"] == "WARN")}}


# ------------------------------------------------------------------ renderers
GEN = "<!-- GENERATED by scripts/ppj_engine.py plan render - do not edit; edit Items/*.md or PPJ_TEAM_ROSTER.md -->"


def _c(v: Any) -> str:
    return str(v or "").replace("|", "\\|").replace("\n", " ").strip()


def _ilink(r: dict) -> str:
    return f"[[{r['file']}\\|{r['id']}]]" if r["file"] else r["id"]


def _staff_txt(staff: list[dict]) -> str:
    return ", ".join(f"{s['name']} ({'?' if s['alloc'] is None else str(s['alloc']) + '%'})" for s in staff)


def render_roadmap_md(a: dict) -> str:
    y, c = a["year"], a["counts"]
    L = [f"---\ntype: ppj_plan_view\nplan: {y}\nview: roadmap\n---", GEN, f"# {a['title']} - Roadmap theo quý", "",
         f"As of **{a['as_of']}** · {c['items']} hạng mục · {c['staffed']} có nhân sự · {c['scheduled']} có lịch · "
         f"{c['dated']} có ngày chi tiết · lỗi {c['errors']} / cảnh báo {c['warnings']}", "",
         f"Xem thêm: [[01_TIMELINE_{y}|Timeline]] · [[02_RESOURCE_{y}|Nhân sự & tải]] · [[PPJ_Roadmap_{y}.canvas|Canvas]] · "
         f"[[PPJ_PLANNING_HOME|Planning Home]]", ""]
    for gid, label in a["groups"].items():
        rows = [r for r in a["rows"] if r["group"] == gid]
        if not rows:
            continue
        L += [f"## {gid} · {label}", "",
              "| ID | Hạng mục | P | Trạng thái | Dự án | Q1 | Q2 | Q3 | Q4 | Nhân sự |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in rows:
            qcells = []
            for q in r["quarters"]:
                t = _c(q["text"]) or ("·" if not q["active"] else "")
                if q["explicit"]:
                    t += f"<br>`{q['start'][5:]}→{q['end'][5:]}`"
                qcells.append(t)
            proj = "<br>".join(f"[[{p['code']}]]" + (f" `{p['stage']}`" if p["stage"] else "") for p in r["projects"]) or "-"
            if r["projects"] and r["mapping"] == "proposed":
                proj += "<br>*(đề xuất)*"
            name = _c(r["name"]) + (f"<br>*{_c(r['flag'])}*" if r["flag"] else "")
            L.append(f"| {_ilink(r)} | {name} | {r['priority']} | {r['status']} | {proj} | " + " | ".join(qcells)
                     + f" | {_c(_staff_txt(r['staff'])) or '**Chưa phân công**'} |")
        L.append("")
    orphan = [r for r in a["rows"] if r["group"] not in a["groups"]]
    if orphan:
        L += ["## Chưa có nhóm", ""] + [f"- {_ilink(r)} {r['name']}" for r in orphan] + [""]
    ms = sorted(((m["date"], r["id"], m["title"]) for r in a["rows"] for m in r["milestones"]))
    if ms:
        L += ["## Milestones", "", "| Ngày | Hạng mục | Milestone |", "| --- | --- | --- |"]
        L += [f"| {d} | {i} | {_c(t)} |" for d, i, t in ms] + [""]
    return "\n".join(L)


def _gantt_txt(s: str) -> str:
    s = re.sub(r"[:;#\n]", " ", s)
    return re.sub(r"\s+", " ", s).strip()[:60] or "-"


def render_timeline_md(a: dict) -> str:
    y = a["year"]
    L = [f"---\ntype: ppj_plan_view\nplan: {y}\nview: timeline\n---", GEN, f"# {a['title']} - Timeline tổng hợp", "",
         f"As of **{a['as_of']}**. Thanh màu đỏ = P0; thanh đã xong = Done. Quý không có ngày chi tiết được vẽ hết quý.", "",
         "## Theo hạng mục", "", "```mermaid", "gantt", f"    title {_gantt_txt(a['title'])}",
         "    dateFormat YYYY-MM-DD", "    axisFormat %m/%y", "    tickInterval 1month", ""]
    n = 0
    for gid, label in a["groups"].items():
        rows = [r for r in a["rows"] if r["group"] == gid and (r["months"] or r["milestones"])]
        if not rows:
            continue
        L.append(f"    section {gid} {_gantt_txt(label)}")
        for r in rows:
            tags = []
            if r["status"] == "Done":
                tags.append("done")
            elif r["priority"] == "P0":
                tags.append("crit")
            for q in r["quarters"]:
                if not q["active"]:
                    continue
                n += 1
                t = f"{r['id']} Q{q['q']} {_gantt_txt(r['name'])}"
                L.append(f"    {t} :{', '.join(tags + [f't{n}'])}, {q['bar_start']}, {q['bar_end']}")
            for m in r["milestones"]:
                n += 1
                L.append(f"    {r['id']} {_gantt_txt(m['title'])} :milestone, t{n}, {m['date']}, 0d")
    L += ["```", ""]
    unsched = [r for r in a["rows"] if not r["months"]]
    if unsched:
        L += ["Chưa lên lịch: " + ", ".join(f"{_ilink(r)} {r['name']}" for r in unsched), ""]
    L += ["## Theo nhân sự", "", "```mermaid", "gantt", "    title Phan cong theo nhan su",
          "    dateFormat YYYY-MM-DD", "    axisFormat %m/%y", "    tickInterval 1month", ""]
    for p in a["people"]:
        if not p["assignments"]:
            continue
        L.append(f"    section {_gantt_txt(p['name'])}")
        for asg in p["assignments"]:
            # one bar per contiguous run of months
            ms, runs = asg["months"], []
            for m in ms:
                if runs and runs[-1][1] == m - 1:
                    runs[-1][1] = m
                else:
                    runs.append([m, m])
            pct = "?" if asg["alloc"] is None else f"{asg['alloc']}%"
            for s, e in runs:
                n += 1
                end = quarter_bounds(y, 4)[1] if e == 12 else (_dt.date(y, e + 1, 1) - _dt.timedelta(days=1)).isoformat()
                L.append(f"    {asg['item']} {_gantt_txt(asg['name'])} {pct} :t{n}, {y}-{s:02d}-01, {end}")
    L += ["```", ""]
    return "\n".join(L)


def _load_cell(v: int, cap: int, unsized: bool) -> str:
    if v == 0:
        return "?" if unsized else "·"
    mark = " ⚠" if v > cap else ""
    return f"**{v}**{mark}" if v > cap else f"{v}{mark}"


def render_resource_md(a: dict) -> str:
    y, c = a["year"], a["counts"]
    L = [f"---\ntype: ppj_plan_view\nplan: {y}\nview: resource\n---", GEN, f"# {a['title']} - Nhân sự & tải theo tháng", "",
         f"As of **{a['as_of']}** · {c['people_assigned']}/{c['people']} người có phân công · {c['overloaded']} người quá tải. "
         "Số = tổng % phân bổ trong tháng; **⚠** = vượt capacity; `?` = có phân công chưa định lượng %.", "",
         "| Nhân sự | Nhóm | Cap | " + " | ".join(f"T{m:02d}" for m in range(1, 13)) + " | Hạng mục |",
         "| --- | --- | --- | " + " | ".join("---" for _ in range(12)) + " | --- |"]
    for p in a["people"]:
        uns_months = {m for asg in p["assignments"] if asg["alloc"] is None for m in asg["months"]}
        cells = [_load_cell(p["load"][m - 1], p["capacity"], m in uns_months) for m in range(1, 13)]
        items = ", ".join(asg["item"] for asg in p["assignments"]) or "-"
        L.append(f"| {_c(p['name'])} | {_c(p['group'])} | {p['capacity']} | " + " | ".join(cells) + f" | {items} |")
    L.append("")
    L += ["## Phân công chi tiết", ""]
    for p in a["people"]:
        if not p["assignments"]:
            continue
        L.append(f"### {p['name']} · {p['group']}")
        for asg in p["assignments"]:
            span = f"T{asg['months'][0]:02d}-T{asg['months'][-1]:02d}" if asg["months"] else "chưa có lịch"
            pct = "?" if asg["alloc"] is None else f"{asg['alloc']}%"
            role = f" · {asg['role']}" if asg["role"] else ""
            L.append(f"- {asg['item']} {asg['name']} · {pct}{role} · {span}")
        L.append("")
    idle = [p["name"] for p in a["people"] if not p["assignments"]]
    unstaffed = [r for r in a["rows"] if not r["staff"]]
    L += ["## Khoảng trống", "",
          "Nhân sự chưa phân công: " + (", ".join(idle) or "không có"), "",
          "Hạng mục chưa có nhân sự: " + (", ".join(f"{_ilink(r)} {r['name']}" for r in unstaffed) or "không có"), ""]
    if a["open_positions"]:
        L += ["Vị trí dự kiến (chưa có người, không tính capacity): " + "; ".join(a["open_positions"]), ""]
    grp: dict[str, list[int]] = {}
    for p in a["people"]:
        g = grp.setdefault(p["group"] or "-", [0] * 12)
        for i, v in enumerate(p["load"]):
            g[i] += v
    L += ["## Tải theo nhóm (tổng %)", "", "| Nhóm | " + " | ".join(f"T{m:02d}" for m in range(1, 13)) + " |",
          "| --- | " + " | ".join("---" for _ in range(12)) + " |"]
    L += [f"| {_c(g)} | " + " | ".join(str(v) if v else "·" for v in vals) + " |" for g, vals in grp.items()]
    L.append("")
    return "\n".join(L)


def render_home_md(analyses: list[dict]) -> str:
    L = ["---\ntype: ppj_plan_view\nview: planning_home\n---", GEN, "# PPJ Planning Home", "",
         "Quản trị & lập kế hoạch danh mục: hạng mục roadmap, phân công nhân sự, timeline tổng hợp.", "",
         "Nguồn dữ liệu (chỉnh trực tiếp trong Obsidian Properties): [[PPJ_TEAM_ROSTER]] · `<năm>/PLAN_<năm>.md` · "
         "`<năm>/Items/*.md`. Mọi view bên dưới tự sinh lại khi lưu (watcher) hoặc chạy `plan render`.", ""]
    for a in analyses:
        y, c = a["year"], a["counts"]
        L += [f"## {a['title']} (as of {a['as_of']})", "",
              f"- Views: [[00_ROADMAP_{y}|Roadmap quý]] · [[01_TIMELINE_{y}|Timeline Gantt]] · "
              f"[[02_RESOURCE_{y}|Nhân sự & tải]] · [[PPJ_Roadmap_{y}.canvas|Canvas]] · "
              f"HTML: `03_Projects/_Planning/{y}/Views/PPJ_Roadmap_{y}.html`",
              f"- Plan: [[PLAN_{y}]]",
              f"- {c['items']} hạng mục · {c['staffed']} có nhân sự · {c['scheduled']} có lịch · {c['dated']} có ngày chi tiết",
              f"- {c['people_assigned']}/{c['people']} nhân sự có phân công · {c['overloaded']} quá tải · "
              f"lỗi {c['errors']} · cảnh báo {c['warnings']}", ""]
        if a["issues"]:
            L += ["### Kiểm tra", "", "| Mức | Đối tượng | Nội dung |", "| --- | --- | --- |"]
            L += [f"| {i['level']} | {_c(i['ref'])} | {_c(i['msg'])} |" for i in a["issues"]] + [""]
        if a["uncovered"]:
            L += ["### Dự án đang chạy chưa nằm trong kế hoạch", "",
                  "Dùng `plan add --project <code>` hoặc `plan link` nếu thuộc một hạng mục có sẵn.", "",
                  "| Dự án | Stage | Status | Domain |", "| --- | --- | --- | --- |"]
            L += [f"| [[{u['code']}]] | {u['stage']} | {u['status']} | {_c(u['domain'])} |" for u in a["uncovered"]] + [""]
    L += ["## Lệnh thường dùng", "", "```powershell",
          "python scripts/ppj_engine.py plan add --year 2027 --name \"Tên hạng mục\" --project <CODE> --priority P1 --group G2",
          "python scripts/ppj_engine.py plan schedule --item R27-03 --quarter Q2 --text \"Nội dung\" --start 2027-04-05 --end 2027-06-20",
          "python scripts/ppj_engine.py plan assign --item R27-03 --person \"Nguyễn Vũ Anh Khoa\" --alloc 50 --role BA",
          "python scripts/ppj_engine.py plan person --name \"Tên\" --group RIM --capacity 100",
          "python scripts/ppj_engine.py plan check --year 2027",
          "python scripts/ppj_engine.py plan import --html <file.html> --year 2027 --apply   # nạp roadmap HTML V2.x",
          "python scripts/ppj_engine.py plan import --backup-json <backup.json> --year 2027 --apply",
          "```", ""]
    return "\n".join(L)


# ----- canvas
def obsidian_canvas_json(nodes: list[dict], edges: list[dict]) -> str:
    one = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return ("{\n\t\"nodes\":[\n" + ",\n".join("\t\t" + one(n) for n in nodes) + "\n\t],\n"
            "\t\"edges\":[\n" + ",\n".join("\t\t" + one(e) for e in edges) + "\n\t],\n"
            "\t\"metadata\":{\n\t\t\"version\":\"1.0-1.0\",\n\t\t\"frontmatter\":{}\n\t}\n}")


PCOLOR = {"P0": "1", "P1": "2", "P2": "5", "P3": "5"}


def render_canvas(a: dict) -> str:
    y = a["year"]
    MW, LEFT, ROWH, GAP, X0 = 170, 520, 230, 30, 560
    nodes: list[dict] = []
    pre = f"plan{y}"

    def mx(month: int, day_frac: float = 0.0) -> int:
        return X0 + int((month - 1 + day_frac) * MW)

    def date_x(d: str, end: bool = False) -> int:
        dd = _dt.date.fromisoformat(d)
        days = (_dt.date(dd.year + (dd.month == 12), dd.month % 12 + 1, 1) - _dt.date(dd.year, dd.month, 1)).days
        return mx(dd.month, (dd.day - (0 if end else 1)) / days)

    nodes.append({"id": f"{pre}-title", "type": "text", "x": 0, "y": -260, "width": X0 + 12 * MW, "height": 110,
                  "text": f"# {a['title']}\nAs of {a['as_of']} · {a['counts']['items']} hạng mục · "
                          f"{a['counts']['staffed']} có nhân sự · nguồn: [[PPJ_PLANNING_HOME]] (file tự sinh, không sửa tay)"})
    for q in range(1, 5):
        nodes.append({"id": f"{pre}-q{q}", "type": "text", "x": mx(QUARTER_MONTHS[q][0]), "y": -130,
                      "width": 3 * MW - 10, "height": 60, "text": f"## Q{q} {y}", "color": "6"})
    yy = 0
    for gid, label in list(a["groups"].items()) + [("", "CHUA CO NHOM")]:
        rows = [r for r in a["rows"] if r["group"] == gid] if gid else [r for r in a["rows"] if r["group"] not in a["groups"]]
        if not rows:
            continue
        gy = yy
        yy += 60
        for r in rows:
            proj = ", ".join(f"[[{p['code']}]]" for p in r["projects"]) or "chưa gắn dự án"
            text = (f"**[[{r['file']}|{r['id']}]] {r['name']}**\n{r['priority']} · {r['status']}\n"
                    f"Dự án: {proj}\nNhân sự: {_staff_txt(r['staff']) or 'CHƯA PHÂN CÔNG'}")
            if r["flag"]:
                text += f"\n_{r['flag']}_"
            nodes.append({"id": f"{pre}-{r['id']}", "type": "text", "x": 20, "y": yy, "width": LEFT - 40,
                          "height": ROWH - GAP, "text": text, **({"color": PCOLOR[r["priority"]]} if r["priority"] in PCOLOR else {})})
            for q in r["quarters"]:
                if not q["active"]:
                    continue
                x1, x2 = date_x(q["bar_start"]), date_x(q["bar_end"], end=True)
                t = q["text"] or "(có lịch)"
                if q["explicit"]:
                    t += f"\n`{q['start']} → {q['end']}`"
                nodes.append({"id": f"{pre}-{r['id']}-q{q['q']}", "type": "text", "x": x1 + 4, "y": yy,
                              "width": max(x2 - x1 - 8, 80), "height": ROWH - GAP - 50, "text": t,
                              **({"color": PCOLOR[r["priority"]]} if r["priority"] in PCOLOR else {})})
            for k, m in enumerate(r["milestones"]):
                x = date_x(m["date"], end=True)
                nodes.append({"id": f"{pre}-{r['id']}-m{k + 1}", "type": "text", "x": x - 60, "y": yy + ROWH - GAP - 45,
                              "width": 160, "height": 45, "text": f"◆ {m['date'][5:]} {m['title']}", "color": "1"})
            yy += ROWH
        nodes.append({"id": f"{pre}-grp-{gid or 'none'}", "type": "group", "x": 0, "y": gy, "width": X0 + 12 * MW + 20,
                      "height": yy - gy, "label": ascii_label(f"{gid} {label}") if gid else "CHUA CO NHOM"})
        yy += 60
    # resource heat map
    yy += 40
    ry = yy
    nodes.append({"id": f"{pre}-res-head", "type": "text", "x": 20, "y": yy + 60, "width": LEFT - 40, "height": 60,
                  "text": "## Tải nhân sự theo tháng (%)\nxanh <=80 · vàng <=cap · đỏ > cap · ? chưa định lượng"})
    for m in range(1, 13):
        nodes.append({"id": f"{pre}-res-m{m:02d}", "type": "text", "x": mx(m) + 4, "y": yy + 60, "width": MW - 8,
                      "height": 60, "text": f"**T{m:02d}**"})
    yy += 130
    for p in a["people"]:
        uns_months = {m for asg in p["assignments"] if asg["alloc"] is None for m in asg["months"]}
        nodes.append({"id": f"{pre}-res-{fold(p['name']).replace(' ', '-')}", "type": "text", "x": 20, "y": yy,
                      "width": LEFT - 40, "height": 60, "text": f"**{p['name']}** · {p['group']} · cap {p['capacity']}%"})
        for m in range(1, 13):
            v = p["load"][m - 1]
            if not v and m not in uns_months:
                continue
            color = "1" if v > p["capacity"] else ("4" if v <= 80 else "3")
            nodes.append({"id": f"{pre}-res-{fold(p['name']).replace(' ', '-')}-{m:02d}", "type": "text",
                          "x": mx(m) + 4, "y": yy, "width": MW - 8, "height": 60,
                          "text": (f"{v}%" if v else "") + (" ?" if m in uns_months else ""),
                          **({"color": color} if v else {})})
        yy += 70
    nodes.append({"id": f"{pre}-grp-resource", "type": "group", "x": 0, "y": ry, "width": X0 + 12 * MW + 20,
                  "height": yy - ry + 20, "label": "NHAN SU - TAI THEO THANG"})
    # groups first so cards draw on top
    nodes.sort(key=lambda n: (n["type"] != "group",))
    return obsidian_canvas_json(nodes, [])


# ----- html dashboard
HTML_TEMPLATE = """<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__</title><style>
*{box-sizing:border-box}body{margin:0;background:#f2f5f8;color:#18334a;font:14px/1.5 system-ui,Segoe UI,sans-serif}header{background:#112f45;color:#fff;padding:20px 28px;border-bottom:4px solid #1ba29c}h1{margin:2px 0;font-size:26px}header small{color:#a5d9d7;letter-spacing:1px}header p{margin:2px 0;color:#c6d9e5}main{padding:18px;max-width:1900px;margin:auto}
.stats,.toolbar,.tabs{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:12px}.stat{background:#fff;border:1px solid #dbe5ea;padding:10px 16px;border-radius:8px;min-width:140px}.stat b{display:block;font-size:24px;color:#087d83}.stat.bad b{color:#b3412f}
button,select,input{font:inherit;border:1px solid #c7d5df;border-radius:5px;padding:6px 9px;background:#fff;color:inherit}button{cursor:pointer;font-weight:600}.tabs button.on{background:#087d83;color:#fff;border-color:#087d83}
.wrap{overflow:auto;border:1px solid #cfdae2;border-radius:8px;background:#fff}table{border-collapse:separate;border-spacing:0;width:100%}th{background:#193e55;color:#fff;text-align:left;padding:9px;position:sticky;top:0;z-index:2;font-weight:600}td{vertical-align:top;padding:8px;border-bottom:1px solid #dce5eb;border-right:1px solid #e5ebef}tr.g td{background:#e3edf2;font-weight:700}
.q{background:#e8f3f2;border-radius:5px;padding:6px;font-size:13px}.q.empty{background:none;color:#9aabb8}.d{font-size:11px;color:#526d7e}.chip{display:inline-block;background:#e2f1ef;border-radius:4px;padding:1px 6px;margin:2px 2px 0 0;font-size:12px}.chip.none{background:#fbe9e5;color:#9a3b2b}.pr{font-weight:700;font-size:12px;padding:1px 6px;border-radius:4px;color:#fff}.P0{background:#b3412f}.P1{background:#c67b1e}.P2{background:#6b7f8e}.P3{background:#8fa1ae}.muted{color:#63798a;font-size:12px}
.gantt{min-width:1300px}.gantt .row{display:grid;grid-template-columns:330px 1fr;border-bottom:1px solid #e5ebef}.gantt .lab{padding:6px 8px;font-size:13px;background:#f8fafb;border-right:1px solid #dce5eb}.gantt .lane{position:relative;min-height:38px;background:repeating-linear-gradient(90deg,transparent 0,transparent calc(100%/12 - 1px),#e5ebef calc(100%/12 - 1px),#e5ebef calc(100%/12))}.bar{position:absolute;top:6px;height:26px;border-radius:5px;color:#fff;font-size:11px;padding:4px 6px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.bar.P0{background:#b3412f}.bar.P1{background:#d08a2e}.bar.P2,.bar.P3,.bar.x{background:#5d8aa8}.ms{position:absolute;top:8px;width:14px;height:14px;background:#18334a;transform:rotate(45deg)}.gh{display:grid;grid-template-columns:330px repeat(12,1fr);background:#193e55;color:#fff;font-size:12px;position:sticky;top:0;z-index:3}.gh div{padding:6px}.gsec{background:#e3edf2;font-weight:700;padding:6px 8px}
.heat td{text-align:center;font-size:12px;min-width:52px}.heat td:first-child,.heat td:nth-child(2){text-align:left}.h0{color:#b9c6cf}.h1{background:#dff1e6}.h2{background:#fbeec9}.h3{background:#f6cfc6;font-weight:700}
.iss td{font-size:13px}.ERROR{color:#b3412f;font-weight:700}.WARN{color:#9a641d;font-weight:600}.INFO{color:#526d7e}
@media print{@page{size:A3 landscape;margin:8mm}.toolbar,.tabs{display:none}header{background:#fff;color:#18334a}.panel{display:block!important;page-break-after:always}}
</style><header><small>PPJ GROUP · PORTFOLIO PLANNING</small><h1>__TITLE__</h1><p id="sub"></p></header><main>
<div class="stats" id="stats"></div>
<div class="tabs" id="tabs"><button data-t="road" class="on">Roadmap quý</button><button data-t="time">Timeline</button><button data-t="res">Nhân sự & tải</button><button data-t="iss">Kiểm tra</button></div>
<div class="toolbar"><input id="q" placeholder="Tìm hạng mục / dự án / nội dung…"><select id="fp"><option value="">Tất cả nhân sự</option><option value="__none">Chưa phân công</option></select><select id="fg"><option value="">Tất cả nhóm</option></select><select id="fpr"><option value="">Mọi ưu tiên</option><option>P0</option><option>P1</option><option>P2</option><option>P3</option></select><button id="csv">Xuất CSV</button><button onclick="print()">In / PDF</button><span class="muted">Bản xem chỉ đọc, tự sinh từ Obsidian. Sửa trong note hạng mục hoặc bằng lệnh <code>plan</code>.</span></div>
<section class="panel" id="road"><div class="wrap"><table><thead><tr><th style="width:21%">Hạng mục</th><th>Q1 · 01–03</th><th>Q2 · 04–06</th><th>Q3 · 07–09</th><th>Q4 · 10–12</th><th style="width:16%">Nhân sự</th></tr></thead><tbody id="rows"></tbody></table></div></section>
<section class="panel" id="time" hidden><div class="wrap"><div class="gantt" id="gantt"></div></div></section>
<section class="panel" id="res" hidden><div class="wrap"><table class="heat"><thead><tr><th>Nhân sự</th><th>Nhóm</th><th>Cap</th>__MONTHS__<th>Hạng mục</th></tr></thead><tbody id="heat"></tbody></table></div><p class="muted" id="gaps"></p></section>
<section class="panel" id="iss" hidden><div class="wrap"><table class="iss"><thead><tr><th>Mức</th><th>Đối tượng</th><th>Nội dung</th></tr></thead><tbody id="issues"></tbody></table></div></section>
</main><script>
const A=__DATA__;
const $=x=>document.getElementById(x),esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
$('sub').textContent=`As of ${A.as_of}${A.version?' · V'+A.version:''} · ${A.counts.items} hạng mục · ${A.people.length} nhân sự`;
const st=[['Hạng mục',A.counts.items],['Có nhân sự',A.counts.staffed],['Có lịch',A.counts.scheduled],['Có ngày chi tiết',A.counts.dated],['Nhân sự được phân công',A.counts.people_assigned+'/'+A.counts.people],['Quá tải',A.counts.overloaded,A.counts.overloaded>0],['Lỗi / cảnh báo',A.counts.errors+' / '+A.counts.warnings,A.counts.errors>0]];
$('stats').innerHTML=st.map(([k,v,b])=>`<div class="stat${b?' bad':''}"><span>${k}</span><b>${v}</b></div>`).join('');
A.people.forEach(p=>$('fp').insertAdjacentHTML('beforeend',`<option>${esc(p.name)}</option>`));
Object.entries(A.groups).forEach(([g,l])=>$('fg').insertAdjacentHTML('beforeend',`<option value="${esc(g)}">${esc(g+' · '+l)}</option>`));
function rows(){const q=$('q').value.toLowerCase(),p=$('fp').value,g=$('fg').value,pr=$('fpr').value;return A.rows.filter(r=>{const s=r.staff.map(x=>x.name);const hay=[r.id,r.name,r.dependency,r.note,...r.quarters.map(x=>x.text),...r.projects.map(x=>x.code),...s].join(' ').toLowerCase();return hay.includes(q)&&(!p||(p==='__none'?!s.length:s.includes(p)))&&(!g||r.group===g)&&(!pr||r.priority===pr)})}
const pct=a=>a==null?'?':a+'%';
function road(){let h='',last=null;for(const r of rows()){if(r.group!==last){last=r.group;h+=`<tr class="g"><td colspan="6">${esc(r.group+' · '+r.group_label)}</td></tr>`}
h+=`<tr><td><b>${esc(r.id)} · ${esc(r.name)}</b> <span class="pr ${esc(r.priority)}">${esc(r.priority)}</span><div class="muted">${esc(r.status)}${r.flag?' · '+esc(r.flag):''}</div>${r.projects.map(p=>`<span class="chip">${esc(p.code)}${p.stage?' · '+esc(p.stage):''}</span>`).join('')}${r.projects.length&&r.mapping==='proposed'?'<div class="muted">gắn dự án: đề xuất</div>':''}<div class="muted">${esc(r.dependency)}</div></td>`+
r.quarters.map(q=>`<td>${q.active?`<div class="q">${esc(q.text||'(có lịch)')}${q.explicit?`<div class="d">${esc(q.start)} → ${esc(q.end)}</div>`:''}</div>`:'<div class="q empty">—</div>'}</td>`).join('')+
`<td>${r.staff.length?r.staff.map(s=>`<span class="chip">${esc(s.name)} · ${pct(s.alloc)}${s.role?' · '+esc(s.role):''}</span>`).join(''):'<span class="chip none">Chưa phân công</span>'}${r.milestones.map(m=>`<div class="d">◆ ${esc(m.date)} ${esc(m.title)}</div>`).join('')}</td></tr>`}
$('rows').innerHTML=h||'<tr><td colspan="6">Không có hạng mục khớp bộ lọc</td></tr>'}
const Y=A.year,yd=d=>{const t=new Date(d+'T00:00:00'),s=new Date(Y,0,1),e=new Date(Y+1,0,1);return Math.max(0,Math.min(1,(t-s)/(e-s)))*100};
function time(){let h='<div class="gh"><div>Hạng mục</div>'+Array.from({length:12},(_,i)=>`<div>T${String(i+1).padStart(2,'0')}</div>`).join('')+'</div>',last=null;
for(const r of rows()){if(r.group!==last){last=r.group;h+=`<div class="gsec">${esc(r.group+' · '+r.group_label)}</div>`}
const bars=r.quarters.filter(q=>q.active).map(q=>{const a=yd(q.bar_start),b=yd(q.bar_end)+100/365;return `<div class="bar ${esc(r.priority)||'x'}" style="left:${a}%;width:${Math.max(b-a,1)}%" title="${esc('Q'+q.q+': '+q.text+(q.explicit?' ('+q.start+' → '+q.end+')':''))}">${esc(q.text||'Q'+q.q)}</div>`}).join('')+r.milestones.map(m=>`<div class="ms" style="left:calc(${yd(m.date)}% - 7px)" title="${esc(m.date+' '+m.title)}"></div>`).join('');
h+=`<div class="row"><div class="lab"><b>${esc(r.id)}</b> ${esc(r.name)}<div class="muted">${esc(r.staff.map(s=>s.name).join(', ')||'Chưa phân công')}</div></div><div class="lane">${bars||'<span class="muted" style="padding:8px;display:block">Chưa lên lịch</span>'}</div></div>`}
$('gantt').innerHTML=h}
function res(){const p=$('fp').value;$('heat').innerHTML=A.people.filter(x=>!p||p==='__none'?(!p||!x.assignments.length):x.name===p).map(x=>{const un=new Set(x.assignments.filter(a=>a.alloc==null).flatMap(a=>a.months));return `<tr><td><b>${esc(x.name)}</b></td><td>${esc(x.group)}</td><td>${x.capacity}</td>`+x.load.map((v,i)=>{const c=v===0?'h0':v>x.capacity?'h3':v>80?'h2':'h1';return `<td class="${c}">${v?v:(un.has(i+1)?'?':'·')}${v&&un.has(i+1)?'+?':''}</td>`}).join('')+`<td>${x.assignments.map(a=>`<span class="chip" title="${esc(a.name)}">${esc(a.item)} ${pct(a.alloc)}</span>`).join('')||'<span class="chip none">—</span>'}</td></tr>`}).join('');
const un=A.rows.filter(r=>!r.staff.length).map(r=>r.id+' '+r.name);$('gaps').textContent='Hạng mục chưa có nhân sự: '+(un.join('; ')||'không có')+(A.open_positions.length?' · Vị trí dự kiến: '+A.open_positions.join('; '):'')}
function iss(){$('issues').innerHTML=A.issues.map(i=>`<tr><td class="${i.level}">${i.level}</td><td>${esc(i.ref)}</td><td>${esc(i.msg)}</td></tr>`).join('')||'<tr><td colspan="3">Không có vấn đề</td></tr>'}
function all(){road();time();res();iss()}
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#tabs button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.panel').forEach(p=>p.hidden=p.id!==b.dataset.t)});
['q','fp','fg','fpr'].forEach(i=>$(i).addEventListener('input',all));
$('csv').onclick=()=>{const out=[['ID','Hạng mục','Nhóm','Ưu tiên','Trạng thái','Dự án',...[1,2,3,4].flatMap(q=>['Q'+q,'Q'+q+' bắt đầu','Q'+q+' kết thúc']),'Nhân sự','Phụ thuộc']];for(const r of rows())out.push([r.id,r.name,r.group,r.priority,r.status,r.projects.map(p=>p.code).join('; '),...r.quarters.flatMap(q=>[q.text,q.start,q.end]),r.staff.map(s=>s.name+' '+pct(s.alloc)).join('; '),r.dependency]);const qv=v=>'"'+String(v??'').replace(/^[=+@-]/,"'$&").replaceAll('"','""')+'"';const u=URL.createObjectURL(new Blob(['\\ufeff'+out.map(r=>r.map(qv).join(',')).join('\\r\\n')],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='PPJ_Roadmap_'+Y+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
all();
</script></html>
"""


def render_html(a: dict) -> str:
    data = json.dumps(a, ensure_ascii=False, sort_keys=True).replace("</", "<\\/")
    months = "".join(f"<th>T{m:02d}</th>" for m in range(1, 13))
    return (HTML_TEMPLATE.replace("__TITLE__", _html.escape(a["title"])).replace("__MONTHS__", months)
            .replace("__DATA__", data))


def _write_if_changed(path: Path, text: str, dry: bool) -> str:
    data = text.encode("utf-8")
    if path.exists():
        cur = path.read_bytes()
        if cur == data:
            return "unchanged"
        if path.suffix == ".canvas":
            try:
                if json.loads(cur.decode("utf-8-sig")) == json.loads(text):
                    return "unchanged"
            except ValueError:
                pass
    if not dry:
        write_atomic(path, data)
    return "written"


def render(years: list[int] | None = None, dry: bool = False) -> dict:
    years = years or plan_years()
    roster, snap = Roster(), snapshot_projects()
    analyses, files = [], {}
    for y in years:
        plan = Plan(y)
        if not plan.meta_path.exists():
            raise PPEError(f"no plan for {y}: run `plan init --year {y}`")
        a = analyse(plan, roster, snap)
        analyses.append(a)
        outs = {plan.views / f"00_ROADMAP_{y}.md": render_roadmap_md(a),
                plan.views / f"01_TIMELINE_{y}.md": render_timeline_md(a),
                plan.views / f"02_RESOURCE_{y}.md": render_resource_md(a),
                plan.views / f"PPJ_Roadmap_{y}.html": render_html(a),
                CANVAS_DIR / f"PPJ_Roadmap_{y}.canvas": render_canvas(a)}
        for p, t in outs.items():
            json.loads(t) if p.suffix == ".canvas" else None
            files[rel(p)] = _write_if_changed(p, t, dry)
    if years:
        files[rel(HOME)] = _write_if_changed(HOME, render_home_md(analyses), dry)
    return {"result": "RENDERED" if not dry else "DRY_RUN", "files": files,
            "counts": {a["year"]: a["counts"] for a in analyses}}


def source_signature() -> tuple:
    """(path, mtime) of every planning source file plus the snapshot; used by the watcher."""
    sig = []
    if PLAN_DIR.exists():
        cands = [ROSTER] + list(PLAN_DIR.glob("*/PLAN_*.md")) + list(PLAN_DIR.glob("*/Items/*.md"))
        for p in sorted(cands):
            try:
                sig.append((str(p), p.stat().st_mtime_ns))
            except FileNotFoundError:
                pass
    try:
        sig.append(("snapshot", SNAPSHOT_JSON.stat().st_mtime_ns))
    except FileNotFoundError:
        pass
    return tuple(sig)
