Báo cáo kiểm nháp chương **ch05 – „Auf der Streichliste“** (tập E008) sau khi xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261211-000958/video.mp4) (02:39, 720p, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261211-000958/audio.mp3).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:12–00:13 | nhẹ | Nhãn sa bàn `ROMAN · 2021 / nicht im Vorschlag` hiện khá ngắn (~2 s), hơi vội khi đọc cùng lúc đổi hình. | Kéo dài thời gian hiện nhãn thêm ~0,8–1 s (bắt đầu sớm hơn ở ~00:11) để người xem kịp đọc trước khi chuyển sang khung 4 góc ở 00:14. |
| 00:30–00:37 | nhẹ | Dùng cảnh Julie McEnery nói không tiếng (00:30–00:33), chèn 3 s phòng sạch (00:34–00:36) rồi cắt lại đúng góc máy đó cho tiếng gốc `o02` (00:37–00:48; cử chỉ tay ở 00:30 rất giống 00:37), tạo cảm giác lặp góc máy nhẹ. | Có thể thay 00:30–00:33 bằng tư liệu kỹ sư/thân kính phòng sạch khác, hoặc nối thẳng cảnh giới thiệu sang `o02` mà không chèn nhảy góc rồi quay lại. |
| 01:05–01:06 | nhẹ | Trước cú rẽ `[RẼ]` („Dann, im April 2025, taucht ein Dokument auf“), nhạc nền dịu và đổi tông trầm nhưng chưa ngắt hẳn một nhịp ngắn trước khi lật ý. | Hạ/tắt nhạc 0,8–1 s ở ~01:05,5 rồi mới vào nền trầm ở 01:06 để cú rẽ gãy gọn hơn. |
| 01:14–01:15 | nhẹ | Khi máy đẩy vào sa bàn tài liệu, hộp chữ `BUDGETENTWURF 2026 / durchgesickert · April 2025` trôi khá sát vùng logo R góc phải trên (chưa đè logo nhưng khoảng thoáng an toàn hẹp). | Dịch hộp nhãn sang trái/xuống thêm ~40–60 px hoặc giảm biên độ zoom ở cảnh này để giữ khoảng cách rõ với logo R. |
| 01:59–02:16 | nhẹ | Sa bàn so sánh: (a) hộp chữ `ROCHESTER, NEW YORK / Reinraum` (02:12–02:16) bám sát đáy khung 4 góc và khá gần viền bạc đáy gương (chữ chưa đè vật nhưng mép hộp chạm gạch ngang dưới của khung 4 góc); (b) phần đáy thân tàu Roman bên trái xuống khá gần thanh dòng thời gian (dưới mức thoáng 180 px, chưa chạm thanh). | Đẩy hai chủ thể lên cao hơn ~40–50 px (hoặc thu nhỏ nhẹ ~5–8%) và kéo hộp `ROCHESTER, NEW YORK / Reinraum` tách rõ khỏi viền dưới khung 4 góc / dùng chú thích neo 45° ra vùng trống. |
| 02:19–02:24 | nhẹ | Sa bàn `2012 / NRO → NASA` đặt khối gương tách nền lơ lửng giữa nền phòng sạch sáng không có bóng đổ hay giá đỡ, độ tương phản hơi tách khỏi nền (đồng bộ sa bàn). | Thêm bóng đổ mềm/lớp hòa màu nhẹ (`unify`) hoặc chuyển nền tối dạng lưới kỹ thuật để hợp với kiểu khối gương lơ lửng. |

### 2. Kiểm tra nhanh các mục bắt buộc
- **Chú thích hình khó hiểu**: không có (đúng, các cảnh tư liệu đều tự rõ).
- **Thẻ thông tin `ch05_s33` (02:33.5, 4,6 s)**: `Ende August 2026 · Kennedy Space Center` — khớp kịch bản và dữ kiện, mang thông tin mới („Kennedy Space Center“ bổ sung cho lời „in Florida auf der Startrampe“), kiểu Mono một dòng góc dưới trái gọn rõ trên cỡ điện thoại, không đè tên lửa, không đè thanh dòng thời gian, không va logo.
- **Thanh dòng thời gian chương**: `2021 → Aug. 2026` chạy mảnh, gọn sát mép dưới từ 00:04 đến hết chương, không giống slide, không va phụ đề hay thẻ.
- **Tiếng gốc `o02` (00:37–00:48)**: nhạc tắt sạch hoàn toàn; tiếng gốc Julie McEnery rõ; phụ đề khớp `oton.yaml`, tối đa 2 dòng, không ngoặc kép; dòng `Julie McEnery · 2026` chỉ hiện ở khối đầu (00:37–00:39) và đọc rõ.
- **Chữ cấm & logo**: tên chương chỉ ghi „Auf der Streichliste“ (không „KAPITEL“/số); không có nhãn AI, „Symbolbild“, credit/nguồn hay vòng nét đứt; logo R có mặt liên tục từ 00:00 đến 02:39.
- **Giọng đọc**: tự nhiên, rõ, đúng toàn bộ tên riêng đã duyệt trong `lexicon_ok.md` (*Roman* „Rohmen“, *Julie McEnery* „Dschuli McEnery“, *Scientific American*, *Rochester*, *NRO* „En-Er-O“), số và năm (*2021, 2025, 2026, 2027, 3,5 Milliarden Dollar*) chuẩn, không lặp hay nuốt chữ.

### 3. Bảng điểm (thang 100 – `docs/qc-checklist.md`)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 24 | 25 | Rất khớp mạch kể; trừ nhẹ ở nhịp cắt lặp góc Julie McEnery (00:30–00:37). |
| Âm thanh: nhạc, SFX, tiếng gốc | 19 | 20 | Nhạc dưới giọng, tắt sạch ở `o02`, phụ đề chuẩn; trừ nhẹ vì chưa ngắt hẳn 1 nhịp ở `[RẼ]` 01:05. |
| Chữ trên hình | 13 | 15 | Đúng luật v5.9, thẻ mốc và thanh chương tốt; trừ nhẹ cho nhãn 00:12 hơi nhanh, hộp 01:14 sát logo R và hộp 02:12 sát khung 4 góc. |
| Chuyển động, điểm cắt, không rác tư liệu | 14 | 15 | Mượt, sạch rác, logo R đủ khung; trừ nhẹ ở độ đồng bộ bóng/khoảng đáy sa bàn 01:59–02:24. |
| Đúng thời đại, đúng vật | 15 | 15 | Toàn bộ tư liệu đúng tàu Roman Space Telescope giai đoạn 2021–2026 và Falcon Heavy tại LC-39A. |
| Giọng đọc đúng | 10 | 10 | Phát âm chính xác, tự nhiên, nhất quán theo `lexicon_ok.md`. |
| **Tổng** | **95** | **100** | **0 lỗi nặng, 6 lỗi nhẹ.** |

KẾT LUẬN: ĐẠT; ĐIỂM: 95; LỖI NẶNG: 0
