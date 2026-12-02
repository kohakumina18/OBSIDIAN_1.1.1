---
type: decision
id: DEC-20261202-REGISTER-MER-ShippingOperationsAutomation
date: 2026-12-02
status: Recorded - business approval pending
owner: "Registration authorized by the user's integration request; business owner TBD"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
project: "MER_ShippingOperationsAutomation_v1.0.0"
---

# Register MER_ShippingOperationsAutomation_v1.0.0

## Decision

Register the Merchandise shipping-operations automation proposal as canonical project `MER_ShippingOperationsAutomation_v1.0.0` (source name `MER_Shipping_Operations_Automation_v1.0`), INTERNAL DEVELOPMENT / BACKLOG, status Pending Decision, Primary Domain Merchandising.

## Basis

- Source proposal dated 2026-12-02, "Business Discovery - Proposed": 4 use cases, 70 questions, 18 rules, 20 UAT scenarios, n8n design. Preserved in `03_Projects/MER_ShippingOperationsAutomation_v1.0.0/Evidence/`.
- Naming follows `<DEPARTMENT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>`; the source's two-part version 1.0 maps to 1.0.0. Source name retained as an alias.
- No equivalent registered project exists (checked registry, aliases, MER_POCommit, MER_CostingAgenticPlatform, MER_MarketIntelligence, MER_InvoiceDataRecheck, PUR_MaterialAllocation, PUR_InventoryReport).

## Not decided

Business owner, technical owner, priority, approval to build, material readiness and shipment date definitions, recipients, approval policy, production go-live. Stage BACKLOG is the safe placement: it asserts no kick-off and no delivery commitment.

Related: [[MER_ShippingOperationsAutomation_v1.0.0]] | [[DEC-20261112-REGISTER-PPJxDetPhuTho]]
