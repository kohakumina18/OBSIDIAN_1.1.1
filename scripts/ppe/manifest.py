"""Project manifest (schema 2.0): validation, defaults, derivation, conflict detection.

An agent writes only what cannot be derived: identity, domain, outcome, problem, users,
sources, next action and (optionally) tasks / process / governance note. Everything else
comes from defaults or the portfolio snapshot. See 06_AI_Automation/PPE/PPE_SPEC.md.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml

from . import SCHEMA_VERSION
from .core import ROOT, SNAPSHOT_JSON, PPEError

NAME_RE = re.compile(r"^[A-Z]{2,6}_[A-Za-z0-9]+_v\d+\.\d+\.\d+$")
STAGES = ["BACKLOG", "KICK-OFF", "ANALYSIS", "DESIGN", "DEVELOPMENT", "UAT / PRE-GO-LIVE",
          "GO-LIVE / PRODUCTION / SUPPORT", "CLOSED"]
STREAMS = ["INTERNAL DEVELOPMENT", "EXTERNAL DEVELOPMENT"]
LIFECYCLE_DEFAULT = {"BACKLOG": "Backlog", "KICK-OFF": "Kick-off", "ANALYSIS": "Analysis", "DESIGN": "Design",
                     "DEVELOPMENT": "Development", "UAT / PRE-GO-LIVE": "UAT", "GO-LIVE / PRODUCTION / SUPPORT": "Production",
                     "CLOSED": "Closed"}
PROFILES = {"standard", "lightweight_automation", "research_and_poc"}

PROJECT_KEYS = {"code", "name", "department", "application", "version", "domain", "aliases", "business_owner",
                "technical_owner", "ba", "priority", "delivery_stream", "delivery_stage", "lifecycle", "status",
                "outcome", "business_problem", "target_users", "next_action", "gate", "capability", "cluster",
                "portfolio_lane", "progress", "risks", "decisions", "dependencies", "next_actions", "latest"}
TOP_KEYS = {"schema_version", "operation", "project", "sources", "tasks", "provisioning", "process",
            "governance", "governance_note", "registration_decision"}
PROVISION_KEYS = {"template_profile", "create_workspace", "create_tasks", "update_registry", "update_executive_board",
                  "update_portfolio_views", "update_domain_views", "update_roadmap", "update_process_map",
                  "update_decision_log", "update_snapshot", "generate_documents"}
REQUIRED = ["name", "domain", "outcome", "business_problem", "target_users", "next_action"]


def load_snapshot() -> dict:
    return json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))


def known_domains(snapshot: dict) -> set[str]:
    return {p["domain"] for p in snapshot["projects"] if p.get("domain")}


def portfolio_lane(stage: str, status: str) -> str:
    s = status.lower()
    if stage == "CLOSED" or s == "closed":
        return "CLOSED"
    if s in {"on hold", "pending decision", "blocked", "waiting"}:
        return "ON HOLD / DECISION"
    if stage == "GO-LIVE / PRODUCTION / SUPPORT":
        return "MAINTENANCE / SUPPORT" if s == "support" else "PRODUCTION"
    return "ACTIVE DELIVERY / UAT"


def load(path: Path) -> dict:
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise PPEError(f"manifest is not valid YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise PPEError("manifest must be a mapping")
    return data


def normalize(data: dict, snapshot: dict | None = None) -> tuple[dict, list[str], list[str]]:
    """Return (resolved manifest, errors, warnings). Never raises for data problems."""
    snapshot = snapshot or load_snapshot()
    errors, warnings = [], []
    for k in data:
        if k not in TOP_KEYS:
            errors.append(f"unknown top-level key '{k}'")
    if str(data.get("schema_version", "")) != SCHEMA_VERSION:
        errors.append(f"schema_version must be '{SCHEMA_VERSION}'")
    if data.get("operation", "onboard") != "onboard":
        errors.append("operation must be 'onboard' (use events for updates)")
    p = dict(data.get("project") or {})
    for k in p:
        if k not in PROJECT_KEYS:
            errors.append(f"unknown project key '{k}'")
    for k in REQUIRED:
        if not str(p.get(k) or "").strip():
            errors.append(f"project.{k} is required")
    # identity
    if not p.get("code"):
        if p.get("department") and p.get("application"):
            p["code"] = f"{str(p['department']).upper()}_{p['application']}_v{p.get('version', '1.0.0')}"
        else:
            errors.append("project.code or (department + application) is required")
    code = p.get("code", "")
    if code and not NAME_RE.match(code):
        errors.append(f"code '{code}' does not follow <DEPT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>")
    p.setdefault("department", code.split("_")[0] if code else "")
    # classification
    if p.get("domain") and p["domain"] not in known_domains(snapshot):
        errors.append(f"domain '{p['domain']}' is not in the portfolio domain model; add it there first "
                      f"(known: {', '.join(sorted(known_domains(snapshot)))})")
    p.setdefault("delivery_stream", "INTERNAL DEVELOPMENT")
    p.setdefault("delivery_stage", "BACKLOG")
    if p["delivery_stream"] not in STREAMS:
        errors.append(f"delivery_stream must be one of {STREAMS}")
    if p["delivery_stage"] not in STAGES:
        errors.append(f"delivery_stage must be one of {STAGES}")
    p.setdefault("lifecycle", LIFECYCLE_DEFAULT.get(p["delivery_stage"], "Backlog"))
    p.setdefault("status", "Pending Decision" if p["delivery_stage"] == "BACKLOG" else "Active")
    for k in ("business_owner", "technical_owner", "ba", "priority", "progress"):
        if p.get(k) in (None, ""):
            p[k] = "TBD"
    p.setdefault("cluster", p.get("domain"))
    p.setdefault("gate", "Business discovery: owners, sources and approval pending")
    p.setdefault("capability", "")
    p.setdefault("portfolio_lane", portfolio_lane(p["delivery_stage"], p["status"]))
    p.setdefault("latest", f"Registered from manifest; {p['lifecycle']} / {p['status']}. No delivery evidence recorded.")
    p.setdefault("next_actions", [p["next_action"]] if p.get("next_action") else [])
    p.setdefault("risks", [])
    p.setdefault("decisions", ["Confirm business owner, technical owner and priority"])
    p.setdefault("dependencies", [])
    aliases = [a for a in (p.get("aliases") or []) if a and a != code]
    p["aliases"] = list(dict.fromkeys(aliases))
    # conflicts with existing portfolio
    existing = {x["code"]: x for x in snapshot["projects"]}
    owner_of_alias = {}
    for x in snapshot["projects"]:
        for a in [x["code"], *x.get("legacy", [])]:
            owner_of_alias[a.casefold()] = x["code"]
    for a in p["aliases"]:
        o = owner_of_alias.get(a.casefold())
        if o and o != code:
            errors.append(f"alias '{a}' already belongs to {o}")
    p["_exists"] = code in existing
    # sources
    sources = []
    for i, s in enumerate(data.get("sources") or []):
        if not isinstance(s, dict) or not s.get("path"):
            errors.append(f"sources[{i}] needs a path"); continue
        path = (ROOT / s["path"]) if not Path(s["path"]).is_absolute() else Path(s["path"])
        if not path.exists():
            errors.append(f"sources[{i}] not found: {s['path']}")
        try:
            relp = path.resolve().relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            errors.append(f"sources[{i}] must be inside the vault (copy it to the project Evidence/ first)")
            relp = s["path"]
        sources.append({"path": relp, "type": s.get("type", "source"), "authoritative": bool(s.get("authoritative")),
                        "profile": s.get("profile", "default")})
    if sum(1 for s in sources if s["authoritative"]) > 1:
        warnings.append("more than one authoritative source: conflicts will be reported, first source wins")
    prov = {k: True for k in PROVISION_KEYS if k != "template_profile"}
    prov["template_profile"] = "standard"
    for k, v in (data.get("provisioning") or {}).items():
        if k not in PROVISION_KEYS:
            errors.append(f"unknown provisioning key '{k}'")
        prov[k] = v
    if prov["template_profile"] not in PROFILES:
        errors.append(f"template_profile must be one of {sorted(PROFILES)}")
    tasks = []
    for i, t in enumerate(data.get("tasks") or []):
        if not t.get("title") or not t.get("acceptance"):
            errors.append(f"tasks[{i}] needs title and acceptance"); continue
        tasks.append({"title": t["title"], "acceptance": t["acceptance"], "priority": t.get("priority", "TBD"),
                      "status": t.get("status", "backlog"), "owner": t.get("owner", "Needs Confirmation")})
    proc = data.get("process")
    if proc and not all(proc.get(k) for k in ("flow", "control", "output")):
        errors.append("process needs flow, control and output")
    gov = {"preserve_existing": True, "require_validation": True, "allow_scope_expansion": False,
           **(data.get("governance") or {})}
    if gov.get("preserve_existing") is not True:
        errors.append("governance.preserve_existing must stay true")
    resolved = {"schema_version": SCHEMA_VERSION, "operation": "onboard", "project": p, "sources": sources,
                "tasks": tasks, "provisioning": prov, "process": proc, "governance": gov,
                "governance_note": data.get("governance_note"),
                "registration_decision": data.get("registration_decision")}
    return resolved, errors, warnings


def missing_business_inputs(m: dict) -> list[str]:
    """Fields still TBD that a human must eventually confirm (reported, never invented)."""
    p = m["project"]
    return [k for k in ("business_owner", "technical_owner", "priority") if p.get(k) in ("TBD", None)] + \
           ([] if m["sources"] else ["sources"])


def snapshot_entry(m: dict, today: str) -> dict[str, Any]:
    p = m["project"]
    code = p["code"]
    return {
        "code": code, "domain": p["domain"], "lifecycle": p["lifecycle"], "gate": p["gate"],
        "priority": p["priority"], "outcome": p["outcome"], "latest": p["latest"],
        "next_actions": p["next_actions"], "risks": p["risks"], "decisions": p["decisions"],
        "dependencies": p["dependencies"], "capability": p["capability"], "progress": p["progress"],
        "confidence": "Needs Confirmation", "owner": "Needs Confirmation" if p["business_owner"] == "TBD" else p["business_owner"],
        "root_file": f"{code}.md", "memory_file": f"{code}.memory.md", "workspace": code,
        "lane": p["portfolio_lane"], "candidate": False, "registration": "Registered",
        "delivery_stage": p["delivery_stage"], "status": p["status"], "stage_entered_date": today,
        "delivery_stream": p["delivery_stream"], "last_verified": today, "legacy": p["aliases"], "link_target": "",
    }
