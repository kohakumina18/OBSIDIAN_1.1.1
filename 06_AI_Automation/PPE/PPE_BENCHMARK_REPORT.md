---
type: report
title: PPE Benchmark Report
date: 2026-12-02
engine_version: "2.0.0"
---
# PPE Benchmark Report (2026-12-02)

## 1. Baseline - MEASURED

Source: Claude Code transcript `6b7cb56c-d494-444f-bf15-8ca6b9789847.jsonl`, segment "AD_AUTO Avery onboarding" (everything before the user's token-optimization question). Reproduce: `python scripts/ppj_engine.py telemetry --session 6b7cb56c-d494-444f-bf15-8ca6b9789847 --split "find ways to optimize token|MASTER IMPLEMENTATION PROMPT"`.

| Metric | Value | Confidence |
| --- | ---: | --- |
| Model calls | 104 | MEASURED |
| Uncached input tokens | 208 | MEASURED |
| Output tokens | 172,061 | MEASURED |
| Cache-creation tokens | 361,076 | MEASURED |
| Cache-read tokens | 27,129,552 | MEASURED |
| Peak context | 392,420 | MEASURED |
| Reasoning tokens / cost | NOT_AVAILABLE | - |

The "~390k" figure quoted earlier is the peak context, not the total. Total tokens processed were about 27.7 million, 98% of them cache reads, because every call re-reads the growing context. Cost therefore scales with (number of calls x context size). That is the lever PPE targets: fewer agent calls and a smaller context.

## 2. Engine scenarios - MEASURED (isolated fixture, `ppj_engine.py benchmark`)

| ID | Scenario | Result | Seconds | Command output read by agent (~tokens, ESTIMATED) | LLM calls in engine |
| --- | --- | --- | ---: | ---: | ---: |
| BM-01 | Cold onboarding, Avery fixture (register + 2 tasks + all portfolio artifacts + 8 managed blocks + process map) | PASS | 4.0 | 68 | 0 |
| BM-02 | Warm onboarding, same source (cache hit) | PASS | 1.4 | 68 | 0 |
| BM-03 | Repeated identical manifest | PASS (NO_OP) | 0.1 | 29 | 0 |
| BM-04 | Status / progress update | PASS | 0.3 | 161 | 0 |
| BM-05 | Blocker added | PASS | 0.2 | 171 | 0 |
| BM-06 | Requirement revision | PASS | 0.2 | 153 | 0 |
| BM-07 | SOW modified -> source_updated (changed record detected) | PASS | 0.3 | 87 | 0 |
| BM-08 | Cache invalidation after source change | PASS | 0.2 | 88 | 0 |
| BM-09 | Index rebuild (40 projects, ~1,500 artifacts) | PASS | 0.7 | 21 | 0 |
| BM-10 | Transaction rollback | PASS | 0.2 | 92 | 0 |
| BM-11 | Concurrent apply with lock held -> refused | PASS | 0.1 | 26 | 0 |
| BM-12 | Cross-domain onboarding (Merchandising source, lightweight profile) | PASS | 1.2 | 68 | 0 |

Agent-authored input for BM-01: manifest 1,173 bytes (~290 tokens ESTIMATED). Context packets on the live Avery project: L1 ~490 tokens, L2 (requirements_change) ~4,200 tokens (ESTIMATED, chars/4).

## 3. Expected agent token use - ESTIMATED, NOT_VERIFIED

Not measured end-to-end yet: no agent session has onboarded a new project through PPE. Estimate for a comparable SOW onboarding: about 8-15 model calls (read prompt/skill, prepare, read unresolved sections, write manifest, dry-run, apply, validate, report) with a peak context of roughly 40-80k, i.e. about 0.4-1.2 million processed tokens and 10-20k output tokens, against 27.7 million processed and 172k output measured for Avery. That would be a reduction above 90% in processed tokens and about 90% in output tokens. Status: **ESTIMATED**. To verify, run the next real onboarding through PPE in a fresh session and measure it with `telemetry`.

Not claimed: a byte reduction in files is not a verified reduction in billed tokens.

Related: [[PPE_ENGINE_OVERVIEW]] · [[PPE_IMPLEMENTATION_REPORT]]
