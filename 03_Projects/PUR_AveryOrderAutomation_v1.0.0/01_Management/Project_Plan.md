---
type: "project_plan"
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
# Project Plan and Delivery Roadmap

Phases are condition-based (SOW section 19). No dates, effort estimates or budget are committed (D12 OPEN).

## Phases

| Phase | Workstream | Work | Deliverable | Exit gate |
| --- | --- | --- | --- | --- |
| P0 - Discovery | WS1 + WS2 | Current process walkthrough, approved rules, correct templates, business ownership, source authority | Signed discovery recap; rules / mapping baseline | Gate A |
| P1 - Parser and rule engine | WS1 | CMS block parsing, normalization, quantity reconciliation, canonical model, request capture, internal validation prototype | Tested normalized dataset; validation report (no submission) | Internal review |
| P2 - Excel preparation | WS1 | Approved template selection, draft generation, preview, review and approval, export validation, audit | Vendor-ready test drafts + SOP | Gate B (WS1 UAT pass) |
| P3 - Integration feasibility | WS2 | WFX and AD workshops, supported protocol, technical access, message contract, POC design | Feasibility matrix; architecture; approved POC test plan | POC approval |
| P4 - Integration POC | WS2 | Authorized test transmission, accepted / rejected acknowledgement, AD reference, duplicate prevention, timeout reconciliation, WFX reference reconciliation | Evidence pack | Gate C (WS2 POC pass) |
| P5 - Controlled rollout | WS1 + WS2 | Security, UAT, vendor approval, SOP, monitoring, support | Production readiness review | Gate D |

## Parallelism rules

- P1 can start with the parser and an internal review report while P0 is still confirming vendor templates.
- P3 can run in parallel with P0 / WS1 if AD and WFX resources are available.
- No vendor-ready file and no production order before the matching dependencies are closed.
- WS1 does not depend on WS2. WS2 POC (P4) depends on P3 and on WS1's canonical order model and approval controls.

## Workstream dependency roadmap (DGM-10)

```mermaid
flowchart LR
    P0["P0 Discovery"] --> GA{"Gate A"}
    P0 -.->|"prototype may start"| P1["P1 Parser and rule engine"]
    GA --> P2["P2 Excel preparation"]
    P1 --> P2
    P2 --> GB{"Gate B WS1 UAT"}
    P0 -.->|"parallel if vendors available"| P3["P3 Integration feasibility"]
    P3 --> P4["P4 Integration POC"]
    P1 -.->|"canonical model reused"| P4
    P4 --> GC{"Gate C WS2 POC"}
    GB --> P5["P5 Controlled rollout"]
    GC -.->|"only if WS2 approved"| P5
    P5 --> GD{"Gate D Production"}
```

Legend: solid = required dependency; dotted = optional or conditional path. All phases are PROPOSED.

## Current position

P0 Discovery. Gate A not passed. See [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Milestones|Milestones and Gates]] and the backlog in [[PUR_AveryOrderAutomation_v1.0.0/08_Implementation/Implementation_Plan|Implementation Plan]].

## Evidence Basis

- Source: SOW v0.1 sections 19 and 16.2 ([[PUR_AveryOrderAutomation_v1.0.0/Evidence/PPJ_AVERY_Order_Automation_Integration_SOW_v0.1|SOW]])
- Last verified: 2026-12-02
