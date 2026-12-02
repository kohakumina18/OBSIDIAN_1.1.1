---
type: "uat_plan"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# UAT Plan

Status: **NOT_STARTED**. Gate 4 cannot open until Gates 1-3 close (see the gate table in [[UAT_Cases]]).

## Approach (proposed)

1. **SIT** on a non-production n8n instance with sample files and an internal test mailbox.
2. **Shadow run**: workflows generate previews or drafts and never send to real recipients (`production_email_enabled = false`).
3. **UAT** with real data, 1-2 weeks, with Merchandisers and XNK (question F08 asks whether this is possible).
4. **Production readiness review** (Gate 5) with an explicit activation approval.

## Participants

Business owner, Merchandisers, XNK, PUR, IT Operations: all TBD / unconfirmed.

## Entry criteria

Representative source files received, mapping approved, recipient matrix approved, rules in [[../02_Business/Scope_and_Business_Rules]] approved.

## Exit criteria

Zero incorrect distributions and zero unintended duplicates during UAT (proposed KPI), critical defects closed, approval recorded by the business owner.

No test has been executed. No defect exists. See [[UAT_Cases]].
