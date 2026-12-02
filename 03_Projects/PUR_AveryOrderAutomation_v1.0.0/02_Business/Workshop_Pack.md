---
type: "workshop_pack"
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
# Discovery Workshop Pack

No meeting has taken place yet. Dates and attendees are TBD; nothing below records a historical meeting.

## Workshop 1 - Business Ordering Process Discovery

| Item | Content |
| --- | --- |
| Participants (subject to availability) | PPJ MER, PPJ PUR, AD Customer Service; BA facilitates |
| Date | TBD |
| Inputs | Business Context baseline, Q01-Q14, Q19-Q20, Q23-Q24, MER-xx, PUR-xx, ADCS-xx questions |
| Agenda | 1. Live walkthrough of one real PLHT order (P0-01) 2. Repeated entry points 3. Source files actually used 4. Product-specific ordering steps (Matchbook, RFID) 5. Quantity authority and allocation 6. Approvals 7. Templates and completed samples |
| Expected outcomes | Confirm actual AS-IS; identify repetitive entry; confirm required source files; confirm product-specific steps; confirm quantity authority; confirm approvals; obtain correct templates |
| Closes | Contributes to Gate A; tasks P0-01 to P0-09, P0-11 to P0-13 |

## Workshop 2 - WFX x Avery Technical Integration Feasibility

| Item | Content |
| --- | --- |
| Participants (subject to availability) | PPJ IT / BA, WFX technical team, AD IT |
| Date | TBD |
| Inputs | Integration feasibility matrix, Q15-Q18, Q21-Q22, ADIT-xx, WFX-xx questions |
| Agenda | 1. Supported channels (API / EDI / file / partner) 2. Capability matrix walk-through 3. Message requirements and correlation key 4. Authorization model 5. Test environment 6. Technical owners 7. POC prerequisites |
| Expected outcomes | Supported integration channels; completed capability matrix; message requirements; authorization; test environment; technical owner; POC prerequisites |
| Closes | Tasks P0-15 to P0-17; input to P3 |

## Meeting note template

Copy into `08_Meeting_Notes/` as `YYYY-MM-DD_PUR_AveryOrderAutomation_<topic>.md` and append a one-line update to the project home and weekly status.

```markdown
---
type: meeting
date: YYYY-MM-DD
time: HH:MM
project: "PUR_AveryOrderAutomation_v1.0.0"
meeting_title: ""
---
# <Meeting title>

Project: [[PUR_AveryOrderAutomation_v1.0.0]]

## Participants
## Context
## Agenda
## Evidence reviewed
## AS-IS findings
## Confirmed facts (state: Demo / Verbal / Document / Test verified)
## Decisions (ID, decision, approver)
## Proposals (not yet approved)
## Open questions
## Risks
## Actions
| Action | Owner | Due date | Related task |
| --- | --- | --- | --- |
## Related requirement IDs
## Related rule IDs
```

## Related

[[PUR_AveryOrderAutomation_v1.0.0/02_Business/Discovery_Questionnaires|Discovery Questionnaires]] · [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Integration_Spec|Integration Feasibility]]
