"""Portfolio integration adapters.

Each adapter is a pure function: current file text -> new file text, idempotent
(returns the input unchanged when the project is already present). They edit the
smallest possible region: one table row, one canvas node line, one counter. No adapter
re-serializes a whole Canvas or Markdown file.
"""
from __future__ import annotations

import json
import re
from typing import Any

from .core import PPEError, md_cell, split_table_row

import ppj_canvas_state_lib as L  # existing vault library (card text, signatures, stable ids, config)


# ---------------------------------------------------------------- generic helpers
def table_rows(lines: list[str], header_prefix: str) -> tuple[int, int]:
    """Return (first_row_index, end_index_exclusive) of the table whose header starts with header_prefix."""
    for i, line in enumerate(lines):
        if line.startswith(header_prefix):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            return i + 2, j
    raise PPEError(f"table not found: {header_prefix[:60]}")


def insert_table_row(text: str, header_prefix: str, code: str, row: str,
                     before: callable | None = None) -> str:
    lines = text.split("\n")
    start, end = table_rows(lines, header_prefix)
    for k in range(start, end):
        if split_table_row(lines[k])[0].strip("` ") == code:
            return text  # idempotent
    pos = end
    if before:
        for k in range(start, end):
            if before(split_table_row(lines[k])):
                pos = k
                break
    lines.insert(pos, row)
    return "\n".join(lines)


def json_string_replace(file_text: str, old: str, new: str) -> str:
    """Replace one JSON string literal in a serialized file without re-serializing the file."""
    for ascii_flag in (False, True):
        o = json.dumps(old, ensure_ascii=ascii_flag)
        if file_text.count(o) == 1:
            return file_text.replace(o, json.dumps(new, ensure_ascii=ascii_flag))
    raise PPEError("could not locate a unique JSON string to update")


def node_line_index(lines: list[str], node_id: str) -> int:
    hits = [i for i, l in enumerate(lines) if re.search(r'"id"\s*:\s*"' + re.escape(node_id) + '"', l)]
    if len(hits) != 1:
        raise PPEError(f"canvas node line for {node_id} not unique ({len(hits)}); file is not one-node-per-line")
    return hits[0]


def insert_node_after(file_text: str, node: dict, anchor_id: str) -> str:
    lines = file_text.split("\n")
    i = node_line_index(lines, anchor_id)
    anchor = lines[i]
    if not anchor.rstrip().endswith(","):
        raise PPEError("anchor node is the last node; refusing to rewrite list punctuation")
    indent = re.match(r"\s*", anchor).group(0)
    compact = '":"' in anchor or '","' in anchor
    js = json.dumps(node, ensure_ascii=False, separators=(",", ":") if compact else (", ", ": "))
    lines.insert(i + 1, indent + js + ",")
    return "\n".join(lines)


def set_node_field(file_text: str, node_id: str, field: str, value: int) -> str:
    lines = file_text.split("\n")
    i = node_line_index(lines, node_id)
    new = re.sub(r'("' + field + r'"\s*:\s*)-?\d+', lambda m: m.group(1) + str(value), lines[i], count=1)
    lines[i] = new
    return "\n".join(lines)


def inside(n: dict, g: dict) -> bool:
    return g["x"] <= n["x"] < g["x"] + g["width"] and g["y"] <= n["y"] < g["y"] + g["height"]


# ---------------------------------------------------------------- snapshot
def snapshot_json(text: str, entry: dict, source_event: str, governance_note: str | None) -> str:
    data = json.loads(text)
    if any(p["code"] == entry["code"] for p in data["projects"]):
        return text
    # insert before the first CLOSED project to keep closed history at the bottom
    idx = next((i for i, p in enumerate(data["projects"]) if p.get("delivery_stage") == "CLOSED"), len(data["projects"]))
    data["projects"].insert(idx, entry)
    data["source_event"] = source_event
    data["last_verified"] = entry["last_verified"]
    if governance_note:
        data.setdefault("governance_exceptions", []).append(governance_note)
    out = json.dumps(data, indent=2, ensure_ascii=False)
    return out + "\n" if text.endswith("\n") else out


def snapshot_md(text: str, snapshot_after: dict, code: str, old_event: str, new_event: str,
                governance_note: str | None) -> str:
    if re.search(r"(?m)^\| " + re.escape(code) + r" \|", text):
        return text
    gen = L.snapshot_markdown(snapshot_after).split("\n")
    rows = [l for l in gen if l.startswith(f"| {code} |")]
    if len(rows) < 1:
        raise PPEError("snapshot_markdown produced no row for the project")
    stages = {p["code"]: p.get("delivery_stage") for p in snapshot_after["projects"]}
    closed = lambda cells: stages.get(cells[0].strip()) == "CLOSED"
    text = insert_table_row(text, "| Project | Domain | Delivery Stream |", code, rows[0], before=closed)
    if len(rows) > 1:
        text = insert_table_row(text, "| Canonical Code | Legacy / Alias Names |", code, rows[1], before=closed)
    if governance_note:
        lines = text.split("\n")
        try:
            h = lines.index("## Governance Exceptions")
            j = h + 1
            while j < len(lines) and (not lines[j].startswith("## ")):
                j += 1
            k = j - 1
            while k > h and not lines[k].startswith("- "):
                k -= 1
            lines.insert(k + 1, "- " + governance_note)
            text = "\n".join(lines)
        except ValueError:
            pass
    if old_event and old_event != new_event:
        text = text.replace(old_event, new_event)
    return text


# ---------------------------------------------------------------- registry tables
def registry_alias_row(text: str, p: dict, today: str) -> str:
    code = p["code"]
    row = f"| {code} | {md_cell('; '.join(p['aliases']) or '-')} | {code}.md | {code} | Registered {today} |"
    return insert_table_row(text, "| Canonical Code | Legacy / Alias Names | Current Physical File |", code, row)


def domain_matrix(text: str, p: dict, today: str) -> str:
    code = p["code"]
    r1 = (f"| {code} | {p['domain']} | {p['delivery_stream']} | {p['delivery_stage']} | {md_cell(p['lifecycle'])} | "
          f"{md_cell(p['status'])} | Registered | {today} |")
    r2 = (f"| {code} | {p['delivery_stream']} | {p['delivery_stage']} | {md_cell(p['lifecycle'])} | "
          f"{md_cell(p['status'])} | {md_cell(p['gate'])} | {today} |")
    text = insert_table_row(text, "| Canonical Project | Primary Domain | Delivery Stream |", code, r1)
    return insert_table_row(text, "| Project | Delivery Stream | Delivery Stage | Lifecycle |", code, r2)


def decision_log_row(text: str, code: str, stage: str, status: str, domain: str, today: str) -> tuple[str, str]:
    dec_id = f"DEC-{today.replace('-', '')}-REGISTER-{code.split('_v')[0].replace('_', '-')}"
    if dec_id in text:
        return text, dec_id
    row = (f"| {dec_id} | Register {code} as a canonical project ({stage} / {status}, {domain}) | {today} | "
           f"Business approval pending | {code} | [[{dec_id}]] |")
    return insert_table_row(text, "| Decision ID | Decision | Date |", dec_id, row), dec_id


def decision_note(dec_id: str, m: dict, today: str, source_event: str) -> str:
    p = m["project"]
    srcs = ", ".join(f"`{s['path']}`" for s in m["sources"]) or "none recorded"
    body = m.get("registration_decision") or (
        f"Register {p['name']} as canonical project `{p['code']}`, {p['delivery_stream']} / {p['delivery_stage']}, "
        f"status {p['status']}, Primary Domain {p['domain']}.")
    return (f"---\ntype: decision\nid: {dec_id}\ndate: {today}\nstatus: Recorded - business approval pending\n"
            f"owner: \"Registration requested through PPE manifest; business owner {p['business_owner']}\"\n"
            f"source_event: \"{source_event}\"\nproject: \"{p['code']}\"\n---\n\n# Register {p['code']}\n\n"
            f"## Decision\n\n{body}\n\n## Basis\n\n- Sources: {srcs}\n- Aliases: {', '.join(p['aliases']) or 'none'}\n"
            f"- Naming standard `<DEPARTMENT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>`; the version is a naming version.\n\n"
            f"## Not decided\n\nBusiness owner ({p['business_owner']}), technical owner ({p['technical_owner']}), "
            f"priority ({p['priority']}), approval to build, schedule, budget.\n\nRelated: [[{p['code']}]]\n")


# ---------------------------------------------------------------- executive board
STAGE_LABEL = {"UAT / PRE-GO-LIVE": "UAT", "GO-LIVE / PRODUCTION / SUPPORT": "GO-LIVE / SUPPORT"}
ATTENTION = {"on hold", "pending decision", "blocked", "waiting", "external collaboration"}


def _bump(text: str, label: str, delta: int = 1, sep: str = ": ") -> tuple[str, bool]:
    rx = re.compile(r"(" + re.escape(label) + re.escape(sep) + r")(\d+)")
    m = rx.search(text)
    if not m:
        return text, False
    return text[:m.start()] + m.group(1) + str(int(m.group(2)) + delta) + text[m.end():], True


def executive_board(file_text: str, item: dict, warnings: list[str]) -> str:
    code = item["code"]
    if f"PPJ_PROJECT_CARD:{code} " in file_text:
        return file_text
    canvas = json.loads(file_text)
    cfg = L.load_config()
    stream = next(s for s in cfg["streams"] if s["name"] == item["delivery_stream"])
    gid = stream["group_ids"][item["delivery_stage"]]
    group = next(n for n in canvas["nodes"] if n["id"] == gid)
    members = [n for n in canvas["nodes"] if n["type"] != "group" and L.center_in(n, group)]
    bottom = max((n["y"] + n["height"] for n in members), default=group["y"] + 60)
    node = {"id": L.stable_project_id(code), "type": "text", "x": group["x"] + 30, "y": bottom + 25,
            "width": 700, "height": 310, "text": L.project_card_text(item)}
    if node["y"] + node["height"] > group["y"] + group["height"]:
        warnings.append(f"lane {group.get('label')} is full; card placed below the lane edge - extend the lane by hand")
    cards = [n for n in canvas["nodes"] if "PPJ_PROJECT_CARD:" in n.get("text", "")]
    anchor = (max(members, key=lambda n: n["y"]) if members else cards[-1])["id"]
    try:
        out = insert_node_after(file_text, node, anchor)
    except PPEError:
        out = insert_node_after(file_text, node, cards[0]["id"])
    # summary counters (minimal +1 edits; missing counters are reported, not invented)
    summary = next((n for n in canvas["nodes"] if n["id"] == "ppj-executive-summary"), None)
    strip_id = "ppj-executive-summary-strip-" + ("internal" if item["delivery_stream"].startswith("INTERNAL") else "external")
    strip = next((n for n in canvas["nodes"] if n["id"] == strip_id), None)
    if summary:
        t = summary["text"]
        for label in ["Registered", "Internal" if item["delivery_stream"].startswith("INTERNAL") else "External"]:
            t, ok = _bump(t, label)
            if not ok: warnings.append(f"summary counter '{label}' not found")
        st = item["status"].lower()
        for key, cond in (("Active", st == "active"), ("Support", st == "support"), ("Closed", st == "closed"),
                          ("Attention", st in ATTENTION)):
            if cond:
                t, ok = _bump(t, key)
                if not ok: warnings.append(f"summary counter '{key}' not found")
        lbl = STAGE_LABEL.get(item["delivery_stage"], item["delivery_stage"])
        t, ok = _bump(t, "| " + lbl)
        if not ok: warnings.append(f"stage counter '{lbl}' not found")
        out = json_string_replace(out, summary["text"], t)
    if strip:
        t = strip["text"]
        t2 = re.sub(r"\| (\d+) PROJECTS", lambda m: f"| {int(m.group(1)) + 1} PROJECTS", t, count=1)
        lbl = STAGE_LABEL.get(item["delivery_stage"], item["delivery_stage"])
        t3, ok = _bump(t2, "| " + lbl, sep=" ")
        if not ok: warnings.append(f"strip counter '{lbl}' not found")
        out = json_string_replace(out, t, t3)
    return out


# ---------------------------------------------------------------- view canvases + roadmap
def view_card_text(item: dict) -> str:
    code = item["code"]
    return (f"<!-- PPJ_PORTFOLIO_VIEW_CARD:{code} -->\n\n## [[03_Projects/{code}|{code}]]\n\n"
            f"Domain: {item['domain']}\nDelivery Stream: {item['delivery_stream']}\nDelivery Stage: {item['delivery_stage']}\n"
            f"Lifecycle: {item['lifecycle']}\nStatus: {item['status']}\nPriority: {item['priority']}\nGate: {item['gate']}")


def view_canvas(file_text: str, item: dict, group_label: str, warnings: list[str]) -> str:
    code = item["code"]
    if f"PPJ_PORTFOLIO_VIEW_CARD:{code} " in file_text:
        return file_text
    canvas = json.loads(file_text)
    g = next((n for n in canvas["nodes"] if n["type"] == "group" and n.get("label") == group_label), None)
    if not g:
        warnings.append(f"view group '{group_label}' not found; view card skipped")
        return file_text
    members = [n for n in canvas["nodes"] if n["type"] != "group" and inside(n, g)]
    y = max((n["y"] + n["height"] for n in members), default=g["y"] + 30) + 30
    node = {"id": "view-card-" + L.stable_project_id(code).split("-")[-1], "type": "text", "x": g["x"] + 30, "y": y,
            "width": 560, "height": 270, "text": view_card_text(item)}
    cards = [n for n in members if "PPJ_PORTFOLIO_VIEW_CARD:" in n.get("text", "")]
    anchor = max(cards or members, key=lambda n: n["y"])["id"] if (cards or members) else None
    if anchor is None:
        warnings.append(f"view group '{group_label}' has no anchor node; view card skipped")
        return file_text
    out = insert_node_after(file_text, node, anchor)
    need = y + 270 + 30 - g["y"]
    if need > g["height"]:
        out = set_node_field(out, g["id"], "height", need)
    return out


def roadmap(file_text: str, item: dict, warnings: list[str]) -> str:
    code = item["code"]
    if code in file_text:
        return file_text
    canvas = json.loads(file_text)
    head = f"## {item['delivery_stream']} / {item['delivery_stage']}"
    node = next((n for n in canvas["nodes"] if n.get("text", "").startswith(head)), None)
    if not node:
        warnings.append(f"roadmap section '{head}' not found; roadmap skipped")
        return file_text
    line = f"- {code} | {item['lifecycle']} | {item['status']} | {item['gate'][:90]}"
    return json_string_replace(file_text, node["text"], node["text"].rstrip("\n") + "\n" + line)


# ---------------------------------------------------------------- process map builder entry
def process_map_entry(script_text: str, code: str, proc: dict) -> str:
    if f'"{code}": (' in script_text:
        return script_text
    m = re.search(r'\n(    "[^"\n]+": \(\n)', script_text)
    if not m:
        raise PPEError("process map builder dictionary not found")
    entry = (f'    "{code}": (\n        {json.dumps(proc["flow"], ensure_ascii=False)},\n'
             f'        {json.dumps(proc["control"], ensure_ascii=False)},\n'
             f'        {json.dumps(proc["output"], ensure_ascii=False)},\n    ),\n')
    return script_text[:m.start(1)] + entry + script_text[m.start(1):]
