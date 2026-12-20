# Báo cáo kiểm nháp chương `ch02` — *Der Festpreis* (E012, lượt 2 — chấm lại có phạm vi)

- **Media kiểm tra:** `video.mp4` (1280×720, H.264, 30 fps, 111,97 s) và `audio.mp3` (MP3, 48 kHz, stereo, 111,96 s). Đã mở xem toàn bộ hình (lưu ý: công cụ hiển thị khung hình lấy mẫu theo từng giây ~1 fps từ `00:00` đến `01:51`, nên các lỗi giật/nháy siêu ngắn < 1 s giữa hai giây không quan sát trực tiếp được) và nghe toàn bộ tiếng. Không có lỗi mất tiếng hay hỏng file.
- **Lưu ý khác:** Chương `ch02` không có tiếng gốc (`O-Ton`), không có chú thích hình khó hiểu, không có cảnh sa bàn/SVG. Logo **R** hiện liên tục ở góc phải trên trên mọi khung kiểm tra. Tên chương `Der Festpreis` (00:00–00:02) đúng luật (chỉ tên, không `KAPITEL`/số chương).

---

## 1. Đối chiếu bảng lỗi lượt 1 (10 lỗi)

1. `00:00–00:06` (`s106` → `s146`, Nặng — sai thời đại/sự kiện): **Đã hết.** Đã đổi sang ảnh bà Kathy Lueders phát biểu tại buổi công bố Commercial Crew năm 2014. *(Phát sinh lỗi nhẹ phông chữ tiếng Anh lớn, ghi ở bảng dưới.)*
2. `00:07–00:09` (`s040_p2` → `s147`, Nặng — sai thời đại OFT-2 2022): **Đã hết.** Đã đổi sang ảnh toàn cảnh bàn họp báo NASA công bố Commercial Crew năm 2014 (có đại diện Boeing và NASA).
3. `00:10–00:12` (`s107` → `s148`, Nặng — sai thời đại ISS 2024/2025): **Đã hết lỗi sai thời đại.** Đã đổi sang ảnh phi hành gia Mike Fincke tại họp báo 2014. *(Tuy nhiên phát sinh **lỗi nặng v5.9** và lỗi nhẹ phông chữ tiếng Anh/khớp chủ thể, ghi ở bảng dưới.)*
4. `00:13–00:23` (`s053`, Nhẹ — nhịp chùng & minh họa yếu): **Còn lỗi.** Giữ nguyên cảnh rộng bệ phóng Falcon 9 kéo dài ~10,9 s gần tĩnh.
5. `00:36–00:41` (`s005_ch02` → `s149`, Nặng — sai thời đại/sự kiện): **Đã hết.** Đã đổi sang ảnh khoang tàu Starliner OFT-1 sau hạ cánh trên giàn kiểm tra trong nhà xưởng, khớp bối cảnh rà soát hậu OFT-1.
6. `01:06–01:11` (`s010_ch02`, Nặng — hình ngược trạng thái & thẻ sai ngày): **Đã hết.** Đã đổi sang cảnh Starliner OFT-2 bay tiếp cận ISS trên quỹ đạo; thẻ sửa đúng thành `"20. Mai 2022 · Testflug OFT-2"`.
7. `01:06–01:10` (`s010_ch02`, Nặng v5.9 — thẻ đè chủ thể): **Đã hết.** Thẻ `"20. Mai 2022 · Testflug OFT-2"` nằm gọn góc dưới trái trên nền mây xám tối trống, cách xa khoang tàu.
8. `01:24–01:27` (`s013_ch02` → `s013_ch02` & `s013_ch02_s1`, Nặng — sai thời đại/sự kiện): **Còn lỗi.** Vẫn dùng cảnh hai phi hành gia huấn luyện trong phòng mô phỏng (tách thành 2 shot: góc trung và góc cận Suni Williams) cho câu công bố hoãn vô thời hạn tháng 6/2023.
9. `01:27–01:28` (Nhẹ — âm thanh trước cú lật `[RẼ]`): **Còn lỗi.** Nhạc nền vẫn chạy liền mạch trong khoảng nghỉ ~0,8 s trước câu *„Bei SpaceX…“*, không ngắt hoặc hạ rõ.
10. `01:33–01:51` (Nhẹ — lặp mô-típ hình cuối chương): **Còn lỗi.** Ba cảnh liên tiếp vẫn quay ngoại cảnh tên lửa/tháp phóng/tòa nhà ULA VIF (lặp mô-típ 00:50–00:53).

---

## 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:06 (`s146`) | nhẹ | *(Mới, cảnh đã đổi)* Chữ tiếng Anh trên phông nền họp báo phía sau (*„COMMERCIAL CREW TRAN…“*) chiếm > 15% diện tích khung hình (`review-brief.md` mục 10a). | Phóng nhẹ/dời `anchor` để cắt bớt mảng chữ phông hoặc thay bằng ảnh họp báo Commercial Crew 2014 có nền ít chữ hơn. |
| 00:10–00:12 (`s148`) | **nặng** | *(Mới, cảnh đã đổi — xác nhận cảnh báo ảnh ghép v5.3)* **LỖI NẶNG v5.9:** Mốc chữ `2024` (và đoạn cuối đường kẻ thanh dòng thời gian chương) ở góc dưới phải nằm **đè trực tiếp lên tay áo xanh** đang giơ lên của phi hành gia Mike Fincke. | Đổi sang ảnh/tư liệu công bố hợp đồng SpaceX năm 2014 có vùng trống/nền tối ở chân khung cho hai mốc `2014` và `2024` (không đè người/chủ thể), hoặc phóng/cắt lại khung (`anchor`) sao cho tay áo không chạm vùng đáy. |
| 00:10–00:12 (`s148`) | nhẹ | *(Mới, cảnh đã đổi)* Chữ tiếng Anh trên phông nền phía sau (*„LAUNCH AM… COMM… CREW TRAN…“*) chiếm > 20% khung hình; đồng thời câu lời đang nhắc riêng *„der jüngere Konkurrent SpaceX 2,6 Milliarden“* nhưng hình chiếu phi hành gia NASA (Mike Fincke) thay vì đại diện/tàu SpaceX. | Gộp sửa với lỗi trên: thay bằng ảnh công bố hợp đồng SpaceX năm 2014 (hoặc Dragon 2 ra mắt năm 2014) ít chữ phông tiếng Anh và có khoảng trống chân khung. |
| 00:13–00:23 (`s053`) | nhẹ | *(Còn từ lượt 1)* Nhịp hơi chùng & minh họa yếu: cảnh rộng bệ phóng Falcon 9 (SLC-40) hơi mờ, gần như tĩnh kéo dài ~10,9 s (sát ngưỡng 12 s) trong khi lời giải thích *cả hai* hợp đồng có giá cố định; chỉ hiện một bệ phóng SpaceX. | Cắt bớt thời lượng hoặc chèn thêm 1 cảnh chuyển (tài liệu hợp đồng / ảnh Boeing–SpaceX đối chiếu) để ngắt nhịp và khớp nội dung *"cả hai hợp đồng"*. |
| 01:24–01:27 (`s013_ch02`, `s013_ch02_s1`) | **nặng** | *(Còn từ lượt 1)* **Sai thời đại/sự kiện & hình không khớp lời:** Lời khẳng định sự kiện cụ thể *„Der erste Crewflug wird auf unbestimmte Zeit verschoben“* (tháng 6/2023, câu chốt ngay trước cú lật `[RẼ]`), nhưng hình vẫn là hai shot huấn luyện CFT trong phòng mô phỏng (Suni Williams và Butch Wilmore; riêng `s013_ch02` mép trái còn cắt nửa mặt một người thứ ba). Không khớp sự kiện công bố hoãn và lệch sắc thái. | Thay cả hai cảnh bằng tư liệu họp báo NASA/Boeing ngày 1/6/2023 (ví dụ góc khác của Steve Stich/Mark Nappi) hoặc trang thông cáo chính thức thông báo hoãn CFT tháng 6/2023; chỉnh năm sự kiện trong metadata thành 2023. |
| 01:27–01:28 | nhẹ | *(Còn từ lượt 1)* **Âm thanh trước cú lật `[RẼ]`:** Nhạc nền chạy liền mạch qua khoảng nghỉ trước câu *„Bei SpaceX fliegen da schon seit 2020…“*, không ngắt hoặc hạ rõ để tạo điểm nhấn cú lật. | Hạ nhạc nền 6–10 dB hoặc ngắt hẳn 0,5–1,0 s trước câu *„Bei SpaceX…“* rồi cho vào lại nhịp mới. |
| 01:33–01:51 | nhẹ | *(Còn từ lượt 1)* **Lặp mô-típ hình cuối chương:** Ba cảnh liên tiếp (~18 s) đều quay ngoại cảnh tên lửa/tháp phóng/tòa nhà ULA VIF (01:33–01:39, 01:40–01:44, 01:45–01:51); riêng tòa nhà ULA VIF lặp lại mô-típ của 00:50–00:53. | Đổi 1–2 cảnh (đặc biệt đoạn 01:33–01:39 nói về khoản lỗ hơn 2 tỉ USD) sang tư liệu họp báo/báo cáo tài chính hoặc góc quay bên trong xưởng để tránh đơn điệu. |

---

## 3. Nhận xét giọng đọc & thẻ thông tin

- **Giọng đọc:** Rõ ràng, tự nhiên, tốc độ đều; mọi tên riêng (*NASA, ISS, Boeing, SpaceX, Suni Williams, Calypso, Jacques-Yves Cousteau, Starliner*), con số (*4,2 Milliarden, 2,6 Milliarden, elf Stunden, 80, 13, zwei Milliarden*) và năm (*2019, 2021, 2020, 2025, 2024*) đều đọc đúng theo `lexicon_ok.md` và chuẩn tiếng Đức. Không lặp chữ, không nuốt chữ, nhạc nền không lấn giọng.
- **Thẻ thông tin:**
  - `00:24.7` (`s003_ch02`): `"20. Dezember 2019 · Testflug OFT-1"` — đúng sự kiện, rõ ràng, không đè chủ thể.
  - `01:06.2` (`s010_ch02`): `"20. Mai 2022 · Testflug OFT-2"` — đúng sự kiện (ngày cập ISS), đã rời khỏi chủ thể, đạt.

---

## 4. Bảng chấm điểm (thang 100 — `docs/qc-checklist.md`)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 19 | Sửa tốt đầu chương, `s149`, `s010_ch02`; còn lỗi nặng `s013_ch02`/`s013_ch02_s1` và nhẹ ở `s053`, `s148`. |
| Âm thanh | 20 | 18 | Giọng rõ, nhạc êm, không lấn; trừ nhẹ do không ngắt/hạ nhạc trước `[RẼ]` (01:27–01:28). |
| Chữ trên hình | 15 | 9 | Tên chương và 2 thẻ mốc đạt; trừ nặng do v5.9 mốc `2024` đè tay áo ở `s148` và nhẹ do phông chữ tiếng Anh (`s146`, `s148`). |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 12 | Không khung đen/nhiễu/viền 4:3; trừ nhẹ do nhịp chùng `s053` và lặp mô-típ 01:33–01:51. |
| Đúng thời đại, đúng vật | 15 | 10 | Khắc phục tốt các lỗi lệch năm 2014/2020/2022; còn lỗi nặng `s013_ch02`/`s013_ch02_s1` (huấn luyện CFT thay cho sự kiện hoãn 6/2023). |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, tự nhiên, khớp `lexicon_ok.md`. |
| **Tổng** | **100** | **78** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 2
