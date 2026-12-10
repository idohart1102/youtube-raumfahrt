Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch02_20261211-015752/video.mp4) (720p, 30 fps, 02:45.1) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch02_20261211-015752/audio.mp3) của chương `ch02` ("Die Bedingung", tập E008).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:04 – 00:08 | nhẹ | Trong cảnh sa bàn mở chương, đường mốc thời gian của sa bàn (`AUG. 2011 / NASA sagt zu` chạy sang chấm tròn thứ hai không có nhãn) nằm xếp tầng ngay trên thẻ thông tin `4. Juni 2012 · Geschenk öffentlich` và thanh dòng thời gian chương `Aug. 2011 → Juni 2012`, tạo cảm giác dư hai dòng thời gian song song (không chạm hay đè nhau). | Đơn giản hóa đường mốc trong sa bàn (bỏ chấm thứ hai không nhãn hoặc chỉ giữ mốc `AUG. 2011`) để bớt rối tầng với thẻ thông tin và thanh chương. |
| 00:10 – 00:12 | nhẹ | Clip hoạt họa bánh xe lọc ánh sáng có chữ tiếng Anh từ video nguồn (`1.875 MICRON`, `1.6 MICRON`, `6250A` trong khung góc trái trên, kéo dài ~3 giây, diện tích chữ < 15%) và phong cách CGI xanh neon hơi cũ/lệch tông so với phần còn lại của chương. | Thay bằng cảnh tư liệu quang học/thiên văn hồng ngoại sạch chữ nước ngoài hoặc phóng cắt nhẹ phần góc trái trên. |
| 01:35 – 01:36 | nhẹ | Cảnh xe nâng chở thùng hàng ngoài bãi đỗ lọt chiếc ô tô hiện đại (kiểu Tesla Model 3 đời cuối 2010s–2020s) ở rìa trái khung hình, hơi lệch thời đại so với mốc chương `Aug. 2011 → Juni 2012` (lời lúc này là câu nhận định chung nên không làm sai sự kiện). | Phóng cắt dịch khung sang phải để loại xe ở rìa trái, hoặc đổi sang cảnh vận chuyển thiết bị trong phòng sạch. |
| 01:41 – 01:46 | nhẹ | Lời kể *"Allerdings weiß auch die NASA im Juni 2012 noch gar nicht, wofür sie die Spiegel nutzen soll"* (lúc 2012 mới có gương thô, chưa có thân tàu), nhưng hình là cảnh cận đáy thân tàu Roman hoàn chỉnh kèm cụm động cơ đẩy/lớp bọc nhiệt giai đoạn lắp ráp sau này, khớp lời hơi yếu (tương tự mức rất nhẹ ở 00:36–00:38 dùng cảnh mảng pin mặt trời hoàn chỉnh của Roman). | Đổi đoạn 01:41–01:46 sang cảnh gương/phòng sạch trung tính hơn để nối mượt vào cảnh sa bàn `MISSION: ? / noch keine` ở 01:47. |

### 2. Kiểm tra các hạng mục bắt buộc
- **Thẻ thông tin & thanh dòng thời gian chương**:
  - `00:03.6` (`4. Juni 2012 · Geschenk öffentlich`, ~4,3 s): đúng sự thật, khớp lời kể, kiểu phim tài liệu gọn ở góc dưới trái, dễ đọc, không đè chủ thể hay chạm thanh chương.
  - Thanh chương `Aug. 2011 → Juni 2012`: bật sau tên chương `Die Bedingung` (chỉ có tên chương, không "KAPITEL"/số chương), chạy mượt tới cuối chương, mảnh gọn.
  - **Chú thích hình khó hiểu**: không có; hình ảnh trong chương đều tự rõ, không thiếu chú thích.
- **Đồ họa & thẻ v5.9**: cả 5 cảnh sa bàn (00:00–00:09, 00:51–01:02, 01:03–01:15, 01:47–01:55, 02:07–02:13) đều dùng khung 4 góc và chú thích neo gập 45° đặt ở vùng trống; **không** chữ nào đè chủ thể, **không** vòng nét đứt, **không** hai hộp chữ chạm nhau, chủ thể thoáng đáy.
- **Âm thanh & giọng đọc**:
  - Nhạc nền êm dưới giọng suốt chương, SFX rất tiết chế. Nhạc **tắt gọn đúng cả hai cú rẽ `[RẼ]`** (01:39–01:41 trước *"Allerdings weiß auch die NASA..."* và 02:20–02:21 trước *"Doch ein Geschenk ohne Kamera..."*). Chương không có tiếng gốc (`[O-TON]`).
  - Giọng Konrad đọc tự nhiên, rõ, đúng 100% kịch bản và `qa/lexicon_ok.md` (`NRO` = En-Er-O nhất quán 3 lần, `KH-11`, `Future Imagery Architecture`, `Planetary Society`, `WFIRST` = Weh-Först, `New York Times`, `Hubble`, các mốc số/năm/tiền tệ chuẩn Đức, ngữ điệu câu hỏi cuối chương tốt).
- **Kỹ thuật & Logo R**: Logo R hiện liên tục 100% khung hình, không khung đen, không viền 4:3, không nhãn cấm ("Symbolbild", "KI-Illustration", credit/nguồn). Khối sa bàn liền dài nhất 25 giây (00:51–01:15, ≤ 30 giây).

### 3. Chấm điểm theo `docs/qc-checklist.md` (Chương — 100 điểm)
- Hình khớp lời, đúng lúc: **23/25**
- Âm thanh (nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế): **20/20**
- Chữ trên hình (tên chương, thẻ thông tin, thanh chương, v5.9): **14/15**
- Chuyển động, điểm cắt, không rác tư liệu: **15/15**
- Đúng thời đại, đúng vật: **13/15**
- Giọng đọc đúng: **10/10**

KẾT LUẬN: ĐẠT; ĐIỂM: 95; LỖI NẶNG: 0
