---
type: guide
title: PPE Quick Start
engine_version: "2.0.0"
---
# PPE Quick Start

All commands run from the vault root. Output is compact by default; add `--json` for agents or `--verbose` for detail. Exit codes: 0 ok, 1 validation/input failure, 2 engine error (e.g. lock busy).

## Find a project

```powershell
python scripts/ppj_engine.py query --alias "Avery"
python scripts/ppj_engine.py query --domain "Sourcing / Purchasing"
python scripts/ppj_engine.py query --project PUR_AveryOrderAutomation_v1.0.0 --records functional_requirement
```

## Load context for an agent

```powershell
python scripts/ppj_engine.py context --project PUR_AveryOrderAutomation_v1.0.0 --purpose status_update --level L1
python scripts/ppj_engine.py context --project PUR_AveryOrderAutomation_v1.0.0 --purpose business_analysis --level L2
python scripts/ppj_engine.py context --project PUR_AveryOrderAutomation_v1.0.0 --purpose requirements_change --level L3 --ids FR-05,BR-05
```

## Create a project

1. Put the source inside the vault (e.g. `03_Projects/<code>/Evidence/`).
2. Write `project.yaml` (template in [[PPE_SPEC]]).
3. Run:

```powershell
python scripts/ppj_engine.py onboard --manifest project.yaml --prepare
python scripts/ppj_engine.py onboard --manifest project.yaml --dry-run
python scripts/ppj_engine.py onboard --manifest project.yaml --apply
```

## Update a project

```powershell
python scripts/ppj_engine.py update --event update.yaml --dry-run
python scripts/ppj_engine.py update --event update.yaml --apply
```

Add a blocker (`blocker.yaml`):

```yaml
schema_version: "2.0"
event:
  type: blocker_added
  project_id: PUR_AveryOrderAutomation_v1.0.0
changes:
  blocker:
    category: external_dependency
    description: "Avery templates for UT27_06A02 / UT27_50A01 not received"
evidence:
  verification_status: verbal
```

## Validate, index, cache, recovery

```powershell
python scripts/ppj_engine.py validate --project PUR_AveryOrderAutomation_v1.0.0
python scripts/ppj_engine.py validate --all
python scripts/ppj_engine.py index status        # or: index rebuild
python scripts/ppj_engine.py cache status        # or: cache clear
python scripts/ppj_engine.py transaction status
python scripts/ppj_engine.py transaction rollback --run-id <run_id>
python scripts/ppj_engine.py adopt --project <code> --source <vault path> --apply   # existing project, no doc edits
python scripts/ppj_engine.py benchmark
python scripts/ppj_engine.py telemetry --split "marker1|marker2"   # measured tokens from Claude Code transcripts
python -m unittest discover -s scripts/ppe/tests -t scripts         # 25 tests, isolated fixtures
```

Compatibility wrappers: `scripts/onboard_ppj_project.py`, `update_ppj_project.py`, `validate_ppj_project.py`, `query_ppj_project.py`.

Related: [[PPE_ENGINE_OVERVIEW]] · [[PPE_SPEC]]

## Planning (roadmap, staffing, timeline)

```powershell
python scripts/ppj_engine.py plan check --year 2027
python scripts/ppj_engine.py plan add --year 2027 --project <CODE> --group G2 --priority P1
python scripts/ppj_engine.py plan schedule --item R27-03 --quarter Q1 --text "AI assistant" --start 2027-01-06 --end 2027-03-20
python scripts/ppj_engine.py plan assign --item R27-03 --person "Nguyễn Vũ Anh Khoa" --alloc 50 --role BA
python scripts/ppj_engine.py plan show --person "Nguyễn Vũ Anh Khoa"
```

Start page: [[PPJ_PLANNING_HOME]]. Details: AGENTS.md section "PPJ Portfolio Planning".
