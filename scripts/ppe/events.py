"""Event-driven incremental updates.

An event changes only the artifacts it affects (dependency map below). Events are
idempotent (stable id; re-applying is a no-op) and recorded append-only in
<workspace>/.ppe/events.jsonl. An event file does not authorize anything by itself:
approval/closure events require evidence, scope additions require allow_scope_expansion.
"""
from __future__ import annotations

import datetime as _dt
import json
import re
from pathlib import Path

import yaml

from . import SCHEMA_VERSION
from . import portfolio as PF
from . import render as R
from .core import (CANVAS_DIR, PROJECTS, REGISTRY, ROOT, SNAPSHOT_JSON, SNAPSHOT_MD, Lock, PPEError, Run, TextFile,
                   md_cell, rel, sha256_json, today)
from .facts import build_facts, facts_path, load_facts, serialize_facts
from .txn import Transaction

import ppj_canvas_state_lib as L

TYPES = {"status_changed", "progress_updated", "priority_changed", "owner_changed", "blocker_added", "blocker_resolved",
         "risk_added", "risk_updated", "decision_proposed", "decision_approved", "requirement_added",
         "requirement_updated", "requirement_deprecated", "source_updated", "milestone_updated", "project_closed",
         "project_created"}
EVIDENCED = {"decision_approved", "project_closed"}
STRONG_EVIDENCE = {"document", "approved", "test_verified", "user_confirmed"}
# artifacts each event type may touch (documentation + dry-run reporting)
AFFECTS = {
    "status_changed": ["snapshot", "domain_matrix", "executive_card", "memory_card", "checkpoint", "ledger"],
    "progress_updated": ["snapshot", "executive_card", "checkpoint", "ledger"],
    "priority_changed": ["snapshot", "executive_card", "memory_card", "checkpoint", "ledger"],
    "owner_changed": ["snapshot", "memory_card", "checkpoint", "ledger"],
    "blocker_added": ["state", "risks_block", "snapshot.risks", "checkpoint", "ledger"],
    "blocker_resolved": ["state", "risks_block", "snapshot.risks", "checkpoint", "ledger"],
    "risk_added": ["state", "risks_block", "checkpoint", "ledger"],
    "risk_updated": ["state", "risks_block", "checkpoint", "ledger"],
    "decision_proposed": ["state", "decisions_block", "checkpoint", "ledger"],
    "decision_approved": ["state", "decisions_block", "checkpoint", "ledger"],
    "requirement_added": ["state", "requirements_block", "checkpoint", "ledger"],
    "requirement_updated": ["state", "requirements_block", "checkpoint", "ledger"],
    "requirement_deprecated": ["state", "requirements_block", "checkpoint", "ledger"],
    "source_updated": ["facts", "all_managed_blocks", "source_index", "checkpoint", "ledger"],
    "milestone_updated": ["state", "checkpoint", "ledger"],
    "project_closed": ["snapshot", "domain_matrix", "executive_card(geometry)", "memory_card", "checkpoint", "ledger"],
}


def load_event(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise PPEError("event must be a mapping")
    return data


def validate_event(ev: dict, snapshot: dict) -> tuple[dict, list[str]]:
    errs = []
    if str(ev.get("schema_version")) != SCHEMA_VERSION:
        errs.append(f"schema_version must be '{SCHEMA_VERSION}'")
    e = ev.get("event") or {}
    t, code = e.get("type"), e.get("project_id")
    if t not in TYPES:
        errs.append(f"event.type must be one of {sorted(TYPES)}")
    if t == "project_created":
        errs.append("project_created is done with an onboarding manifest, not an event")
    item = next((p for p in snapshot["projects"] if p["code"] == code), None)
    if not item:
        alias = next((p for p in snapshot["projects"] if code in p.get("legacy", [])), None)
        errs.append(f"unknown project '{code}'" + (f" (did you mean {alias['code']}?)" if alias else ""))
    ch = ev.get("changes") or {}
    evid = ev.get("evidence") or {}
    opts = {"preserve_history": True, "allow_scope_expansion": False, **(ev.get("options") or {})}
    if t in EVIDENCED and (str(evid.get("verification_status", "")).lower() not in STRONG_EVIDENCE or not evid.get("source_path")):
        errs.append(f"{t} needs evidence.source_path and verification_status in {sorted(STRONG_EVIDENCE)}")
    if t == "requirement_added" and not opts["allow_scope_expansion"]:
        errs.append("requirement_added changes scope: set options.allow_scope_expansion: true (and record the approval)")
    need = {"status_changed": ["status"], "progress_updated": ["progress"], "priority_changed": ["priority"],
            "blocker_added": ["blocker"], "blocker_resolved": ["blocker_id"], "risk_added": ["risk"],
            "risk_updated": ["risk_id"], "decision_proposed": ["decision"], "decision_approved": ["decision_id"],
            "requirement_added": ["requirement"], "requirement_updated": ["requirement_id", "status"],
            "requirement_deprecated": ["requirement_id"], "milestone_updated": ["milestone"]}
    for k in need.get(t, []):
        if k not in ch:
            errs.append(f"changes.{k} is required for {t}")
    if t == "status_changed" and str(ch.get("status", "")).lower() == "closed":
        errs.append("closing a project uses project_closed (with evidence)")
    if t == "owner_changed" and not (ch.get("business_owner") or ch.get("technical_owner")):
        errs.append("owner_changed needs business_owner and/or technical_owner")
    eid = e.get("id") or "EV-" + sha256_json({"t": t, "p": code, "c": ch})[:12]
    return {"id": eid, "type": t, "project": code, "occurred_at": e.get("occurred_at") or today(), "changes": ch,
            "evidence": evid, "options": opts, "item": item}, errs


def _next_id(prefix: str, rows: list[dict]) -> str:
    n = max([int(r["id"].split("-")[-1]) for r in rows if r["id"].startswith(prefix) and r["id"].split("-")[-1].isdigit()] or [0])
    return f"{prefix}{n + 1:02d}"


def _apply_state(ev: dict, state: dict, warnings: list[str]) -> list[str]:
    """Mutate project state; return a short summary list."""
    t, ch, eid = ev["type"], ev["changes"], ev["id"]
    out = []
    if t == "blocker_added":
        b = ch["blocker"]
        bid = b.get("id") or _next_id("BLK-", state["blockers"])
        if any(x["id"] == bid for x in state["blockers"]):
            raise PPEError(f"blocker {bid} already exists")
        state["blockers"].append({"id": bid, "description": b["description"], "category": b.get("category"),
                                  "status": b.get("status", "open"), "event_id": eid, "opened_at": ev["occurred_at"]})
        out.append(f"blocker {bid} added")
    elif t == "blocker_resolved":
        b = next((x for x in state["blockers"] if x["id"] == ch["blocker_id"]), None)
        if not b:
            raise PPEError(f"blocker {ch['blocker_id']} not found")
        b.update(status="resolved", resolution=ch.get("resolution"), resolved_at=ev["occurred_at"], resolved_by_event=eid)
        out.append(f"blocker {b['id']} resolved")
    elif t == "risk_added":
        r = ch["risk"]
        rid = r.get("id") or _next_id("RSK-", state["risks"])
        state["risks"].append({"id": rid, "description": r["description"], "severity": r.get("severity"),
                               "mitigation": r.get("mitigation"), "status": r.get("status", "open"), "event_id": eid})
        out.append(f"risk {rid} added")
    elif t == "risk_updated":
        r = next((x for x in state["risks"] if x["id"] == ch["risk_id"]), None)
        if not r:
            raise PPEError(f"risk {ch['risk_id']} not found (only event-recorded risks can be updated)")
        for k in ("status", "severity", "mitigation", "description"):
            if k in ch:
                r[k] = ch[k]
        r["event_id"] = eid
        out.append(f"risk {r['id']} updated")
    elif t == "decision_proposed":
        d = ch["decision"]
        did = d.get("id") or _next_id("DEC-", state["decisions"])
        state["decisions"].append({"id": did, "decision": d["text"] if isinstance(d, dict) else str(d),
                                   "status": "proposed", "event_id": eid})
        out.append(f"decision {did} proposed")
    elif t == "decision_approved":
        d = next((x for x in state["decisions"] if x["id"] == ch["decision_id"]), None)
        if not d:
            state["decisions"].append({"id": ch["decision_id"], "decision": ch.get("text", "(source decision)"),
                                       "status": "approved", "approver": ch.get("approver"), "event_id": eid,
                                       "evidence": ev["evidence"].get("source_path")})
        else:
            d.update(status="approved", approver=ch.get("approver"), event_id=eid, evidence=ev["evidence"].get("source_path"))
        out.append(f"decision {ch['decision_id']} approved")
    elif t in ("requirement_updated", "requirement_deprecated"):
        status = "DEPRECATED" if t == "requirement_deprecated" else ch["status"]
        state["requirement_overrides"][ch["requirement_id"]] = {"status": status, "event_id": eid}
        out.append(f"{ch['requirement_id']} -> {status}")
    elif t == "requirement_added":
        q = ch["requirement"]
        state.setdefault("added_requirements", []).append({**q, "event_id": eid, "origin": "USER_CONFIRMED"})
        state["requirement_overrides"][q["id"]] = {"status": q.get("status", "PROPOSED"), "event_id": eid}
        out.append(f"requirement {q['id']} added (scope expansion authorized by event)")
    elif t == "milestone_updated":
        ms = ch["milestone"]
        cur = next((x for x in state["milestones"] if x["id"] == ms["id"]), None)
        if cur:
            cur.update(ms)
        else:
            state["milestones"].append(dict(ms))
        out.append(f"milestone {ms['id']} {ms.get('status', '')}")
    return out


def _snapshot_fields(ev: dict, item: dict, state: dict) -> dict:
    t, ch = ev["type"], ev["changes"]
    f: dict = {}
    if t == "status_changed":
        f["status"] = ch["status"]
        for k in ("lifecycle", "gate", "latest"):
            if ch.get(k):
                f[k] = ch[k]
    elif t == "progress_updated":
        f["progress"] = str(ch["progress"])
        if ch.get("latest"):
            f["latest"] = ch["latest"]
    elif t == "priority_changed":
        f["priority"] = str(ch["priority"])
    elif t == "owner_changed":
        if ch.get("business_owner"):
            f["owner"] = ch["business_owner"]
    elif t in ("blocker_added", "blocker_resolved"):
        base = [r for r in item.get("risks", []) if not r.startswith("Blocker ")]
        f["risks"] = base + [f"Blocker {b['id']}: {b['description']}" for b in state["blockers"] if b["status"] == "open"]
    elif t == "project_closed":
        f.update(status="Closed", lifecycle="Closed", delivery_stage="CLOSED", stage_entered_date=ev["occurred_at"],
                 latest=ev["changes"].get("reason") or item.get("latest"))
    if f:
        f["last_verified"] = today()
    return f


def _replace_row(text: str, header: str, code: str, new_row: str) -> str:
    lines = text.split("\n")
    s, e = PF.table_rows(lines, header)
    for k in range(s, e):
        if lines[k].startswith(f"| {code} |"):
            lines[k] = new_row
            return "\n".join(lines)
    return text


def _memory_frontmatter(text: str, fields: dict) -> str:
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---", 4)
    head, rest = text[:end], text[end:]
    for k, v in fields.items():
        head = re.sub(rf'(?m)^{k}: .*$', f'{k}: "{v}"', head)
    return head + rest


def _ledger_row(ev: dict, summary: str, field: str, old, new) -> str:
    ts = _dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (f"| {ts} | {ev['project']} | {ev['type']} | {md_cell(summary)} | {field} | {md_cell(old)} | {md_cell(new)} | "
            f"{ev['id']} | {ev['evidence'].get('verification_status', 'unknown')} | PPE | - |")


def _move_card_to_closed(file_text: str, item: dict) -> str:
    canvas = json.loads(file_text)
    code = item["code"]
    card = next(n for n in canvas["nodes"] if f"PPJ_PROJECT_CARD:{code} " in n.get("text", ""))
    cfg = L.load_config()
    stream = next(s for s in cfg["streams"] if s["name"] == item["delivery_stream"])
    g = next(n for n in canvas["nodes"] if n["id"] == stream["group_ids"]["CLOSED"])
    members = [n for n in canvas["nodes"] if n["type"] != "group" and n["id"] != card["id"] and L.center_in(n, g)]
    y = max((n["y"] + n["height"] for n in members), default=g["y"] + 60) + 25
    out = PF.set_node_field(file_text, card["id"], "x", g["x"] + 30)
    return PF.set_node_field(out, card["id"], "y", y)


def apply_event(path: Path, mode: str, run: Run) -> dict:
    raw = load_event(path)
    snap_tf = TextFile.read(SNAPSHOT_JSON)
    snapshot = json.loads(snap_tf.text)
    ev, errs = validate_event(raw, snapshot)
    run.project = ev["project"]
    if errs:
        return {"result": "INVALID_EVENT", "errors": errs}
    item = ev["item"]
    ws = PROJECTS / (item.get("workspace") or item["code"])
    state = R.load_state(ws)
    if ev["id"] in state["applied_events"]:
        return {"result": "NO_OP", "reason": f"event {ev['id']} already applied", "event_id": ev["id"]}
    warnings: list[str] = []
    tx = Transaction(run.id, f"event:{ev['type']}", item["code"])
    summary = _apply_state(ev, state, warnings)
    state["applied_events"].append(ev["id"])
    # facts (source_updated)
    facts = load_facts(ws)
    changed_records = []
    if ev["type"] == "source_updated":
        if not facts:
            return {"result": "INVALID_EVENT", "errors": ["project has no PPE facts; onboard its sources first"]}
        sources = [{"path": s["path"], "type": s.get("type"), "authoritative": s.get("authoritative"),
                    "profile": s.get("profile", "default")} for s in facts["source_documents"]]
        new_facts, _ = build_facts(item["code"], sources, run)
        old = {r["record_id"]: (r["title"], r.get("fields")) for r in facts["records"]}
        new = {r["record_id"]: (r["title"], r.get("fields")) for r in new_facts["records"]}
        changed_records = sorted([k for k in new if k not in old or old[k] != new[k]] + [f"-{k}" for k in old if k not in new])
        tx.stage(facts_path(ws), serialize_facts(new_facts, facts))
        facts = new_facts
        summary.append(f"{len(changed_records)} record(s) changed")
    # snapshot + derived rows + executive card
    fields = _snapshot_fields(ev, item, state)
    new_item = {**item, **fields}
    if fields:
        data = json.loads(snap_tf.text)
        for p in data["projects"]:
            if p["code"] == item["code"]:
                p.update(fields)
        new_json = json.dumps(data, indent=2, ensure_ascii=False) + ("\n" if snap_tf.text.endswith("\n") else "")
        tx.stage(SNAPSHOT_JSON, snap_tf.encode(new_json))
        md = TextFile.read(SNAPSHOT_MD)
        gen = [l for l in L.snapshot_markdown(data).split("\n") if l.startswith(f"| {item['code']} |")]
        if gen:
            tx.stage(SNAPSHOT_MD, md.encode(_replace_row(md.text, "| Project | Domain | Delivery Stream |", item["code"], gen[0])))
        if {"status", "lifecycle", "gate", "delivery_stage"} & set(fields):
            dm = TextFile.read(REGISTRY / "PPJ_PROJECT_DOMAIN_ASSIGNMENT_MATRIX.md")
            t = dm.text
            p = new_item
            t = _replace_row(t, "| Canonical Project | Primary Domain |", item["code"],
                             f"| {p['code']} | {p['domain']} | {p['delivery_stream']} | {p['delivery_stage']} | {md_cell(p['lifecycle'])} | {md_cell(p['status'])} | Registered | {today()} |")
            t = _replace_row(t, "| Project | Delivery Stream | Delivery Stage | Lifecycle |", item["code"],
                             f"| {p['code']} | {p['delivery_stream']} | {p['delivery_stage']} | {md_cell(p['lifecycle'])} | {md_cell(p['status'])} | {md_cell(p.get('gate', ''))} | {today()} |")
            tx.stage(dm.path, dm.encode(t))
        if {"status", "lifecycle", "gate", "progress", "priority", "delivery_stage", "outcome"} & set(fields):
            ex = TextFile.read(CANVAS_DIR / "PPJ_Executive_Board_v2.canvas")
            canvas = json.loads(ex.text)
            card = next((n for n in canvas["nodes"] if f"PPJ_PROJECT_CARD:{item['code']} " in n.get("text", "")), None)
            if card and L.card_is_pristine(card["text"], item):
                out = PF.json_string_replace(ex.text, card["text"], L.project_card_text(new_item))
                if ev["type"] == "project_closed":
                    out = _move_card_to_closed(out, item)
                tx.stage(ex.path, ex.encode(out))
            elif card:
                warnings.append("executive card was edited by hand; card text left unchanged (the watcher reconciles card edits)")
        mem = PROJECTS / "_Registry" / "Project_Memory" / f"{item['code']}.memory.md"
        mfields = {k: v for k, v in {"status": fields.get("status"), "priority": fields.get("priority"),
                                     "phase": fields.get("lifecycle")}.items() if v}
        if ev["type"] == "owner_changed" and ev["changes"].get("business_owner"):
            mfields["business_owner"] = ev["changes"]["business_owner"]
        if mfields and mem.exists():
            mt = TextFile.read(mem)
            tx.stage(mem, mt.encode(_memory_frontmatter(mt.text, mfields)))
    # managed blocks (only blocks that exist or pristine docs; human docs are never touched)
    if facts:
        blocks = {"blocker_added": ["risks"], "blocker_resolved": ["risks"], "risk_added": ["risks"], "risk_updated": ["risks"],
                  "decision_proposed": ["decisions"], "decision_approved": ["decisions"],
                  "requirement_added": ["requirements"], "requirement_updated": ["requirements"],
                  "requirement_deprecated": ["requirements"]}.get(ev["type"], [])
        if ev["type"] == "source_updated":
            blocks = list(R.TARGETS)
        for b in blocks:
            relp, title = R.TARGETS[b]
            tf = TextFile.read(ws / relp)
            if not tf.exists:
                continue
            new, outcome = R.upsert_block(tf.text, b, R.block_body(b, facts, state), title, item["code"], pristine=False)
            if outcome == "CONFLICT_MANUAL_EDIT":
                warnings.append(f"{relp}#{b}: block edited by hand; not regenerated")
            if new is not None:
                tx.stage(tf.path, tf.encode(new))
    tx.stage(ws / ".ppe" / "state.json", R.dump_state(state))
    tx.stage(ws / ".ppe" / "checkpoint.yaml", R.checkpoint(new_item, state, facts, rel(ws)).encode("utf-8"))
    hist = TextFile.read(ws / ".ppe" / "events.jsonl")
    rec = {"id": ev["id"], "type": ev["type"], "occurred_at": ev["occurred_at"], "changes": ev["changes"],
           "evidence": ev["evidence"], "summary": summary, "run_id": run.id}
    tx.stage(hist.path, (hist.text + json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))
    led = TextFile.read(REGISTRY / "PPJ_PROJECT_UPDATE_LEDGER.md")
    field = next(iter(fields), "state") if fields else "state"
    row = _ledger_row(ev, "; ".join(summary) or ev["type"], field, item.get(field, "") if fields else "", fields.get(field, "") if fields else "")
    tx.stage(led.path, led.encode(led.text.rstrip("\n") + "\n" + row + "\n"))
    result = {"event_id": ev["id"], "type": ev["type"], "summary": summary, "affects": AFFECTS.get(ev["type"], []),
              "files": tx.changed_paths(), "changed_records": changed_records[:40], "warnings": warnings}
    if mode == "dry-run":
        return {"result": "PLANNED", **result}
    res = tx.apply(lock_name="registry")
    run.count("files_written", len(tx.writes))
    return {"result": "APPLIED", **result, "journal": res["journal"]}
