---
type: project_memory
project_name: "MER_ShippingOperationsAutomation_v1.0.0"
project_file: "MER_ShippingOperationsAutomation_v1.0.0.md"
project_code: "MER_ShippingOperationsAutomation_v1.0.0"
department: "Merchandising"
cluster: "Automation"
phase: "BACKLOG"
status: "Registered"
priority: "TBD"
business_owner: "TBD"
ba_coordination: ["Kohaku"]
technical_members: ["TBD"]
stakeholders: []
systems: []
data_sources: ["Merchandise Order Tracking Excel; Packing List shared folder"]
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
workspace_path: "03_Projects/MER_ShippingOperationsAutomation_v1.0.0"
project_home: "03_Projects/MER_ShippingOperationsAutomation_v1.0.0/00_Project_Home.md"
project_board: "03_Projects/MER_ShippingOperationsAutomation_v1.0.0/Project_Executive_Board.canvas"
task_folder: "03_Projects/MER_ShippingOperationsAutomation_v1.0.0/Tasks"
documentation_status: "Workspace Created"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
---

# Project Memory: MER_ShippingOperationsAutomation_v1.0.0

## One-Line Understanding

Merchandising project for Shipping Operations: Automation.

## Business Meaning

Manual tracking and sending of shipping documents, deadline reminders, material shortage alerts and monthly plans by Merchandisers

## Outcome

Automate actual Packing List distribution, shipment deadline reminders, material readiness alerts and monthly Shipping Plan distribution via n8n; business rules and data readiness still to be validated

## What This Project Is

A proposed n8n workflow-automation project for four Merchandise operations: UC01 actual Packing List distribution to XNK, UC02 shipment deadline reminder (D-7/D-5), UC03 material readiness alert (7 days before the sync date), UC04 monthly Shipping Plan distribution. MVP source: order-tracking Excel + Packing List shared folder; AI optional.

## What This Project Is Not

Not a replacement or merger of another canonical project unless separately approved.

## Key Users

Merchandisers, Export-Import (XNK), PUR, Planning

## Systems / Data

Merchandise Order Tracking Excel; Packing List shared folder

## Current Phase / Status

BACKLOG / Pending Decision. Source status: Business Discovery - Proposed. Development, UAT and production: Not Confirmed. Registered 2026-12-02; full proposal (70 questions, 18 rules, 20 UAT cases, risks R01-R18) is in the workspace, all as proposals.

## Known Risks

Source files and folder access unvalidated; shipment date, sync date and "materials ready" undefined; recipient routing and approval unconfirmed; owners unconfirmed. See Risks_Issues (R01-R18, preliminary).

## Decisions Needed

Business/technical owner and priority; approval to proceed; definitions (actual PL, shipment date, sync date, materials ready); recipient matrix; Shipping Plan approval policy; source of truth.

## Next Actions

Stakeholder workshop, collect source files, confirm material readiness and shipment date definitions

## Do Not Drift Rules

- Separate confirmed (stated in the request) from proposed; never promote a proposal to a requirement.
- UNKNOWN material status is not ready and not zero shortage. SENT means accepted by the mail provider only.
- No WFX/DWH integration exists; no n8n workflow is built; do not send real business emails.
- Related MER and PUR projects are not confirmed dependencies.
- Do not invent owners, systems, tables, dates, rules or implementation status.
- Do not merge or rename this project without approval.

## Source Links

- [[MER_ShippingOperationsAutomation_v1.0.0]]
- [[03_Projects/MER_ShippingOperationsAutomation_v1.0.0/00_Project_Home|Project Workspace]]
