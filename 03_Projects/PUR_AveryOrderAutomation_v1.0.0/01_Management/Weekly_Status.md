---
type: "weekly_status"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "OBSERVED"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Weekly Status

## Current Snapshot

- Project: Avery Order Intelligence & B2B Integration (`PUR_AveryOrderAutomation_v1.0.0`)
- Delivery position: INTERNAL DEVELOPMENT / ANALYSIS (Discovery / Requirements Analysis)
- Lifecycle: Analysis
- Progress: Not measured (documentation is not implementation progress)
- Gate: Gate A - Discovery complete (pending)
- Priority: TBD

## Latest Verified Update

Status entries are append-only. Add a new dated entry above older ones; do not rewrite past entries.

### 2026-12-02 - Initial executive update

Objective: reduce repetitive order preparation and entry between Merchandise, WFX and Avery Dennison.

Latest confirmed source date: 02 December 2026 (SOW v0.1 draft).

Current progress: the sample CMS workbook, the MER PLHT order request (email image) and an AD order form were analysed in the SOW. The two workbooks were re-checked read-only on 2026-12-02 and the SOW figures matched. Two workstreams are proposed:

1. WS1 - PLHT Order Preparation Automation.
2. WS2 - WFX x Avery B2B Integration.

Key findings:

- Two PIDs (KLG3MM, L03XPL) and 36 size-level CMS detail records (18 sizes each).
- Three quantity versions exist (PCMS 109,121; CMS 109,260; CMS 11.09 109,193) and require approval; none is authoritative by default.
- OC / Indent / Dept allocation for the four request lines requires confirmation.
- The supplied AD template (Target woven / printed / heat transfer label form, dated 2022.05.26) does not establish compatibility with Matchbook UT27_06A02 or RFID Hangtag UT27_50A01.
- Printing specifications need more data (TPP for Matchbook Copy 5; meaning of "inseam 5").
- WFX and Avery API / EDI capability remains unverified.

Next actions:

- Confirm quantity and allocation rules.
- Obtain the correct AD product templates.
- Obtain the corresponding WFX PO.
- Complete business discovery (Workshop 1).
- Prepare the internal parser / validation prototype scope.
- Arrange vendor technical discovery (Workshop 2).

Implementation and production progress: not verified.

## Current Blockers

- B01 templates; B02 quantity version; B03 allocation; B04 TPP / print content; B05 consumption / allowance / MOQ / UOM; B06 WFX PO sample; B07 WFX capability; B08 AD API / EDI capability; B09 master data and dates; B10 approval ownership. See [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Risks_Issues|Risks and Issues]].

## Decisions Needed

- D04-D11 (P0) and REG-01 (domain / code confirmation). See [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log|Decision Log]].

## Next Actions

- Walk through one complete PLHT ordering case and confirm quantity basis, allocation and Avery product templates (P0-01 to P0-07).

## Update Protocol

Weekly updates should change only affected project memory, home, tasks, risks, decisions and relevant working documents.

## Evidence Basis

- Root project note: [[03_Projects/PUR_AveryOrderAutomation_v1.0.0]]
- Project memory: [[03_Projects/_Registry/Project_Memory/PUR_AveryOrderAutomation_v1.0.0.memory]]
- Source: [[PUR_AveryOrderAutomation_v1.0.0/Evidence/PPJ_AVERY_Order_Automation_Integration_SOW_v0.1|SOW v0.1]]
- Source event: PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202
- Last verified: 2026-12-02
- Confidence: Needs Confirmation
