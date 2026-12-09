---
type: "ppj_plan_item"
plan: 2027
id: "R27-02"
seq: 2
name: "ClickHouse và các Dashboard"
group: "G1"
priority: "P0"
status: "Proposed"
projects: []
project_mapping: "none"
dependency: "ClickHouse của team AI; triển khai theo ứng dụng cần dữ liệu, không phải DWH của đội dự án."
quarter_flag: "Chưa chốt quý"
q1:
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

# R27-02 · ClickHouse và các Dashboard

## Kế hoạch gốc

Migrate WFX vào ClickHouse; ETL vào ClickHouse; PostgreSQL cho ứng dụng; Airflow lập lịch và đồng bộ; Kafka message queue; Power BI và dashboard tự phát triển (vibe code). Chưa chốt quý.

## Bối cảnh / giá trị

Các báo cáo Finance và Kho cần cùng định nghĩa dữ liệu, lịch làm mới và truy vết. WFX là hệ thống nguồn; DWH phục vụ phân tích, không mặc định thay thế WFX.

## Đầu ra đề xuất

Danh mục nguồn, mapping và lineage; ingestion có retry, reconciliation và cảnh báo; bộ dữ liệu đã chuẩn hóa cho từng domain; semantic KPI và phân quyền BI.

## Điều kiện / đo lường

Business xác nhận công thức, khóa và ngoại lệ. Đo độ mới, tỷ lệ job thành công, sai lệch đối soát, thời gian truy vấn; chỉ chuyển nguồn báo cáo sau nghiệm thu.

## Ghi chú planning

