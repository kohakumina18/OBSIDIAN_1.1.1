"""Isolated fixture vaults for tests and benchmarks.

Copies the minimum structure the engine and the existing registration scripts need into a
temp directory. Commands are run with the fixture's own scripts/, so ROOT is the fixture and
the live vault is never written. Golden fixture: the Avery SOW (copied inside the fixture).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .core import ROOT

COPY_DIRS = ["scripts", "03_Projects", "07_Decision_Log"]
COPY_FILES = ["AGENTS.md", "02_BA_Knowledge/Enterprise_Architecture/PPJ_Project_Process_Map.md",
              "10_Reports/PPJ_PROJECT_PROCESS_MAP_BUILD_20260919.md"]
IGNORE = shutil.ignore_patterns("__pycache__", ".venv", "*.pyc")

AVERY_SOW = "03_Projects/PUR_AveryOrderAutomation_v1.0.0/Evidence/PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md"
MER_SOURCE = "03_Projects/MER_ShippingOperationsAutomation_v1.0.0/Evidence/MER_Shipping_Operations_Automation_v1.0.md"


def make(base: Path | None = None) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="ppe_fixture_", dir=base))
    for d in COPY_DIRS:
        shutil.copytree(ROOT / d, tmp / d, ignore=IGNORE)
    for f in COPY_FILES:
        if (ROOT / f).exists():
            (tmp / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / f, tmp / f)
    # PPE-managed per-project state from the live vault is not part of the baseline fixture
    for p in (tmp / "03_Projects").glob("*/.ppe"):
        shutil.rmtree(p)
    return tmp


def engine(fx: Path, *args: str, timeout: int = 300) -> tuple[int, dict | str]:
    proc = subprocess.run([sys.executable, str(fx / "scripts" / "ppj_engine.py"), *args, "--json"], cwd=fx,
                          capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    try:
        return proc.returncode, json.loads(proc.stdout)
    except json.JSONDecodeError:
        return proc.returncode, proc.stdout + proc.stderr


def avery_manifest(code: str = "TST_AveryFixture_v1.0.0", tasks: int = 2, process: bool = True) -> str:
    t = "".join(f"  - title: \"Fixture task {i}\"\n    acceptance: \"Evidence recorded for fixture task {i}\"\n    priority: P0\n"
                for i in range(1, tasks + 1))
    proc = ("process:\n  flow: \"MER request + CMS -> parse -> rules -> review -> approved template\"\n"
            "  control: \"MER and PUR approve quantity and content\"\n  output: \"Validated order package (fixture)\"\n") if process else ""
    return f"""schema_version: "2.0"
operation: onboard
project:
  code: {code}
  name: Avery fixture onboarding
  domain: Sourcing / Purchasing
  aliases: ["{code} alias"]
  delivery_stage: ANALYSIS
  outcome: "Fixture outcome: validated PLHT order package from the Avery SOW sample."
  business_problem: "Fixture problem: repeated order data entry across MER, CMS, WFX and Avery."
  target_users: "Fixture users: PUR and MER"
  next_action: "Fixture next action: walkthrough"
  gate: "Gate A pending (fixture)"
sources:
  - path: {AVERY_SOW}
    type: sow
    authoritative: true
tasks:
{t}{proc}governance_note: "`{code}`: fixture registration for PPE regression tests."
"""
