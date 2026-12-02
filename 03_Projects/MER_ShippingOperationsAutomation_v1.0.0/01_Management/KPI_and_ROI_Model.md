---
type: "kpi_roi"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# KPI and ROI Model

**All targets are proposals. None has been achieved or measured.**

| KPI | Proposed MVP target |
| --- | ---: |
| Valid Packing List processed successfully | >= 99% |
| Unintended duplicate emails | 0 |
| Wrong document distributed in UAT | 0 |
| Packing List sent after readiness | <= 5 minutes (feasibility unproven: 5-min polling plus stability check plus send can exceed it; measure end to end) |
| Eligible shipments reminded | 100% |
| Material alerts correct against valid source | >= 99% (must be reconciled to business ground truth, not just workflow logs) |
| Monthly Shipping Plan sent on approved schedule | 100% |
| Emails with audit trail | 100% |
| Manual processing time reduction | >= 70% (source ROI example assumes 80%) |

## ROI formulas

```text
Monthly Hours Saved = Users x Daily Manual Minutes x Working Days per Month x Automation Savings Rate / 60
Monthly Capacity Value = Monthly Hours Saved x Hourly Labor Cost
Net Annual Economic Benefit = Annual Capacity Value + Verified Avoided Losses - Implementation Cost - Annual Operating Cost
```

## Illustrative example (assumptions from source, not measured)

| Assumption | Value |
| --- | ---: |
| Merchandisers | 10 |
| Minutes per person per day | 30 |
| Working days per month | 22 |
| Time saved | 80% |
| Labor cost per hour | 100,000 VND |
| Hours saved per month | 88 |
| Hours saved per year | 1,056 |
| Capacity value per month | 8.8 million VND |
| Capacity value per year | 105.6 million VND |

Check: 10 x 30 x 22 / 60 x 0.8 = 88 h. 88 x 100,000 = 8,800,000 VND.

This is **labor capacity value, not cash savings**. It excludes implementation, maintenance, licence, AI / OCR and review cost. Implementation cost, operating cost and avoided losses are unknown, so Net Annual Economic Benefit cannot be computed.

## Baseline measurement checklist

- [ ] Number of Merchandisers affected (A02)
- [ ] Minutes per day on checking and sending (A03)
- [ ] Items, POs and lots per day (A02)
- [ ] Late / forgotten / wrong incidents per month (A04)
- [ ] Packing Lists per month and per day
- [ ] Time from PL readiness to XNK receipt today
- [ ] Time to compile the monthly Shipping Plan (E01)
- [ ] Hourly labor cost agreed with Finance / HR
