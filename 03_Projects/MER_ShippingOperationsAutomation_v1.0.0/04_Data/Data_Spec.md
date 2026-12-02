---
type: "data_spec"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Logical Data Specification

**Logical model only.** The fields below are proposed logical fields. They are **not** confirmed Excel headers, WFX fields or DWH columns. No physical table name, API, endpoint or field mapping exists or is invented here. A physical mapping needs a real sample file and an owner (see [[../02_Business/Discovery_Questions]]).

## Lineage

```mermaid
flowchart LR
    A[Merchandise Excel Files] --> B[Source Adapter]
    B --> C[Validation and Mapping]
    C --> D[Canonical Order Dataset]
    D --> E[Shipment Reminder]
    D --> F[Material Readiness Alert]
    D --> G[Monthly Shipping Plan]
```

Several Merchandiser files (A, B, C) may feed one adapter. Keep lineage per record: source file, sheet, row or business key, source version, ingestion timestamp.

## Data dictionary

| Field | Business definition | Type | Source | Source field | Target field | Mandatory for | Transformation | Validation | Null handling | Duplicate handling | Data owner | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Customer | Buyer / customer of the order | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Customer | UC02 UC03 UC04 | Trim; normalise case per approved list | Non-empty | Exception row | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Style_Code | Garment style code | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Style_Code | UC02 UC03 UC04 | Trim | Non-empty | Exception row | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| PO_Number | Customer purchase order | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | PO_Number | UC02 UC03 UC04 | Trim | Non-empty | Exception row | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| OC_Number | Order confirmation number | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | OC_Number | UC02 UC03 UC04 | Trim | Non-empty | Exception row | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Shipment_ID | Delivery lot identifier within a PO | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Shipment_ID | UC02 UC04 | Derive if absent, only by an approved rule | Unique within PO | Exception (cannot track lot) | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Factory | Producing factory | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Factory | UC03 UC04 | Trim | Approved list | Warn | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Order_Qty | Ordered quantity | Number | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Order_Qty | UC02 UC04 | Numeric parse | >= 0 | Warn | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Shipped_Qty | Quantity already shipped | Number | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Shipped_Qty | UC02 UC04 | Numeric parse | 0 <= value <= Order_Qty (to confirm) | Treat as unknown, not zero | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Planned_Shipment_Date | Planned shipment date (definition open: ETD / ex-factory / delivery) | Date | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Planned_Shipment_Date | UC02 UC04 | Excel serial to ISO date; confirmed format only | Valid date | No deadline calc; exception | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Actual_Shipment_Date | Actual shipment date | Date | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Actual_Shipment_Date | UC02 UC04 | As above | Valid date | Blank allowed (not shipped) | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Material_Sync_Date | Material synchronization date (definition open) | Date | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Material_Sync_Date | UC03 | As above | Valid date | Data-quality exception (TC14) | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Material_Status | Material readiness status | Enum | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Material_Status | UC03 | Map source labels to enum; unknown label -> UNKNOWN | Allowed set (to be defined) | UNKNOWN (never READY) | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Shipment_Status | Shipment status | Enum | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Shipment_Status | UC02 UC04 | Map labels; unknown -> UNKNOWN | Allowed set (to be defined) | UNKNOWN | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Material_ETA | Expected arrival of missing material | Date | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Material_ETA | UC03 | As date | Valid date | Blank allowed | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Merchandiser_ID | Responsible Merchandiser (routing key) | Text | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Merchandiser_ID | UC02 UC03 UC04 | Map to email via recipient matrix | In recipient matrix | Exception: owner missing | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |
| Source_Updated_At | When the source row/file was last updated | DateTime | Merchandise Order Tracking Excel (proposed) | TBD (needs sample file) | Source_Updated_At | UC02 UC03 UC04 | Capture at ingestion; file mtime is NOT row-level proof | Not in the future | Freshness warning | Key by PO + Shipment_ID, not Style | TBD | NOT_CONFIRMED |

Never use Style as a unique key: one Style spans several POs and shipment lots.

## Data layers

| Layer | Content |
| --- | --- |
| Raw | Values as read from the source |
| Normalized | Dates in ISO, trimmed text, mapped enums |
| Derived | DaysRemaining = ShipmentDate - Today; DaysToSync = SyncDate - Today; ShortageQty = max(RequiredQty - ReadyQty, 0) only when valid per-material quantities exist |
| Aggregated | Digest per Merchandiser; monthly Shipping Plan |
| AI-inferred | Document classification (optional, if ever approved) |
| User-confirmed | Status confirmed by a person |

## Data quality rules

| Issue | Handling |
| --- | --- |
| Missing mandatory field | Exception; no deadline computed |
| Invalid date or Excel serial date | Normalise to ISO; check the workbook date system |
| Several date formats | Use only the confirmed format |
| Duplicate PO / Style | Check shipment lot / business key |
| Multiple shipments per PO | Track each lot separately (TC09) |
| Merged cells, hidden rows or sheets | Handle per real structure; verify with real files |
| Renamed columns | Mapping configuration |
| Missing owner | Exception |
| Stale data | Freshness warning (do not use file mtime as row proof) |
| Conflicting statuses | Flag for review |
| Unknown status label | UNKNOWN |
| Formula not recalculated | Do not use the unverified value |
| Layout change | Schema check each run |
| File access failure | Operator alert; no partial run |

**Unknown material readiness is not zero shortage and is not ready.** When only a status exists (no quantities), keep the known status and do not invent quantities, shortage or readiness scores (TC13). The source example (OC-00125) is simulated and must not be read as data.

## Source vs. future systems

| Component | Role | Status |
| --- | --- | --- |
| Excel + shared folder | Proposed MVP operational source | Proposed; no file received |
| WFX | Operational business system | **No integration exists or is planned for this project** (future option only) |
| DWH | Analytical / integration data layer, different from WFX | Future option only; not confirmed as a source |
| Small database (snapshot, log, notification state) | Proposed MVP store | Proposed; no DWH needed for MVP |

## Audit fields (proposed)

Execution_ID, Workflow_ID, Business_Key, Source_File, File_Hash, Source_Version, Triggered_At, Recipient, Status, Message_ID, Retry_Count, Error_Message.

Related: [[Data_Source_Inventory]] | [[Data_Quality_and_Traceability]] | [[../06_Solution/Solution_Overview]]
