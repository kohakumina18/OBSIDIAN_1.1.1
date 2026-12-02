---
type: "scope_rules"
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
# Scope and Business Rules Catalogue

This note is the single source for scope and for business rules BR-01 to BR-20. IDs are kept from SOW v0.1 and are not renumbered.

## 1. Scope

### WS1 - PLHT Order Preparation Automation (priority)

In scope: source ingestion (CMS `.xlsx`, email metadata / structured input, PPJ-provided PO / export, approved product templates); multi-block CMS parsing and file versioning; LOT / CPOF / PDC metadata and size-level detail; PID / wash / OC / Indent matching with explicit many-to-many allocation; canonical order request; normalization of DPCI, UPC / TCIN, size, colour, retail and variable content; quantity reconciliation and rule engine (approved quantity basis, allocation, consumption / allowance / MOQ / rounding only if approved); review screen or sheet with warnings and unresolved fields; approval; template registry by AD product code / version; Excel generation preserving formulas, dropdowns, merged ranges and dependent sheets; validation report and manifest; manual dispatch tracking; acknowledgement tracking.

Deliverables (SOW 8): source schema, mapping catalogue, business rules register, parser + validation prototype, template configuration, draft output, review workflow, test report, SOP.

Readiness: sample evidence available; parser and internal validation prototype can be designed; official vendor-ready order generation is BLOCKED until mandatory rules and product templates are confirmed.

### WS2 - WFX x Avery B2B Integration (conditional)

In scope once vendors confirm: capability discovery; outbound approved PO and PO revision from WFX; inbound order and outbound confirmation / status at AD; candidate channels official API, EDI, supported file exchange or approved integration partner; message contract and correlation key; idempotency, validation, retry, reconciliation, access controls; minimum POC (one approved order from the canonical payload, accepted / rejected and AD reference received, linked back to WFX if possible).

Readiness: DISCOVERY - NOT VERIFIED. No WFX or AD endpoint, authorization, sandbox, schema or production capability is confirmed. Order status, shipment and invoice synchronization are conditional expansion only.

### Out of scope (SOW 8)

Payment automation; invoice posting / accounting; vendor substitution; sourcing marketplace; replacing WFX or AD; automatic artwork / TPP creation; automatic confirmation of unapproved label content; calling internal or private endpoints without permission; production API before vendor sign-off; full procurement automation; ERP replacement; new DWH integration scope. Changing or cancelling real AD orders and full shipment / invoice sync are expansion scope requiring separate approval.

## 2. Rule classification

| Class | Rules |
| --- | --- |
| Observed source rule (seen in email or AD form) | BR-02, BR-03, BR-09, BR-10, BR-11, BR-13, BR-14, BR-15, BR-20 |
| Observed data pattern with proposed control | BR-01, BR-06 |
| Proposed implementation control | BR-04, BR-08, BR-16, BR-17, BR-18, BR-19 |
| Unapproved business policy (OPEN) | BR-05, BR-07, BR-12 |

No rule is APPROVED as of 2026-12-02. Rule owner is TBD for every rule.

## 3. Catalogue

### Data ingestion

| Field | BR-01 |
| --- | --- |
| Statement | Parse by CMS block; a detail row needs a valid key; skip header, total and blank rows |
| Rationale | CMS Sheet1 holds two blocks with headers, metadata and totals, not a flat table |
| Product / WS | All / WS1 |
| Input | CMS workbook, Sheet1 |
| Expected output | 2 blocks, 36 detail rows; total rows 29 and 62 excluded |
| Evidence | SRC-02 (A9, A42; rows 11-28, 44-61) |
| Approval | Not approved (proposed control on observed structure) |
| Exception | Quarantine unrecognized rows |
| Test | TC-01 |

### Identifiers and master data

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-02 | DPCI is 9-digit text; B+C+E must equal F and G (without hyphens) | Leading zeros and the AD formula G27 depend on it | Dept, Class, Item -> DPCI checked | SRC-02, SRC-03 (Note, G27) | Not approved | Block if mismatch | TC-02, TC-11 |
| BR-03 | Size 00 is never converted to 0; UPC / TCIN stay strings | 00 and 0 are separate sizes with separate DPCI / UPC | Size, UPC, TCIN -> unchanged text | SRC-02 | Not approved | Block on identifier loss | TC-02 |
| BR-15 | Factory PPLA is not the Target VMM Factory ID; VMM ID must match F + 8 digits when required | AD Note requires VMM ID format | Factory master -> VMM ID | SRC-03 (Note) | Not approved | Block if wrong master used | TC-14 |

### Product matching

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-04 | PID / wash matching uses raw and normalized values; mismatch or ambiguity goes to review | L03XPL Ven Style `L03XPL_UTPPJSRING27_70` differs from Wash Name `UTPPJSPRING27_70`; KLG3MM wash has a trailing space | Request line + CMS block -> match or review item | PROPOSED (on SRC-02 observation) | Not approved | No fuzzy auto-match | No dedicated TC in SOW (gap) |
| BR-08 | AD product code determines product profile, required fields and template | Matchbook and RFID need different content and forms | Product code -> profile + template version | PROPOSED; templates OPEN | Not approved | Block if unmapped | TC-09 |

### Quantity versions and allocation

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-05 | Use only the quantity basis approved by the owner; V (CMS 11.09) is not the default | Three versions differ (109,121 / 109,260 / 109,193) | Versions T / U / V / Y -> one approved basis per scope | OPEN policy | Not approved | Block release if none chosen | TC-03 |
| BR-06 | LOT allocation must belong to the matching version; never add the two groups | Group A sums to V, group B to U | Allocation matrix -> one group | DERIVED; proposed control | Not approved | Block if over scope | TC-04 |
| BR-07 | Allocation by OC / Indent / Dept needs a confirmed bridge; allocated total never exceeds approved scope | CMS Dept is 014 for both PIDs while email has D14 and D21 | Request lines + CMS detail -> allocation bridge | OPEN mapping | Not approved | Block if missing or duplicated | TC-05 |

### Consumption and allowance

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-12 | Trim quantity depends on approved garment quantity, consumption, allowance, pack, MOQ and UOM | No source states any of these values | Garment qty + product rule -> order qty | OPEN | Not approved | No automatic buffer or rounding | TC-07 (test vector only); no TC for the rule itself (gap) |

### Printing content

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-09 | Matchbook Copy 4 follows garment size; Copy 5 needs TPP; Copies 1-3 and 6 follow approved content | Email instructions | Request + TPP -> Matchbook copy fields | SRC-01; TPP OPEN | Not approved | Keep draft, request data | TC-08 |
| BR-10 | RFID sizes 2-16 print RETAIL $28.00; other sizes BLANK RETAIL; FULL SIZE does not mean all retail | Email rule; CMS column R shows 28 for every size, so copying R is wrong | Size -> retail print value or intentional blank | SRC-01 | Not approved | Block mismatch in output | TC-06, TC-07 |
| BR-11 | RFID "without string", "20% Recycle cotton" and Matchbook "inseam 5" are kept exactly as approved | Brand content must not be rewritten | Instruction text -> unchanged | SRC-01 | Not approved | No inference | No dedicated TC (gap) |

### Template selection

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-14 | E25 / Part I / Part II and validations follow the matching template; sample form has 20 detail rows | 36 rows do not fit one 20-row form | Draft -> template cells, or split request | SRC-03 | Not approved | Block overflow, or approved split | TC-11, TC-12 |
| BR-16 | Detail totals must equal the label quantity for the scope when the form requires detail | N47 = SUM(N27:N46) vs L19:L21 | Draft lines -> totals reconciled | PROPOSED, conditional | Not approved | Block on failure | TC-11 |
| BR-19 | Never use example values from another PO's template as defaults | AD form holds MR865X / C326 / TA05_05A1T-9N / 15,955 | Template -> clean draft | PROPOSED | Not approved | Block on contamination | TC-10 |
| BR-20 | HTL / care-label rules apply only to the right product and confirmed AD scope | AD Note rules N04-N07 are care / HTL specific | Product profile -> applicable rules | SRC-03 | Not approved | Block if mandatory rule unmet | TC-09 |

### Date semantics

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-13 | Keep Set date, FRD, PDC, PLHT sync date, order date, ship date and manufacturing date code separate | Formats and meanings unconfirmed; form ship date is B7+10 | Raw dates -> typed dates only after confirmation | SRC-01 / 02 / 03 | Not approved | Block when a required date is missing; never infer | TC-13 |

### Approval, revision, duplicate prevention, reconciliation

| Rule | Statement | Rationale | Input -> output | Evidence | Approval | Exception | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-17 | Each release needs an approval tied to the exact payload / template / version; any change needs re-approval | Prevent releasing data that changed after review | Approval + payload hash -> valid or invalidated | PROPOSED | Not approved | Invalidate approval | TC-15 |
| BR-18 | Never resend a business transaction whose status is unknown; reconcile before retry | Avoid duplicate commercial orders | Submission state -> hold / reconcile | PROPOSED | Not approved | Hold and reconcile manually | TC-18, TC-19 |

Duplicate import (TC-16) is covered by FR-13 and BR-17 / BR-18 together.

## 4. Critical controls

| # | Control | Rule(s) | Type |
| --- | --- | --- | --- |
| 1 | Preserve size 00 versus 0 | BR-03 | Observed source rule |
| 2 | Preserve DPCI leading zeros | BR-02 | Observed source rule |
| 3 | Do not assume CMS 11.09 is approved | BR-05 | Unapproved policy (OPEN) |
| 4 | Do not combine alternate allocation groups | BR-06 | Proposed control |
| 5 | Do not duplicate quantities across departments | BR-07 | Unapproved policy (OPEN) |
| 6 | Apply retail printing rules by size | BR-10 | Observed source rule |
| 7 | Blank retail stays blank (intentional_blank, not missing or zero) | BR-10 | Observed source rule |
| 8 | Matchbook Copy 5 requires TPP | BR-09 | Observed source rule |
| 9 | Require product-specific approved templates | BR-08, BR-14 | Proposed control |
| 10 | No default MOQ, allowance or consumption | BR-12 | Unapproved policy (OPEN) |
| 11 | No sample-order contamination | BR-19 | Proposed control |
| 12 | No unauthorized order submission | BR-17, NFR-09 | Proposed control |
| 13 | Re-approval after material source changes | BR-17 | Proposed control |
| 14 | Reconcile unknown submission outcomes before retrying | BR-18 | Proposed control |

## 5. Quantity calculation framework (not approved)

```text
approved_garment_qty = quantity_basis(scope, PID, size, version, allocation)
base_trim_qty        = approved_garment_qty x approved_consumption_per_garment
adjusted_trim_qty    = apply_approved_allowance(base_trim_qty, rule_version)
order_qty            = apply_approved_MOQ_pack_rounding(adjusted_trim_qty, UOM)
```

No source confirms `consumption_per_garment = 1`, a buffer percentage, MOQ, rounding, UOM or stock netting. A parameter that does not apply must be confirmed as `not applicable`. The CMS garment case pack is not a PLHT pack rule. No combined order total is made for both trims from 109,193 garment candidates.

## 6. Grouping and allocation

Proposed canonical line grain: one demand allocation of one size / DPCI, for one AD product variant, one order scope and one quantity version. This is not an AD schema.

- Keep the bridge Request line <-> CMS detail <-> allocation <-> OC / Indent <-> PO line, with allocated quantity and basis for every many-to-many link.
- Do not merge different PIDs, Depts, destinations or printing content.
- Split groups only where AD requires (one PID / product / Dept / print configuration per file); keep the parent batch to reconcile totals after the split.
- Deduplicate by lineage and allocation context, never by DPCI alone; never add alternate version columns.
- For partial orders keep the remaining scope; do not force allocated total to equal the full CMS.

## Evidence Basis

- SOW v0.1 sections 8, 10, 10.1, 10.2; AD Note rules AD-N01 to AD-N09 are listed in [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Spec|Data Specification]]
