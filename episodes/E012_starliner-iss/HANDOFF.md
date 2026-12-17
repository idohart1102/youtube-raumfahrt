# HANDOFF · E012 (`Boeing Starliner & die ISS`)

## Trạng thái hiện tại — DỪNG CỨNG TRƯỚC BƯỚC TẠO GIỌNG (TTS) CHỜ SẾP DUYỆT KỊCH BẢN (v1.6.0)
- **Nhánh:** `idohart1102/e012-starliner-iss` (đồng bộ `origin/main` `677d7b2`, space-studio-core v1.6.0; `core/config.yaml` giữ nguyên không sửa).
- **Kịch bản cũ sao lưu:** `episodes/E012_starliner-iss/script.de.v3-backup.md`.
- **Kịch bản FINAL mới (v5, chuẩn v1.6.0):** `episodes/E012_starliner-iss/script.de.md` (2.621 chữ Đức · ~21,7 phút · 11 chương gồm Mở đầu + Ch1–Ch10 · 10 O-Ton).
- **Bản dịch tiếng Việt (Gemini 4 Neon Low):**
  - `episodes/E012_starliner-iss/script.vi.md` (trọn bộ 81/81 mục cho Sếp đọc duyệt).
  - `episodes/E012_starliner-iss/goi-dang/ban-dich-vi.md` (song ngữ DE–VI đầy đủ 81/81 mục).
- **Kiểm máy (`script_check.py` + `storytelling_v15.py`):** **ĐẠT** — `0 lỗi chặn`, `0 cảnh báo Storytelling v1.5` (1 cảnh báo máy cũ `A.9-Sie` đã được Neon High xác nhận bỏ vì là đại từ ngôi 3 số nhiều `Sie` sau dấu hai chấm).
  - **Mốc ngày lịch đọc thành lời (L0):** **4** (`6. Juni 2024`, `24. August 2024`, `18. März 2025`, `19. Februar 2026`; ≤ 5, không cần ngoại lệ L0). Câu mở bằng ngày lịch: **0**.
  - **CTA 3 nhịp v6.0:** ĐẠT đủ 3 nhịp (Nhịp 1 ~56s sub 1 lần duy nhất; Nhịp 2 ~82% câu hỏi suy ngẫm không nhắc comment; Nhịp 3 10–15s cuối chữ ký `Raumzeugen` + Like & Comment, không cầu nối End Screen, không chào tạm biệt).
  - **Khai báo AI trong lời đọc:** 0.
- **Chấm cổng `qc-script` (Gemini 4 Neon High, rubric v1.5.0/v1.6.0):**
  - Vòng 1 (`qa/qc-script_v1.md`): ĐẠT 86/100 (0 lỗi nặng) → Opus 5.5 Medium chạy 1 lượt `sua-kich-ban` sửa gộp đủ 12 điểm nhẹ.
  - Vòng 2 (`qa/qc-script_v2.md`): **ĐẠT 92/100 (0 lỗi nặng)** — Hook 14/15 · Giữ chân 13/15 · Cốt truyện 14/15 · Dữ kiện/Lời hứa/L0-L2 23/25 · Native & Anti-AI 18/20 (**Native 10/12 + Anti-AI 8/8**) · Điều mới 10/10.
- **Số phiên Opus 5.5 Medium đã dùng (đợt viết lại v1.6.0):** 2 phiên (`viet-kich-ban` 1 lượt + `sua-kich-ban` 1 lượt, đều ≤ 35 lượt).

## Việc tiếp theo (CHỈ chạy sau khi Sếp duyệt kịch bản & chốt Tiêu đề + Hook)
1. Bổ sung mục phát âm vào `core/lexicon.yaml` (theo mục 6 của `qa/qc-script_v2.md`).
2. Chạy bước tải tư liệu (`tu-lieu`), đối chiếu từng chữ 6 đoạn O-Ton có dấu ⚠ (`o02, o05, o06, o08, o09, o10`), chạy `coverage.py`.
3. Chạy bước giọng (`giong` / TTS Konrad) và dựng tập (`dung-tap`).
