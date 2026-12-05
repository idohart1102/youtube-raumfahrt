---
name: quet-song
description: Bước 1 của Raumzeugen - quét sóng đề tài, kéo số vidIQ, lọc và xếp hạng 3-5 đề có giải thích sóng để Sếp duyệt chủ đề qua MrBeast (MrBeast chốt kênh đích). Dùng khi cần đề mới, khi kho sắp hết đề đang chờ làm, hoặc khi MrBeast hỏi nên làm đề gì. Không tự chốt đề.
---

# Quét sóng và xếp hạng đề
Luật: `docs/topic-compass.md` (đọc trước, toàn bộ). Mỗi lượt ghi vào `research/sóng-<YYYY-MM-DD>.md`.

1. **Quét (Gemini 4 Neon Med)**: `gemini_run.py --role topic-scout --note "<khung thời gian, vùng đề ưu tiên, số đề cần>"`.
   - Ra 6-8 đề thô, mỗi đề kèm sóng đang bám, có link và ngày.
   - Máy tự đưa `docs/kho.md` vào lời nhắc để loại đề và góc kể đã có trong kho.
2. **Kéo số vidIQ (Sonnet)**: giao một agent Sonnet chạy các lệnh ở la bàn Bước 1 cho từng đề thô:
   - `vidiq_outliers` (de, theo khung thời gian), `vidiq_keyword_research`, `vidiq_youtube_search` vùng DE.
   - Ghi số vào file sóng. Khoảng 3-4 lệnh mỗi đề.
   - **Hết credit**: báo MrBeast nạp thêm (2026-12-05). Không tự bỏ qua, không thay bằng nguồn khác khi MrBeast chưa trả lời.
3. **Lọc và xếp hạng (Opus)**:
   - Lọc theo la bàn Bước 3-4: lời hứa của kênh, kho tư liệu đủ khoảng 80% video, trùng kho, đề Sternenakte đã làm, góc mới.
   - Viết 3-5 đề theo mẫu ở la bàn Bước 5. Mỗi đề gồm:
     - Điểm, sóng đang bám và tuổi sóng, số vidIQ.
     - Góc kể, nhóm độ dài, kho tư liệu dự kiến, rủi ro.
     - **Kênh đích đề xuất** (bộ áo, `docs/bo-ao.md`).
   - Ghi nghĩa tiếng Việt cho mọi chữ tiếng Đức.
4. **Gửi MrBeast**: danh sách xếp hạng, ngắn gọn. MrBeast trình **Sếp duyệt chủ đề** và tự chốt kênh đích, rồi mở tập bằng `new_episode.py --slug <slug> --topic "<đề>" --length-group <nhóm> --skin <bộ áo>` và chuyển sang `san-xuat-tap`.
