---
type: project
project_name: "PUR_AveryOrderAutomation_v1.0.0"
project_code: "PUR_AveryOrderAutomation_v1.0.0"
canonical_code: "PUR_AveryOrderAutomation_v1.0.0"
current_file: "PUR_AveryOrderAutomation_v1.0.0.md"
department: "PUR"
object: "AveryOrder"
project_characteristic: "Automation"
version: "1.0.0"
phase: "Analysis"
lifecycle: "Analysis"
cluster: "Sourcing / Purchasing"
priority: "TBD"
business_owner: "TBD"
ba_coordination: "TBD"
technical_members: ["TBD"]
status: "Registered"
last_updated: "2026-12-02"
last_verified: "2026-12-02"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
confidence: "Needs Confirmation"
---

# PUR_AveryOrderAutomation_v1.0.0

<!-- PPJ_PROJECT_KNOWLEDGE_START -->
## Business Problem

PLHT ordering data is re-entered across MER email, CMS size-level data, WFX PO and Avery order forms; quantity versions, OC/Indent allocation, product-specific printing rules and templates are unconfirmed; WFX/Avery API or EDI capability is unverified.

## Business Outcome

Prepare validated, traceable PLHT order packages for Avery Dennison from MER requests, CMS and verified WFX PO data (WS1), and assess an officially supported WFX-Avery order exchange (WS2); no unapproved order submission.

## Target Users

PPJ Purchasing and Merchandise users who prepare and release PLHT orders to Avery Dennison

## Systems / Data

PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md; KLG3MM & L03XPL - CMS.xlsx; Worksheet 1 in AVERY-PO 2026.xlsx; MER PLHT request email (image)

## Next Action

Walk through one complete PLHT ordering case and confirm quantity basis, allocation and Avery product templates

## Identity

Avery Order Intelligence & B2B Integration (Tự động hóa chuẩn bị đơn đặt PLHT và tích hợp hệ thống đặt hàng Avery Dennison). Aliases: PPJ_AVERY_ORDER_AUTOMATION, MER_AVERY_Order_Automation_v1.0, PPJ Avery Order Automation, WFX Avery Integration, Avery B2B Integration, PLHT Order Automation, CMS-to-AD Order Automation. Primary Domain Sourcing / Purchasing (to confirm); INTERNAL DEVELOPMENT / ANALYSIS; SOW v0.1 DRAFT; nothing built.

## Workstreams

- WS1 PLHT Order Preparation Automation - prototype can be designed; vendor-ready output blocked (templates, quantity rules, TPP).
- WS2 WFX x Avery B2B Integration - DISCOVERY, NOT VERIFIED.

## Workspace

- [[PUR_AveryOrderAutomation_v1.0.0/00_Project_Home|Project Workspace]]
- [[PUR_AveryOrderAutomation_v1.0.0/Avery_Project_Command_Center.canvas|Project Command Center]]
- [[DEC-20261202-REGISTER-PUR-AveryOrderAutomation|Registration decision]]
- [[PUR_AveryOrderAutomation_v1.0.0/Project_Executive_Board.canvas|Project Executive Board]]
<!-- PPJ_PROJECT_KNOWLEDGE_END -->
