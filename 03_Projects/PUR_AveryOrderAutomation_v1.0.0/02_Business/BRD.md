---
type: "brd"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "PROPOSED"
business_owner: "TBD"
technical_owner: "TBD"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Business Requirements Document (decision-driven)

This BRD summarises the problem and the decisions needed. Detailed content lives in one place each and is linked, not copied.

| Section | Content | Single source |
| --- | --- | --- |
| Problem | Repeated entry of PLHT order data across MER email, CMS, WFX PO and AD forms; data needs consolidation, version selection, allocation, printing rules and template selection before any integration | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Business_Context\|Business Context]] |
| Root cause | No canonical order request: sources are not linked, quantity authority is undefined, product templates and rules are not confirmed, vendor capabilities are unknown | Same |
| Decision needed | D02-D12 (sequencing, authorities, quantity, allocation, templates, rules, TPP, WFX / AD capability, roles, stack) | [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log\|Decision Log]] |
| Options | Excel template + human dispatch; official bulk upload / file exchange; API-to-API; EDI / partner; UI automation / RPA (not baseline) | [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Solution_Overview\|Solution Overview]] |
| Recommended option (PROPOSED, D02) | Build the canonical order model, rules and Excel preparation first (WS1); assess API / EDI in parallel (WS2); no production API without vendor authorization | Same |
| Expected outcome | Enter once at an authorized source; one standard draft from many sources showing direct / derived / manual / missing values; control quantity, content, mapping, deadline and duplication before release; trace Request -> CMS version -> OC / Indent -> WFX PO -> AD reference | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Project_Profile\|Charter]] |
| Process impact | AS-IS reconstructed from evidence, pending walkthrough; TO-BE adds ingestion, rule engine, review / approval, dispatch and acknowledgement tracking | [[PUR_AveryOrderAutomation_v1.0.0/03_Process/AS_IS_Process\|AS-IS]], [[PUR_AveryOrderAutomation_v1.0.0/03_Process/TO_BE_Process\|TO-BE]] |
| User behaviour impact | MER / PUR review a prepared draft instead of building it; exceptions are resolved in a queue; release needs an authorized approval tied to the exact payload | [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Use_Cases\|Use Cases]] |
| Data requirement | CMS size-level data, MER request, verified WFX PO, approved product profiles and templates, master data | [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Spec\|Data Specification]] |
| AI / automation design | Deterministic parsing, rules and template filling; workflow automation for routing; AI optional for free-text email extraction only, with evidence and review | [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Solution_Overview\|Solution Overview]] |
| Requirements | FR-01 to FR-19, NFR-01 to NFR-09 | [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Functional_Requirements\|Requirements]] |
| Business rules | BR-01 to BR-20 | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Scope_and_Business_Rules\|Business Rules Catalogue]] |
| Validation criteria | TC-01 to TC-20; Gates A-D | [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/UAT_Cases\|Test Catalogue]], [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Acceptance_Criteria\|Acceptance Criteria]] |
| Fallback | Manual Excel preparation and dispatch stays the baseline; without the right template only an internal review report is produced; WS2 failure does not block WS1 | [[PUR_AveryOrderAutomation_v1.0.0/03_Process/Process_Gaps\|Exceptions]] |
| KPI | Preparation time, re-entry count, reconciliation pass, first-pass acceptance, duplicates, traceability (baselines TBD) | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/KPI_and_Benefits\|KPI and Benefits]] |
| Risk | Wrong template, wrong quantity basis, D14 / D21 duplication, missing TPP, unsupported API, no writeback | [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Risks_Issues\|Risks and Issues]] |
| Next action | P0-01 walkthrough; P0-02 to P0-10 confirmations; P0-15 to P0-17 vendor discovery | [[PUR_AveryOrderAutomation_v1.0.0/08_Implementation/Implementation_Plan\|Backlog]] |

All requirements are PROPOSED and are not vendor commitments. The SOW is a scope proposal, not an implementation commitment, a quotation or an acceptance.

## Final scope position (SOW 25)

Two parts stay separate: order preparation automation (data structure, quantity, printing content, template) and order exchange integration (transmission, acknowledgement, writeback). Both use the same canonical order model so channel changes do not rebuild the logic. Parser and reconciliation design can start from the current samples. There is not enough data yet to issue a valid AD order file for KLG3MM / L03XPL, and no evidence confirms API or EDI for the PPJ account. This document is not an order instruction or a production authorization.

Related Concepts: [[Impact Analysis]] · [[Decision Matrix]]
