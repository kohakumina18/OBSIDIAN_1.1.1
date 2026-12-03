---
type: specification
title: PPE Manifest and Event Specification
schema_version: "2.0"
---
# PPE Manifest and Event Specification (schema 2.0)

The authoritative validators are `scripts/ppe/manifest.py` and `scripts/ppe/events.py`; unknown keys are rejected.

## Onboarding manifest

```yaml
schema_version: "2.0"
operation: onboard                      # optional, only value
project:
  code: PUR_ExampleOrderAutomation_v1.0.0   # or department + application (+ version, default 1.0.0)
  name: Example Order Automation            # required
  domain: Sourcing / Purchasing             # required; must exist in the portfolio domain model
  aliases: ["Example Order Automation"]     # must not belong to another project
  delivery_stream: INTERNAL DEVELOPMENT     # default
  delivery_stage: BACKLOG                   # default; one of the 8 stages
  lifecycle: Backlog                        # default from stage
  status: Pending Decision                  # default: Pending Decision for BACKLOG, else Active
  business_owner: TBD                       # defaults TBD (never invented)
  technical_owner: TBD
  priority: TBD
  outcome: "..."                            # required
  business_problem: "..."                   # required
  target_users: "..."                       # required
  next_action: "..."                        # required
  gate: "..."                               # optional
  capability: "..."                         # optional
sources:
  - path: 03_Projects/<code>/Evidence/source.md   # must be inside the vault
    type: sow
    authoritative: true
    profile: default                        # parser profile (scripts/ppe/config/parser_profiles.yaml)
tasks:                                      # optional; existing titles are skipped (idempotent)
  - {title: "...", acceptance: "...", priority: P0, status: backlog, owner: Needs Confirmation}
process: {flow: "...", control: "...", output: "..."}   # optional process-map entry
governance_note: "`<code>`: ..."            # optional snapshot governance bullet
registration_decision: "..."                # optional decision text
provisioning:                               # all true by default
  template_profile: standard                # standard | lightweight_automation | research_and_poc
  create_workspace: true
  create_tasks: true
  generate_documents: true
  update_registry: true
  update_snapshot: true
  update_executive_board: true
  update_portfolio_views: true
  update_domain_views: true
  update_roadmap: true
  update_process_map: true
  update_decision_log: true
governance: {preserve_existing: true, require_validation: true, allow_scope_expansion: false}
```

Template profiles decide which managed blocks are generated:

| Profile | Blocks |
| --- | --- |
| standard | requirements, business_rules, test_cases, use_cases, questions, decisions, risks, source_index |
| lightweight_automation | requirements, business_rules, test_cases, decisions, risks, source_index |
| research_and_poc | questions, decisions, risks, source_index |

## Event

```yaml
schema_version: "2.0"
event:
  id: null                 # optional; default = hash of type + project + changes (idempotent)
  type: status_changed
  project_id: PUR_ExampleOrderAutomation_v1.0.0
  occurred_at: null        # default today
changes: {status: Active, gate: "..."}
evidence: {source_path: null, verification_status: unknown}
options: {preserve_history: true, allow_scope_expansion: false}
```

| Type | Required `changes` | Guard | Artifacts touched |
| --- | --- | --- | --- |
| status_changed | status (+ lifecycle, gate, latest) | not Closed | snapshot JSON/MD, domain matrix, executive card text, memory card, checkpoint, ledger |
| progress_updated | progress (+ latest) | - | snapshot, card, checkpoint, ledger |
| priority_changed | priority | - | snapshot, card, memory card, checkpoint, ledger |
| owner_changed | business_owner and/or technical_owner | - | snapshot, memory card, checkpoint, ledger |
| blocker_added / blocker_resolved | blocker {description, category} / blocker_id, resolution | - | state, risks block, snapshot risks, checkpoint, ledger |
| risk_added / risk_updated | risk {description, severity, mitigation} / risk_id + fields | - | state, risks block, checkpoint, ledger |
| decision_proposed / decision_approved | decision {text} / decision_id, approver | approval needs evidence | state, decisions block, checkpoint, ledger |
| requirement_added | requirement {id, title, priority} | `allow_scope_expansion: true` | state, requirements block |
| requirement_updated / requirement_deprecated | requirement_id (+ status) | - | state, requirements block |
| source_updated | - | project has PPE facts | facts, all managed blocks, source index |
| milestone_updated | milestone {id, name, status, date} | - | state, checkpoint |
| project_closed | reason | evidence required | snapshot, domain matrix, card text + move to CLOSED lane, memory card |

Evidence for guarded events: `evidence.source_path` and `verification_status` in document, approved, user_confirmed, test_verified. Stage changes other than closure are made by moving the card on the Executive Board.
