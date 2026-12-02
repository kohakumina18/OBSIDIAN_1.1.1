---
type: "project_profile"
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
# Project Profile and Charter

## 1. Identity

| Field | Value | Note |
| --- | --- | --- |
| Canonical code | PUR_AveryOrderAutomation_v1.0.0 | Portfolio standard `<DEPT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>` |
| Project ID (source) | PPJ_AVERY_ORDER_AUTOMATION | Kept as alias |
| Proposed folder (source) | MER_AVERY_Order_Automation_v1.0 | Kept as alias; not used as folder |
| Title | Avery Order Intelligence & B2B Integration | |
| Vietnamese title | Tự động hóa chuẩn bị đơn đặt PLHT và tích hợp hệ thống đặt hàng Avery Dennison | |
| Other aliases | PPJ Avery Order Automation; WFX Avery Integration; Avery B2B Integration; PLHT Order Automation; CMS-to-AD Order Automation | |
| Primary Domain | Sourcing / Purchasing | Domain model: Purchasing = transaction, allocation, indent; the SOW makes PUR responsible for quantity basis, templates and order release. Needs owner confirmation (REG-01) |
| Secondary domains (tags) | Merchandising, B2B Commerce, ERP Integration, AI & Automation | Tags only, no duplicate cards |
| Delivery stream / stage | INTERNAL DEVELOPMENT / ANALYSIS | PPJ builds; AD and WFX are counterparties, not the developer |
| Lifecycle / status | Analysis / Active | Equivalent of "Discovery / Requirements Analysis" |
| SOW version | 0.1 DRAFT | `v1.0.0` in the code is a naming version, not a delivered release |
| Business owner / Technical owner | TBD / TBD | No names invented |

## 2. Purpose

PPJ wants to stop re-entering the same PLHT (phụ liệu hoàn tất, finishing trims) ordering data across MER emails, CMS files, WFX purchase orders and Avery Dennison order forms or platform, and eventually exchange orders with AD through a supported channel. The sample evidence shows the problem is wider than connectivity: quantity version selection, size-level processing, OC/Indent allocation, variable printing content, product-specific templates and human approval all have to be solved first.

## 3. Objectives

| ID | Objective | Evidence state |
| --- | --- | --- |
| OBJ-01 | Reduce manual re-entry between WFX and AD (SOW D01) | USER-CONFIRMED OBJECTIVE |
| OBJ-02 | Produce a validated, traceable internal order package from MER request + CMS + verified WFX data (WS1) | PROPOSED |
| OBJ-03 | Assess and, if authorized, pilot a supported WFX-AD order exchange with acknowledgement and reference (WS2) | PROPOSED, conditional |
| OBJ-04 | Trace Request -> CMS version -> OC/Indent -> WFX PO -> AD order reference | PROPOSED |

## 4. Scope summary

In scope and out of scope are kept in one place: [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Scope_and_Business_Rules|Scope and Business Rules]]. Out of scope in short: payment automation, invoice posting, vendor substitution, sourcing marketplace, replacing WFX or AD, automatic artwork / TPP creation, auto-approving label content, calling unauthorized endpoints, production API without vendor sign-off, full procurement automation, ERP replacement, new DWH integration scope.

## 5. Evidence taxonomy

The vault uses `confidence` (Needs Confirmation / Confirmed) and status words. This project uses the SOW taxonomy and maps it as follows:

| Project evidence state | Meaning | Vault `confidence` mapping |
| --- | --- | --- |
| OBSERVED | Directly seen in a supplied source | Confirmed (source fact only) |
| DERIVED | Calculated or reconciled from observed data | Confirmed (calculation only) |
| USER-CONFIRMED OBJECTIVE | Objective stated by the user | Confirmed (objective only) |
| PROPOSED | Suggested requirement, design or solution | Needs Confirmation |
| OPEN | Requires confirmation | Needs Confirmation |
| APPROVED | Approved by an authorized stakeholder | Confirmed |
| DEMO VERIFIED | Seen working in a demonstration | Needs Confirmation until tested |
| VERBAL CONFIRMATION | Said but not documented or tested | Needs Confirmation |
| TEST VERIFIED | Supported by test evidence | Confirmed |

No item in this workspace is APPROVED, DEMO VERIFIED or TEST VERIFIED as of 2026-12-02.

## 6. Stakeholder register (roles only)

| Stakeholder group | Interest | Role in project | Named person |
| --- | --- | --- | --- |
| PPJ Merchandise (MER) | Correct PLHT request, print content, TPP | Source of request and content; reviewer | TBD |
| PPJ Purchasing (PUR) | Less re-entry, correct quantities, order release | Primary user; proposed accountable for quantity basis | TBD |
| Email recipient in SRC-01 | Receives the PLHT request ("em kiểm tra & đặt hàng") | Observed recipient only; role and authority unconfirmed | Not assigned as owner |
| PPJ WFX system owner | PO data, approval state, writeback | Data authority for PO (proposed) | TBD |
| PPJ IT / AI & Automation / BA | Design, prototype, integration | Proposed project owner for automation | TBD |
| Planning | Allocation inputs | Consulted | TBD |
| QA | Test evidence | UAT support | TBD |
| AD Customer Service / Operations | Order channels, templates, acknowledgement | External: templates, rules | TBD |
| AD IT / Digital | API / EDI / file exchange | External: integration capability | TBD |
| WFX technical team | Outbound PO, writeback, custom integration | External: integration capability | TBD |
| Brand (Target) content owner | Printing content | Consulted via MER | TBD |

## 7. RACI (proposed, from SOW section 17)

| Work item | Accountable | Responsible | Consulted |
| --- | --- | --- | --- |
| Confirm request, TPP, retail / content | MER business owner | MER | PUR, brand / AD CS |
| Quantity basis and OC/Indent allocation | PUR business owner (to confirm) | PUR + MER | Planning, WFX owner |
| Product templates / AD rules | AD designated owner | AD CS / digital team | PUR, PPJ IT |
| WFX PO / access / writeback | PPJ WFX system owner | WFX technical team | PUR, PPJ IT |
| Automation and validation design | PPJ IT project owner | BA / AI & Automation / Dev | MER, PUR, QA |
| UAT and business release | PPJ business owner | PUR / MER users + QA | AD CS, PPJ IT |
| API / EDI POC | PPJ IT project owner | PPJ IT + AD / WFX technical teams | Business owners, security |

All assignments are PROPOSED. Names, permissions and accountability are confirmed through task P0-13.

## 8. Constraints

- No production order is placed, no supplier API is called and no external system is changed under this project until Gate C / Gate D evidence exists.
- PPJ customer, supplier, barcode and PO data are not sent to external AI services without approval (NFR-02).
- No technology stack, schedule, budget or SLA is approved (D12).

## Related

[[PUR_AveryOrderAutomation_v1.0.0/00_Project_Home|Project Home]] · [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Project_Plan|Project Plan]] · [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log|Decision Log]]

Related Concepts: [[Stakeholder Management]] · [[Impact Analysis]]
