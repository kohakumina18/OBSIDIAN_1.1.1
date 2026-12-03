---
type: report
title: PPE V2.0 Implementation Report
date: 2026-12-02
engine_version: "2.0.0"
language: vi
---
# Báo cáo triển khai PPE V2.0 (PPJ Project Provisioning Engine)

## 1. Tóm tắt điều hành

- **Đã làm:** engine tạo/cập nhật dự án theo manifest và sự kiện, chạy hoàn toàn bằng code (Python + PyYAML, offline, không gọi LLM). Thành phần: parser SOW, facts + cache theo hash, index SQLite, context packet L0–L4, transaction có rollback an toàn, validation theo dự án, telemetry token đo thật, benchmark. Tất cả nằm trong `scripts/ppe/`, gọi qua `scripts/ppj_engine.py`.
- **Thay đổi vận hành:** agent không còn tự gõ ~35 tài liệu, dòng registry hay thẻ canvas. Agent chỉ viết một manifest (~300 token) hoặc một event, rồi engine làm phần còn lại trong một giao dịch có kiểm tra.
- **Mức sẵn sàng:** engine chạy được và đã kiểm thử: 25/25 test, 12/12 benchmark trên fixture cô lập. Dự án Avery thật đã được gắn vào PPE mà không sửa tài liệu người viết. Mức tiết kiệm token khi một agent thật dùng PPE **chưa được đo**.
- **Giá trị kỳ vọng:** onboarding đo được trước đây tốn 104 lượt gọi model và khoảng 27,7 triệu token xử lý. Ước tính với PPE còn khoảng 8–15 lượt và dưới 1,2 triệu token (giảm trên 90%, **ước tính**).

## 2. Kiến trúc cũ và mới

| Bước | Trước (phiên Avery, đo được) | PPE V2.0 |
| --- | --- | --- |
| Tìm dự án | Đọc registry, canvas, script | `query --alias` từ index SQLite |
| Đọc nguồn | Đọc toàn bộ SOW và prompt dài vào context | Parser trích xuất 1 lần, lưu cache; agent chỉ đọc các mục chưa giải quyết |
| Đăng ký | Chạy script, rồi sửa tác dụng phụ bằng tay | Chạy chính các script có sẵn như một bước giao dịch; tác dụng phụ đã sửa tận gốc |
| Portfolio | 8 script tạm viết trong phiên | 10 adapter tái sử dụng được, sửa tối thiểu, idempotent |
| Tài liệu | Agent gõ tay ~179 KB | Khối quản lý được sinh từ facts, kèm link nguồn theo dòng |
| Cập nhật | Sửa nhiều file bằng tay | Một event, chỉ cập nhật các artifact bị ảnh hưởng |
| Kiểm tra | Script kiểm tra tạm | `validate --project` có exit code thật |
| An toàn | Backup rời rạc | Journal, khoá, kiểm tra revision, rollback không ghi đè sửa đổi sau đó |

## 3. Thành phần đã triển khai

| Thành phần | Trạng thái | File | Bằng chứng | Giới hạn |
| --- | --- | --- | --- | --- |
| Parser + profile | Xong | `ppe/sow_parser.py`, `ppe/config/parser_profiles.yaml` | Avery: FR 19, NFR 9, BR 20, TC 20, Q 24, D 12 đúng tuyệt đối; MER Shipping: BR 18, TC 20, Q 70 | Chỉ đọc bảng Markdown và heading có ID; văn xuôi, Word/PDF/Excel thì báo là "chưa giải quyết" |
| Facts + cache | Xong | `ppe/facts.py` | Test cache hit/miss/invalidation; trùng ID được ghi nhận | Cache giữ tối đa 200 mục |
| Manifest | Xong | `ppe/manifest.py` | Test lỗi mã dự án, domain, alias trùng | 3 template profile |
| Onboarding | Xong | `ppe/onboard.py`, `ppe/portfolio.py`, `ppe/render.py` | BM-01 4 s, PASS; chạy lại = NO_OP; không đổi chéo dự án (test_03) | Bộ đếm executive summary được cộng dồn chứ không tính lại |
| Event | Xong (16 loại) | `ppe/events.py` | Test idempotent, chặn event thiếu bằng chứng, sửa tay được bảo vệ, `source_updated`, `project_closed` dời thẻ | Đổi stage (ngoài đóng dự án) vẫn do kéo thẻ canvas |
| Index | Xong | `ppe/index.py` | 40 dự án, ~1.500 artifact, rebuild 0,7 s | Không phải nguồn sự thật |
| Context | Xong | `ppe/context.py` | Avery L1 ~490 token, L2 ~4.200 token (ước tính) | Kích thước tính theo ký tự/4 |
| Transaction + khoá | Xong | `ppe/txn.py`, `ppe/core.py` | Test rollback đúng hash, không ghi đè sửa đổi sau đó, khoá đang giữ, khoá treo, xung đột revision | Khoá không chặn được máy khác hay git pull; kiểm tra revision sẽ huỷ thay vì ghi đè |
| Validation | Xong | `ppe/validate.py` | Phát hiện đúng lỗi có sẵn của dự án khác | Chỉ kiểm cú pháp link; không kiểm tra hiển thị trong Obsidian |
| Telemetry | Xong | `ppe/telemetry.py` | Đo baseline từ transcript | Log Codex chưa đọc được |
| Benchmark | Xong | `ppe/bench.py` | 12/12 PASS | Token của agent mới là ước tính |
| Adopt | Xong | `ppe/adopt.py` | Avery thật: PASS, 136 record | - |
| Tích hợp agent | Xong | `.claude/skills/ppj-project-onboarding`, `ppj-project-update`, mục mới trong `AGENTS.md` | Skill ~400–500 token mỗi cái | Chưa chạy thử với Codex thật |

## 4. Ảnh hưởng tới vault

- **Tạo mới:** `scripts/ppe/` (18 module, config, tests), `scripts/ppj_engine.py` và 4 wrapper, 2 skill, `.rgignore`, 6 tài liệu trong `06_AI_Automation/PPE/`, cùng các file PPE của Avery (`.ppe/facts.json`, `state.json`, `checkpoint.yaml`, `Evidence/PPE_Source_Index.md`).
- **Sửa:** `.gitignore` (thêm `/.ppe/`); `AGENTS.md` (thêm một mục ở cuối); `upgrade_ppj_project_workspaces.py`, `register_ppj_project.py`, `new_ppj_project_task.py`, `sync_ppj_project_boards.py` (sửa lỗi ở mục 7).
- **Cố ý không đổi:** mọi tài liệu và registry của dự án khác; snapshot; các canvas portfolio của vault thật (chỉ thay đổi trong fixture); tài liệu người viết của Avery.
- **Migration:** không có.
- **Lưu ý:** tác vụ git sync 19:15 đã tự commit và đẩy phần lớn thay đổi lên `origin/main`. Không có file bí mật trong đó.

## 5. Kết quả kiểm thử

- `python -m unittest discover -s scripts/ppe/tests -t scripts`: **25 chạy, 25 PASS, 0 FAIL**, khoảng 38 s. Gồm unit, end-to-end (prepare, dry-run, apply, no-op, không đổi chéo dự án, event, sửa tay, nguồn đổi, context, đóng dự án) và an toàn (rollback, ghi đè, khoá, khoá treo, xung đột revision, nguồn sai).
- Benchmark: **12/12 PASS**.
- **Lỗi có sẵn từ trước** (`validate --all`, `/.ppe/logs/validate_all_baseline.json`): 38/39 dự án fail. Lý do: link hỏng do template cũ (38 dự án), thẻ nằm sai lane so với stage (5), thiếu workspace (2). Chỉ Avery PASS. Đây không phải lỗi do PPE gây ra; template đã được sửa cho các dự án tạo sau này.
- Test thất bại trong quá trình làm, đã sửa: rollback nhiều bước, ngày sync bị đóng dấu lại trong bảng registry thứ hai, link generator, trùng ID trong nguồn MER.
- **Chưa phủ:** onboarding thật bằng agent (đo token), Codex, hiển thị trong Obsidian, đồng bộ nhiều máy cùng lúc.

## 6. Hiệu năng và token

| Loại | Kết quả |
| --- | --- |
| Đo được (vận hành) | Onboarding 4,0 s lạnh / 1,4 s ấm; cập nhật 0,2–0,3 s; mọi thao tác engine 0 lượt gọi LLM |
| Đo được (token, baseline) | Phiên Avery: 104 lượt, output 172.061, cache-creation 361.076, cache-read 27.129.552, context đỉnh 392.420 |
| Ước tính (token với PPE) | Khoảng 8–15 lượt, context đỉnh khoảng 40–80k, tổng khoảng 0,4–1,2 triệu, giảm trên 90% |
| Chưa kiểm chứng | Mức giảm thực trên một phiên agent mới |

## 7. Bảo mật và quản trị

- Backup: trong mỗi giao dịch, giữ bản sao gốc trước khi ghi tại `/.ppe/transactions/<run>/backup/` (không commit).
- Transaction: journal ghi trạng thái, hash gốc và hash cuối; validation fail thì tự rollback (đã kiểm chứng trong quá trình làm).
- Rollback: đã kiểm chứng khôi phục đúng hash; sửa đổi sau đó được giữ nguyên và báo "skipped".
- Đồng thời: khoá registry, khoá treo được thu hồi, kiểm tra revision trước khi ghi.
- Toàn vẹn nguồn: SHA-256 nguồn lưu trong facts; validation báo "stale" khi nguồn đổi; tài liệu Excel thô vẫn để ngoài vault.

## 8. Hướng dẫn nhanh

```powershell
# Tạo dự án
python scripts/ppj_engine.py onboard --manifest project.yaml --prepare
python scripts/ppj_engine.py onboard --manifest project.yaml --dry-run
python scripts/ppj_engine.py onboard --manifest project.yaml --apply
# Cập nhật dự án / thêm blocker (event YAML, xem PPE_SPEC)
python scripts/ppj_engine.py update --event blocker.yaml --dry-run
python scripts/ppj_engine.py update --event blocker.yaml --apply
# Tra cứu
python scripts/ppj_engine.py query --alias "Avery"
# Context cho agent
python scripts/ppj_engine.py context --project PUR_AveryOrderAutomation_v1.0.0 --purpose status_update --level L1
# Kiểm tra
python scripts/ppj_engine.py validate --project PUR_AveryOrderAutomation_v1.0.0
```

## 9. Rủi ro và giới hạn còn lại

- Nguồn không phải bảng Markdown (văn xuôi, Word, PDF, Excel) chưa trích xuất được: agent phải đọc từng mục mà engine liệt kê là chưa giải quyết.
- Mới kiểm chứng trên: Avery (Purchasing), MER Shipping (Merchandising), Finance và Costing (chỉ phần FR). Dệt Phú Thọ chưa có nguồn dạng bảng để thử.
- Watcher trên Ubuntu và HAKU sẽ nhận code mới qua git pull. Watcher Windows không cần khởi động lại vì không import module PPE.
- 38 dự án cũ vẫn còn link hỏng có sẵn; cần một đợt dọn riêng nếu muốn.
- Bộ đếm executive summary vốn đã lệch so với snapshot từ trước.
- Bước thủ công còn lại: chọn Primary Domain và mã dự án, xác nhận owner và priority, kéo thẻ để đổi stage.

## 10. Trạng thái phát hành

```text
ENGINEERING_STATUS:            VERIFIED            (25/25 test, 12/12 benchmark trên fixture)
DATA_INTEGRITY_STATUS:         VERIFIED            (không đổi chéo dự án, rollback đúng hash, adopt Avery PASS)
BACKWARD_COMPATIBILITY_STATUS: PARTIALLY_VERIFIED  (script cũ vẫn chạy dry-run; chưa chạy upgrade_ppj_project_workspaces --apply toàn vault)
TOKEN_OPTIMIZATION_STATUS:     NOT_VERIFIED        (baseline đã đo; mức giảm mới là ước tính)
PRODUCTION_READINESS:          PARTIALLY_VERIFIED  (dùng được cho dự án mới, có dry-run và rollback; cần một lần onboarding thật để đo token)
```

Khuyến nghị: dùng PPE cho dự án mới tiếp theo trong một phiên mới, rồi đo bằng `telemetry` để chuyển TOKEN_OPTIMIZATION sang MEASURED.

Liên quan: [[PPE_ENGINE_OVERVIEW]] · [[PPE_BENCHMARK_REPORT]] · [[PPE_QUICK_START]] · [[PPE_SPEC]] · [[PPE_CHANGELOG]]
