# Báo cáo qc-chapter: E012 ch02 „Der Festpreis“ (01:52.0)

**Giới hạn của lần chấm này**
- Tôi chấm từ 7 trang khung hình, mỗi 2 giây một ô, cộng bản Whisper và số đo âm lượng.
- Tôi không nghe được audio.mp3, nên chất giọng, âm sắc và mức nhạc so với giọng đều ghi là "không nghe được".
- Cảnh ngắn hơn 2 giây có thể lọt giữa hai ô, nên tôi không khẳng định được là không có cảnh dưới 1 giây.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:06 | nhẹ | Chữ backdrop tiếng Anh của phim nguồn („…ERCIA… EW TRAN…“, „THE …ON IS IN“) to, chiếm khoảng 25–30% nửa trên khung trong khoảng 6 s. Luật 10a: chữ nước ngoài > 15% khung. | Phóng cắt xuống mặt Lueders (`anchor` thấp hơn, zoom khoảng 1,3×) để dải chữ ra khỏi khung. Tên chương giữ nguyên vị trí. |
| ~00:12–00:24.7 | nhẹ | Cảnh rộng Atlas V/Starliner trên bệ, gần như đứng yên, dài khoảng 12–13 s (> 12 s là chùng). Lời ở đoạn này trừu tượng („fester Preis… Handwerker“), hình không thêm gì. | Tách làm hai: giữ cảnh bệ khoảng 6 s. Phần „Wird es teurer, zahlt die Firma…“ thay bằng tư liệu khác của Boeing (nhà xưởng, kỹ sư Starliner) hoặc thêm đẩy máy chậm. |
| 00:47–00:53 | nhẹ | Lời „nach dem Forschungsschiff von Jacques-Yves Cousteau“ nằm trên cảnh flycam tháp VIF/bệ SLC-41. Hình không liên quan tới con tàu. | Kéo cảnh Williams (00:40–00:48) tới khoảng 00:50.5, rồi cắt sang flycam đúng chữ „Dieselbe Kapsel…“. Có ảnh PD của tàu Calypso của Cousteau thì có thể chèn 2–3 s thay thế. |
| 00:28–00:36 | nhẹ | Cảnh camera trên tàu (luồng lửa động cơ) nằm dưới lời „Borduhr… verbrennt Treibstoff zur falschen Zeit“. Từ khung hình tôi không xác định được đây là băng OFT-1 (2019) hay CFT (2024). Nếu là CFT thì sai năm so với lời. | Đối chiếu nguồn trong `footage.yaml`. Nếu không phải OFT-1 thì đổi sang băng onboard OFT-1, hoặc khai `stand_in` (lời hiện không khẳng định cụ thể nên chưa thành lỗi nặng). |
| 01:44–01:51 | nhẹ | Câu kết chương (kiểu c, sự thật) „Kein einziger Mensch ist bis zum Sommer 2024 mit einem Starliner ins All geflogen“ nằm trên cảnh tòa VIF trống, không thấy Starliner. Cú kết yếu. | Dùng lại một góc Starliner đứng chờ trên bệ (khác 01:33–01:43), hoặc cảnh khoang Starliner trống ghế. Kéo nhẹ ra để giữ dư âm. |
| 00:13 / 00:49 / 01:33–01:51 | nhẹ | Lặp chủ thể: 5 cảnh Starliner/Atlas/tháp ULA trên bệ trong một chương 1:52 (00:13, 00:49, 00:53, 01:33, 01:41, 01:45). Dễ thành nhàm hình. | Thay 1–2 cảnh, ví dụ 01:45 VIF đổi sang tư liệu kế toán/bảng tin Boeing, nhà máy, hoặc phòng điều khiển. Soát `edl.json` để chắc không trùng đoạn nguồn. |
| 00:26–00:32 | nhẹ (cần nghe) | Whisper ghi „um 11? Stunden“, tức máy không chắc từ „elf“. Tôi không nghe được để xác nhận đây là đọc mờ hay chỉ là Whisper. | Nghe lại đoạn này. Nếu „elf“ không rõ thì tạo lại câu giọng đó. |
| 01:06.2 | kiểm (không tính lỗi) | Thẻ „20. Mai 2022 · Testflug OFT-2“: OFT-2 phóng ngày 19/5/2022 và ghép trạm ngày 20/5/2022 (giờ EDT, tức 21/5 UTC). Thẻ nằm trên cảnh tiếp cận trạm, đúng lời „Die Station erreicht die Kapsel“, nên hợp lý nếu `facts.md` ghi ngày ghép trạm. | Đối chiếu `facts.md`. Nếu ở đó ghi ngày phóng 19/5 thì thẻ đang sai, thành **lỗi nặng**: sửa ngày, hoặc đổi thành „20. Mai 2022 · OFT-2 an der ISS“. |

## Soát theo mục

**1. Hình khớp lời**
- Phần lớn đổi cảnh đúng lúc lời nhắc tới:
  - 00:07: hội đồng họp báo trao hợp đồng 2014 (Bolden, Lueders) đúng lúc „zwei Aufträge“.
  - ~00:08: Dragon của SpaceX đúng lúc „SpaceX 2,6 Milliarden“.
  - 00:24.7: cảnh phóng OFT-1 kèm thẻ, đúng lúc „ersten Testflug“.
  - ~00:40: Williams trước Starliner, ngay trước câu „tauft“.
  - 00:53: bệ phóng đúng lúc „Startrampe“.
  - 01:12: ba dù đúng lúc „Fallschirmen“.
  - 01:27: tổ bay mặc đồ SpaceX đúng cú RẼ „Bei SpaceX fliegen…“.
- Không có hình ngược câu then chốt.
- 3 câu hỏi cho ảnh tĩnh/đứng thay: ảnh Williams (00:41–00:47) đúng người, đúng giai đoạn (đồ mùa đông, sau hạ cánh OFT-1) và đúng sắc thái. Không có cảnh khai `stand_in` nào lộ sai.

**2. Âm thanh**
- Đo: -14,5 LUFS, đỉnh thật -1,7 dBTP, LRA 2,8 LU. Không có tiếng gốc trong chương, nên không cần phụ đề hay tên người nói.
- Mức nhạc so với giọng, nhạc trước cú RẼ (01:27.5, chỉ có khe khoảng 0,8 s) và SFX: không nghe được, không chấm.
- Lời Whisper khớp đủ câu với kịch bản, không thiếu, không thừa.

**3. Chữ trên hình**
- Tên chương chỉ ghi „Der Festpreis“, không có „KAPITEL“, đọc được.
- Thanh dòng thời gian „2014 → 2024“ chạy từ 00:03, mảnh, đúng mốc chương.
- Thẻ OFT-1 đúng ngày (20/12/2019), mang thông tin mới so với lời „Ende 2019“, không đè chủ thể.
- Không có nhãn Symbolbild, chữ báo AI hay chữ nguồn. Không có hai hộp chữ chạm nhau.

**4. Chuyển động và điểm cắt**
- Không thấy khung đen, nhiễu băng hay logo đài.
- Logo R có ở mọi khung, kể cả nền tường trắng ở 01:27–01:31.
- Không có SVG; toàn bộ là tư liệu thật. Tỉ lệ tư liệu thật khoảng 100%, vượt sàn.

**5. Thời đại và vật**
- Không thấy vật hiện đại lọt vào cảnh cũ.
- Cảnh bệ phóng dưới câu hợp đồng 2014 không khẳng định năm, nên chấp nhận được.

**6. Giọng**
- „Sunni Williams“, „Kalypso“ chỉ là cách Whisper viết các tên đã duyệt trong lexicon, không phải lỗi.
- Số và năm (4,2 / 2,6 Milliarden, 2019, 2021, 13, 2020, 2025, 2024) Whisper nghe đúng. Riêng „elf“ cần nghe lại.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 20/25 |
| Âm thanh | 20/20 (phần không nghe được không trừ) |
| Chữ trên hình | 14/15 |
| Chuyển động, điểm cắt | 12/15 |
| Thời đại, vật | 14/15 |
| Giọng | 9/10 |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
