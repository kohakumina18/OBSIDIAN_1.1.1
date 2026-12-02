---
type: "discovery_questionnaire"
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
# Discovery Questionnaires

Rules for every question:

- Multiple answers allowed unless marked "single"; every question also allows "Khác / Other" and "Chưa rõ / Unknown".
- Answers are not pre-filled. Record the answer, then the answer status: `Pending` / `Demo` / `Verbal` / `Document` / `Test verified`.
- Attach evidence where possible. Never ask for real passwords or tokens.

## Part A - Original SOW questionnaire Q01-Q24 (preserved)

| ID | Câu hỏi | Lựa chọn | Owner | Priority | Answer | Answer status | Follow-up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q01 | Khi nhận email PLHT, chị đặt hàng từ đâu trước? | A WFX; B AD portal; C Excel/email AD; D kết hợp | PUR | P0 | | Pending | P0-01 |
| Q02 | File CMS nào là bản được phép dùng để đặt? | A PCMS; B CMS; C CMS 11.09; D bản khác đã duyệt | MER/PUR | P0 | | Pending | P0-02 |
| Q03 | Đặt theo cả PID hay từng LOT/OC? | A Cả PID; B LOT; C OC; D từng Indent | PUR | P0 | | Pending | P0-03 |
| Q04 | D14 và D21 trong email chia quantity như thế nào? | A Theo WFX; B CMS khác; C file mapping; D thủ công | MER/PUR | P0 | | Pending | P0-04 |
| Q05 | Ký hiệu OC `->8`/`->9` có nghĩa gì? | A Dải OC; B revision; C ký hiệu nội bộ khác | MER/PUR | P0 | | Pending | P0-05 |
| Q06 | Mỗi garment dùng bao nhiêu PLHT? | A 1 cái/loại; B theo BOM; C tùy size/type; D theo AD | MER/PUR | P0 | | Pending | P0-09 |
| Q07 | Có cộng hao hụt hoặc MOQ không? | A Không; B % cố định; C theo mã; D AD pack/MOQ | PUR/AD | P0 | | Pending | P0-09 |
| Q08 | Copy 5 refer to TPP lấy từ đâu? | A TPP file; B WFX; C approved artwork; D MER nhập | MER | P0 | | Pending | P0-08 |
| Q09 | RFID size ngoài 2–16 cần gì? | A Vẫn đặt blank retail; B không đặt; C rule khác | MER/AD | P0 | | Pending | P0-08 |
| Q10 | AD có form riêng Matchbook/RFID không? | A Riêng từng loại; B chung form; C portal schema; D khác | AD | P0 | | Pending | P0-06, P0-07 |
| Q11 | Một file/order có thể chứa gì? | A Một PID; B nhiều PID; C một product code; D nhiều product code | AD | P0 | | Pending | P0-06, P0-07 |
| Q12 | Ngày dùng để đặt ship date là gì? | A Đồng bộ PLHT trừ lead time; B FRD; C ngày user chọn; D AD xác nhận | PUR/AD | P0 | | Pending | P0-12 |
| Q13 | P.O.# và ship-to/bill-to lấy từ đâu? | A WFX; B master; C email; D nhập tay | PUR/WFX | P0 | | Pending | P0-10, P0-11 |
| Q14 | Ai kiểm tra và duyệt trước khi gửi? | A MER; B PUR; C quản lý; D kết hợp | PPJ | P0 | | Pending | P0-13 |
| Q15 | AD có hỗ trợ import file nhiều dòng? | A Excel; B CSV; C portal upload; D không | AD | P0 | | Pending | P0-15 |
| Q16 | AD nhận đơn tự động từ ERP khách chưa? | A API; B EDI; C file exchange; D chưa/chưa rõ | AD IT | P0 | | Pending | P0-15 |
| Q17 | AD trả gì sau khi nhận PO? | A Order ID; B accepted/rejected; C email; D portal status | AD | P0 | | Pending | P0-15 |
| Q18 | WFX có thể lấy PO approved và nhận AD reference? | A API; B export/import; C custom integration; D chưa rõ | WFX | P0 | | Pending | P0-16 |
| Q19 | Nếu đặt trùng hoặc sai quantity xử lý ra sao? | A Chặn tự động; B CS xử lý; C PPJ đối chiếu; D khác | AD/PUR | P0 | | Pending | P0-15 |
| Q20 | Khi CMS/PO thay đổi sau khi gửi? | A Sửa portal; B gửi revision; C cancel/reorder; D CS xử lý | PUR/AD | P1 | | Pending | Workshop 1 |
| Q21 | Có thể thử bằng môi trường nào? | A Sandbox; B sample offline; C controlled pilot; D chưa rõ | AD/WFX IT | P0 | | Pending | P0-17 |
| Q22 | Ai hỗ trợ kỹ thuật và chi phí ra sao? | A Local IT; B Regional/global; C partner; D cần đánh giá | AD/WFX | P0 | | Pending | P0-15, P0-16 |
| Q23 | Một đơn mất bao lâu để chuẩn bị và gửi? | A <5 phút; B 5–15; C 15–30; D >30 (đo thực tế bổ sung) | PUR | P1 | | Pending | KPI baseline |
| Q24 | Phát sinh lỗi/rework chủ yếu ở đâu? | A Qty; B mã/size; C print content; D PO/ship date; E khác | PUR/MER | P1 | | Pending | KPI baseline |

Evidence to request in workshops (SOW 18): one full walkthrough email -> CMS -> WFX PO -> Excel / portal -> AD acknowledgement; completed order forms for UT27_06A02 and UT27_50A01 with blank template, version and field instructions; approved CMS version and OC / Indent / Dept allocation for KLG3MM / L03XPL; TPP, BOM / consumption, allowance, MOQ / UOM, split and lead-time rules; WFX PO / export of the same case; AD B2B integration documentation, test environment, authentication mechanism and technical contact.

## Part B - Bảng hỏi nghiệp vụ (tiếng Việt)

Câu hỏi mới dùng ID theo nhóm (MER-xx, PUR-xx), trạng thái PROPOSED; câu trùng với Part A ghi tham chiếu Q.

### B1. PPJ Merchandise (MER)

| ID | Câu hỏi | Lựa chọn (chọn nhiều) | Vì sao cần hỏi | Bằng chứng cần | Ưu tiên | Trả lời | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MER-01 | Yêu cầu đặt PLHT thường được gửi bằng cách nào? | A Email; B file Excel đính kèm; C WFX; D chat; Khác / Chưa rõ | Xác định nguồn đầu vào để tự động hóa | Email mẫu | P0 | | Pending |
| MER-02 (Q02) | File CMS nào là bản được phép dùng để đặt? | Xem Q02 | Chọn quantity authority | Xác nhận bằng văn bản | P0 | | Pending |
| MER-03 | Khi CMS thay đổi, chị báo cho bộ phận đặt hàng bằng cách nào? | A Email mới; B ghi đè file; C WFX; D không báo; Khác | Xử lý revision | Ví dụ thay đổi | P0 | | Pending |
| MER-04 (Q05) | Ký hiệu OC `->8`/`->9` có nghĩa gì? | Xem Q05 | Không tự diễn giải OC | Giải thích bằng văn bản | P0 | | Pending |
| MER-05 (Q08) | Copy 5 "refer to TPP" lấy từ đâu? | Xem Q08 | Hoàn tất nội dung in Matchbook | File TPP | P0 | | Pending |
| MER-06 | "inseam 5" nghĩa là gì và đơn vị là gì? | A inch; B cm; C mã kiểu dáng; Khác / Chưa rõ | Tránh in sai | Spec sản phẩm | P0 | | Pending |
| MER-07 (Q09) | RFID size ngoài 2–16 cần gì? | Xem Q09 | Quy tắc retail theo size | Xác nhận brand | P0 | | Pending |
| MER-08 | Ngày Set date "6.1", FRD "06/10/26" và ngày đồng bộ "11-Dec" nghĩa là gì? | A ngày/tháng; B tháng/ngày; C mã tuần; Khác / Chưa rõ | Không tự suy ngày | Định nghĩa ngày | P0 | | Pending |
| MER-09 | Ai duyệt nội dung in cuối cùng? | A MER; B brand; C AD; D kết hợp; Khác | Quy trình duyệt | Ma trận phân quyền | P0 | | Pending |

### B2. PPJ Purchasing (PUR)

| ID | Câu hỏi | Lựa chọn (chọn nhiều) | Vì sao cần hỏi | Bằng chứng cần | Ưu tiên | Trả lời | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PUR-01 (Q01) | Khi nhận email PLHT, chị đặt hàng từ đâu trước? | Xem Q01 | AS-IS thật | Walkthrough | P0 | | Pending |
| PUR-02 | PO trên WFX được tạo trước hay sau khi đặt AD? | A Trước; B Sau; C Cùng lúc; Khác / Chưa rõ (chọn một) | Xác định trigger | WFX PO mẫu | P0 | | Pending |
| PUR-03 | Những trường nào chị phải gõ lại bằng tay? | A PO#; B PID/size; C số lượng; D nội dung in; E địa chỉ; Khác | Đo re-entry | Quan sát | P0 | | Pending |
| PUR-04 (Q06, Q07) | Số lượng PLHT được tính thế nào (định mức, hao hụt, MOQ)? | Xem Q06/Q07 | Quantity rule | Bảng tính mẫu | P0 | | Pending |
| PUR-05 (Q03, Q04) | Phân bổ theo OC/Indent/Dept thế nào? | Xem Q03/Q04 | Allocation bridge | File mapping | P0 | | Pending |
| PUR-06 | Chị dùng form AD nào cho Matchbook và RFID? | A form riêng; B form chung; C portal; Khác / Chưa rõ | Template | File đã điền | P0 | | Pending |
| PUR-07 | Khi AD từ chối đơn, chị xử lý thế nào? | A sửa và gửi lại; B gọi CS; C tạo đơn mới; Khác | Exception handling | Ví dụ thực tế | P1 | | Pending |
| PUR-08 (Q20) | Khi CMS/PO thay đổi sau khi gửi? | Xem Q20 | Revision | Ví dụ | P1 | | Pending |
| PUR-09 | Chị theo dõi trạng thái đơn AD ở đâu? | A email; B portal AD; C Excel riêng; D WFX; Khác | Reconciliation | Ảnh chụp/tệp theo dõi | P1 | | Pending |
| PUR-10 (Q23, Q24) | Một đơn mất bao lâu; lỗi chủ yếu ở đâu? | Xem Q23/Q24 | KPI baseline | Đo thời gian | P1 | | Pending |

## Part C - Supplier and technical questionnaires (English)

### C1. Avery Customer Service / Operations

| ID | Question | Options (multi-select) | Why we ask | Evidence requested | Priority | Answer | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ADCS-01 (Q15, Q16) | Which ordering channels do you accept from PPJ? | A Portal entry; B Portal bulk upload; C Excel by email; D EDI; E API; Other / Unknown | Channel options | Channel documentation | P0 | | Pending |
| ADCS-02 (Q10) | Is there a specific order form or input schema for Matchbook UT27_06A02 and RFID Hangtag UT27_50A01? | A Separate per product; B Shared form; C Portal schema; Other / Unknown | Correct template (B01) | Blank template, version, completed sample | P0 | | Pending |
| ADCS-03 | Which fields are mandatory for each product? | Free list | Required field set | Field list | P0 | | Pending |
| ADCS-04 (Q11) | Can one order or file contain several PIDs, Depts or product codes? | A One PID; B Several PIDs; C One product code; D Several; Other / Unknown | Grouping and split rules | Written rule | P0 | | Pending |
| ADCS-05 | How are variable printing fields (size, retail, copy lines) supplied? | A Per size line; B Per order; C Artwork file; Other / Unknown | Print data model | Example | P0 | | Pending |
| ADCS-06 (Q17) | What confirmation do you return after receiving an order? | A Order ID; B Accepted / rejected; C Email; D Portal status; Other / Unknown | Acknowledgement | Sample confirmation | P0 | | Pending |
| ADCS-07 (Q19) | How do you handle duplicates, rejections and changes? | A Auto block; B CS handles; C Customer reconciles; Other / Unknown | Exception and revision | Written procedure | P0 | | Pending |
| ADCS-08 (Q07, Q12) | What are MOQ, pack, UOM and lead time for these products? | Free list | Quantity and date rules | Product sheet | P0 | | Pending |

### C2. Avery IT / Integration team

| ID | Question | Options (multi-select) | Why we ask | Evidence requested | Priority | Answer | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ADIT-01 (Q16) | Do you offer an officially supported API for customer purchase orders? | A Yes, for our account / region; B Yes, elsewhere; C No; Other / Unknown | WS2 feasibility | API documentation | P0 | | Pending |
| ADIT-02 | Do you support EDI (e.g. via a B2B partner)? | A Yes; B No; Other / Unknown | Alternative channel | EDI guide | P0 | | Pending |
| ADIT-03 | Do you support bulk file exchange (SFTP / upload)? | A Yes; B No; Other / Unknown | Transitional route | Format spec | P0 | | Pending |
| ADIT-04 | Which transaction types are supported? | A Order; B Order change; C Cancel; D Acknowledgement; E Status; F Shipment notice; G Invoice; Other | Contract scope | Transaction list | P0 | | Pending |
| ADIT-05 | How is authentication handled? | A API key; B OAuth; C Certificates; D Partner-managed; Other / Unknown | Security design | Security document (no secrets) | P0 | | Pending |
| ADIT-06 (Q21) | Is a sandbox or test environment available? | A Sandbox; B Offline sample validation; C Controlled pilot; Other / Unknown | POC conditions | Test terms | P0 | | Pending |
| ADIT-07 | What error codes, rate limits and idempotency support exist? | Free list | Reliability design | Error catalogue | P0 | | Pending |
| ADIT-08 (Q22) | Who owns integration support and what are the costs? | A Local IT; B Regional / global; C Partner; Other / Unknown | Ownership and cost | Commercial terms | P0 | | Pending |

### C3. WFX technical team

| ID | Question | Options (multi-select) | Why we ask | Evidence requested | Priority | Answer | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| WFX-01 (Q18) | Can approved POs be sent or read outbound? | A API; B Scheduled export; C Event / webhook; D Custom integration; Other / Unknown | Source of PO data | Documentation, sample payload | P0 | | Pending |
| WFX-02 | Which PO line data is available (lines, quantities, OC, size)? | Free list | Mapping | Field list | P0 | | Pending |
| WFX-03 | What marks a PO as approved, and can that trigger an integration? | A Status field; B Workflow event; Other / Unknown | Approved trigger | Workflow description | P0 | | Pending |
| WFX-04 | Can an external reference (AD order ID) be written back? | A API; B Import; C Custom field; D No; Other / Unknown | Reconciliation | Documentation | P0 | | Pending |
| WFX-05 | Can PO status be updated from an external system? | A Yes; B No; Other / Unknown | Status sync (expansion) | Documentation | P1 | | Pending |
| WFX-06 | What security model applies to integrations? | A Service account; B Token; C IP allow-list; Other / Unknown | Security | Security document | P0 | | Pending |
| WFX-07 | What are limits, support model and costs for custom integration? | Free list | Feasibility | Commercial terms | P0 | | Pending |

## Part D - Collaboration brief for Avery Dennison (English, from SOW 24)

We would like to explore a more efficient ordering process between PPJ and Avery Dennison. Our current order preparation requires information from merchandise requests, CMS files, and WFX purchase orders. We would like to reduce repetitive data entry and improve consistency, particularly for size-level quantities and variable printing information.

As a first step, could your team help us confirm the correct order templates and required data fields for Matchbook UT27_06A02 and RFID Hangtag UT27_50A01? We would also like to understand your bulk-order submission options and whether customer ERP systems can exchange purchase orders and order acknowledgements through an officially supported API, EDI, or file-based interface.

Once the ordering rules and templates have been confirmed, we propose reviewing a small sample order together and arranging a technical discussion with our WFX team to assess the feasibility of a controlled integration pilot. No production orders would be submitted as part of the technical test without prior agreement.

Before sending: remove internal quantities and customer data not needed by AD, and confirm the AD contact channel (the contact details on the 2022 form may be outdated).

## Related

[[PUR_AveryOrderAutomation_v1.0.0/02_Business/Workshop_Pack|Workshop Pack]] · [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Decision_Log|Decision Log]]

Methods: [[Impact Analysis]]
