---
type: "risks_issues"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Risks and Control Register

**All ratings are PRELIMINARY** (proposed by this integration from the source design; no stakeholder has confirmed likelihood, severity or ownership). Owners are TBD. Source section 8 lists controls; the 18 risks R01-R18 are those requested for this integration.

| Risk ID | Risk | Cause | Potential impact | Likelihood (prelim.) | Severity (prelim.) | Mitigation | Detection | Contingency | Owner | Status | Use Case | Test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | Sending incorrect Packing List | Weak actual-vs-planned signal; wrong file in folder | Wrong export documents reach XNK | Medium | High | Business-defined actual signal (BR02); allowlist; shadow run; human review when unsure | Review queue; UAT zero-misdistribution gate | Recall email; manual correction by MER | TBD | OPEN (preliminary) | UC01 | TC01, TC05 |
| R02 | Sending duplicate email | Re-copy, rename, concurrent runs, retry after timeout | XNK confusion, loss of trust | Medium | Medium | Business key + SHA-256 + atomic claim (DB unique constraint) | Duplicate counter in audit log | Notify XNK; reconcile log | TBD | OPEN (preliminary) | UC01-UC04 | TC02, TC03, TC17, TC20 |
| R03 | Sending incomplete or corrupted attachment | File still copying; corrupt or password-protected file | Unusable document sent | Medium | High | File stability check; open/validate before send; send original binary only | Validation failures logged | Move to exception folder; manual send | TBD | OPEN (preliminary) | UC01 | TC04, ET07 |
| R04 | Incorrect recipient routing | Recipient matrix unconfirmed (BR14) | Data to wrong people or deadline missed | Medium | High | Approved routing matrix in configuration; recipient allowlist | Unknown recipient triggers review | Manual redirect | TBD | OPEN (preliminary) | UC01-UC04 | GAP; ET09 |
| R05 | Revised PL not detected | No revision rule (BR05); different hash taken for a new document | XNK works from a superseded PL | Medium | High | Approved revision rule; hash change goes to review until rule exists | Hash-change alerts | Manual resend | TBD | OPEN (preliminary) | UC01 | TC06 |
| R06 | Stale order tracking data | Merchandiser did not update Excel; file mtime is not row freshness | Wrong or missing reminders and alerts | High | Medium | Freshness check and warning; define update owner | Source_Updated_At age report | Manual check by MER lead | TBD | OPEN (preliminary) | UC02-UC04 | TC19, ET08 |
| R07 | Incorrect shipment date interpretation | ETD vs ex-factory vs delivery undefined (C02); calendar vs working days (C05) | Reminders fire on the wrong day | High | High | Confirm definition before build; configuration, not hard-coding | Sample reconciliation in shadow run | Disable reminders until confirmed | TBD | OPEN (preliminary) | UC02 | TC07, ET12 |
| R08 | Missing partial shipment | Style or PO used as the key; lots not tracked | Remaining lot not reminded or reminded after shipping | Medium | Medium | Use Shipment_ID / lot in the key (never Style alone) | Lot-level reconciliation | Manual list | TBD | OPEN (preliminary) | UC02, UC04 | TC09 |
| R09 | Incorrect material readiness definition | L1-L4 not agreed (D04) | False alerts or missed shortages | High | High | Workshop decision; version the definition | Shadow-run comparison with MER judgement | Status-only fallback | TBD | OPEN (preliminary) | UC03 | TC11, TC12 |
| R10 | Missing material data treated as ready | Blank status read as OK | Silent shortage | Medium | High | Unknown is not ready (BR11); alert on data quality | UNKNOWN count per run | Manual check | TBD | OPEN (preliminary) | UC03 | TC13, ET11 |
| R11 | Incorrect monthly reporting period | Current vs next month undefined (E04) | Wrong plan to XNK | Medium | High | Period in configuration; period shown in subject; approval gate | Period check before send | Resend corrected plan | TBD | OPEN (preliminary) | UC04 | TC15, ET10 |
| R12 | Email delivery uncertainty | SMTP accepts without confirming delivery; timeouts | Assumed delivered but not | Medium | Medium | SENT means accepted by provider only; UNCERTAIN state; reconcile before retry | Message_ID tracking | Manual confirmation with recipient | TBD | OPEN (preliminary) | UC01-UC04 | TC18, ET04 |
| R13 | Shared folder unavailable | Network, permission, Docker path mapping | No detection of new Packing Lists | Medium | Medium | Health check; alert operator; mount verified in container | Heartbeat / last-seen file time | Manual monitoring | TBD | OPEN (preliminary) | UC01 | ET01 |
| R14 | Unauthorized disclosure of business documents | Wrong recipient; external AI service; verbose logs | Confidential data leak | Low | High | Least-privilege account; allowlist; no external AI without security approval; limited logging | Access review | Incident process (IT policy) | TBD | OPEN (preliminary) | UC01-UC04 | ET09 |
| R15 | Excel schema changes | Column renames, merged cells, hidden sheets | Mapping breaks silently | High | Medium | Mapping configuration; schema check each run | Schema validation failures | Pause workflow, notify owner | TBD | OPEN (preliminary) | UC02-UC04 | TC14 |
| R16 | Missed scheduled execution | n8n or host down at trigger time | Reminder window missed | Medium | Medium | Catch-up rule (needs approval); monitor schedule | Run-gap detector | Manual run | TBD | OPEN (preliminary) | UC02-UC04 | ET02 |
| R17 | Concurrent execution causing duplication | Two executions of the same file or key | Duplicate send | Medium | Medium | Atomic claim; concurrency limit | Claim-conflict log | Reconcile | TBD | OPEN (preliminary) | UC01 | TC20, ET05 |
| R18 | Unclear operational ownership | No business or technical owner confirmed | No one fixes errors or approves rules | High | High | Name owners before Gate 2 | Owner field in registry | Escalate to Merchandising head | TBD | OPEN (preliminary) | UC01-UC04 | n/a |

## Email processing states (proposed)

`DETECTED -> VALIDATED -> (PENDING_REVIEW -> APPROVED | REJECTED) -> SENDING -> SENT | FAILED | UNCERTAIN`; `DUPLICATE` for a detected repeat.

- `SENT` means the mail provider accepted the message. It does not prove inbox delivery or that anyone read it.
- Do not claim SMTP provides exactly-once delivery. When the outcome is `UNCERTAIN`, reconcile with the mail log or human review before retrying.

## Idempotency keys (proposed; validate against real business granularity)

| Workflow | Key |
| --- | --- |
| WF01 | DocumentBusinessKey + FileHash + Revision (source: Business Key + File Hash; `Revision` is added here because a different hash is not automatically a valid new PL) |
| WF02 | ShipmentKey + PlannedShipmentDate + ReminderStage |
| WF03 | OrderKey + MaterialSyncDate + AlertStage |
| WF04 | Team + ReportingMonth + ReportVersion |

Safeguards: database unique constraint for an atomic claim, concurrency control, and linking each alert key to its digest email batch.

## Issues

None recorded. No development has started.

Related: [[Decision_Log]] | [[Dependencies]] | [[../07_Test_UAT/UAT_Cases]]
