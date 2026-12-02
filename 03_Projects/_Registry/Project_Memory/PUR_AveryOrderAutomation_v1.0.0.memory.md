---
type: project_memory
project_name: "PUR_AveryOrderAutomation_v1.0.0"
project_file: "PUR_AveryOrderAutomation_v1.0.0.md"
project_code: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
aliases: ["PPJ_AVERY_ORDER_AUTOMATION", "MER_AVERY_Order_Automation_v1.0", "Avery Order Intelligence & B2B Integration", "PPJ Avery Order Automation", "WFX Avery Integration", "Avery B2B Integration", "PLHT Order Automation", "CMS-to-AD Order Automation"]
department: "PUR"
cluster: "Sourcing / Purchasing"
primary_domain: "Sourcing / Purchasing"
secondary_domains: ["Merchandising", "B2B Commerce", "ERP Integration", "AI & Automation"]
delivery_stream: "INTERNAL DEVELOPMENT"
delivery_stage: "ANALYSIS"
phase: "Analysis"
status: "Active"
priority: "TBD"
business_owner: "TBD"
technical_owner: "TBD"
ba_coordination: ["TBD"]
technical_members: ["TBD"]
stakeholders: ["PPJ Merchandise", "PPJ Purchasing", "PPJ IT / AI & Automation", "PPJ WFX system owner", "WFX technical team", "Avery Dennison Customer Service", "Avery Dennison IT"]
systems: ["WFX (capability not verified)", "Avery Dennison ordering platform / order forms", "CMS Excel"]
data_sources: ["PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md", "KLG3MM & L03XPL - CMS.xlsx", "Worksheet 1 in AVERY-PO 2026.xlsx", "MER PLHT request email image (SOURCE_MISSING)"]
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
workspace_path: "03_Projects/PUR_AveryOrderAutomation_v1.0.0"
project_home: "03_Projects/PUR_AveryOrderAutomation_v1.0.0/00_Project_Home.md"
project_board: "03_Projects/PUR_AveryOrderAutomation_v1.0.0/Project_Executive_Board.canvas"
task_folder: "03_Projects/PUR_AveryOrderAutomation_v1.0.0/Tasks"
documentation_status: "Workspace Created"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
---

# Project Memory: PUR_AveryOrderAutomation_v1.0.0

## One-Line Understanding

Avery Order Intelligence & B2B Integration: turn MER PLHT requests, CMS size-level data and verified WFX POs into validated Avery Dennison order packages (WS1), and assess a supported WFX-Avery order exchange (WS2).

## Business Meaning

PLHT (finishing trim) ordering data for Target garments is re-entered across MER email, CMS, WFX PO and Avery forms. Before any integration the project must solve quantity version selection, OC / Indent / Dept allocation, product-specific printing content, correct product templates and human approval.

## Outcome

Prepare validated, traceable PLHT order packages for Avery Dennison from MER requests, CMS and verified WFX PO data (WS1), and assess an officially supported WFX-Avery order exchange (WS2); no unapproved order submission.

## What This Project Is

- WS1 PLHT Order Preparation Automation: ingestion, CMS parsing, canonical order request, quantity reconciliation, printing rules, review / approval, Excel from approved templates, dispatch and acknowledgement tracking.
- WS2 WFX x Avery B2B Integration: capability discovery and, if authorized, a controlled POC (API / EDI / file / partner).

## What This Project Is Not

Not payment or invoice automation, not full procurement automation, not an ERP or WFX / Avery replacement, not a new DWH integration, not authorization to place orders. Not a merger with PUR_HMLabelProcessing, PUR_GDIAutomation or any MER project.

## Key Users

PPJ Purchasing and Merchandise users who prepare and release PLHT orders to Avery Dennison.

## Systems / Data

CMS workbook (2 PIDs KLG3MM / L03XPL, 36 size rows, versions PCMS 109,121 / CMS 109,260 / CMS 11.09 109,193); MER request (4 lines R01-R04, Matchbook UT27_06A02, RFID Hangtag UT27_50A01); AD order form (care / main / COO label form 2022.05.26, not suitable as-is). WFX and Avery API / EDI not verified.

## Current Phase / Status

INTERNAL DEVELOPMENT / ANALYSIS, Active, Gate A pending. SOW v0.1 DRAFT. Nothing built; no UAT; no production.

## Known Risks

B01 templates, B02 quantity version, B03 allocation, B04 TPP / print content, B05 consumption / MOQ / UOM, B06 WFX PO sample, B07 WFX capability, B08 Avery API / EDI capability, B09 master data and dates, B10 approval ownership.

## Decisions Needed

D04-D11 (P0) from the SOW; REG-01 confirm Primary Domain Sourcing / Purchasing and PUR prefix (rename if MER should own); business owner, technical owner, priority.

## Next Actions

Walk through one complete PLHT ordering case; confirm quantity basis and allocation; obtain Avery templates for UT27_06A02 and UT27_50A01, TPP and the matching WFX PO; arrange the WFX x Avery technical workshop.

## Do Not Drift Rules

- Do not invent owners, systems, tables, dates, rules or implementation status.
- Do not merge or rename this project without approval.
- Never treat CMS 11.09 as approved, never allocate a PID's full quantity to both D14 and D21, never reuse MR865X sample values, never invent WFX / Avery API fields or endpoints.
- Documentation readiness is not implementation progress.

## Source Links

- [[PUR_AveryOrderAutomation_v1.0.0]]
- [[03_Projects/PUR_AveryOrderAutomation_v1.0.0/00_Project_Home|Project Workspace]]
- [[DEC-20261202-REGISTER-PUR-AveryOrderAutomation]]
