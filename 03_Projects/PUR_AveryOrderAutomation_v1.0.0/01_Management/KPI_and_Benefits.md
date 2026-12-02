---
type: "kpi_benefits"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "PROPOSED"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Benefits and KPI Framework

Baselines and business targets are TBD until measured and approved. No ROI or annual saving is claimed. Machine run time is not counted as labour saved.

| KPI | Definition | Formula | Measurement source | Baseline | Target | Frequency | Proposed owner | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Active manual preparation time | Active minutes per request from complete inputs to approved draft | sum(active minutes) / requests, same complexity | Time study during walkthrough (Q23), later system log | TBD | TBD | Per pilot, then monthly | PUR (TBD) | OPEN |
| Re-entry count | Fields / lines re-typed between sources, WFX and AD | count per request | Walkthrough observation (P0-01) | TBD | TBD | Per pilot | BA (TBD) | OPEN |
| Quantity reconciliation pass rate | Drafts passing quantity / identifier validation / drafts tested | passed / tested | Validation report | n/a | UAT proposed: 100% of approved test scope | Per test cycle | QA (TBD) | PROPOSED threshold |
| First-pass order acceptance | Orders accepted by AD on first submission / submitted | accepted first time / submitted | AD acknowledgement records | TBD | TBD | Monthly | PUR (TBD) | OPEN |
| Exception rate | Requests with blocking exception / total requests, by cause | blocked / total | Exception queue | TBD | Not targeted until cause mix known | Monthly | PUR (TBD) | PROPOSED |
| Rework rate | Requests reworked after review or AD rejection / total | reworked / total | Review log, AD rejections | TBD | TBD | Monthly | PUR (TBD) | OPEN |
| Traceability coverage | Approved order lines with source + rule + PO / reference mapping / approved lines | traced / approved | Audit trail | n/a | UAT proposed: 100% in approved test scope | Per test cycle | IT (TBD) | PROPOSED threshold |
| Duplicate order count | Commercial orders duplicated by the automation | count | Submission log + AD records | n/a | UAT proposed: 0 | Continuous | IT (TBD) | PROPOSED threshold |
| Acknowledgement lead time | Time from verified dispatch to AD business acknowledgement | ack time - dispatch time | Dispatch and acknowledgement records | TBD | Depends on AD | Monthly | PUR (TBD) | OPEN |
| Operator adoption | Eligible requests prepared through the new flow / eligible requests | via flow / eligible | Usage log | n/a | TBD | Monthly after rollout | Business owner (TBD) | OPEN |
| Net labour hours saved | (baseline active minutes - post-automation active minutes) x actual volume / 60 | as stated | Time study + volume | TBD | Measured after pilot | After pilot | Business owner (TBD) | OPEN |

The three proposed UAT thresholds (100% approved-scope reconciliation, 100% traceability in approved test scope, zero duplicate commercial orders) are acceptance thresholds, not achieved KPIs.

Before any business case: measure integration cost, licence / EDI / infrastructure / support cost and exception-handling effort.

## Evidence Basis

- SOW v0.1 section 20
