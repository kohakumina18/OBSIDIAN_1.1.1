---
name: ppj-project-onboarding
description: Register / onboard a NEW PPJ project (SOW, proposal, BRD) into this vault through the PPE engine. Use instead of writing workspace documents, registry rows or canvas cards by hand.
---

# PPJ project onboarding (PPE V2.0)

Deterministic work is done by `scripts/ppj_engine.py`. Spend tokens only on what code cannot decide.

1. **Identity first.** `python scripts/ppj_engine.py query --alias "<name>" --json`. If it resolves, the project exists: use the `ppj-project-update` skill instead.
2. **Source into the vault.** Copy the source byte-identical into `03_Projects/<code>/Evidence/` (create the folder) or keep it where it already is inside the vault. Raw customer / PO spreadsheets stay outside the vault: register path + SHA-256 only.
3. **Prepare (reads the source once, cached).**
   Write a manifest (template: `06_AI_Automation/PPE/PPE_SPEC.md`), then
   `python scripts/ppj_engine.py onboard --manifest <m>.yaml --prepare --json`.
   It returns record counts, unresolved tables and missing business inputs. Read only the unresolved source sections it lists (`context --level L3 --ids ...`), not the whole SOW.
4. **Your judgement goes into the manifest only:** code (`<DEPT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>`), Primary Domain (read `03_Projects/_Registry/PPJ_PORTFOLIO_DOMAIN_MODEL.md` if unsure), stage, outcome, problem, users, next action, initial tasks, process line, governance note. Unknown = leave TBD. Never invent owners, dates, approvals or API capabilities.
5. `onboard --dry-run` -> check `files_to_write`, warnings -> `onboard --apply`. Apply runs the existing registration and task scripts inside one transaction, validates, and rolls back on failure.
6. Report: `validate --project <code>`; give the user the result lines, warnings and any TBD inputs. Do not paste generated documents into the chat.

Rules: never hand-edit text between `<!-- PPE:BEGIN ... -->` markers (record an event or edit the source). Never run `register_ppj_project.py --create-canvas-card` or `sync_ppj_executive_canvas_state.py --to-canvas --apply`. Rollback: `transaction rollback --run-id <id>`.
