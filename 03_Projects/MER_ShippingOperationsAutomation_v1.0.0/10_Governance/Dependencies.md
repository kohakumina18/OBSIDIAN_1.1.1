---
type: "dependencies"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Dependencies and Portfolio Relationships

## Dependencies

| Dependency | Status |
| --- | --- |
| Order-tracking Excel (actual file and access) | Not received |
| Packing List folder, samples, naming | Not received |
| Recipient / routing matrix | Not received |
| Mail service and n8n deployment decision (IT) | Not confirmed |
| Confirmed business definitions and ownership | Not confirmed |

## Relationships to other portfolio items (none confirmed)

| Item | Relationship class | Basis |
| --- | --- | --- |
| MER_POCommit_v1.1.0 (closed) | RELATED_BUSINESS_DOMAIN | Same Merchandising order flow; closed project |
| MER_CostingAgenticPlatform_v1.1.0 | RELATED_BUSINESS_DOMAIN | Same department; no shared component evidenced |
| MER_MarketIntelligence_v1.1.0 | NOT_CONFIRMED | Same department only |
| MER_InvoiceDataRecheck_v1.1.0 | NOT_CONFIRMED | Same department; possible later reuse of email / audit patterns |
| PUR_MaterialAllocation_v1.1.0 | POTENTIAL_DEPENDENCY | UC03 needs material allocation / readiness; could be a future data source if verified |
| PUR_InventoryReport_v2.1.0 | POTENTIAL_DEPENDENCY | Possible inventory view for readiness; unverified |
| WFX | FUTURE_INTEGRATION | Operational system; not integrated |
| DWH | FUTURE_INTEGRATION | Analytical layer; not a confirmed source |
| Existing PPJ n8n / automation services | REUSABLE_COMPONENT | Reuse not yet assessed |

Existing registered projects were not modified. No dependency is claimed as confirmed.
