"""`ppj_engine.py plan ...` operations. Every mutation edits the source notes, then re-renders the views."""
from __future__ import annotations

import json
import re
from pathlib import Path

from .core import PPEError, rel
from . import planning as P

BODY_SECTIONS = ["Kế hoạch gốc", "Bối cảnh / giá trị", "Đầu ra đề xuất", "Điều kiện / đo lường"]


def _years(a) -> list[int]:
    return [a.year] if getattr(a, "year", None) else P.plan_years()


def _year(a) -> int:
    if getattr(a, "year", None):
        return a.year
    ys = P.plan_years()
    if len(ys) == 1:
        return ys[0]
    raise PPEError("--year is required (plans: " + ", ".join(map(str, ys)) + ")")


def _finish(res: dict, year: int, dry: bool) -> dict:
    if dry:
        res["render"] = "skipped (dry-run)"
    else:
        changed = [k.rsplit("/", 1)[-1] for k, v in P.render([year])["files"].items() if v == "written"]
        res["views_updated"] = "; ".join(changed) if changed else "none"
    return res


def _quarter(q: str) -> int:
    m = re.fullmatch(r"[Qq]?([1-4])", q.strip())
    if not m:
        raise PPEError(f"quarter must be Q1..Q4, got {q!r}")
    return int(m.group(1))


def _date(v: str | None, what: str) -> str:
    v = (v or "").strip()
    if v and not P.DATE_RE.match(v):
        raise PPEError(f"{what} must be YYYY-MM-DD, got {v!r}")
    return v


def _resolve_project(ident: str) -> str:
    snap = P.snapshot_projects()
    ident = P.link_target(ident)
    if ident in snap:
        return ident
    folded = {P.fold(c): c for c in snap}
    if P.fold(ident) in folded:
        return folded[P.fold(ident)]
    try:
        from .index import resolve
        code = resolve(ident)
        if code in snap:
            return code
    except Exception:  # index unavailable: fall back to a substring match on codes
        pass
    hits = [c for c in snap if P.fold(ident) in P.fold(c)]
    if len(hits) == 1:
        return hits[0]
    if hits:
        raise PPEError(f"project {ident!r} is ambiguous: {hits}")
    raise PPEError(f"project {ident!r} not found in the portfolio snapshot; register it first (ppj-project-onboarding) "
                   "or pass the canonical code")


# ------------------------------------------------------------------ init / groups / people
def cmd_init(a) -> dict:
    plan = P.Plan(a.year)
    if not plan.meta:
        plan.meta = {"type": "ppj_plan", "year": a.year, "title": a.title or f"PPJ Roadmap {a.year}",
                     "version": a.version or "1.0", "as_of": a.as_of or P._dt.date.today().isoformat(),
                     "source": a.source or "", "groups": [], "governance": [], "tags": ["ppj/planning"]}
        plan.meta_body = (f"# {plan.meta['title']}\n\nGhi chú kế hoạch năm (tự do). Nhóm (groups) và câu trả lời quản trị "
                          "(governance) nằm trong Properties ở trên.\n")
    res = {"plan": plan.write_meta(a.dry_run)}
    if not P.ROSTER.exists():
        r = P.Roster()
        r.meta = {"type": "ppj_team_roster", "as_of": plan.meta["as_of"], "groups": [], "people": [],
                  "open_positions": [], "tags": ["ppj/planning"]}
        r.body = ("# PPJ Team Roster\n\nMỗi dòng `people`: `Họ tên | Nhóm | capacity %` (100 = toàn thời gian cho "
                  "danh mục dự án). Sửa trực tiếp trong Properties; tên phải khớp với `staff` trong các hạng mục.\n")
        res["roster"] = r.write(a.dry_run)
    return _finish({"result": "OK", **res}, a.year, a.dry_run)


def cmd_group(a) -> dict:
    plan = P.Plan(_year(a))
    groups = plan.groups()
    if a.remove:
        groups.pop(a.id, None)
    else:
        groups[a.id] = a.label or groups.get(a.id, a.id)
    plan.meta["groups"] = [f"{k} | {v}" for k, v in groups.items()]
    return _finish({"result": "OK", "plan": plan.write_meta(a.dry_run), "groups": plan.meta["groups"]}, plan.year, a.dry_run)


def cmd_person(a) -> dict:
    r = P.Roster()
    hit = r.resolve(a.name)
    if a.remove:
        if not hit:
            raise PPEError(f"person {a.name!r} not in roster")
        r.people.remove(hit)
        action = "removed"
    elif hit:
        if a.group:
            hit["group"] = a.group
        if a.capacity is not None:
            hit["capacity"] = a.capacity
        action = "updated"
    else:
        if not a.group:
            raise PPEError("--group is required for a new person")
        r.people.append({"name": a.name.strip(), "group": a.group, "capacity": 100 if a.capacity is None else a.capacity})
        action = "added"
    groups = P._list(r.meta.get("groups"))
    for p in r.people:
        if p["group"] and p["group"] not in groups:
            groups.append(p["group"])
    r.meta["groups"] = groups
    res = {"result": "OK", "person": action, "roster": r.write(a.dry_run)}
    for y in P.plan_years():
        if not a.dry_run:
            P.render([y])
    return res


# ------------------------------------------------------------------ items
def _new_item(plan: P.Plan, name: str, seq: int | None = None) -> dict:
    seq = seq or plan.next_seq()
    iid = P.item_id(plan.year, seq)
    if any(P._str(i.get("id")) == iid for i in plan.items):
        raise PPEError(f"{iid} already exists")
    it = {"type": "ppj_plan_item", "plan": plan.year, "id": iid, "seq": seq, "name": name.strip(), "group": "",
          "priority": "", "status": "Proposed", "projects": [], "project_mapping": "none", "dependency": "",
          "quarter_flag": ""}
    for q in range(1, 5):
        it[f"q{q}"], it[f"q{q}_start"], it[f"q{q}_end"] = "", "", ""
    it.update({"staff": [], "milestones": [], "note": "", "tags": [f"ppj/plan-{plan.year}"],
               "_body": f"# {iid} · {name.strip()}\n\n## Ghi chú planning\n\n"})
    plan.items.append(it)
    return it


def cmd_add(a) -> dict:
    plan = P.Plan(_year(a))
    if not plan.meta:
        raise PPEError(f"no plan for {plan.year}: run `plan init --year {plan.year}`")
    code = _resolve_project(a.project) if a.project else ""
    snap = P.snapshot_projects().get(code, {}) if code else {}
    name = a.name or code
    if not name:
        raise PPEError("--name or --project is required")
    if code and any(code in [P.link_target(x) for x in P._list(i.get("projects"))] for i in plan.items) and not a.force:
        owner = [i["id"] for i in plan.items if code in [P.link_target(x) for x in P._list(i.get("projects"))]]
        raise PPEError(f"{code} is already in plan item(s) {owner}; use `plan link` or --force")
    it = _new_item(plan, name)
    if code:
        it["projects"], it["project_mapping"] = [f"[[{code}]]"], "confirmed"
        outcome = snap.get("outcome") or ""
        it["_body"] += f"Dự án: [[{code}]] · stage {snap.get('delivery_stage', '')} · {snap.get('domain', '')}\n\n" \
                       + (f"Outcome: {outcome}\n" if outcome else "")
    if a.group:
        if a.group not in plan.groups():
            raise PPEError(f"group {a.group!r} not in plan; add it with `plan group --id {a.group} --label ...`")
        it["group"] = a.group
    if a.priority:
        it["priority"] = a.priority
    elif snap.get("priority") in P.PRIORITIES:
        it["priority"] = snap["priority"]
    if a.dependency:
        it["dependency"] = a.dependency
    st = plan.write_item(it, a.dry_run)
    return _finish({"result": "OK", "item": it["id"], "file": rel(it.get("_path") or plan.items_dir / "?"), "write": st},
                   plan.year, a.dry_run)


def cmd_link(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    code = _resolve_project(a.project) if not a.remove else P.link_target(a.project)
    cur = [P.link_target(x) for x in P._list(it.get("projects"))]
    if a.remove:
        cur = [c for c in cur if c != code]
    elif code not in cur:
        cur.append(code)
    it["projects"] = [f"[[{c}]]" for c in cur]
    prev = P._str(it.get("project_mapping"))
    if not cur:
        it["project_mapping"] = "none"
    elif a.confirm:
        it["project_mapping"] = "confirmed"
    elif not a.remove:
        it["project_mapping"] = "confirmed" if prev == "confirmed" else "proposed"
    return _finish({"result": "OK", "item": it["id"], "projects": cur, "mapping": it["project_mapping"],
                    "write": plan.write_item(it, a.dry_run)}, plan.year, a.dry_run)


def cmd_schedule(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    q = _quarter(a.quarter)
    if a.clear:
        it[f"q{q}"], it[f"q{q}_start"], it[f"q{q}_end"] = "", "", ""
    else:
        if a.text is not None:
            it[f"q{q}"] = a.text
        if a.start is not None:
            it[f"q{q}_start"] = _date(a.start, "--start")
        if a.end is not None:
            it[f"q{q}_end"] = _date(a.end, "--end")
        qa, qb = P.quarter_bounds(plan.year, q)
        for k in ("start", "end"):
            v = P._str(it.get(f"q{q}_{k}"))
            if v and not qa <= v <= qb:
                raise PPEError(f"Q{q} {k} {v} is outside {qa}..{qb}; split work across quarters")
        if P._str(it.get(f"q{q}_start")) and P._str(it.get(f"q{q}_end")) and it[f"q{q}_start"] > it[f"q{q}_end"]:
            raise PPEError("start is after end")
    return _finish({"result": "OK", "item": it["id"], "quarter": f"Q{q}", "write": plan.write_item(it, a.dry_run)},
                   plan.year, a.dry_run)


def cmd_assign(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    person = P.Roster().resolve(a.person)
    if not person:
        raise PPEError(f"{a.person!r} not in roster; add with `plan person --name ... --group ...`")
    alloc = None
    if a.alloc not in (None, "", "?"):
        try:
            alloc = int(float(str(a.alloc).rstrip("%")))
        except ValueError:
            raise PPEError("--alloc must be 0-100 or ?")
        if not 0 <= alloc <= 100:
            raise PPEError("--alloc must be 0-100")
    staff = [P.parse_staff(x) for x in P._list(it.get("staff"))]
    hit = next((s for s in staff if P.fold(s["name"]) == P.fold(person["name"])), None)
    if hit:
        if a.alloc is not None:
            hit["alloc"] = alloc
        for k, v in (("role", a.role), ("from", a.start), ("to", a.end)):
            if v is not None:
                hit[k] = _date(v, k) if k != "role" else v
        action = "updated"
    else:
        staff.append({"name": person["name"], "alloc": alloc, "role": a.role or "",
                      "from": _date(a.start, "--from"), "to": _date(a.end, "--to")})
        action = "assigned"
    it["staff"] = [P.format_staff(s) for s in staff]
    return _finish({"result": "OK", "item": it["id"], "person": person["name"], "action": action,
                    "write": plan.write_item(it, a.dry_run)}, plan.year, a.dry_run)


def cmd_unassign(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    before = P._list(it.get("staff"))
    it["staff"] = [x for x in before if P.fold(P.parse_staff(x)["name"]) != P.fold(a.person)]
    if len(it["staff"]) == len(before):
        raise PPEError(f"{a.person!r} is not assigned to {it['id']}")
    return _finish({"result": "OK", "item": it["id"], "write": plan.write_item(it, a.dry_run)}, plan.year, a.dry_run)


def cmd_milestone(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    d = _date(a.date, "--date")
    ms = P._list(it.get("milestones"))
    if a.remove:
        ms = [m for m in ms if not m.startswith(d)]
    else:
        ms = sorted(set(ms) | {f"{d} | {a.title or 'Milestone'}"})
    it["milestones"] = ms
    return _finish({"result": "OK", "item": it["id"], "milestones": ms, "write": plan.write_item(it, a.dry_run)},
                   plan.year, a.dry_run)


SETTABLE = {"name", "group", "priority", "status", "dependency", "note", "quarter_flag"}


def cmd_set(a) -> dict:
    plan = P.Plan(_year(a))
    it = plan.find(a.item)
    if a.field not in SETTABLE:
        raise PPEError(f"--field must be one of {sorted(SETTABLE)}")
    if a.field == "status" and a.value not in P.STATUSES:
        raise PPEError(f"status must be one of {P.STATUSES}")
    if a.field == "priority" and a.value not in P.PRIORITIES + [""]:
        raise PPEError(f"priority must be one of {P.PRIORITIES}")
    if a.field == "group" and a.value not in plan.groups():
        raise PPEError(f"group {a.value!r} not in plan")
    it[a.field] = a.value
    return _finish({"result": "OK", "item": it["id"], a.field: a.value, "write": plan.write_item(it, a.dry_run)},
                   plan.year, a.dry_run)


# ------------------------------------------------------------------ check / render / show
def cmd_check(a) -> dict:
    roster, snap = P.Roster(), P.snapshot_projects()
    out, code = {}, 0
    for y in _years(a):
        an = P.analyse(P.Plan(y), roster, snap)
        c = an["counts"]
        out[f"plan_{y}"] = (f"{c['items']} items, {c['staffed']} staffed, {c['scheduled']} scheduled, "
                            f"{c['people_assigned']}/{c['people']} people assigned, {c['overloaded']} overloaded, "
                            f"{c['errors']} errors, {c['warnings']} warnings")
        lines = [f"{i['level']} | {i['ref']} | {i['msg']}" for i in an["issues"] if a.all or i["level"] != "INFO"]
        out[f"issues_{y}"] = ("\n  " + "\n  ".join(lines)) if lines else "none"
        code |= 1 if c["errors"] else 0
    return {"result": "FAIL" if code else "PASS", **out, "_code": code}


def cmd_render(a) -> dict:
    return P.render(_years(a) or None, dry=a.dry_run)


def cmd_show(a) -> dict:
    year = _year(a)
    an = P.analyse(P.Plan(year), P.Roster(), P.snapshot_projects())
    if a.person:
        p = P.Roster().resolve(a.person)
        if not p:
            raise PPEError(f"{a.person!r} not in roster")
        rec = next(x for x in an["people"] if x["name"] == p["name"])
        return {"person": rec["name"], "group": rec["group"], "capacity": rec["capacity"],
                "load_by_month": dict(zip([f"T{m:02d}" for m in range(1, 13)], rec["load"])),
                "overloaded_months": rec["over"],
                "assignments": [f"{x['item']} {x['name']} | {'?' if x['alloc'] is None else x['alloc']}% | "
                                f"months {x['months']}" for x in rec["assignments"]]}
    plan = P.Plan(year)
    it = plan.find(a.item)
    row = next(r for r in an["rows"] if r["id"] == it["id"])
    return {k: row[k] for k in ("id", "name", "group", "priority", "status", "dependency", "months")} | {
        "projects": [f"{p['code']} ({p['stage']})" for p in row["projects"]],
        "quarters": [f"Q{q['q']}: {q['text']} {q['start']}..{q['end']}".strip() for q in row["quarters"] if q["active"]],
        "staff": [P.format_staff(s) for s in row["staff"]], "file": rel(it["_path"])}


# ------------------------------------------------------------------ import
def _raw_js_value(text: str, name: str):
    m = re.search(r"\b" + re.escape(name) + r"\s*=\s*", text)
    if not m:
        raise PPEError(f"{name}= not found in the HTML")
    val, _ = json.JSONDecoder().raw_decode(text, m.end())
    return val


def parse_roadmap_html(path: Path) -> dict:
    """Extract the data literals of a PPJ Roadmap HTML (V2.x). Parsed as JSON only - nothing is executed."""
    text = path.read_text(encoding="utf-8")
    out = {"BASE": _raw_js_value(text, "BASE"), "PEOPLE": _raw_js_value(text, "PEOPLE")}
    for k in ("ANSWERS", "LETTERS"):
        try:
            out[k] = _raw_js_value(text, k)
        except PPEError:
            out[k] = []
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    out["title"] = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    m = re.search(r"\bV(\d+(?:\.\d+)+)\b", text)
    out["version"] = m.group(1) if m else ""
    return out


def _item_by_seq(plan: P.Plan, seq: int) -> dict | None:
    return next((i for i in plan.items if int(i.get("seq") or 0) == seq), None)


def cmd_import(a) -> dict:
    year = a.year
    plan = P.Plan(year)
    dry = not a.apply
    changes: list[str] = []
    if a.html:
        src = parse_roadmap_html(Path(a.html))
        if not plan.meta:
            plan.meta = {"type": "ppj_plan", "year": year, "title": f"PPJ Roadmap {year}", "version": src["version"] or "1.0",
                         "as_of": a.as_of or P._dt.date.today().isoformat(), "source": Path(a.html).name,
                         "groups": [], "governance": [], "tags": ["ppj/planning"]}
            plan.meta_body = f"# PPJ Roadmap {year}\n\nNạp từ `{Path(a.html).name}`. Ghi chú kế hoạch năm (tự do).\n"
            changes.append(f"plan PLAN_{year}.md created")
        else:
            plan.meta["source"] = Path(a.html).name
            if src["version"]:
                plan.meta["version"] = src["version"]
            if a.as_of:
                plan.meta["as_of"] = a.as_of
        groups = plan.groups()
        for g in sorted({int(b.get("g", 0)) for b in src["BASE"]}):
            gid = f"G{g + 1}"
            if gid not in groups:
                groups[gid] = f"Nhóm {g + 1}"
                changes.append(f"group {gid} added (đặt tên bằng `plan group --id {gid} --label ...`)")
        plan.meta["groups"] = [f"{k} | {v}" for k, v in groups.items()]
        if src["ANSWERS"]:
            letters = src["LETTERS"] + [""] * len(src["ANSWERS"])
            plan.meta["governance"] = [f"G{i + 1:02d} | {letters[i]} | {ans}" for i, ans in enumerate(src["ANSWERS"])]
        changes.append(f"plan meta: {plan.write_meta(dry)}")
        # roster
        r = P.Roster()
        if not r.meta:
            r.meta = {"type": "ppj_team_roster", "as_of": plan.meta.get("as_of"), "groups": [], "people": [],
                      "open_positions": [], "tags": ["ppj/planning"]}
            r.body = ("# PPJ Team Roster\n\nMỗi dòng `people`: `Họ tên | Nhóm | capacity %`. Sửa trong Properties; tên phải "
                      "khớp `staff` trong hạng mục.\n")
        groups_r = P._list(r.meta.get("groups"))
        for grp, names in src["PEOPLE"].items():
            if grp not in groups_r:
                groups_r.append(grp)
            for n in names:
                if not r.resolve(n):
                    r.people.append({"name": n, "group": grp, "capacity": 100})
                    changes.append(f"person + {n} ({grp})")
        r.meta["groups"] = groups_r
        changes.append(f"roster: {r.write(dry)}")
        # items
        for b in src["BASE"]:
            seq = int(b["id"])
            it = _item_by_seq(plan, seq)
            if it and not a.update_existing:
                changes.append(f"{it['id']} exists - kept (use --update-existing to refresh quarter text)")
                continue
            if not it:
                it = _new_item(plan, b["name"], seq)
                parts = b.get("parts") or {}
                body = [f"# {it['id']} · {b['name']}", ""]
                for k in BODY_SECTIONS + [k for k in parts if k not in BODY_SECTIONS]:
                    if parts.get(k):
                        body += [f"## {k}", "", parts[k], ""]
                orig = b.get("original") or []
                if any(orig):
                    body += ["## Mốc quý gốc (nguồn)", ""] + [f"- Q{i + 1}: {v or '—'}" for i, v in enumerate(orig)] + [""]
                body += ["## Ghi chú planning", ""]
                it["_body"] = "\n".join(body) + "\n"
            it["name"] = b["name"]
            it["group"] = f"G{int(b.get('g', 0)) + 1}"
            it["priority"] = b.get("p", "") or it.get("priority", "")
            it["dependency"] = b.get("dep", "")
            for q in range(1, 5):
                it[f"q{q}"] = (b.get("q") or ["", "", "", ""])[q - 1]
            changes.append(f"{it['id']} {b['name']}: {plan.write_item(it, dry)}")
    if a.backup_json:
        data = json.loads(Path(a.backup_json).read_text(encoding="utf-8"))
        rows = data.get("rows")
        if not isinstance(rows, list):
            raise PPEError("backup JSON has no rows[]")
        roster = P.Roster()
        for row in rows:
            it = _item_by_seq(plan, int(row["id"]))
            if not it:
                changes.append(f"row {row['id']}: no plan item - skipped (import the HTML first)")
                continue
            before = P.dump_frontmatter({k: v for k, v in it.items() if not k.startswith("_")}, P.ITEM_KEYS)
            q = row.get("q") or []
            dates = row.get("dates") or []
            for i in range(4):
                if i < len(q):
                    it[f"q{i + 1}"] = q[i]
                if i < len(dates):
                    it[f"q{i + 1}_start"] = dates[i].get("start", "")
                    it[f"q{i + 1}_end"] = dates[i].get("end", "")
            old = {P.fold(s["name"]): s for s in map(P.parse_staff, P._list(it.get("staff")))}
            staff = []
            for n in row.get("staff") or []:
                person = roster.resolve(n)
                if not person:
                    changes.append(f"{it['id']}: unknown person {n!r} skipped")
                    continue
                staff.append(old.get(P.fold(person["name"])) or {"name": person["name"], "alloc": None})
            it["staff"] = [P.format_staff(s) for s in staff]
            if row.get("note"):
                it["note"] = row["note"]
            after = P.dump_frontmatter({k: v for k, v in it.items() if not k.startswith("_")}, P.ITEM_KEYS)
            if before != after:
                changes.append(f"{it['id']}: {plan.write_item(it, dry)}")
    if not a.html and not a.backup_json:
        raise PPEError("--html or --backup-json is required")
    res = {"result": "DRY_RUN" if dry else "APPLIED", "changes": changes}
    if not dry:
        _finish(res, year, False)
    else:
        res["next"] = "re-run with --apply"
    return res


# ------------------------------------------------------------------ parser wiring
def register(sub, out_parent) -> None:
    pl = sub.add_parser("plan", help="portfolio planning: roadmap items, staffing, timeline")
    ps = pl.add_subparsers(dest="plan_cmd", required=True)

    def sp(name, fn, help_=""):
        p = ps.add_parser(name, parents=[out_parent], help=help_)
        p.add_argument("--year", type=int)
        p.add_argument("--dry-run", action="store_true")
        p.set_defaults(plan_fn=fn)
        return p

    p = sp("init", cmd_init, "create the year plan and the roster")
    p.add_argument("--title"); p.add_argument("--version"); p.add_argument("--as-of"); p.add_argument("--source")
    p = sp("import", cmd_import, "load a PPJ Roadmap HTML (V2.x) and/or its backup JSON (dry-run unless --apply)")
    p.add_argument("--html"); p.add_argument("--backup-json"); p.add_argument("--as-of")
    p.add_argument("--update-existing", action="store_true"); p.add_argument("--apply", action="store_true")
    p = sp("group", cmd_group, "add / rename / remove a plan group")
    p.add_argument("--id", required=True); p.add_argument("--label"); p.add_argument("--remove", action="store_true")
    p = sp("person", cmd_person, "add / update / remove a person in the roster")
    p.add_argument("--name", required=True); p.add_argument("--group"); p.add_argument("--capacity", type=int)
    p.add_argument("--remove", action="store_true")
    p = sp("add", cmd_add, "load a new item (optionally from a registered project)")
    p.add_argument("--name"); p.add_argument("--project"); p.add_argument("--group"); p.add_argument("--priority")
    p.add_argument("--dependency"); p.add_argument("--force", action="store_true")
    p = sp("link", cmd_link, "attach / detach a registered project to an item")
    p.add_argument("--item", required=True); p.add_argument("--project", required=True)
    p.add_argument("--confirm", action="store_true"); p.add_argument("--remove", action="store_true")
    p = sp("schedule", cmd_schedule, "set quarter text and dates")
    p.add_argument("--item", required=True); p.add_argument("--quarter", required=True); p.add_argument("--text")
    p.add_argument("--start"); p.add_argument("--end"); p.add_argument("--clear", action="store_true")
    p = sp("assign", cmd_assign, "assign a person (allocation %, role, window)")
    p.add_argument("--item", required=True); p.add_argument("--person", required=True); p.add_argument("--alloc")
    p.add_argument("--role"); p.add_argument("--from", dest="start"); p.add_argument("--to", dest="end")
    p = sp("unassign", cmd_unassign)
    p.add_argument("--item", required=True); p.add_argument("--person", required=True)
    p = sp("milestone", cmd_milestone)
    p.add_argument("--item", required=True); p.add_argument("--date", required=True); p.add_argument("--title")
    p.add_argument("--remove", action="store_true")
    p = sp("set", cmd_set, "set name/group/priority/status/dependency/note/quarter_flag")
    p.add_argument("--item", required=True); p.add_argument("--field", required=True); p.add_argument("--value", default="")
    p = sp("check", cmd_check, "validate plans; exit 1 on errors")
    p.add_argument("--all", action="store_true", help="include INFO lines")
    sp("render", cmd_render, "regenerate views (the watcher does this automatically)")
    p = sp("show", cmd_show, "one item or one person's load")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--item"); g.add_argument("--person")
    pl.set_defaults(fn=run)


def run(a) -> tuple[dict, int]:
    res = a.plan_fn(a)
    code = res.pop("_code", 0)
    return res, code
