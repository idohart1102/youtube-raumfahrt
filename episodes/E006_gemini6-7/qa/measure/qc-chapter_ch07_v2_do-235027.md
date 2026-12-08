### Báo cáo chấm nháp chương `ch07` („Drei Jahre später“) — Tập E006

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch07_20261208-234719/video.mp4) (87,37 giây, 1280×720) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch07_20261208-234719/audio.mp3) (87,37 giây).

---

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:04–00:20, 00:32–00:38 | Nhẹ | Chữ trắng mảnh của thanh dòng thời gian chương (`1968 · Apollo 7 & 8` / `1969 · Apollo 10`) nằm trên vùng áo phi hành gia màu trắng sáng nên độ tương phản thấp, hơi khó đọc trên cỡ màn hình điện thoại. | Thêm dải tối mờ nhẹ (gradient/scrim) sát mép dưới hoặc tăng đổ bóng cho chữ thanh dòng thời gian. |
| 00:21–00:28 | Nhẹ | Mạch lời từ 00:25 chuyển sang việc Schirra yêu cầu đưa Guenter Wendt trở lại đóng nắp khoang cho Apollo 7 (1968, nhà thầu North American), nhưng hình dùng tư liệu đội bệ phóng thời Gemini có chữ **MCDONNELL** màu đỏ rất nổi trên lưng áo. Vì lời không khẳng định trực tiếp đây là bệ phóng Apollo 7 (ngay trước đó vừa nhắc „Gemini“) nên không gây sai sự thật, nhưng dễ tạo cảm giác lệch sứ mệnh. | Thay đoạn 00:25–00:28 bằng tư liệu đội bệ phóng Apollo 7 (nếu có), hoặc cắt ngắn/cúp gần hơn để giảm độ nổi bật của chữ „MCDONNELL“. |
| 00:33–00:36 | Nhẹ | Thẻ thông tin `Apollo 10 · zweiter bemannter Flug zum Mond` (khai loại `[craft]`) đặt trên ảnh chân dung Tom Stafford thay vì ảnh tàu Apollo 10. Nội dung đúng sự thật, có thông tin mới, đọc rõ và không gây hiểu nhầm (Stafford là chỉ huy Apollo 10), nhưng chưa khớp chặt quy ước „thẻ tàu trên đúng vật“. | Giữ nếu coi là thẻ sứ mệnh đi cùng chỉ huy, hoặc chuyển sang ảnh tàu/phóng Apollo 10 ở nửa sau câu (00:35–00:38) / đổi sang thẻ nhân vật cho Tom Stafford. |
| 01:09–01:26 | Nhẹ | Sau khi lời đọc dứt (~01:08,5) và thanh thời gian tắt, ảnh tàu Gemini 7 vẫn ở giữa khung và zoom chậm tiếp suốt 18 giây cuối (tổng thời lượng cảnh là ~26 giây từ 01:01–01:26, vượt ngưỡng ~12 giây), thay vì chuyển về nền tối trống chỉ có logo R cho vùng end screen — dễ bị thẻ video gợi ý của YouTube đè lên thân tàu. | Cho ảnh tàu Gemini 7 mờ dần (fade out) xuống nền tối trống (giữ nguyên logo R) từ khoảng 01:10–01:12 để vùng màn hình kết gọn sạch. |
| 01:14–01:27 | Nhẹ | Nhạc nền tắt hẳn khoảng 01:13–01:14, để lại ~13–14 giây cuối im lặng hoàn toàn trong khi hình vẫn tiếp tục chạy. | Kéo dài phần nhạc nền kết dịu nhẹ tới ~01:25 rồi mới fade out êm ở 01:26–01:27. |

---

### 2. Rà soát nhanh các hạng mục đạt yêu cầu
- **Tên chương (00:00–00:02)**: Chỉ hiện `Drei Jahre später`, không có „KAPITEL“ hay số chương, nền tối mờ dễ đọc, tắt mượt trước 00:03.
- **Chú thích hình & nhãn cấm**: Không có chú thích hình (hình tự rõ, đúng yêu cầu); không có nhãn „Symbolbild“, nhãn báo AI, chữ nguồn/credit/giấy phép hay dấu FALSCH/X đỏ.
- **Thẻ thông tin & thanh dòng thời gian**:
  - `00:33–00:36`: `Apollo 10 · zweiter bemannter Flug zum Mond` (3,5 s) đúng sự thật (Apollo 8 là chuyến đầu, Apollo 10 là chuyến có người lái thứ hai tới Mặt Trăng), mang thông tin mới không chép lời, 1 dòng gọn kiểu phim tài liệu, không đè thanh dòng thời gian hay logo R.
  - Thanh dòng thời gian `1968 · Apollo 7 & 8 → 1969 · Apollo 10` gọn mảnh, chạy suốt từ sau tên chương và tắt sạch ở 01:09 (không lọt vào vùng end screen).
- **Logo R**: Hiện liên tục ở góc phải trên xuyên suốt từ 00:00 đến 01:26, không bị chữ đè.
- **Chuyển động & điểm cắt**: Không khung đen, không nhiễu băng, không viền 4:3, không cảnh dưới 1 giây; cận cảnh Guenter Wendt (00:29–00:31) hơi mờ do nguồn phim cũ nhưng chỉ ~3 giây (≤ 4 giây, hợp lệ); ảnh bệ phóng 19 (00:39–00:50) có zoom chậm mượt, ~12 giây.
- **Giọng đọc & âm thanh**: Giọng Konrad rõ, ấm, nhịp kết trầm lắng phù hợp. Toàn bộ tên riêng (`Frank Borman`, `Jim Lovell`, `Wally Schirra`, `Mercury, Gemini`, `Guenter Wendt`, `Tom Stafford`, `Apollo 7/8/10`) đọc đúng theo `qa/lexicon_ok.md`; năm (`1968`, `1969`), số (`Rampe 19`, `dreißig Zentimeter`) đọc chuẩn tiếng Đức; không nuốt chữ, không lặp chữ, không vỡ tiếng. Nhạc nền nằm gọn dưới giọng, không lấn giọng; SFX tiết chế.

---

### 3. Bảng điểm (theo `docs/qc-checklist.md` mục Chương)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 24 / 25 | Các mốc tổ bay Apollo 8, Apollo 7, Wendt, Stafford, bệ phóng 19 và cảnh hai tàu Gemini khớp lời tốt; trừ nhẹ 1 điểm đoạn 00:25–00:28 và độ dài ảnh tĩnh cuối. |
| Âm thanh (nhạc, SFX, cân bằng) | 19 / 20 | Giọng – nhạc cân bằng tốt, không lấn giọng; trừ 1 điểm đoạn im lặng 01:14–01:27. |
| Chữ trên hình | 13 / 15 | Đúng luật tên chương, thẻ thông tin và thanh thời gian; trừ 2 điểm nhẹ độ tương phản thanh thời gian trên nền áo trắng và loại thẻ `[craft]` trên chân dung Stafford. |
| Chuyển động, điểm cắt, không rác tư liệu | 13 / 15 | Cắt mượt, sạch rác, đủ logo R; trừ 2 điểm nhẹ cảnh cuối kéo dài 26 giây chưa tối dần cho end screen. |
| Đúng thời đại, đúng vật | 14 / 15 | Tư liệu đúng sự kiện/nhân vật; trừ 1 điểm nhẹ chữ MCDONNELL thời Gemini trong đoạn nói về Apollo 7. |
| Giọng đọc đúng | 10 / 10 | Đọc chuẩn 100% tên riêng, năm, số và ngữ điệu tự nhiên. |
| **Tổng** | **93 / 100** | **0 lỗi nặng, 5 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
