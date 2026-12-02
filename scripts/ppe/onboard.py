"""Manifest-driven onboarding: prepare -> dry-run -> apply (one recoverable transaction)."""
from __future__ import annotations

import json
from pathlib import Path

from . import manifest as M
from . import portfolio as PF
from . import render as R
from .core import (PROJECTS, REGISTRY, ROOT, RUNTIME, SNAPSHOT_JSON, SNAPSHOT_MD, SCRIPTS, Lock, PPEError, Run,
                   TextFile, rel, today)
from .facts import build_facts, facts_path, load_facts, serialize_facts
from .txn import Transaction

CANVAS = PROJECTS / "_Canvas"
FILES = {
    "exec": CANVAS / "PPJ_Executive_Board_v2.canvas",
    "portfolio": CANVAS / "PPJ_Portfolio.canvas",
    "domain": CANVAS / "PPJ_Domain_Encapsulation.canvas",
    "roadmap": CANVAS / "PPJ_Roadmap_2026.canvas",
    "alias": REGISTRY / "PPJ_PROJECT_ALIAS_MAP.md",
    "naming": REGISTRY / "PPJ_PROJECT_CANONICAL_NAMING_DICTIONARY.md",
    "domain_matrix": REGISTRY / "PPJ_PROJECT_DOMAIN_ASSIGNMENT_MATRIX.md",
    "decision_log": ROOT / "07_Decision_Log" / "Decision_Log.md",
    "process_builder": SCRIPTS / "build_ppj_project_process_map.py",
}
REGISTER_TOUCHES = [REGISTRY / "PPJ_PROJECT_MEMORY_INDEX.md", REGISTRY / "PPJ_PROJECT_REGISTRY.md",
                    REGISTRY / "PPJ_PROJECT_MODULE_INDEX.md", PROJECTS / "PROJECT_COMMAND_CENTER.md",
                    REGISTRY / "PPJ_PROJECT_UPDATE_LEDGER.md"]


def _resolve(manifest_path: Path) -> tuple[dict, list[str], list[str]]:
    return M.normalize(M.load(manifest_path))


def prepare(manifest_path: Path, run: Run) -> dict:
    m, errors, warnings = _resolve(manifest_path)
    out = {"project": m["project"].get("code"), "exists": m["project"].get("_exists"), "errors": errors,
           "warnings": warnings, "missing_business_inputs": M.missing_business_inputs(m) if not errors else []}
    if errors:
        return out
    facts, cache = build_facts(m["project"]["code"], m["sources"], run)
    out["cache"] = cache
    out["records_by_type"] = {}
    for r in facts["records"]:
        out["records_by_type"][r["record_type"]] = out["records_by_type"].get(r["record_type"], 0) + 1
    out["unresolved_tables"] = [f"{p}:L{t['line']} {t['section'][-60:]}" for p, c in facts["coverage"].items()
                                for t in c["unresolved_tables"]]
    out["source_conflicts"] = facts["conflicts"]
    stage = RUNTIME / "staging" / m["project"]["code"]
    stage.mkdir(parents=True, exist_ok=True)
    (stage / "prepare.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    out["detail"] = rel(stage / "prepare.json")
    return out


def _plan_portfolio(m: dict, tx: Transaction, warnings: list[str]) -> dict:
    """Stage every portfolio adapter write. Returns item (snapshot entry) used by later steps."""
    p, prov, day = m["project"], m["provisioning"], today()
    code = p["code"]
    event = f"PPJ-PROJECT-REGISTRATION-{code}-{day.replace('-', '')}"
    item = M.snapshot_entry(m, day)
    snap = TextFile.read(SNAPSHOT_JSON)
    data = json.loads(snap.text)
    existing = next((x for x in data["projects"] if x["code"] == code), None)
    if existing:
        item = existing
    if prov["update_snapshot"]:
        new_json = PF.snapshot_json(snap.text, item, event, m.get("governance_note"))
        tx.stage(SNAPSHOT_JSON, snap.encode(new_json))
        md = TextFile.read(SNAPSHOT_MD)
        tx.stage(SNAPSHOT_MD, md.encode(PF.snapshot_md(md.text, json.loads(new_json), code, data.get("source_event", ""),
                                                       event if not existing else data.get("source_event", ""),
                                                       m.get("governance_note"))))
    if prov["update_registry"]:
        for key in ("alias", "naming"):
            f = TextFile.read(FILES[key])
            tx.stage(FILES[key], f.encode(PF.registry_alias_row(f.text, p, day)))
        f = TextFile.read(FILES["domain_matrix"])
        tx.stage(FILES["domain_matrix"], f.encode(PF.domain_matrix(f.text, p, day)))
    if prov["update_executive_board"]:
        f = TextFile.read(FILES["exec"])
        tx.stage(FILES["exec"], f.encode(PF.executive_board(f.text, item, warnings)))
    if prov["update_portfolio_views"]:
        f = TextFile.read(FILES["portfolio"])
        tx.stage(FILES["portfolio"], f.encode(PF.view_canvas(f.text, item, item["lane"], warnings)))
    if prov["update_domain_views"]:
        f = TextFile.read(FILES["domain"])
        tx.stage(FILES["domain"], f.encode(PF.view_canvas(f.text, item, item["domain"], warnings)))
    if prov["update_roadmap"]:
        f = TextFile.read(FILES["roadmap"])
        tx.stage(FILES["roadmap"], f.encode(PF.roadmap(f.text, item, warnings)))
    if prov["update_decision_log"]:
        f = TextFile.read(FILES["decision_log"])
        new, dec_id = PF.decision_log_row(f.text, code, p["delivery_stage"], p["status"], p["domain"], day)
        tx.stage(FILES["decision_log"], f.encode(new))
        note = ROOT / "07_Decision_Log" / f"{dec_id}.md"
        if not note.exists():
            tx.stage(note, PF.decision_note(dec_id, m, day, event).encode("utf-8"))
    if prov["update_process_map"] and m.get("process"):
        f = TextFile.read(FILES["process_builder"])
        tx.stage(FILES["process_builder"], f.encode(PF.process_map_entry(f.text, code, m["process"])))
    return item


def _plan_project_files(m: dict, item: dict, tx: Transaction, pristine: set[Path], run: Run) -> dict:
    p, code = m["project"], m["project"]["code"]
    ws = PROJECTS / code
    outcomes = {}
    prev = load_facts(ws)
    facts, cache = build_facts(code, m["sources"], run)
    tx.stage(facts_path(ws), serialize_facts(facts, prev))
    state = R.load_state(ws)
    if not (ws / ".ppe" / "state.json").exists():
        tx.stage(ws / ".ppe" / "state.json", R.dump_state(state))
    if m["provisioning"].get("generate_documents", True):
        for block in R.PROFILES[m["provisioning"]["template_profile"]]:
            relp, title = R.TARGETS[block]
            path = ws / relp
            tf = TextFile.read(path)
            new, outcome = R.upsert_block(tf.text if tf.exists else None, block, R.block_body(block, facts, state),
                                          title, code, pristine=path in pristine)
            outcomes[relp + "#" + block] = outcome
            if new is not None:
                tx.stage(path, tf.encode(new) if tf.exists else new.encode("utf-8"))
    tx.stage(ws / ".ppe" / "checkpoint.yaml", R.checkpoint(item, state, facts, rel(ws)).encode("utf-8"))
    return {"documents": outcomes, "cache": cache}


def _existing_task_titles(ws: Path) -> set[str]:
    out = set()
    for f in (ws / "Tasks").glob("*.md") if (ws / "Tasks").exists() else []:
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("title:"):
                out.add(line.split(":", 1)[1].strip().strip('"').casefold())
                break
    return out


def _register_argv(m: dict, mode: str) -> list[str]:
    p = m["project"]
    srcs = "; ".join(s["path"] for s in m["sources"]) or "TBD"
    return ["scripts/register_ppj_project.py", mode, "--project-name", p["code"], "--department", p["department"],
            "--object", p["code"].split("_")[1], "--characteristic", p.get("capability") or "Project",
            "--version", p["code"].rsplit("_v", 1)[1], "--cluster", p["cluster"], "--phase", p["lifecycle"],
            "--priority", p["priority"], "--outcome", p["outcome"], "--business-owner", p["business_owner"],
            "--ba", p["ba"], "--technical-members", p["technical_owner"], "--business-problem", p["business_problem"],
            "--target-users", p["target_users"], "--source-data", srcs, "--next-action", p["next_action"]]


def onboard(manifest_path: Path, mode: str, run: Run) -> dict:
    m, errors, warnings = _resolve(manifest_path)
    code = m["project"].get("code")
    run.project = code
    if errors:
        return {"result": "INVALID_MANIFEST", "errors": errors, "warnings": warnings}
    p, prov = m["project"], m["provisioning"]
    ws = PROJECTS / code
    tx = Transaction(run.id, "onboard", code)
    if mode == "dry-run":
        import subprocess, sys
        plan = {"register": "already registered (skipped)" if p["_exists"] else "register_ppj_project.py would run"}
        if not p["_exists"] and prov["create_workspace"]:
            proc = subprocess.run([sys.executable, *_register_argv(m, "--dry-run")], cwd=ROOT, capture_output=True,
                                  text=True, encoding="utf-8")
            plan["register_dry_run"] = [l.strip() for l in proc.stdout.splitlines() if "Hard stop" in l or l.startswith(" - ")][:6]
            if proc.returncode != 0 or "Hard stops:\n - None" not in proc.stdout.replace("\r", ""):
                stops = proc.stdout.split("Hard stops:")[-1].strip().splitlines()[:5]
                return {"result": "BLOCKED", "register_hard_stops": stops, "warnings": warnings}
        titles = _existing_task_titles(ws)
        plan["tasks_to_create"] = [t["title"] for t in m["tasks"] if t["title"].casefold() not in titles]
        item = _plan_portfolio(m, tx, warnings)
        pristine = set() if p["_exists"] else {ws / R.TARGETS[b][0] for b in R.PROFILES[prov["template_profile"]]}
        docs = _plan_project_files(m, item, tx, pristine, run) if ws.exists() or not p["_exists"] else {}
        stage = RUNTIME / "staging" / code / "dry_run"
        for path, data in tx.writes.items():
            dst = stage / rel(path)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
        return {"result": "PLANNED" if (tx.writes or plan["tasks_to_create"] or not p["_exists"]) else "NO_OP",
                "files_to_write": tx.changed_paths(), "plan": plan, "documents": docs.get("documents", {}),
                "warnings": warnings, "staged_copy": rel(stage)}
    # ---------------- apply
    with Lock("registry"):
        try:
            if not p["_exists"] and prov["create_workspace"]:
                tx.run_external("register", _register_argv(m, "--apply"), REGISTER_TOUCHES,
                                [ws, PROJECTS / f"{code}.md", REGISTRY / "Project_Memory" / f"{code}.memory.md"])
            titles = _existing_task_titles(ws)
            created_tasks = 0
            for t in m["tasks"] if prov["create_tasks"] else []:
                if t["title"].casefold() in titles:
                    continue
                tx.run_external(f"task_{created_tasks + 1:02d}",
                                ["scripts/new_ppj_project_task.py", "--apply", "--project", code, "--title", t["title"],
                                 "--priority", t["priority"], "--owner", t["owner"], "--status", t["status"],
                                 "--acceptance", t["acceptance"]],
                                REGISTER_TOUCHES + [ws / "Project_Executive_Board.canvas"], [ws / "Tasks"])
                titles.add(t["title"].casefold())
                created_tasks += 1
            item = _plan_portfolio(m, tx, warnings)
            pristine = set(tx.created_by_external)
            docs = _plan_project_files(m, item, tx, pristine, run)
            if not tx.writes and not tx.external:
                return {"result": "NO_OP", "warnings": warnings, "documents": docs["documents"]}
            res = tx.apply(lock_name=None)
            if prov["update_process_map"] and m.get("process") and FILES["process_builder"] in tx.writes:
                tx.run_external("process_map", ["scripts/build_ppj_project_process_map.py", "--apply"],
                                [CANVAS / "PPJ_Project_Process_Map.canvas",
                                 ROOT / "02_BA_Knowledge" / "Enterprise_Architecture" / "PPJ_Project_Process_Map.md",
                                 ROOT / "10_Reports" / "PPJ_PROJECT_PROCESS_MAP_BUILD_20260919.md"], [])
            from .validate import validate_project
            v = validate_project(code, quiet=True)
            if v["status"] != "PASS":
                rb = tx.rollback()
                tx.state = "ROLLED_BACK"
                tx._journal(validation=v, rollback=rb)
                return {"result": "ROLLED_BACK", "validation": v, "rollback": rb}
            tx._journal(validation=v)
        except PPEError:
            if tx.applied or tx.external:
                tx.rollback(); tx.state = "ROLLED_BACK"; tx._journal()
            raise
    run.count("files_written", len(tx.writes))
    return {"result": "APPLIED", "files_written": tx.changed_paths(), "created_by_scripts": len(tx.created_by_external),
            "tasks_created": created_tasks, "documents": docs["documents"], "validation": v["status"],
            "warnings": warnings, "journal": res["journal"]}
