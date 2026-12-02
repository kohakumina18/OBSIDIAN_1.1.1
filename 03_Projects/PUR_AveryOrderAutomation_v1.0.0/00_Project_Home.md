---
type: "project_home"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
title: "Avery Order Intelligence & B2B Integration"
title_vi: "Tự động hóa chuẩn bị đơn đặt PLHT và tích hợp hệ thống đặt hàng Avery Dennison"
aliases: ["PPJ_AVERY_ORDER_AUTOMATION", "MER_AVERY_Order_Automation_v1.0", "PPJ Avery Order Automation", "WFX Avery Integration", "Avery B2B Integration", "PLHT Order Automation", "CMS-to-AD Order Automation"]
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
primary_domain: "Sourcing / Purchasing"
secondary_domains: ["Merchandising", "B2B Commerce", "ERP Integration", "AI & Automation"]
delivery_stream: "INTERNAL DEVELOPMENT"
delivery_stage: "ANALYSIS"
lifecycle: "Analysis"
status: "Active"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "PROPOSED"
business_owner: "TBD"
technical_owner: "TBD"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
tags: ["ppj", "purchasing", "merchandising", "b2b-commerce", "wfx", "avery-dennison", "automation"]
---
# Avery Order Intelligence & B2B Integration

Tự động hóa chuẩn bị đơn đặt PLHT và tích hợp hệ thống đặt hàng Avery Dennison.

Canonical code `PUR_AveryOrderAutomation_v1.0.0`. The `v1.0.0` is the portfolio naming version, not a software release; the SOW is DRAFT v0.1 and nothing has been built.

## Executive Snapshot

| Field | Value | Evidence |
| --- | --- | --- |
| Objective | Reduce repetitive PLHT order preparation and re-entry between Merchandise requests, CMS, WFX purchase orders and Avery Dennison (AD); later enable a supported WFX-AD order exchange | USER-CONFIRMED OBJECTIVE (SOW D01) |
| Business problem | Ordering data is scattered across MER email, CMS size-level data, WFX PO and AD forms; quantity version, OC/Indent allocation, printing content and product templates are unconfirmed | OBSERVED in samples |
| Delivery position | INTERNAL DEVELOPMENT / ANALYSIS (Discovery / Requirements Analysis) | Registered 2026-12-02 |
| Evidence readiness | Sources OBSERVED; requirements PROPOSED; business rules partly observed, none approved | [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Source_Inventory\|Evidence register]] |
| WS1 status | Discovery and prototype preparation; vendor-ready output blocked | See dashboard below |
| WS2 status | DISCOVERY - NOT VERIFIED; no WFX or AD API/EDI capability confirmed | See dashboard below |
| Last confirmed update | 2026-12-02 (SOW v0.1 draft) | SOW document control |
| Proposed stakeholders | MER, PUR, PPJ IT / AI & Automation, WFX technical team, AD Customer Service and AD IT (roles only, no names confirmed) | SOW section 17 |
| Progress | Not measured; documentation is not implementation progress | Section 10 of the execution prompt |

### Readiness (kept separate)

| Dimension | State |
| --- | --- |
| Documentation readiness | Discovery pack, requirements, rules, data spec, test catalogue and questionnaires drafted (v0.1, PROPOSED) |
| Business readiness | NOT READY: quantity basis, allocation, templates, TPP, product rules, owners unconfirmed |
| Technical readiness | NOT VERIFIED: no prototype, no stack decision, no WFX or AD access |
| Production readiness | NOT VERIFIED: Gates A-D all pending |

### Critical blockers

B01 templates, B02 quantity version, B03 allocation, B04 TPP / print content, B05 consumption / MOQ / UOM, B06 WFX PO sample, B07 WFX capability, B08 AD API/EDI capability, B09 master data and dates, B10 approval ownership. Details: [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Risks_Issues|Risks and Issues]].

### Immediate next actions

1. Walk through one complete PLHT ordering case with the person who places orders ([[PUR_AveryOrderAutomation_v1.0.0-TASK-001_P0-01-Walk-through-one-complete-PLHT-ordering-case|P0-01]]).
2. Confirm quantity basis and allocation for KLG3MM / L03XPL (P0-02 to P0-05).
3. Request the correct Matchbook and RFID Hangtag templates from AD (P0-06, P0-07).
4. Obtain TPP, consumption / MOQ rules and the matching WFX PO (P0-08 to P0-10).
5. Arrange the WFX x AD technical feasibility workshop (P0-15 to P0-17).

## Project Navigation

| Area | Notes |
| --- | --- |
| Charter, stakeholders, RACI | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Project_Profile\|Project Profile and Charter]] |
| Status and executive update | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Weekly_Status\|Weekly Status]] |
| Roadmap and gates | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Project_Plan\|Project Plan]], [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Milestones\|Milestones and Gates]] |
| Benefits and KPI | [[PUR_AveryOrderAutomation_v1.0.0/01_Management/KPI_and_Benefits\|KPI and Benefits]] |
| SOW (original, preserved) | [[PUR_AveryOrderAutomation_v1.0.0/Evidence/PPJ_AVERY_Order_Automation_Integration_SOW_v0.1\|SOW v0.1]] |
| Business context and request baseline | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Business_Context\|Business Context]] |
| BRD (decision-driven) | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/BRD\|BRD]] |
| Scope and business rules | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Scope_and_Business_Rules\|Scope and Business Rules Catalogue]] |
| Discovery questionnaires | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Discovery_Questionnaires\|Discovery Questionnaires]] |
| Workshops and meeting template | [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Workshop_Pack\|Workshop Pack]] |
| Process | [[PUR_AveryOrderAutomation_v1.0.0/03_Process/AS_IS_Process\|AS-IS]], [[PUR_AveryOrderAutomation_v1.0.0/03_Process/TO_BE_Process\|TO-BE]], [[PUR_AveryOrderAutomation_v1.0.0/03_Process/Process_Gaps\|Gaps and Exceptions]] |
| Source and evidence register | [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Source_Inventory\|Data Source Inventory]] |
| CMS and AD template analysis, data mapping, canonical model | [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Spec\|Data Specification]] |
| Quantity reconciliation, data quality, traceability | [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Quality_and_Traceability\|Data Quality and Traceability]] |
| Requirements | [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Functional_Requirements\|Functional and Non-functional Requirements]], [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Use_Cases\|Use Cases]], [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Acceptance_Criteria\|Acceptance Criteria]] |
| Architecture | [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Solution_Overview\|Solution Overview]], [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Integration_Spec\|Integration Discovery and State Machine]] |
| Tests | [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/UAT_Cases\|Test Catalogue TC-01 to TC-20]], [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/UAT_Plan\|UAT Plan]], [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/Defect_Log\|Defect Log]] |
| Backlog and roadmap | [[PUR_AveryOrderAutomation_v1.0.0/08_Implementation/Implementation_Plan\|Implementation Plan and Backlog]] |
| Governance | [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Risks_Issues\|Risks and Issues]], [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log\|Decision Log and Open Questions]], [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Dependencies\|Dependencies and Related Projects]], [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Change_Log\|Change Log]] |
| Meeting notes | None yet. New notes use the template in [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Workshop_Pack\|Workshop Pack]] and go to `08_Meeting_Notes/` |
| Canvas | [[PUR_AveryOrderAutomation_v1.0.0/Avery_Project_Command_Center.canvas\|Project Command Center]], [[PUR_AveryOrderAutomation_v1.0.0/Project_Executive_Board.canvas\|Project Executive Board (tasks)]] |
| Validation report | [[PUR_Avery_Order_Automation_Obsidian_Integration_Report\|Integration and Validation Report]] |

## Workstream Dashboard

| Item | WS1 - PLHT Order Preparation Automation | WS2 - WFX x Avery B2B Integration |
| --- | --- | --- |
| Objective | Turn CMS, MER requirements and verified WFX data into an internally reviewed, validated order package | Transmit approved POs through an officially supported channel and receive acknowledgement and AD reference |
| Readiness | Sample evidence available; parser and internal validation prototype can be designed; vendor-ready output BLOCKED | DISCOVERY - NOT VERIFIED; no endpoint, authorization, sandbox or schema confirmed |
| Dependencies | Approved quantity basis, allocation bridge, product templates, TPP, product quantity rules, master data | WFX outbound / writeback capability, AD API / EDI / file option, test environment, commercial terms |
| Blockers | B01-B06, B09, B10 | B07, B08, B10 |
| Next deliverable | Discovery recap (Gate A) and agreed CMS parser / reconciliation prototype scope (P0-14) | Integration feasibility matrix with vendor evidence (P0-15, P0-16) |
| Proposed responsible team | PPJ IT / AI & Automation with PUR and MER (proposed, unconfirmed) | PPJ IT / BA with WFX and AD technical teams (proposed, unconfirmed) |
| Exit gate | Gate A, then Gate B (WS1 UAT pass) | Gate C (WS2 POC pass) |

The two workstreams share the canonical order model but are not sequential: WS1 P1 prototype work can start while P0 discovery is open, and WS2 feasibility (P3) can run in parallel.

## Decision Center

Open P0 decisions from the [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log|Decision Log]]:

| ID | Decision | Status |
| --- | --- | --- |
| D02 | Canonical order + Excel preparation before any production API | PROPOSED |
| D03 | WFX = PO authority; approved CMS version = garment quantity authority | PROPOSED |
| D04 | Quantity basis T/U/V/Y and allocation group | OPEN P0 |
| D05 | Mapping D14/D21, OC ranges, Indent, CPOF/LOT | OPEN P0 |
| D06 | AD templates for UT27_06A02 and UT27_50A01 | OPEN P0 |
| D07 | Consumption / allowance / MOQ / UOM | OPEN P0 |
| D08 | TPP and final printing specs | OPEN P0 |
| D09 | WFX PO data, approved trigger, AD writeback | OPEN P0 |
| D10 | AD API / EDI, permission, sandbox, cost | OPEN P0 |
| D11 | Dates, master data, grouping, approval roles | OPEN P0 |
| REG-01 | Primary Domain and canonical code assigned at registration (Sourcing / Purchasing, PUR prefix) | PROPOSED - needs owner confirmation |

## Action Center

The vault has no Dataview or Tasks query blocks in project notes, so actions are listed statically. Task notes are the source of truth for status.

| Task | Workstream | Blocker |
| --- | --- | --- |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-001_P0-01-Walk-through-one-complete-PLHT-ordering-case\|P0-01 Walk through one PLHT ordering case]] | WS1 | - |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-002_P0-02-Confirm-approved-CMS-quantity-version\|P0-02 Approved CMS quantity version]] | WS1 | B02 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-003_P0-03-Confirm-LOT-CPOF-allocation-version\|P0-03 LOT/CPOF allocation version]] | WS1 | B02 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-004_P0-04-Confirm-D14-D21-and-OC-Indent-allocation\|P0-04 D14/D21 and OC/Indent allocation]] | WS1 | B03 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-005_P0-05-Clarify-OC-range-notation\|P0-05 OC range notation]] | WS1 | B03 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-006_P0-06-Obtain-approved-Matchbook-order-template\|P0-06 Matchbook template]] | WS1 | B01 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-007_P0-07-Obtain-approved-RFID-Hangtag-order-template\|P0-07 RFID Hangtag template]] | WS1 | B01 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-008_P0-08-Obtain-TPP-and-final-printing-content\|P0-08 TPP and printing content]] | WS1 | B04 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-009_P0-09-Confirm-consumption-allowance-MOQ-UOM-and-rounding\|P0-09 Consumption / allowance / MOQ / UOM]] | WS1 | B05 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-010_P0-10-Obtain-matching-WFX-PO-sample\|P0-10 Matching WFX PO sample]] | WS1 | B06 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-011_P0-11-Confirm-ship-to-bill-to-and-factory-master\|P0-11 Ship-to / bill-to / factory master]] | WS1 | B09 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-012_P0-12-Confirm-date-semantics-and-delivery-rules\|P0-12 Date semantics]] | WS1 | B09 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-013_P0-13-Confirm-approval-and-release-responsibilities\|P0-13 Approval and release roles]] | WS1 | B10 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-014_P0-14-Define-CMS-parsing-and-reconciliation-prototype\|P0-14 CMS parser prototype scope]] | WS1 | - |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-015_P0-15-Confirm-official-Avery-integration-options\|P0-15 Avery integration options]] | WS2 | B08 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-016_P0-16-Confirm-WFX-outbound-and-writeback-capabilities\|P0-16 WFX outbound / writeback]] | WS2 | B07 |
| [[PUR_AveryOrderAutomation_v1.0.0-TASK-017_P0-17-Obtain-authorized-integration-test-conditions\|P0-17 Integration test conditions]] | WS2 | B07, B08 |

## Guardrails

- This workspace is documentation only. It is not a production application, not a completed integration, not a completed UAT and not authorization to place orders.
- No WFX table, WFX field, AD API endpoint or AD schema has been verified. Do not add one without vendor evidence.
- No owner, approver, date, budget, estimate or ROI has been confirmed. Use TBD.
- Raw CMS and AD workbooks are not copied into the synced vault; they are registered by path and hash only.

## Related

- Root note: [[PUR_AveryOrderAutomation_v1.0.0]]
- Memory card: [[PUR_AveryOrderAutomation_v1.0.0.memory]]
- Portfolio: [[PPJ_PORTFOLIO_CURRENT_SNAPSHOT]], [[PPJ_Executive_Board_v2.canvas|Executive Board]]
