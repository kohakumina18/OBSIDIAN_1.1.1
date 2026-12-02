---
type: "integration_spec"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "OPEN"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# WS2 Integration Discovery, Contract (TBD), Controls and State Machine

WS2 status: DISCOVERY - NOT VERIFIED. This is not an API specification. No endpoint URL, schema, credential or field is known. No API call has been made, no browser session token is used, and supplier authorization is never bypassed. A website using internal HTTP endpoints does not mean an integration is available.

## 1. Integration feasibility matrix

All capabilities default to OPEN.

| Capability | WFX | Avery | Evidence | Status | Next action |
| --- | --- | --- | --- | --- | --- |
| Approved PO retrieval | OPEN | n/a | None | OPEN | WFX-01, P0-16 |
| PO line retrieval | OPEN | n/a | None | OPEN | WFX-02 |
| Product master | OPEN | OPEN | None | OPEN | ADCS-03, WFX-02 |
| Price information | OPEN | OPEN | None | OPEN | Workshop 2 |
| Product-specific variable fields | n/a | OPEN | None | OPEN | ADCS-05 |
| Order submission | n/a | OPEN | None | OPEN | ADIT-01 to ADIT-03, P0-15 |
| Order acknowledgement | OPEN (writeback) | OPEN | None | OPEN | ADCS-06, WFX-04 |
| External reference | OPEN (writeback) | OPEN | None | OPEN | WFX-04 |
| Revision | OPEN | OPEN | None | OPEN | ADIT-04 |
| Cancellation | OPEN | OPEN | None | OPEN | ADIT-04 |
| Order status | OPEN | OPEN | None | OPEN (expansion) | ADIT-04, WFX-05 |
| Shipment status | n/a | OPEN | None | OPEN (expansion) | ADIT-04 |
| Authentication | OPEN | OPEN | None | OPEN | ADIT-05, WFX-06 |
| API rate limits | OPEN | OPEN | None | OPEN | ADIT-07 |
| EDI support | OPEN | OPEN | None | OPEN | ADIT-02 |
| File-based exchange | OPEN | OPEN | None | OPEN | ADIT-03 |
| Sandbox | OPEN | OPEN | None | OPEN | ADIT-06, P0-17 |
| Error semantics | OPEN | OPEN | None | OPEN | ADIT-07 |
| Idempotency | OPEN | OPEN | None | OPEN | ADIT-07 |
| Vendor support | OPEN | OPEN | None | OPEN | ADIT-08, WFX-07 |
| Commercial costs | OPEN | OPEN | None | OPEN | ADIT-08, WFX-07 |

Prior note (not evidence for the PPJ account): the earlier discovery canvas in the MER_MarketIntelligence workspace records that a 2019 Avery document mentions B2B exchange through a partner for another business line, and that WFX advertises custom integrations. Neither proves the capability for PPJ's account, products or region.

## 2. Contract checklist (TBD, SOW 13.1)

| Capability | WFX | AD | Required evidence |
| --- | --- | --- | --- |
| Outbound approved PO | OPEN | n/a | Event / export / API docs + sample payload |
| Inbound order creation | n/a | OPEN | Supported product types + validation rules |
| PO line reference and external key | OPEN | OPEN | Stable correlation key, cardinality |
| Product master / variable data | OPEN | OPEN | Approved field dictionary + code lists |
| Acknowledgement / AD order ID | OPEN writeback | OPEN response | Sample accepted / rejected + semantics |
| Revision / change / cancel | OPEN | OPEN | Allowed states and authorization |
| Auth, sandbox, rate limits | OPEN | OPEN | Vendor-issued credentials and test terms |
| Error / status handling | OPEN | OPEN | Error codes, retry rules, query / status feed |

## 3. Security and controls

- Credentials issued by vendors, stored in an approved secret store, never logged (NFR-01).
- Least privilege: separate upload, review, release, admin roles; only release role can trigger a send (TC-20).
- Idempotency key (proposed): business transaction reference + group / line scope + authorized revision. A file hash only detects duplicate artifacts; it is not the commercial order key.
- Technical result and business acknowledgement are stored separately.
- No production order in a POC without separate approval.
- Data shared with vendors is limited to what the order needs (NFR-02).

## 4. DGM-07 Order lifecycle state diagram (proposed internal states)

These are states of the proposed automation service, not WFX or AD native statuses. Vendor status names are used only after verification.

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> NEEDS_REVIEW
    NEEDS_REVIEW --> VALIDATED: All blocking checks pass
    VALIDATED --> APPROVED: Authorized reviewer
    APPROVED --> NEEDS_REVIEW: Source or payload changed
    APPROVED --> GENERATED: Excel package
    GENERATED --> DISPATCHED: Verified dispatch
    APPROVED --> SUBMITTING: Authorized integration
    SUBMITTING --> DISPATCHED: Transport success
    SUBMITTING --> UNKNOWN: Timeout or ambiguous outcome
    DISPATCHED --> PENDING_AD: Await business acknowledgement
    PENDING_AD --> ACKNOWLEDGED: AD accepted with evidence
    PENDING_AD --> REJECTED: AD business rejection
    UNKNOWN --> PENDING_AD: Verified receipt
    UNKNOWN --> NEEDS_REVIEW: Confirmed not received
    UNKNOWN --> ACKNOWLEDGED: AD confirmation obtained
    UNKNOWN --> REJECTED: AD rejection obtained
    REJECTED --> NEEDS_REVIEW: New revision
```

Critical semantics:

- GENERATED does not mean dispatched; DISPATCHED does not mean accepted.
- HTTP success does not mean business acceptance.
- UNKNOWN must be reconciled before any retry.
- AD acceptance and WFX writeback are separate; a failed WFX update never causes a second AD order.
- A material revision invalidates the earlier approval.

## 5. DGM-06 Conditional WFX x Avery submission sequence

Every interaction below is conditional on Gate C evidence; message names are placeholders, not vendor APIs.

```mermaid
sequenceDiagram
    participant U as PPJ releaser
    participant S as Automation service - proposed
    participant A as Avery channel - not verified
    participant W as WFX - not verified
    U->>S: Release approved draft revision
    S->>S: Revalidate, check idempotency key, create submission record
    S->>A: Send order through authorized channel
    alt Technical success
        A-->>S: Transport receipt
        S->>S: State DISPATCHED then PENDING_AD
        A-->>S: Business acknowledgement accepted or rejected
        S->>S: State ACKNOWLEDGED or REJECTED
    else Timeout or ambiguous
        S->>S: State UNKNOWN, no retry
        S->>A: Query status or reconcile with CS
    end
    opt AD accepted and WFX writeback supported
        S->>W: Write AD reference
        alt Writeback fails
            S->>S: Raise exception, retry writeback only
        end
    end
```

## Related

[[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Solution_Overview|Solution Overview]] · [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Discovery_Questionnaires|Questionnaires]] · [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Workshop_Pack|Workshop 2]]
