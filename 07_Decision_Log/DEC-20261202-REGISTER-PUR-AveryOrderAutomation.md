---
type: decision
id: DEC-20261202-REGISTER-PUR-AveryOrderAutomation
date: 2026-12-02
status: Recorded - business approval pending
owner: "Registration authorized by the user's execution request; business owner TBD"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
project: "PUR_AveryOrderAutomation_v1.0.0"
---

# Register PUR_AveryOrderAutomation_v1.0.0

## Decision

Register "Avery Order Intelligence & B2B Integration" (source project ID `PPJ_AVERY_ORDER_AUTOMATION`, proposed folder `MER_AVERY_Order_Automation_v1.0`) as canonical project `PUR_AveryOrderAutomation_v1.0.0`, INTERNAL DEVELOPMENT / ANALYSIS, status Active, Primary Domain Sourcing / Purchasing, with two separate workstreams: WS1 PLHT Order Preparation Automation and WS2 WFX x Avery B2B Integration (discovery, not verified).

## Basis

- Source: `PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md` dated 2026-12-02 (DRAFT - Business Discovery / Requirements Validation), preserved byte-identical in `03_Projects/PUR_AveryOrderAutomation_v1.0.0/Evidence/`. Both source workbooks re-checked read-only; figures matched.
- No equivalent registered project exists (checked registry, snapshot, alias map, discovery register and keywords Avery, PLHT, Matchbook, RFID Hangtag, Trim / Label Ordering). Earlier Avery discovery notes exist only as a scratch canvas in the MER_MarketIntelligence workspace and a weekly-report mention; neither is a registered project.
- Domain: Purchasing covers purchasing transactions, allocation and indent (domain model); the SOW makes PUR accountable for quantity basis, templates and order release, with MER as requester and content owner. Merchandising is a secondary tag.
- Naming: `<DEPARTMENT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>`; `v1.0.0` is a naming version, not a release. Source names kept as aliases.
- Stage ANALYSIS is the vault equivalent of "Discovery / Requirements Analysis"; it claims no kick-off approval, build or delivery date.

## Not decided

Business owner, technical owner, priority, whether MER rather than PUR should own the project (rename via `--approve-rename` if so), approval to build, technology stack, schedule, budget, any vendor integration.

Related: [[PUR_AveryOrderAutomation_v1.0.0]] | [[DEC-20261202-REGISTER-MER-ShippingOperationsAutomation]]
