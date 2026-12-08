### Báo cáo kiểm nháp chương `ch07` ("Drei Jahre später") – Tập `E006`

**Tư liệu đã kiểm tra trực tiếp:** [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch07_20261208-234230/video.mp4) (1280×720, 30 fps, 87,37 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch07_20261208-234230/audio.mp3) (48 kHz, stereo, 87,37 s), đối chiếu với [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/razorbill/episodes/E006_gemini6-7/facts.md), kịch bản và `qa/lexicon_ok.md`. Không có đoạn nào không xem/nghe được.

---

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:04–00:19 | nhẹ | Chữ trắng của thanh dòng thời gian chương (`1968 · Apollo 7 & 8` và `1969 · Apollo 10`) nằm trực tiếp trên nền bộ đồ phi hành gia màu trắng sáng (ảnh Apollo 8 ở 00:04–00:11 và Apollo 7 ở 00:12–00:19), độ tương phản thấp, hơi khó đọc trên màn hình điện thoại. | Thêm dải mờ tối nhẹ (bottom gradient scrim) dọc mép dưới dưới thanh dòng thời gian để chữ luôn nổi rõ trên nền sáng. |
| 00:24–00:28 | nhẹ | Cảnh đội bệ phóng mặc áo khoác ghi chữ "McDONNELL" đưa phi hành gia vào khoang Gemini (khớp phần "Gemini" ở 00:21–00:24) kéo dài sang câu về Apollo 7 năm 1968 ("dass auf der Rampe wieder ein bestimmter Mann die Luke schließt"), khi Wendt đã sang làm cho North American. Không khẳng định sai sự kiện nên chỉ là lệch nhẹ thời đại/nhà thầu. | Nếu có sẵn tư liệu bệ phóng Apollo 7 / Wendt năm 1968 thì cắt sang ở 00:24; không có thì có thể giữ nhưng cắt sớm sang ảnh Wendt khoảng 0,5–1 s. |
| 00:29–00:31 | nhẹ | Cảnh cận mặt đen trắng của Guenter Wendt bị cắt phóng quá sát, hình rất nhòe và vỡ hạt so với các ảnh trước/sau (tuy vẫn nhận ra người và dưới giới hạn 4 s). | Đổi sang ảnh chân dung hoặc khung hình Guenter Wendt nét hơn nếu kho tư liệu của tập có sẵn. |
| 00:33–00:36 | nhẹ | Thẻ thông tin `Apollo 10 · zweiter bemannter Flug zum Mond` (đúng `facts.md` F64, có thông tin mới, đúng kiểu tài liệu) bị mất độ tương phản ở nửa sau (`bemannter Flug zum Mond`) vì chữ trắng đè thẳng lên vai áo phi hành gia màu trắng sáng của Tom Stafford, rất khó đọc ở cỡ điện thoại. (Lưu ý thêm: thẻ thuộc loại `[craft]` nhưng đặt trên chân dung Stafford, không gây hiểu nhầm nhưng kém tối ưu bằng ảnh tàu Apollo 10.) | Thêm lớp nền tối mờ nhẹ hoặc viền đổ bóng đậm hơn dưới dòng thẻ thông tin góc dưới trái (hoặc dùng ảnh nền tối hơn của tàu/chân dung Stafford). |
| 00:39–00:50 | nhẹ | Cảnh tĩnh ảnh bệ phóng 19 (Titan II bốc khói) kéo dài sát ngưỡng 12 giây qua 4 câu ngắn dồn nhịp ("Ein Sonntagmorgen… Eine Uhr… Eine Rakete…"), hơi tĩnh về cuối đoạn. | Có thể giữ nếu ưu tiên không khí lắng đọng, hoặc chèn thêm 1 cảnh cận ngắn (3–4 s) ở câu "Eine Uhr, die läuft" để cắt nhịp dưới 10 s. |
| 01:09–01:27 | nhẹ | Trong ~18 giây vùng end screen cuối tập (sau khi lời kết thúc và thanh dòng thời gian tắt ở 01:09), ảnh tàu Gemini 7 **đứng hình hoàn toàn** ở giữa khung thay vì mờ về nền tối trống chỉ có logo R theo thiết kế (dễ vướng thẻ video đề xuất của YouTube); đồng thời nhạc tắt hẳn từ 01:10 để lại ~17 giây im lặng hoàn toàn. | Cho ảnh `c07_09` mờ dần về nền tối trống (chỉ giữ logo R ở góc phải trên) ngay sau 01:09 cho vùng end screen ~18 s; giữ nhạc nền nhẹ nhỏ dần tới sát cuối thay vì cắt im lặng sớm ở 01:10. |

---

### Nhận xét chi tiết theo 6 hạng mục

1. **Hình khớp lời, đúng lúc (23/25):** Mạch hình khớp sát lời kể từ Apollo 8 (Borman, Lovell, Anders), Apollo 7 (Schirra, Eisele, Cunningham), đội bệ phóng → Guenter Wendt, Tom Stafford (chân dung thời Apollo), ảnh bệ phóng 19 ngày 12/12/1965, cảnh Schirra & Stafford bước ra khỏi nhà chuẩn bị trong đêm, tới video và ảnh Gemini 7 trên quỹ đạo. Điểm trừ nhỏ ở độ dài cảnh bệ phóng 19 (~12 s) và đoạn chuyển từ Gemini sang Apollo 7 (00:24–00:28).
2. **Âm thanh (19/20):** Nhạc nền ấm, nằm gọn dưới giọng đọc, không lấn giọng; hạ nhạc mượt đúng nhịp nghỉ 00:55 trước đoạn kết. Không có SFX lố hay tiếng gốc lỗi (chương này không có O-Ton). Trừ 1 điểm vì nhạc tắt hẳn sớm lúc 01:10, để 17 s im lặng cuối video.
3. **Chữ trên hình (12/15):**
   - Tên chương `Drei Jahre später` (00:00–00:02) đúng luật (không "KAPITEL", không số chương), dễ đọc.
   - Không có nhãn cấm (`Symbolbild`, nhãn AI, chữ nguồn/credit).
   - Thẻ thông tin `Apollo 10 · zweiter bemannter Flug zum Mond` (00:33,0–00:36,5): đúng sự thật theo `facts.md` (F64), bổ sung thông tin mới ngoài lời đọc, 1 dòng gọn không kiểu slide, không đè phụ đề hay logo R — nhưng chữ trắng bị chìm trên áo trắng của Stafford.
   - Thanh dòng thời gian `1968 · Apollo 7 & 8 → 1969 · Apollo 10`: gọn, mảnh, đúng mốc sự kiện, kết thúc sạch trước end screen; hơi mờ khi nằm trên áo phi hành gia trắng (00:04–00:19).
4. **Chuyển động, điểm cắt, không rác tư liệu (12/15):** Tỉ lệ 16:9 sạch, không viền đen, không nhiễu băng/watermark ngoài. Không có cảnh dưới 1 s hay cắt giật; hai cảnh Gemini 7 kề nhau (00:56–01:00 và 01:01–01:08) khác góc và nhịp, không trùng hình. Logo R có mặt liên tục suốt từ 00:00 đến cuối (00:00–00:03 hơi chìm nhẹ trên thanh vịn kim loại sáng, vẫn nhìn thấy rõ). Điểm trừ chính là đoạn đứng hình Gemini 7 suốt 18 s end screen (01:09–01:27) và ảnh Wendt hơi nhòe (00:29–00:31).
5. **Đúng thời đại, đúng vật (14/15):** Đúng tàu, đúng tổ bay, đúng trang phục các sứ mệnh Gemini 6A/7 (1965) và Apollo 7/8/10 (1968–1969). Lưu ý nhẹ phần áo "McDONNELL" ở 00:24–00:28 khi lời nhắc tới bệ phóng Apollo 7.
6. **Giọng đọc đúng (10/10):** Toàn bộ lời đọc khớp 100% kịch bản, tự nhiên, không nuốt chữ, không lặp chữ, không vỡ tiếng. Mọi tên riêng và năm (`Frank Borman`, `Jim Lovell`, `Wally Schirra`, `Mercury, Gemini`, `Guenter Wendt`, `Tom Stafford`, `Apollo 7/8/10`, `1968`, `1969`, `Rampe 19`, `dreißig Zentimeter`) đọc chuẩn và nhất quán với `qa/lexicon_ok.md`.

---

### Bảng chấm điểm (thang 100)

| Mục | Điểm đạt | Tối đa |
|---|---:|---:|
| Hình khớp lời, đúng lúc | 23 | 25 |
| Âm thanh | 19 | 20 |
| Chữ trên hình | 12 | 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 12 | 15 |
| Đúng thời đại, đúng vật | 14 | 15 |
| Giọng đọc đúng | 10 | 10 |
| **Tổng cộng** | **90** | **100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
