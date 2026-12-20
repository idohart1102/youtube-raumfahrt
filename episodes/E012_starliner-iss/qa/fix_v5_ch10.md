# fix v5 — ch10 „Nach heutigem Stand“ (sua-noi-dung, Opus 5.5)

Phiếu: `qa/qc-chapter_ch10_v4.md` (77/100, 1 lỗi nặng). Lời, giọng, mốc `at`, audio_plan và oton giữ nguyên. Không đụng chương nào khác.

## Cảnh đã đổi

| Cảnh | Mốc tuyệt đối | Cũ → mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s247 | 1217,57–1223,13 („Wilmore verlässt die NASA … nach 25 Jahren“) | I184 (buổi tiếp khách, không nhận ra Wilmore) → **P01**: chân dung Wilmore rõ mặt trên ISS (6/2024), máy đẩy vào chậm, neo vào mặt (0,52/0,45). Năm 2025 → 2024 | P01 `media/raw/I12-Butch-Wilmore-ISS-portrait.jpg`, NASA PD (iss071e235668), đã khai trong footage.yaml, tập chưa dùng | **NẶNG** ~1:23,5–1:30 |
| s213 → máy đổi id thành **s308** | 1237,8–1242,57 („Die Protokolle … stehen heute im Bericht der NASA“) | I42 (Canadarm2 chung chung) → **D03**: trang báo cáo PIT 19/02/2026, kind `doc`, focus phóng 2,4 vào mục „Insufficient Flight Data“ (telemetry) từ 0,3 s. Không có chữ nguồn trên hình | D03, NASA (PDF báo cáo), đã khai trong footage.yaml, tập chưa dùng | nhẹ ~1:44–1:50 |

## Chưa sửa, kèm lý do

- **Lỗi gốc s291** (đoạn F15 1900,0 + 22 s vắt qua điểm cắt của phim gốc) **và vùng màn hình kết** (capsule trôi, đuôi mô phỏng rendezvous lọt vào 2:22–2:28): **chưa sửa được**.
  - Em đã thử tách s291 thành 4 cảnh nằm trọn từng shot của danh mục (F15 1894,0 / 1900,8 / 1907,6 / 1914,4; khung 1916,0 vẫn là capsule, mô phỏng chỉ bắt đầu hiện mờ). Lỗi vắt điểm cắt hết, nhưng dHash báo 3 cặp „gần trùng 100%“ vì khung gần đen giống nhau (s291↔s291c, s291b↔s291d, s029_ch07↔s291d), nên em bỏ bản tách.
  - Bộ dựng chưa có kiểu cảnh „nền tối thuần“ cho vùng màn hình kết. Clip không có trường freeze/until. Still/illus cần ảnh đã khai, mà illus phải có lớp chủ thể.
  - Hướng đề xuất: (a) cho máy một kiểu cảnh nền tối, ví dụ still từ `e012_bg_studio_dark` hoặc một cờ `endscreen_blank` trong core; việc này thuộc core, phiên này không được sửa. Hoặc (b) cắt s291 ở F15 1894,0 dài ≤ 6,8 s rồi nối một nguồn tối khác nguồn, có GPT xác nhận `reuse_ok`.
- Thẻ logo Boeing (s059, F01 848,0) và thẻ logo NASA (s230a, F01 840,5): nhẹ, chưa sửa vì hết lượt. Đề xuất thay bằng shot doghouse/RCS hoặc Starliner trên bệ có trong danh mục.
- s288 Pad Abort 2019 dưới câu cải tiến: nhẹ, giữ nguyên. Đã có `stand_in` và lời không khẳng định đây là bản mới.
- Khung tối ~0:30–0:36 (s297 I92), khung đỡ trống ở s210 (I81), bug „NASA LIVE“ ở s290 (F01 290,0): nhẹ, chưa sửa vì hết lượt.
- Whisper „Lager-/Lampholzhausen“: thuộc giọng, ngoài phạm vi sửa hình.

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch10.json --apply` cho kết quả: LỖI GỐC 1 (s291, có sẵn), **LỖI MỚI 0**, **CH02: KHÔNG ĐỔI**, 20 cảnh báo. Script ghi „chỉ còn lỗi gốc có sẵn, không thêm lỗi mới → cho áp“.

**ĐÃ --apply** vào edl.json (bản cũ ở `qa/edl_v4_backups/`).
