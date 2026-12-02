---
type: changelog
title: PPE Changelog
---
# PPE Changelog

## 2.0.0 - 2026-12-02

Added
- `scripts/ppe/` engine (18 modules), `scripts/ppj_engine.py`, four compatibility wrappers, 25 tests, 12 benchmark scenarios.
- Claude Code skills `ppj-project-onboarding`, `ppj-project-update`; PPE routing section in `AGENTS.md`.
- `.rgignore` (99_Attachments, /.ppe, .smart-env, .trash); `.gitignore` entry for the `/.ppe/` runtime.
- Live adoption of `PUR_AveryOrderAutomation_v1.0.0`: `.ppe/facts.json` (136 records), `state.json`, `checkpoint.yaml`, `Evidence/PPE_Source_Index.md`. No human document edited.

Fixed in existing scripts
- `upgrade_ppj_project_workspaces.py`: `keep_previous_sync_dates` - registering or adding a task no longer re-stamps "Last Workspace Sync" on every project; templates no longer link to folders, link the Board with `.canvas`, and drop links to documents a lifecycle does not create.
- `register_ppj_project.py`, `new_ppj_project_task.py`: pass previous block text; compact warnings.
- `sync_ppj_project_boards.py`: `compact_warnings` collapses repeated "Task priority normalized" notices into one line.
