---
type: "ppj_plan_item"
plan: 2027
id: "R27-09"
seq: 9
name: "Automation"
group: "G4"
priority: "P0"
status: "Proposed"
projects:
  - "[[PUR_GDIAutomation_v1.0.0]]"
  - "[[PUR_AveryOrderAutomation_v1.0.0]]"
  - "[[MER_ShippingOperationsAutomation_v1.0.0]]"
project_mapping: "proposed"
dependency: "Tuyển +1 engineer; WFX API"
quarter_flag:
q1: "Platform automation; Sales ordering; Purchasing; XNK; bộ skills"
q1_start:
q1_end:
q2: "Platform automation; Sales ordering; Purchasing; XNK; bộ skills"
q2_start:
q2_end:
q3: "Platform automation; Sales ordering; Purchasing; XNK; bộ skills"
q3_start:
q3_end:
q4: "Platform automation; Sales ordering; Purchasing; XNK; bộ skills"
q4_start:
q4_end:
staff: []
milestones: []
note:
tags:
  - "ppj/plan-2027"
---

# R27-09 · Automation

## Kế hoạch gốc

Q1–Q4: xây platform automation; ordering process Sales, Purchasing, XNK; bổ sung 1 automation engineer (vibe code); xây bộ skills.

## Bối cảnh / giá trị

GRN–Invoice Matching và Invoice Downloader đã có vận hành theo cập nhật danh mục trước đây; có thể dùng làm bài học về log, exception và bảo trì. Purchasing còn phụ thuộc WFX API/save ở một số luồng.

## Đầu ra đề xuất

Workflow catalog, connector/skills dùng chung, lịch chạy, hàng đợi ngoại lệ, retry, idempotency, run logs, manual fallback; pilot các luồng có volume và rule rõ.

## Điều kiện / đo lường

Chốt vai trò 1 engineer, code review, quyền service account và người xử lý exception. Đo giờ công ròng, tỷ lệ chạy thành công, lỗi/nhập trùng và adoption.

## Mốc quý gốc (nguồn)

- Q1: Platform / skills / quy trình
- Q2: Platform / skills / quy trình
- Q3: Platform / skills / quy trình
- Q4: Platform / skills / quy trình

## Ghi chú planning

