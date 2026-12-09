---
type: "ppj_plan_item"
plan: 2027
id: "R27-01"
seq: 1
name: "MLOps & GPU"
group: "G1"
priority: "P0"
status: "Proposed"
projects: []
project_mapping: "none"
dependency: "TCO, workload, bảo mật"
quarter_flag:
q1: "Chốt LLM/VLM: 4× H200 hay cloud API"
q1_start:
q1_end:
q2:
q2_start:
q2_end:
q3:
q3_start:
q3_end:
q4:
q4_start:
q4_end:
staff: []
milestones: []
note:
tags:
  - "ppj/plan-2027"
---

# R27-01 · MLOps & GPU

## Kế hoạch gốc

Q1 chốt LLM/VLM tự host (4× H200) hay API đám mây; dựng cluster để triển khai KubeBlocks; model trên cloud. Hai hạng mục sau chưa có mốc quý riêng.

## Bối cảnh / giá trị

Finance assistant, Perri, đọc techpack và image-to-wash có nhu cầu mô hình khác nhau. Cần phân loại tác vụ theo độ nhạy dữ liệu, độ trễ và chi phí.

## Đầu ra đề xuất

Hồ sơ so sánh self-host / cloud API / hybrid; benchmark theo workload thật; môi trường thử nghiệm, model registry, versioning, logs, phân quyền, rollback.

## Điều kiện / đo lường

Chỉ đầu tư GPU sau khi có TCO, tải sử dụng, SLA, chất lượng và phương án bảo mật. Xác nhận vai trò KubeBlocks đối với dịch vụ dữ liệu và phạm vi cluster.

## Mốc quý gốc (nguồn)

- Q1: Chốt LLM/VLM: 4× H200 hay cloud API
- Q2: —
- Q3: —
- Q4: —

## Ghi chú planning

