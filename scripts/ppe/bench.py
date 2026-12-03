"""Benchmark scenarios BM-01..BM-12 on isolated fixtures.

Measures deterministic operations (duration, files written, cache outcome, bytes an agent
would read from the command output). LLM token use of these operations is 0 by construction
(no model calls). Agent-side token figures are ESTIMATED as bytes/4 and kept separate from
the MEASURED transcript baseline.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .core import ROOT, write_detail
from .fixture import AVERY_SOW, MER_SOURCE, avery_manifest, make


def _run(fx: Path, *args: str) -> tuple[float, int, str, dict | None]:
    t = time.perf_counter()
    p = subprocess.run([sys.executable, str(fx / "scripts/ppj_engine.py"), *args], cwd=fx, capture_output=True, text=True,
                       encoding="utf-8")
    dt = time.perf_counter() - t
    pj = subprocess.run([sys.executable, str(fx / "scripts/ppj_engine.py"), "transaction", "status", "--json", "--limit", "1"],
                        cwd=fx, capture_output=True, text=True, encoding="utf-8")
    return dt, p.returncode, p.stdout, None


def _event(fx: Path, name: str, body: str) -> str:
    (fx / f"{name}.yaml").write_text(body, encoding="utf-8")
    return f"{name}.yaml"


def run_benchmarks(scenario: str = "standard") -> dict:
    fx = make()
    code = "TST_BenchAvery_v1.0.0"
    res = []

    def bm(id_, label, *args, expect=None):
        dt, rc, out, _ = _run(fx, *args)
        status = "PASS" if rc == 0 and (expect is None or expect in out) else "FAIL"
        res.append({"id": id_, "scenario": label, "seconds": round(dt, 2), "exit": rc, "status": status,
                    "agent_output_bytes": len(out.encode()), "agent_tokens_estimated": len(out.encode()) // 4,
                    "llm_calls": 0, **({"output": out[-400:]} if status == "FAIL" else {})})
        return out

    try:
        man = avery_manifest(code)
        (fx / "m.yaml").write_text(man, encoding="utf-8")
        manifest_bytes = len(man.encode())
        shutil.rmtree(fx / ".ppe" / "cache", ignore_errors=True)
        bm("BM-01", "Cold onboarding (Avery fixture, empty cache)", "onboard", "--manifest", "m.yaml", "--apply", expect="APPLIED")
        man2 = avery_manifest("TST_BenchWarm_v1.0.0", tasks=0, process=False)
        (fx / "m2.yaml").write_text(man2, encoding="utf-8")
        bm("BM-02", "Warm onboarding (same source, cache hit)", "onboard", "--manifest", "m2.yaml", "--apply", expect="APPLIED")
        bm("BM-03", "Repeated identical manifest", "onboard", "--manifest", "m.yaml", "--apply", expect="NO_OP")
        bm("BM-04", "Single status update", "update", "--event", _event(fx, "e4",
           f'schema_version: "2.0"\nevent: {{type: progress_updated, project_id: {code}}}\nchanges: {{progress: "10%"}}\n'), "--apply", expect="APPLIED")
        bm("BM-05", "Single blocker update", "update", "--event", _event(fx, "e5",
           f'schema_version: "2.0"\nevent: {{type: blocker_added, project_id: {code}}}\nchanges: {{blocker: {{description: "bench blocker"}}}}\n'), "--apply", expect="APPLIED")
        bm("BM-06", "Requirement revision", "update", "--event", _event(fx, "e6",
           f'schema_version: "2.0"\nevent: {{type: requirement_updated, project_id: {code}}}\nchanges: {{requirement_id: FR-05, status: DEFERRED}}\n'), "--apply", expect="APPLIED")
        src = fx / AVERY_SOW
        src.write_text(src.read_text(encoding="utf-8").replace("| FR-19 |", "| FR-21 | Bench requirement | P1 | x |\n| FR-19 |", 1), encoding="utf-8")
        bm("BM-07", "SOW source modification -> source_updated", "update", "--event", _event(fx, "e7",
           f'schema_version: "2.0"\nevent: {{type: source_updated, project_id: {code}}}\nchanges: {{}}\n'), "--apply", expect="FR-21")
        bm("BM-08", "Cache invalidation visible (prepare after change)", "onboard", "--manifest", "m.yaml", "--prepare", expect="records_by_type")
        bm("BM-09", "Registry-only synchronization (index rebuild)", "index", "rebuild", expect="projects")
        tx = subprocess.run([sys.executable, str(fx / "scripts/ppj_engine.py"), "transaction", "status", "--json", "--limit", "20"],
                            cwd=fx, capture_output=True, text=True, encoding="utf-8").stdout
        first = [l for l in json.loads(tx)["transactions"] if "TST_BenchWarm" in l]
        rid = first[0].split(" | ")[0] if first else "none"
        bm("BM-10", "Transaction rollback (warm onboarding)", "transaction", "rollback", "--run-id", rid, expect="removed")
        lock = fx / ".ppe/locks/registry.lock"
        lock.write_text(json.dumps({"pid": __import__("os").getpid(), "host": __import__("socket").gethostname(), "t": time.time()}), encoding="utf-8")
        dt, rc, out, _ = _run(fx, "onboard", "--manifest", "m2.yaml", "--apply")
        res.append({"id": "BM-11", "scenario": "Concurrent operation conflict (lock held)", "seconds": round(dt, 2), "exit": rc,
                    "status": "PASS" if rc == 2 and "lock busy" in out else "FAIL", "agent_output_bytes": len(out.encode()),
                    "agent_tokens_estimated": len(out.encode()) // 4, "llm_calls": 0})
        lock.unlink()
        mer = (f'schema_version: "2.0"\nproject:\n  code: TST_BenchMerShipping_v1.0.0\n  name: Merchandising cross-domain fixture\n'
               f'  domain: Merchandising\n  outcome: "fixture"\n  business_problem: "fixture"\n  target_users: "MER"\n'
               f'  next_action: "fixture"\nsources:\n  - {{path: {MER_SOURCE}, authoritative: true}}\nprovisioning: {{template_profile: lightweight_automation}}\n')
        (fx / "m3.yaml").write_text(mer, encoding="utf-8")
        bm("BM-12", "Cross-domain onboarding (Merchandising, lightweight profile)", "onboard", "--manifest", "m3.yaml", "--apply", expect="APPLIED")
        summary = {
            "fixture": str(fx), "scenarios": len(res), "passed": sum(r["status"] == "PASS" for r in res),
            "llm_calls_deterministic_ops": 0, "manifest_bytes": manifest_bytes,
            "manifest_tokens_estimated": manifest_bytes // 4,
            "results": [f"{r['id']} {r['status']} {r['seconds']}s out~{r['agent_tokens_estimated']}tok | {r['scenario']}" for r in res],
        }
        summary["detail"] = str(write_detail("benchmark", {"summary": summary, "results": res}))
        return summary
    finally:
        shutil.rmtree(fx, ignore_errors=True)
