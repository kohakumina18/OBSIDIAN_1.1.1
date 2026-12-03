---
name: ppj-project-update
description: Apply a status, progress, blocker, risk, decision, requirement, milestone or source change to an EXISTING PPJ project through PPE events; also load compact project context for analysis or reporting.
---

# PPJ project update (PPE V2.0)

1. Resolve: `python scripts/ppj_engine.py query --alias "<name>" --json` (never scan the vault).
2. Load the smallest context: `ppj_engine.py context --project <code> --purpose <status_update|blocker_update|risk_review|decision_update|requirements_change|weekly_report|business_analysis> --level L1`. Go to L2/L3 only if L1 is insufficient.
3. Write one event YAML (spec: `06_AI_Automation/PPE/PPE_SPEC.md`). Types: status_changed, progress_updated, priority_changed, owner_changed, blocker_added, blocker_resolved, risk_added, risk_updated, decision_proposed, decision_approved*, requirement_added**, requirement_updated, requirement_deprecated, source_updated, milestone_updated, project_closed*.
   (*) needs `evidence.source_path` + `verification_status: document|approved|user_confirmed|test_verified`. (**) needs `options.allow_scope_expansion: true` after a recorded approval.
4. `ppj_engine.py update --event <e>.yaml --dry-run` -> `--apply`. Re-applying the same event is a no-op.
5. Stage moves (BACKLOG -> ANALYSIS ...) are made by moving the card on `PPJ_Executive_Board_v2.canvas` (the watcher persists them), not by events. Closing uses `project_closed`.
6. Projects created before PPE have no facts: `ppj_engine.py adopt --project <code> --source <path> --apply` attaches facts/state/checkpoint without editing human documents.

Report only: event id, summary, files changed, warnings. Validate with `ppj_engine.py validate --project <code>`.
