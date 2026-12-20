# QC chương ch03 „Ein akzeptiertes Leck“ (E012, video 01:54.4)

**Giới hạn của lượt chấm này**
- Hình được chấm qua 57 ô khung hình, mỗi 2 s một ô. Cảnh ngắn hơn 2 s có thể lọt giữa hai ô.
- Tiếng được chấm qua bản Whisper và số đo âm lượng.
- Có ba điều **không nghe được**: chất giọng, mức nhạc so với giọng, và nhạc có tắt dưới o02 và trước [RẼ] 01:04 hay không. Tôi không trừ điểm cho ba điều này.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| ~00:38–00:40 | nhẹ | Lời nói „Nach dem ersten Abbruch entdecken die Teams … ein kleines Heliumleck am Servicemodul“. Hình là Wilmore ngồi trước màn mô phỏng ghép nối ISS (ô 00:39). Hình không liên quan việc phát hiện rò helium. | Đổi sang tư liệu kỹ thuật viên ở bệ hoặc nhà xưởng, hoặc cận Servicemodul / cụm động cơ. Đặt bản mô phỏng ở chỗ khác. |
| ~01:19–01:24 | nhẹ | Lời nói „In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf“. Hình là Trái Đất ban ngày, mây sáng (ô 01:21–01:23), nên sai thời điểm theo câu hỏi (2). Giữa khung còn một chấm đen tròn, giống bụi ống kính hoặc pixel chết (rác tư liệu). | Đổi sang cảnh đêm quỹ đạo, ví dụ Starliner bay tự do lúc tối hoặc cabin giờ ngủ. Nếu giữ cảnh này thì phóng cắt để bỏ chấm đen. |
| ~00:24–00:28 | nhẹ | Cận động cơ RD-180 của tầng một (ô 00:25–00:27) kéo sang đầu câu „Ventil an der **Oberstufe**“ (~27,5 s). Tầng trên Centaur không phải RD-180. | Cắt cảnh RD-180 trước 27,3 s. Dưới câu „Oberstufe“ dùng hình tầng Centaur hoặc toàn tên lửa. |
| 01:45–01:53 | nhẹ | Câu kết chương nói „an ihrem Servicemodul sitzen vier Kästen“. Khung chủ yếu cho thấy khoang tổ bay đã ghép nối, không thấy rõ các „Kästen“ (doghouse) trên Servicemodul. Câu này là cài trước cho chương sau. | Đẩy khung hoặc pan xuống Servicemodul trong 3 s cuối, hoặc chèn cảnh cận doghouse. |
| 00:48–00:54 và 01:00–01:04 | nhẹ | Cùng một đoạn tư liệu dùng lại hai lần trong chương: cảnh drone nhìn xuống tên lửa, bãi xe bên phải (ô 00:49–00:53 và 01:01–01:03). | Thay lần thứ hai (dưới „Die Dichtung bleibt, wo sie ist“) bằng cận Servicemodul / mặt bích, hoặc cảnh bệ khác. |
| 01:04–01:20 | nhẹ | Hình chạy ngược thời gian: 01:05–01:09 tên lửa đã bay lên, rồi 01:11–01:19 quay lại bệ, đếm ngược và đánh lửa. | Dưới lời 01:04–01:10 và thẻ thời điểm, dùng cảnh tên lửa trên bệ trước đánh lửa. Phần o02 giữ đánh lửa rồi nối tiếp cảnh bay lên. |
| 00:25–00:27, 00:41–00:47 | nhẹ | Số camera in sẵn của tư liệu nguồn („4182“, „41Ø1“) nằm ở góc dưới trái. Đây là rác chữ của nguồn. | Phóng cắt hoặc dời `anchor` để bỏ dải chữ. |
| 01:10–01:19 | nhẹ | Hộp phụ đề o02 che phần thân dưới và chân tên lửa đúng lúc đánh lửa (ô 01:13–01:17). Đây là phụ đề tiếng gốc nên tôi không xếp vào lỗi nặng v5.9, nhưng chi tiết đang được kể bị che. | Kéo khung hình lên hoặc phóng cho chân tên lửa nằm trên hộp phụ đề, hoặc chọn đoạn lửa lộ rõ hơn. |
| 01:10–01:19 | nhẹ | Phụ đề ghi „Atlas **fünf**“. Đó là cách đọc trong lexicon bị chép vào chữ. Phụ đề tiếng Đức nên ghi tên riêng „Atlas V“. | Sửa `oton.yaml o02.sub` thành „… Starliner und Atlas V!“ |
| ~00:40, ~00:52, ~01:20 | nhẹ (?) | Whisper ghi „Helium-**Leg**“, „mit dem **Leg** zu fliegen“, „Helium-**Lacks**“, trong khi ở 00:59 và 01:03 lại ghi đúng „Leck“. Có thể âm cuối /k/ bị mềm hoặc nguyên âm của „Lecks“ bị lệch. Từ này là từ khóa trong tên chương. Không nghe được nên chưa khẳng định. | Nghe lại ba chỗ. Nếu đúng là đọc lệch thì tạo lại đoạn giọng, hoặc thêm „Heliumleck(s)“ vào lexicon. |

**Ghi chú, không phải lỗi**
- o02 (01:09.7–01:19.1): Whisper không ghi được câu tiếng Anh. Khoảng trống 9,4 s khớp `dur` 9,2 s. Tôi không xác minh được độ rõ của tiếng gốc hay việc nhạc có tắt.
- Dòng cuối của Whisper „Vielen? Dank.“ (01:54.1, 0,2 s) gần như chắc là Whisper tự bịa ra ở đoạn đuôi gần lặng. Không trừ điểm, chỉ nên nghe xác nhận.
- „Atlas V“ đã có trong lexicon. Whisper ghi dạng chữ La Mã nên không kiểm được có đọc „fünf“ hay không.

## s108 (chuyển từ ảnh ghép): Gordon Cooper / Atlas V, ~00:15–00:23

Trả lời ba câu hỏi bắt buộc:
1. **Đúng vật?** Có. Chủ ngữ của câu là „Die Atlas V unter ihnen“, và hình là chính Atlas V của chuyến CFT tại SLC-41.
2. **Đúng thời điểm?** Có, trước phóng năm 2024.
3. **Đúng sắc thái?** Có.

Vế „seit Gordon Cooper, 61 Jahre zuvor“ chỉ là mốc so sánh. Lời không khẳng định hình là chuyến bay năm 1963, nên đây **không phải lỗi sai thời đại**.

Gợi ý không bắt buộc: chèn khoảng 2 s tư liệu Mercury-Atlas 9 (Faith 7, 1963) đúng lúc nghe „Gordon Cooper“ (~20,5–22,5 s) để làm rõ nối tiếp lịch sử.

Dữ kiện trong lời đúng: Wilmore 61 tuổi và Williams 58 tuổi vào tháng 6/2024; Cooper bay tháng 5/1963, cách 61 năm.

## Những điểm đạt
- **Tên chương** „Ein akzeptiertes Leck“: chỉ có tên, không có „KAPITEL“, đọc được, không đè Wilmore.
- **Thanh dòng thời gian** „Mai 2024 —— Juni 2024“: đúng mốc, mảnh, chạy từ 00:03.
- **Thẻ thời điểm** 01:04.8 „5. Juni 2024 · 10:52 Uhr EDT · SLC-41“ đạt cả ba điểm:
  - Đúng dữ kiện CFT và bật đúng lúc lời nói „hebt … ab“.
  - Mang thông tin mới, vì lời không đọc ngày, giờ và bệ.
  - Một dòng góc dưới trái, không đè tên lửa, không chạm phụ đề (tắt 01:09.3, trước o02).
- **Phụ đề o02:** 2 dòng, không ngoặc kép, có tên người nói.
- **Logo R** có mặt ở mọi ô.
- **Không thấy** SVG, sa bàn, nhãn AI/Symbolbild, chữ nguồn, khung đen hay cảnh dưới 1 s (trong phạm vi thấy được với độ phân giải 2 s).
- **Tư liệu thật:** gần như 100%, đạt sàn của tập.
- **Lời đọc:** đủ 18/18 câu kịch bản, không thiếu, không thừa, không lặp.
- **Âm lượng:** −14,4 LUFS, đỉnh −1,7 dBTP, hợp lý.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 20/25 |
| Âm thanh | 20/20 (phần không nghe được không trừ) |
| Chữ trên hình | 13/15 |
| Chuyển động, điểm cắt, rác | 11/15 |
| Thời đại, đúng vật | 15/15 |
| Giọng | 8/10 |
| **Tổng** | **87/100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
