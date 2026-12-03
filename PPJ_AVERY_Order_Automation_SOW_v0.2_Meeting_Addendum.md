---
title: "PPJ × Avery Dennison — SOW v0.2 Meeting Addendum"
project_id: PPJ_AVERY_ORDER_AUTOMATION
version: "0.2"
date: 2026-12-02
status: "DRAFT — detailed process discovery / POC definition"
baseline: "PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md"
tags: [PPJ, PUR, MER, WFX, Avery-Dennison, PLHT, automation, SOW]
---

# PPJ × Avery Dennison — Meeting Update & SOW Addendum v0.2

## 1. Purpose and evidence

- Meeting: PUR – AD AUTOMATION, 02/12/2026, recording titled 14:05:36.
- Source: `Pasted text(2).txt`, automatic transcript of https://www.youtube.com/watch?v=o1pWzBo51HQ (00:22–1:32:27).
- Prior baseline: `PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md`.
- This is a change addendum, not a full replacement of v0.1. Preserve earlier source analysis, evidence and open items unless specifically superseded here.
- Evidence labels: MEETING-REPORTED (statement or narrated demo in transcript), PROPOSED (solution suggestion), OPEN (unconfirmed), CONFLICT (sources disagree). No video frames, live portal, actual new templates or new WFX export were inspected for this addendum. Transcript has significant ASR errors; timestamps refer to the recording, not wall-clock time. No development, credentials, live order or formal vendor authorization has been verified.

## 2. Executive scope change

The main problem is repeated ordering data entry, especially portal entry and row-level quantity reconciliation. Excel form preparation is another problem but is less attractive to automate across all product types because templates and instructions vary and input preparation remains manual.

| Area | v0.1 baseline | Meeting update | Status |
|---|---|---|---|
| Priority | Order preparation first; integration conditional | Portal entry automation favored first; validate ROI and feasibility | MEETING DIRECTION, 1:22:53–1:28:58 |
| Excel scope | Product-specific generation, scope open | Target RFID Hangtag and Matchbook first, other forms excluded initially | MEETING DIRECTION, 50:48–52:51, 56:05 |
| Quantity | CMS candidate versions unresolved | Use actual WFX PO size-level quantities for demonstrated order preparation | MEETING-REPORTED, 11:55–14:19, 25:40, 1:15:10 |
| Input | CMS + MER email + WFX | Standardize variable instructions in Excel; use prepared WFX export/copy initially | MEETING DIRECTION, 11:04–11:55, 16:41–18:16 |
| Batch | Unspecified | Group inputs by PO and item type; produce corresponding PO-named outputs | PROPOSED, 21:10–23:16, 40:33 |
| Integration | Official API/EDI discovery | Add authorized portal-assisted draft entry POC as potential interim route | PROPOSED; API/EDI still OPEN |
| Approval | Human approval before submission | Portal Save Order then PUR review and manual Confirm/Submit, if supported | PROPOSED / MEETING-REPORTED, 58:35–59:32, 1:06:35, 1:24:45 |

Do not infer all portal workflows are Avery-specific. Discussion mentions other vendors and transitions into other portal demos around 53:30–58:35. Confirm vendor, portal URL, brand, account and product family for each flow before development. If portal belongs to another supplier, track it as a separate candidate or approved extension, not silently under AD scope. The GDI test discussion at 1:31:17 onward is a separate topic and is excluded.

## 3. Workstream structure and priority

Retain one canonical parent project and original WS IDs to preserve registry traceability.

| ID | Proposed updated name | Current position |
|---|---|---|
| WS1 | Target PLHT Order Form Automation | Restricted to RFID Hangtag and Matchbook; collect matched templates and input/expected outputs |
| WS2 | Vendor Ordering Automation & WFX B2B Integration | Portal feasibility prioritized; identify vendor(s); API/EDI discovery remains strategic and unconfirmed |
| WS2-A | Authorized Portal Draft Entry POC | Proposed substream; not approved for live operation |
| WS2-B | Official WFX–AD API/EDI Integration | Conditional; obtain vendor confirmation and official documentation |

Do not equate WS2-A with an implemented integration or WS2-B with an available API. If official integration satisfies the same business need with acceptable cost and timing, prefer it over fragile browser automation. Any actual portfolio priority, effort or delivery date requires confirmation.

## 4. AS-IS process — order form

1. MER sends an email with a mandatory CMS workbook and product-dependent instructions; number and types of items vary by style.
2. PUR creates PO on WFX first; WFX generates the PO number and quantity by size.
3. PUR opens the vendor-provided order form specific to the item/article.
4. Header fields are entered, including PO number, date, required delivery date and item code as applicable.
5. PUR copies relevant CMS identifiers and size information; uses WFX PO quantities matched by size and appropriate PO context.
6. Printing instructions come from MER; some are outside CMS in email.
7. PUR generates a separate file as needed by PO/item/color and sends completed file to vendor; actual grouping cardinality still needs sample validation.
8. PO reference is used for downstream warehouse identification.

Evidence: 03:52–23:16, 25:40–40:33. No confirmed WFX API or DWH freshness guarantee. Manual Excel export/copy is the initial input boundary.

## 5. WS1 — RFID Hangtag

### 5.1 Input and transformation matrix

| Data | Source | Proposed processing | Evidence / gap |
|---|---|---|---|
| PO reference | WFX PO | Copy into correct header and output filename | 21:10–21:46 |
| Order / delivery date, article | WFX / request / selected template | Populate validated header | 06:05–06:47; exact source/fields OPEN |
| Product identifiers | CMS | Copy to appropriate columns | 06:47–07:28; exact RP/CP/item column labels need actual form |
| Color/style composite | CMS | Concatenate color identifier + `/` + style, no spaces, for demonstrated target field | 06:47–07:28; exact source header and scope OPEN |
| SKU | CMS UPC-like column | Copy as text; validate barcode length/format | 11:55; transcript says UVC, exact label requires workbook |
| Size | CMS, WFX PO | Match normalized size with original values preserved | 11:55–16:41 |
| Order quantity | WFX PO | Join to correct item/size within PO, color and fit context; never by row position | 12:38–14:19 |
| Retail amount | CMS Retail | Use amount only where MER explicitly authorizes printing | 07:28–11:55 |
| Retail range | MER | Explicit size list/range in structured Excel; blank otherwise | 07:28–11:55 |

### 5.2 Important controls

- WFX PO quantity supersedes CMS garment quantity **for the demonstrated workflow**. CMS still provides item attributes and comparison data; no global rule for all items is implied.
- Treat WFX size labels with parentheses as raw values until mapping is confirmed. Do not collapse 00, 0 and (0) globally or strip leading zeros. Example: size 00, SKU ending 5638 and WFX quantity 328 were narrated at 13:40; verify against an actual paired export before creating a golden test.
- Retail conflict: earlier email states size 2–16 prints $28; meeting example at 08:42 says 2–17. Do not overwrite original evidence; confirm rule per PO/style and explicit allowed size set. Blank means no retail print, not zero quantity or omitted size.
- Exact RFID template and all required fields still missing from newly available source package.

## 6. WS1 — Matchbook

| Data / rule | Source | Treatment |
|---|---|---|
| Quantity | WFX PO | Match exact PO/item/size context |
| Copy 1/2/3/... | MER instructions | Map each indexed copy to its corresponding template AW table/row; validate product-specific mapping |
| Fixed colored cells | Vendor template | Preserve locked/static content, formatting and constraints; do not use color alone as field definition |
| Size option | Vendor template dropdown | Resolve exact full allowed option from size; retain suffixes and reference data |
| Inseam | MER instructions | Apply explicit size-range/value rules after user review |
| Other Copy fields | MER / approved spec | Missing required values block order generation |

Evidence: 25:40–36:11, 38:19–40:33. Inseam example stated at 33:57–35:36: size 00–16 → 2.75, size 17–30 → 3.5. This differs from the earlier email case's full-size inseam 5; keep as different examples unless business confirms they refer to same style/PO. Units and inclusivity require confirmation. Do not hardcode universal rules.

The template may use VBA, dropdowns and/or hidden reference data. VBA was suspected during meeting, not verified. Request actual template with macros if applicable; inspect structure, validations, named ranges and formulas before deciding implementation. Do not run untrusted macros or promise that generic spreadsheet libraries preserve all template features.

## 7. WS1 — Target operating process

```mermaid
flowchart TD
    A[MER instructions and CMS] --> D[PO input package]
    B[WFX PO export or prepared copy] --> D
    C[Approved vendor template version] --> D
    D --> E[Validate files and item type]
    E --> F[Normalize size and reconcile quantities]
    F --> G[Apply printing rules]
    G --> H{Complete and valid?}
    H -->|No| I[Exception report for PUR and MER]
    H -->|Yes| J[Generate draft order form]
    J --> K[PUR review]
    K --> L[Manual approved release]
```

Suggested batch contract (not approved folder convention):

```text
Batch_Input/
  RFID/
    PO_A/
      CMS.xlsx
      WFX_PO.xlsx
      MER_Instructions.xlsx
    PO_B/...
  MATCHBOOK/
    PO_C/...
```

Template may be supplied per package or selected from approved registry. Manifest carries PO ID, item/article, template version and source revisions. Output names should include PO and item discriminator if required to avoid collisions. Batch output includes per-PO status, exception report and generated file links. One invalid input should not contaminate other orders. No assumption that 10 folders always means exactly 10 files: grouping rules determine output.

### Proposed structured MER instructions

- Buyer, supplier, PID/style, OC/Indent, item/article, color/wash and PO reference where known.
- Per-size instruction table: size or allowed list/range, retail print flag, retail value/currency, inseam value/unit, Copy index/value, specification reference and revision.
- Validate overlaps, gaps and contradictions. Prefer row-based structured fields over free-text, but retain original instructions for review.

## 8. WS2-A — Portal workflow discovery

The meeting narrates two distinct patterns; portal/vendor identity for each is OPEN.

| Pattern | A — Add order lines | B — Update preloaded order data |
|---|---|---|
| Starting point | PUR selects product/article and creates or adds rows | Buyer-released PO/data already available in portal |
| Manual work | Select attributes, add/copy rows, enter quantities | Locate customer PO/color/size/SKU, adjust quantities |
| Quantity source | WFX / PUR-prepared Excel | WFX / PUR-prepared Excel |
| Matching | Article, size, fit and other required dimensions | Customer PO + article + color + size + SKU/fit as applicable |
| Additional fields | Customer item/reference, delivery, instruction | Existing customer PO reference; avoid unnecessary overwrite |
| Draft outcome | Save Order and retrieve reference | Save Order and retrieve reference, if supported |
| Evidence | 58:35–1:10:09 | 1:13:40–1:25:27 |

### Portal-specific rules and limitations

- Add mode: reference field reportedly restricts slashes and length; verify allowed character set, uniqueness and mapping. Do not silently truncate a reference.
- Local delivery was reported as always selected in demonstrated flow; validate applicability before defaulting.
- Update mode: buyer-released data may contain color or quantity mismatches. WFX quantities are the required input for demo; compare customer PO data when inconsistencies occur.
- Color extraction from an OC string may be unreliable because MER naming is not guaranteed. Use structured color description or approved alias mapping first. AI/fuzzy suggestions are not authorization to update a row.
- Fit variants such as Regular/Short were discussed. Include them in identity when relevant; size-only matching across the portal is unsafe.
- Some RFID and another item transcribed as VBS/PVS/PV use matching quantities twice. Confirm correct article codes and legitimate item relationship; do not infer an automatic duplicate quantity rule across arbitrary items.
- Save vs Confirm/Submit semantics were described, not independently tested. Require proof that draft Save does not release a purchase or send order to supplier. If no safe draft mechanism exists, stop before the potentially committing action.
- Portal may time out and concurrent login may disrupt a session (1:16:40; 1:06:35). Verify session rules, rate limits and supported automation before POC.

## 9. Proposed technical architecture

```mermaid
flowchart TD
    A[WFX PO export and approved PUR data] --> N[Canonical order lines]
    B[CMS and structured MER instructions] --> N
    N --> V[Validation and matching]
    V --> W1[WS1 RFID and Matchbook template adapters]
    V --> W2[WS2-A Authorized portal draft adapter]
    V -. Conditional .-> W3[WS2-B Official API or EDI adapter]
    W1 --> R[Human review]
    W2 --> R
    W3 --> R
    R --> S[Authorized commercial release]
    S --> T[Reference and acknowledgement reconciliation]
```

A shared canonical data model and validation layer is recommended; do not create an independent full engine per article. Build small versioned template/portal adapters for actual supported combinations. Candidate browser automation tools: Playwright, Power Automate Desktop or existing PPJ-approved RPA, subject to suitability assessment. No technology selected or tested.

Portal POC stages: approved access → non-mutating inspection → row matching dry-run → verified test/sandbox draft fill → draft reconciliation → business review. No auto-confirm/submit. Use dedicated authorized identity or user-managed session under approved policy; no shared personal passwords in chat, vault, repository or logs. Never circumvent access restrictions, MFA, CAPTCHA or vendor controls. Unknown outcome requires reconciliation, not blind retry. Retain redacted logs and least-privilege access.

## 10. Delta requirements (proposed IDs; reconcile with v0.1 before assigning canonical IDs)

| ID | Requirement | Priority / status |
|---|---|---|
| DELTA-01 | WFX PO quantity extraction and line-level reconciliation | P0, meeting direction |
| DELTA-02 | Structured MER variable print instruction intake | P0, meeting direction |
| DELTA-03 | Explicit size normalization and composite key matching | P0, proposed control |
| DELTA-04 | RFID template generation and validation | P0 WS1, template missing |
| DELTA-05 | Matchbook template generation with Copy, inseam and allowed dropdown options | P0 WS1, template missing |
| DELTA-06 | Batch processing by PO/item with isolated exceptions | P1, proposed |
| DELTA-07 | Identify each vendor/portal and supported order patterns | P0 WS2, open |
| DELTA-08 | Authorized portal add-lines draft operation | P0 WS2, feasibility open |
| DELTA-09 | Authorized preloaded-row quantity update draft operation | P0 WS2, feasibility open |
| DELTA-10 | Match customer PO, article, color, size and fit with ambiguity blocking | P0, proposed control |
| DELTA-11 | Read-back comparison and retrieval of saved order reference | P0, proposed |
| DELTA-12 | Manual confirm/submit with access and approval controls | P0, proposed release boundary |
| DELTA-13 | Official API/EDI assessment retained | P1 strategic, open |
| DELTA-14 | Measure manual preparation and portal entry separately | P0 discovery, proposed |

## 11. Acceptance scenarios

| Test | Expected outcome |
|---|---|
| WFX quantity differs from CMS | Use approved WFX PO line quantity for in-scope demonstrated workflow; discrepancy visible |
| Same size on two POs/colors/fits | No cross-assignment |
| 00, 0, (0) ambiguity | Preserve original and block ambiguous mapping |
| Retail range conflict | Require explicit confirmed per-order instructions |
| Missing Matchbook Copy or inseam | No vendor-ready output |
| Unknown dropdown option / new template version | Exception; no guessed suffix |
| Batch contains malformed package | Other valid packages unaffected |
| Portal customer data color differs from approved order | Stop affected row and request review |
| Unexpected or duplicate portal match | Do not update row |
| Draft save and read-back | Saved draft reference and exact field comparison recorded, only if authorized and proven non-committing |
| Timeout after Save | Reconcile existing drafts; no blind duplicate action |
| Confirm/Submit | Remains manual by authorized PUR; automation cannot invoke commercial release |

## 12. Open decisions, blockers and next actions

| ID | Action / unresolved issue | Proposed role | Priority |
|---|---|---|---|
| A01 | Obtain matched WFX exports and completed AD RFID/Matchbook order forms, source MER/CMS instructions for same PO | PUR/MER | P0 |
| A02 | Confirm actual WFX PO quantity authority, edits/rounding, size mapping, PO/item/color/fit grouping | PUR/MER + WFX owner | P0 |
| A03 | Confirm retail range and inseam case differences; agree structured MER input | MER/PUR | P0 |
| A04 | Confirm template version, dropdown sources, actual macro dependency | PUR + vendor + IT | P0 |
| A05 | Identify vendor/portal identity for each demo flow and obtain official documentation/permissions | PUR + IT + vendor | P0 |
| A06 | Obtain representative anonymized input and existing draft examples for Add and Update modes | PUR | P0 |
| A07 | Verify Save Order versus Submit semantics and test environment | Vendor + IT | P0 |
| A08 | Confirm approved identity/session policy and whether browser automation is permitted | IT/security + vendor | P0 |
| A09 | Measure volume, active handling minutes, number of lines and rework by item/portal | BA + PUR | P0 |
| A10 | Create dry-run mapping and draft-fill POC plan (no production submission) | IT/AI + BA | P0 conditional |
| A11 | Request official AD API/EDI capability and WFX integration details | IT + vendor + WFX | P1 strategic |
| A12 | Confirm final workstream scope, priority and separate supplier project if applicable | Business + IT | P0 |

No deadlines or individual owners were formally established in the transcript. Some file requests were agreed verbally; delivery not confirmed. Meeting estimates of 2–3 minutes automated and several hours manual are not validated KPIs. No automation ROI yet established. Prior SOW acceptance gates remain pending and should be supplemented with portal permission/draft safety gates.

## 13. Proposed delivery gates

1. Discovery: exact portal identity, matching sample packs, approved source rules, initial baseline and scope confirmation.
2. Portal feasibility: authorized access, permitted automation, reliable identifiers, proven safe test/draft behavior.
3. Dry-run/UAT: 100% reconciliation against approved expected outputs on selected golden test cases, no ambiguous or duplicate writes, reviewable exceptions. Target proposed for pilot; not achieved.
4. Controlled rollout: approved operational support, access and audit policy, regression tests and recovery procedure. Commercial release remains manual unless separately approved.

## 14. Obsidian update instructions

- Preserve existing canonical project ID and v0.1 as historical baseline. Add this document as meeting addendum; do not overwrite sources.
- Update executive overview, project status, WS1 and WS2, decision/risk registers, backlog, data dictionary, RTM, UAT and roadmap using existing vault conventions.
- Record quantity-source change at relevant rules; keep CMS candidate totals as historical evidence, not purchase quantities.
- Add portal patterns with vendor identity marked OPEN and do not duplicate existing PPJ projects. If other supplier portal is confirmed, obtain scope approval before assigning it to AD.
- Preserve exact original requirement IDs and map DELTA IDs to existing requirements or allocate new IDs under existing conventions.
- Update portfolio status to Detailed Discovery / POC Definition equivalent; do not mark dev, prod or approved without evidence.
- Add meeting reference with restricted access as appropriate; never store credentials. Avoid wider disclosure of internal source material.
- No new project unless duplicate scan shows none; no production automation deployment; report changed notes and validation.

## 15. Evidence index

| Time range | Topic |
|---|---|
| 03:52–06:47 | Mandatory CMS, variable item instructions, WFX first, form header/detail |
| 06:47–18:16 | RFID mapping, retail instructions, WFX quantities, size format and export |
| 18:43–23:16 | Item/color-specific forms, PO naming, batch proposal |
| 25:40–40:33 | Matchbook Copy rules, template dropdown, inseam, MER Excel input |
| 42:02–52:51 | Third item walkthrough, many templates, scope narrowed to RFID/Matchbook |
| 53:30–59:32 | Portal limitations, possible other vendor, login and Save/Confirm |
| 1:01:44–1:10:09 | Portal add lines, reference constraints, delivery and draft |
| 1:13:40–1:25:27 | Portal preloaded data, PO/color/size matching, quantity update |
| 1:26:26–1:30:40 | Prepared Excel input, portal-first direction, sample request |
| 1:31:17–1:32:27 | Separate GDI test discussion; excluded |
