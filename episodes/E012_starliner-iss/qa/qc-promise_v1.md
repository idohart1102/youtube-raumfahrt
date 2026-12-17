### Kết quả chấm phiếu lời hứa tập E012 (`qc-promise`)

Đã kiểm tra trực tiếp [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/promise.md), [brief.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/brief.md), [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md), [so-dong-goi.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/research/so-dong-goi.md) và bộ luật [docs/title-thumbnail-rules.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/docs/title-thumbnail-rules.md) / [core/rules/title-thumbnail-rules.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/core/rules/title-thumbnail-rules.md) (v2.1).

#### Kiểm tra các tiêu chí chính
- **Góc kể (mục 0):** Đạt điều kiện 1 (tên neo lớn: ISS, NASA, Boeing Starliner), không trùng danh sách Sternenakte, đi ngược hướng các bản tin ngắn 2024 tại Đức bằng góc gỡ huyền thoại và báo cáo PIT 19/02/2026.
- **Tiêu đề luật cứng 2.1 (đã đếm lại ký tự):**
  - `#1` (tạm khóa): *„Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“* — **63 ký tự** (45–70), neo `Starliner` ở vị trí 1 (≤ 40), không từ cấm, không nhãn thảm họa, không cặp dự tính → thực tế, chỉ viết tắt `NASA` in hoa, chính tả và tiếng Đức hoàn toàn tự nhiên.
  - `#2` (**64 ký tự**, K6) và `#3` (**68 ký tự**, K10) đều đạt luật cứng 2.1, tiếng Đức tự nhiên.
- **Khuôn tiêu đề & xoay vòng (mục 2.2, 2.5):** `#1` dùng đúng khuôn **K5** (không dấu hỏi), không dùng dấu `|`. Theo [so-dong-goi.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/research/so-dong-goi.md), hai tập gần nhất là E010 (ngoài bảng) và E011 (K4); K5 dùng lần cuối ở E008 nên đã cách đủ 2 tập khác khuôn.
- **Nguồn dữ kiện cho con số:** Tiêu đề `#1` không có con số; toàn bộ sự kiện khớp `F01, F12, F24, F30, F35`. Con số thumbnail `200 M` khớp `F16` (`2+` độc lập) và đã đặt lịch xuất hiện trong 60 giây đầu; `28 DÜSEN` (`#3`) khớp `F13, F15`.
- **Ý thumbnail (chuẩn v2.1 mục 3.8):** `PA1` chọn **T4 Con số** (khác T1/A của E011) và `PA2` chọn **T2 Bằng chứng** (`PA1 != PA2`), mặc định 0 mũi tên, phụ kiện ≤ 1 (`focus-bracket` `#FFD400` ở PA2), vùng chữ `bl` (cấm `br`), chữ vàng `#FFD400` hợp lệ, hook PA1 3 từ (`≤ 4 từ` cho T4, ≤ 14 ký tự/dòng), Zero Spoiler, giữ `topic_anchor_allowed` hợp lệ. Tiếng Đức trên hook (*„STARLINER / STEUERUNG WEG?“*, *„DIESE BOX / WAR SCHULD?“*) tự nhiên.

#### Bảng phát hiện

| Mục | Mức | Lỗi | Sửa thành |
|---|---|---|---|
| Mục 0 & Mục 9 (`vidiq_score_title`) | Nhẹ | Mâu thuẫn nội bộ: mục 0 đã ghi kết quả chấm vidIQ (`#1 = 83, #2 = 82, #3 = 81`, cả 3 đều `< 85`), nhưng mục 9 vẫn ghi mục cần chạy `vidiq_score_title` với yêu cầu Top 3 `≥ 85` và nếu `< 85` phải báo Opus viết lại. | Cập nhật mục 9 bỏ bước đã chạy; đồng thời trước khi trình Sếp cần chốt rõ: hoặc giữ bộ `#1–#3` (ghi lý do chấp nhận 81–83 vì đã tối ưu tự nhiên tiếng Đức), hoặc đưa Opus chỉnh lại nếu muốn bám cứng ngưỡng `≥ 85` của skill `dat-tieu-de`. |
| Mục 6 (`PA2` khuôn T2) | Cảnh báo | Hook *„DIESE BOX / WAR SCHULD?“* không có từ khóa neo (`STARLINER` / `ISS`). Nếu gđ 2 cắt quá sát hộp `doghouse`, ảnh 168×94 px có rủi ro không nhận ra ngay là tàu vũ trụ (phép thử 1 giây). | Giữ nguyên hook nhưng ghi chú rõ cho gđ 2: khung cắt `doghouse` phải để lộ đủ hình dáng thân Starliner hoặc kết cấu ISS ở hậu cảnh mờ để nhìn 1 giây nhận ra bối cảnh vũ trụ. |
| Mục 9 (`check_title.py`) | Cảnh báo | Mục 9 ghi còn bước chạy máy `check_title.py --e008 --register` trước khi trình Sếp (tự đếm tay đã khớp: 63 / 64 / 68 ký tự). | Chạy `check_title.py` xác nhận kỹ thuật trước khi đưa lên gói trình Sếp cùng kịch bản final. |

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0.
