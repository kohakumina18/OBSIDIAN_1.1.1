---
type: "solution_overview"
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
# Solution Overview and Integration Architecture (proposed)

Nothing here is built or deployed. No technology stack is approved (D12).

## 1. Logical components

| # | Component | Responsibility | Type | Status |
| --- | --- | --- | --- | --- |
| 1 | Source ingestion | Receive and version CMS, request, WFX export | Workflow + deterministic | PROPOSED |
| 2 | Canonical order preparation | Build canonical request / lines / allocation bridge | Deterministic | PROPOSED |
| 3 | Deterministic rule engine | Quantity basis, allocation, product rules, print fields | Deterministic | PROPOSED |
| 4 | Validation and reconciliation | DQ rules, totals, identifier checks, duplicates | Deterministic | PROPOSED |
| 5 | Human approval | Review screen / sheet, approval bound to payload hash | Human + workflow | PROPOSED |
| 6 | Product template registry | Template per AD product code / version | Configuration | PROPOSED; templates OPEN |
| 7 | Excel generator | Fill approved template, keep formulas / validations / LOV | Deterministic | PROPOSED |
| 8 | Conditional integration adapter | API / EDI / file adapter after authorization | Integration | CONDITIONAL (WS2) |
| 9 | Acknowledgement and reconciliation | Record AD response, link WFX PO | Workflow | PROPOSED; WFX writeback OPEN |
| 10 | Audit and monitoring | Audit events, exception queue, metrics | Workflow | PROPOSED |

Verified source capabilities today: CMS workbook structure and AD form structure (OBSERVED). Nothing on the WFX or AD side is verified.

## 2. DGM-04 System context

```mermaid
flowchart LR
    subgraph EXIST["Existing systems and sources"]
        MER["MER email request"]
        CMS["CMS Excel"]
        WFX["WFX - capability not verified"]
        ADP["Avery Dennison platform or CS"]
    end
    subgraph PROPOSED["Proposed automation - not built"]
        ING["Ingestion"]
        STORE[("Canonical order store")]
        ENG["Rules and reconciliation"]
        REV["Review and approval"]
        GEN["Excel generator"]
        API["API or EDI adapter - conditional"]
        REC["Reconciliation"]
    end
    PEOPLE["PUR and MER reviewers - human decisions"]
    MER --> ING
    CMS --> ING
    WFX -.->|"approved PO export or API - TBD"| ING
    ING --> STORE
    STORE --> ENG
    ENG --> REV
    PEOPLE --> REV
    REV -->|"approved draft"| GEN
    GEN -->|"authorized manual dispatch"| ADP
    REV -.->|"WS2 conditional"| API
    API -.-> ADP
    ADP -.->|"acknowledgement if supported"| REC
    REC -.->|"writeback - TBD"| WFX
    REC --> STORE
```

Legend: solid = baseline WS1 path; dotted = unverified or conditional interface.

## 3. Channel options

| Option | Fit | Decision condition |
| --- | --- | --- |
| Excel template + human dispatch | WS1 baseline | Correct template, quantity rules, approved review workflow |
| Official bulk upload / file exchange | Possible transitional route | AD confirms import format, required fields, acknowledgement |
| API-to-API | Target option | AD and WFX endpoints / contracts and access officially confirmed |
| EDI / B2B partner service | Alternative target | Vendor supports the account / product / region; format, cost and operations agreed |
| UI automation / RPA | Not baseline | Only if expressly approved by vendor and PPJ and justified; never bypasses authorization |

## 4. Automation classification

| Class | Components |
| --- | --- |
| Deterministic automation | Excel parsing, block detection, column mapping, quantity reconciliation, identifier preservation, printing rules, template population, validation, duplicate detection, version tracking |
| Workflow automation | File ingestion, review task creation, notifications, approval routing, export orchestration, dispatch tracking, retry orchestration |
| Optional AI | Extracting unstructured MER emails, identifying candidate instructions, exception summaries, draft explanations |

AI-extracted fields must keep source evidence, a confidence value or an explicit `unknown_confidence`, and human review. The SOW finds no evidence that AI is needed for the standard spreadsheet work; Excel is never generated freely by an LLM.

LLMs never decide: commercial purchase quantity, approved quantity version, consumption, MOQ, missing artwork content, final label printing content, purchase authorization.

No barcode / PO / vendor / customer data goes to an external AI service without approval.

## 5. Implementation options (no decision)

| Option | Strengths | Concerns | Decision criteria |
| --- | --- | --- | --- |
| Existing PPJ application infrastructure | Reuses access control and hosting | Fit to be assessed | Security model, owner, support |
| Python processing engine | Deterministic parsing and regression tests | Needs hosting and UI for review | Testability, maintainability |
| Existing workflow service / n8n (if compatible) | Orchestration, notifications, approvals | Not for core rule logic; file access from containers | Compatibility with PPJ hosting and credentials policy |
| Authorized API / EDI adapters | Required for WS2 | Depends entirely on vendor confirmation | Gate C evidence |

Criteria for choosing: determinism and testability of rules, audit trail, access control, ability to preserve Excel templates, hosting and support ownership, cost. A tool is not chosen just because it is available.

## Related

[[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Integration_Spec|Integration Discovery, Security and State Machine]] · [[PUR_AveryOrderAutomation_v1.0.0/03_Process/TO_BE_Process|TO-BE]]
