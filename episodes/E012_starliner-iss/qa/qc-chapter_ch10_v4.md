# QC chương ch10 „Nach heutigem Stand“ — E012 (qc-chapter, Opus thay Neon)

**Giới hạn:** Tôi chỉ chấm trên 74 ô khung hình (mỗi ô cách 2 s) và bản Whisper kèm số đo âm lượng.
- Không nghe được chất giọng, âm sắc, mức nhạc so với giọng hay SFX. Các mục này ghi "không nghe được" và không trừ điểm vì giới hạn đó.
- Cảnh ngắn hơn 2 s có thể lọt giữa hai ô. Vì vậy cảnh dưới 1 giây không xác nhận được.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| ~1:23,5–1:30 (s247) | **nặng** | Lời: „Wilmore verlässt die NASA fünf Monate nach der Rückkehr, nach 25 Jahren“. Hình là một buổi tiếp khách trong phòng khách sang trọng. Williams ngồi giữa, còn Wilmore chỉ thấy lưng hoặc nghiêng ở góc dưới trái, không nhận ra mặt. Trả lời 3 câu hỏi F4: (1) Đúng vật? Không, Wilmore không rõ. (2) Đúng thời điểm? Không, đây không phải lúc ông rời NASA. (3) Đúng sắc thái? Tạm được. Đây là câu khép lại nhân vật chính ở đoạn kết tập. GPT đã chuyển cảnh này sang sau 2/2 lượt và nó vẫn chưa sửa. | Thay bằng ảnh chân dung Wilmore rõ mặt, ví dụ ảnh chính thức NASA hoặc ảnh ông ở ISS/Starliner có máy đẩy chậm. Cách khác: trang thông báo nghỉ hưu của NASA (8/2025) có máy trượt, không kèm nhãn nguồn. Cảnh này chỉ được dài đến hết câu (~1:30). |
| ~0:18–0:20 | nhẹ | Thẻ logo Boeing trên nền đen nằm dưới câu „Boeing verbessert den Hitzeschutz in den Hundehütten und ändert … Ventildichtungen“. Hình không nói gì về doghouse hay van. Đây là đồ họa phẳng nên không tính vào tư liệu thật. | Đổi sang tư liệu doghouse/RCS của Servicemodul, hoặc cảnh thử động cơ White Sands chưa dùng trong tập. |
| ~0:20–0:24 | nhẹ | Cảnh động cơ thoát hiểm phụt lửa giữa sa mạc, nhiều khả năng là Pad Abort Test 2019 ở White Sands. Cảnh này đặt dưới câu về việc cải tiến hiện nay, nên người xem dễ hiểu đó là thử nghiệm sau cải tiến. Lời không khẳng định điều đó nên chỉ là lỗi nhẹ. | Rút cảnh này hoặc thay bằng tư liệu doghouse/van. Nếu giữ, chỉ để dưới câu chung chung. |
| ~0:24–0:28 | nhẹ | Thẻ logo NASA trên nền đen dưới câu „Starliner-1 frühestens Anfang 2027, ohne Besatzung“. Đây là thẻ logo thứ hai trong 10 giây, không mang thông tin gì. | Thay bằng tư liệu Starliner/Atlas V trong nhà xưởng hoặc trên bệ, hoặc nối dài cảnh VIF ở 0:29. |
| ~0:30–0:36 | nhẹ | Khung gần đen khoảng 6 s: chỉ có vài chấm sao và quầng đỏ ở góc phải dưới, không nhận ra chủ thể. Luật cho cảnh nhòe/tối tối đa 4 s. Cảnh nằm dưới câu „Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten“. | Thay bằng cảnh đêm của bệ phóng có chủ thể rõ, hoặc cắt còn ≤ 2 s rồi nối tư liệu cụm van. |
| ~0:58–1:06 | nhẹ | Khung đỡ/bệ vận chuyển trống, có cột đánh số 1-2-3, nằm dưới câu „Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen“. Không thấy mô-đun ESM hay động cơ nào. | Đổi sang tư liệu ESM đang lắp ở Bremen, hoặc cận cảnh cụm động cơ RCS của ESM. |
| ~1:44–1:50 | nhẹ | Cánh tay Canadarm2 trên nền Trái Đất, dưới câu „Die Protokolle … stehen heute im Bericht der NASA“. Hình chung chung, không gợi tới bản báo cáo. | Thay bằng trang báo cáo PIT 19/02/2026 có máy trượt (không ghi nguồn trên hình), hoặc dời cảnh docking lên sớm hơn. |
| ~1:50–1:54 | nhẹ | Logo „NASA LIVE“ của nguồn phát nằm ở góc phải trên, chồng đúng lên logo R của kênh. Đây vừa là logo bên khác, vừa là chữ tư liệu nằm dưới logo R. | Phóng hoặc cắt khung như ở 1:55 (lúc đó bug đã mất), hoặc dùng bản nguồn sạch. |
| ~2:07–2:22 (vùng màn hình kết) | nhẹ | Lời đã hết ở 2:08,7, nhưng vùng end screen vẫn có một mô hình capsule Starliner nhỏ trôi trên nền đen. Thiết kế yêu cầu nền tối chỉ có logo R, và vật trôi sẽ va với ô end screen của YouTube. | Bỏ lớp capsule, để nền tối và logo R. |
| ~2:22–2:28 (vùng màn hình kết) | nhẹ (phải sửa) | Một đoạn mô phỏng rendezvous (3D, mũi tên vàng, bảng telemetry đầy chữ và số) lọt vào 6 s cuối tập. Khung bị lệch tỉ lệ, có viền hồng ở mép trên. Đây là đuôi clip thừa và có chữ trong vùng màn hình kết (lỗi vặt 20). | Cắt điểm ra của cảnh trước ở 2:08,7. Toàn bộ 2:08,7–2:28,2 chỉ để nền tối và logo R. |
| 1:00 (Whisper) | nhẹ "?" | Whisper ghi „Lagerregelungstriebwerke“ (kịch bản: Lageregelungs-) và „Lampholzhausen“. Lampoldshausen nằm trong lexicon_ok, nên tôi không chê cách đọc đã duyệt. Tôi không xác định được giọng có thật sự đọc thành „Lager-“ hay „-holz-“ không. | Nghe lại khoảng 0:59–1:05. Nếu sai thì tạo lại đoạn giọng hoặc thêm lexicon „Lage-regelungs-“. |

## Ghi chú theo mục

- **Hình khớp lời:**
  - Mở chương bằng Starliner nhìn từ ISS là hợp. Cảnh Artemis I với cánh pin ESM và Mặt Trăng (1:07) khớp đúng câu.
  - An-124 chở ESM (1:15) khớp „Europa anvertraut“.
  - Williams ở Cupola (1:31) khớp câu nghỉ hưu.
  - Dù kép hạ cánh của Calypso (1:39) khớp câu „nach Hause gebracht hat sie keiner von beiden“ và là điểm mạnh.
  - Góc nhìn docking (1:50) khớp câu „200 Meter … von Hand gehalten“.
  - Duy nhất s247 là lỗi nặng.
- **Âm thanh:**
  - Tích hợp −14,4 LUFS, đỉnh thật −1,8 dBTP, không có khoảng lặng ≥ 1,2 s.
  - Chương không có tiếng gốc. Whisper ghi đủ mọi câu của kịch bản ch10, không thiếu, không thừa, không lặp, và các số 6→4, 2027, 2028, 2030, 24, 25, 27, 608 đều đúng.
  - Mức nhạc so với giọng và SFX: không nghe được.
  - Dòng „Untertitelung des ZDF, 2020“ ở 2:26,7 là ảo giác quen thuộc của Whisper trên đoạn nhạc hoặc nền. Không có phụ đề thật nào trên hình, nên không tính lỗi. Dòng này chỉ cho thấy vùng end screen vẫn còn âm thanh.
- **Chữ trên hình:**
  - Tên chương chỉ ghi tên, không có „KAPITEL“ hay số chương, nằm trên chủ thể nhận ra được và đọc được.
  - Thanh dòng thời gian „Herbst 2025 ——— 2028“ đúng mốc đã duyệt, mảnh, hiện từ sau tên chương, tắt quanh 2:09. Thanh không giống slide.
  - Không có thẻ hay chú thích nào, đúng với danh sách. Không có nhãn AI, Symbolbild hay chữ nguồn.
  - Không thấy cảnh SVG hay đồ họa vẽ phẳng thay vật thể. Hai thẻ logo là logo thật của tổ chức, không phải vật thể vẽ lại. Chúng được ghi lỗi nhẹ vì khớp lời yếu.
- **Logo R:** thấy ở mọi khung. Riêng 1:51–1:53 bị bug NASA LIVE chồng lên (đã ghi lỗi ở trên).
- **Sàn tư liệu thật:** đồ họa, logo và khung tối cộng lại khoảng 12 s trên khoảng 129 s có lời, tức khoảng 90% là tư liệu thật. Đạt sàn riêng của tập.
- **Thời đại / vật:** Atlas V/Starliner, ESM và Orion đều đúng loại. Pad Abort Test 2019 đặt dưới câu cải tiến là lỗi nhẹ (đã ghi).

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 15/25 |
| Âm thanh | 18/20 (phần nhạc và SFX không nghe được) |
| Chữ trên hình | 12/15 |
| Chuyển động, điểm cắt, rác tư liệu | 10/15 |
| Đúng thời đại, đúng vật | 13/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **77/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 1
