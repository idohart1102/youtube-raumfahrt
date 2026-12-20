# Báo cáo qc-chapter: E012, ch10 „Nach heutigem Stand“ (video 02:28.2)

**Giới hạn của lượt chấm này**

- Tôi chấm hình theo các ô khung hình, mỗi ô cách nhau 2 s. Cảnh ngắn dưới 2 s có thể lọt giữa hai ô.
- Tôi chấm tiếng theo bản Whisper và số đo âm lượng.
- Tôi **không nghe được** chất giọng, âm sắc, độ cân giữa nhạc và giọng, hay độ lớn của SFX. Các mục này không bị trừ điểm vì giới hạn đó.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:02 | **nặng** | LỖI NẶNG v5.9: tên chương „Nach heutigem Stand“ nằm đè lên chân, đầu gối của hai phi hành gia bên trái (ô 00:01). Đây là chữ chạm người, tức chạm chủ thể. | Dời tên chương sang vùng trống. Hoặc đổi nền tên chương sang cảnh có khoảng trống ở góc dưới trái. |
| 00:00–00:08 | nhẹ | Nền tên chương là tổ bay 4 người trong cabin Crew Dragon (đồ SpaceX trắng). Lời lại là „Für Boeing schlägt sich der Flug im Vertrag nieder… kürzt die NASA… Starliner-Flüge“. Hình và lời lệch chủ đề Boeing. Tôi không nhận ra chắc từng người trong khung. | Dùng hình Starliner/Boeing, hoặc trang thông báo sửa hợp đồng. Nếu giữ Dragon thì chỉ giữ tới hết câu đầu. |
| 00:12–00:30 (s229, s230, s231) | **nặng** (tính gộp 1) | Ba cảnh lắp, nâng capsule CFT năm 2024 (ô 00:13–00:17, 00:25–00:27, 00:29) nằm dưới lời về Starliner chở hàng tiếp theo và Starliner-1 „frühestens Anfang 2027“. Kế hoạch chưa khai stand_in, tức sai năm mà không khai. Kiểm 3 câu hỏi: đúng vật (Starliner) có; đúng thời điểm thì **không**; đúng sắc thái có. | Khai `stand_in` cho cả ba cảnh, không thêm nhãn. Lời đã không chỉ vào hình nên giữ nguyên. Nên thay một cảnh bằng góc khác để chuỗi ảnh nâng capsule bớt lặp. |
| 00:18–00:24 (s059) | **nặng** | Lời „Boeing verbessert den Hitzeschutz in den Hundehütten und ändert … Ventildichtungen“ nằm trên một mảng kim loại tối, phóng cắt rất gần, không nhận ra chủ thể (ô 00:19–00:23). Theo ghi chú, đây là tư liệu OFT-2 năm 2022. Hình không cho thấy doghouse hay gioăng van, ở câu then chốt về cách sửa. | Dùng tư liệu kỹ thuật đúng đợt sửa đổi. Nếu không có, dựng cận cảnh doghouse và van bằng PNG 3D 9router có `refs`. |
| 00:30–00:36 (s060_r2) | **nặng** | Lời „Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten“ nằm trên mặt xám nhòe, có vệt cam, không nhận ra vật (ô 00:31–00:35). Nguồn là OFT-2 năm 2022, trong khi „dieser Flug“ chỉ Starliner-1. Cảnh nhòe dài khoảng 6 s, vượt trần 4 s. | Thay bằng hình kế hoạch Starliner-1, hoặc dùng một cảnh Starliner nhận ra được và khai stand_in. Bỏ đoạn phóng nhòe. |
| 00:58–01:06 (s210) | **nặng** | Lời „Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen“ nằm suốt khoảng 8 s trên một cửa nhà xưởng đóng (ô 00:59–01:05). Theo ghi chú, đây là cảnh tiếp nhận ESM, không phải Bremen. Hình sai nơi dưới câu khẳng định cụ thể, trong khối RẼ. | Đặt cảnh Airbus lắp ESM ở Bremen dưới vế đầu. Từ chữ „ArianeGroup“ cắt sang ảnh cụm động cơ điều khiển tư thế của ESM. |
| 00:53–00:57 và 01:11–01:19 | nhẹ | Cùng một phòng sạch Airbus, cùng góc máy timelapse, xuất hiện hai lần cách nhau 14 s. Ô 01:19 lặp lại tấm pin đen của ô 00:53. Đây là lặp tư liệu. | Giữ một lần. Lần thứ hai thay bằng ảnh Orion ESM khác, ví dụ cảnh thử nghiệm hoặc cảnh Artemis I. |
| 01:17–01:23 | nhẹ | Lời „Für Butch Wilmore und Suni Williams war es der letzte Flug ihrer Laufbahn“ rơi vào cuối timelapse Airbus rồi sang capsule đang nâng (ô 01:21–01:23). Hai người chỉ xuất hiện từ khoảng 01:24, trễ khoảng 6 s. Ảnh nâng capsule cũng lặp lần thứ ba (sau 00:13 và 00:25). | Dời cảnh Wilmore và Williams (ô 01:25) lên khoảng 01:17. Bỏ cảnh nâng capsule ở 01:20. |
| 01:54–01:57 (s248) | **nặng** | Câu kết tập „…hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte“ (01:50.5–01:56.6). Hình cắt sang cảnh tên lửa đưa ra bệ phóng (ô 01:55) trước khi câu xong. Đây là sai giai đoạn nhiệm vụ ở câu then chốt. | Kéo dài cảnh Starliner tiếp cận ISS (ô 01:51–01:53) tới khoảng 01:57.5, hoặc thay bằng cảnh tổ bay điều khiển tay ngày 6/6/2024. |
| 01:50–01:54 | (cần kiểm) | Không xác định được cảnh Starliner tiếp cận ISS là CFT 2024 hay OFT-2 2022. Lời khẳng định đây là chuyến của Wilmore. | Đối chiếu nguồn. Nếu là OFT-2 thì phải thay. |
| Thanh chương 00:03–02:09 | nhẹ | Hai mốc của thanh là „2026 → 2028“, nhưng chương kể cả mùa thu 2025 (cắt hợp đồng), cuối 2025 (Williams nghỉ hưu) và khoảng 2030 (ISS ngừng). Mốc đầu không khớp nội dung. | Xem lại facts.md. Đề xuất „Herbst 2025 → 2028“. |
| 02:09–02:28 (vùng end screen) | nhẹ | Sau lời cuối (02:08.7) vẫn chạy montage tư liệu khoảng 19 s, không phải nền tối chỉ có logo theo thiết kế Điều 7a. Montage có nhiều cảnh khoảng 2 s hoặc ngắn hơn (ô 02:11, 02:17, 02:19, 02:21), nghi vượt luật „hơn 3 cảnh dưới 2 s liền nhau“. Williams mở miệng nói nhưng không có tiếng (ô 02:13–02:15, 02:21). | Thay vùng này bằng nền tối có logo R như thiết kế. Nếu Sếp muốn giữ hình, dùng một cảnh dài, không có người đang nói. |
| 02:26.7 | ghi chú | Whisper ra dòng „Untertitelung des ZDF, 2020“. Đây gần như chắc là ảo giác quen thuộc của Whisper trên đoạn nhạc hoặc lặng, không phải bằng chứng có tiếng ZDF. | Nghe tay 2 s cuối để xác nhận không lọt tiếng đài khác. |
| 00:58.9–01:06.7 | nhẹ (?) | Whisper ghi „Lagerregelungstriebwerke“ (thừa „r“) và „Lampholzhausen“. Lampoldshausen đã có trong lexicon_ok, nên chỉ báo nếu nghe khác hẳn. | Nghe lại đoạn này. Nếu thật sự đọc „Lager-“ thì tạo lại câu giọng. Riêng Lampoldshausen chỉ sửa khi mất âm „d“ rõ. |

## Các mục khác

- **Lời và kịch bản:** Whisper khớp toàn bộ đoạn ch10, không thiếu câu, không thừa câu. Số 6→4, 2027, 2028, 2030, 24, 25, 27, 608 đều đúng.
- **Tiếng gốc:** chương này không có tiếng gốc, nên không có yêu cầu tắt nhạc dưới tiếng gốc.
- **Âm lượng:** -14,4 LUFS, đỉnh thật -1,8 dBTP, LRA 12 LU. Không nghe được tỉ lệ nhạc/giọng, việc nhạc có hạ trước RẼ ở 00:51–00:52 hay không, và mức SFX.
- **Logo R:** thấy ở mọi ô.
- **SVG:** không thấy cảnh SVG hay hình phẳng nào.
- **Nhãn:** không có nhãn Symbolbild, nhãn AI hay chữ nguồn.
- **Tên chương:** không có chữ „KAPITEL“ hay số chương.
- **Tỉ lệ tư liệu thật:** gần như toàn bộ chương là tư liệu thật, đạt sàn riêng của tập.
- **Cảnh khớp tốt:** Artemis I (01:07), Williams trong Cupola (01:31), dù Calypso (01:39–01:43), ESM Airbus (00:53).

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 10/25 |
| Âm thanh | 18/20 |
| Chữ trên hình | 9/15 |
| Chuyển động, điểm cắt | 10/15 |
| Đúng thời đại, đúng vật | 8/15 |
| Giọng | 9/10 |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 6
