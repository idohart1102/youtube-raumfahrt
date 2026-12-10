Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch04_20261210-233105/video.mp4) (720p, 114,5 giây) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch04_20261210-233105/audio.mp3) (114,5 giây) của chương **ch04 – „Die Mutter von Hubble“** (E008). Chương không có đoạn tiếng gốc (`[O-TON]`) và không có chú thích hình khó hiểu (hình tự rõ, hợp lệ).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:26 | nhẹ | Ảnh tách nền Nancy Grace Roman trên sa bàn mở đầu (00:00–00:18) bị cắt cụt ngang hông lơ lửng, hai tay bám vào khoảng không (do xóa kệ sách); ngay sau đó (00:19–00:26) cắt thẳng sang đúng tấm ảnh gốc đó, gây lặp nguồn ảnh ở hai cảnh kề. | Thay ảnh tách nền ở 00:00–00:18 bằng ảnh chân dung độc lập khác (không để tay bám khoảng không), hoặc đổi cảnh 00:19–00:26 sang tư liệu NASA khác của bà. |
| 00:59–01:02 | nhẹ | Logo R ở góc phải trên nằm đè trực tiếp lên mặt kỹ thuật viên đứng sát mép phải trên trong ảnh mài gương. | Dịch vùng cắt (`anchor`) lệch nhẹ sang trái hoặc phóng nhẹ để đẩy mặt nhân vật nền khỏi vùng góc phải trên. |
| 01:03–01:08 | nhẹ | Ảnh chân dung dọc của Jim Bridenstine bị phóng quá cận để lấp khung 16:9, cắt mất trán và cằm (thanh dòng thời gian chạy ngang vùng môi dưới/cằm), bố cục ngợp. | Đổi sang ảnh ngang (landscape) của Jim Bridenstine (ví dụ ảnh họp báo/phát biểu NASA) hoặc chọn khung hình rộng hơn. |
| 01:22–01:23 | nhẹ | Sa bàn ghép cụm gương/thân kính OTA vào nền nhà kho tối xanh bị lệch đồng bộ rõ: vật thể chụp phòng sạch sáng trắng lơ lửng không bệ đỡ, không đổ bóng, mép giấy bạc góc dưới trái thô; logo NASA hiện rõ giữa gương ngay lúc lời kể *„aus dem Bestand eines Geheimdienstes“*. | Chỉnh lớp `unify` hạ sáng/đồng bộ tông xanh tối và thêm bóng/đế đỡ, hoặc thay bằng tư liệu phòng sạch thật. |
| 01:32–01:49 | nhẹ | Trên sa bàn ngân sách *„HAUSHALT 2021“*, mép phải (cạnh trang giấy) của asset cuốn sách bìa kem bị răng cưa nặng như lưỡi cưa (lỗi tách nền). | Xử lý lại mép cắt bằng `check_cutout.py --soften` hoặc thay bằng asset PNG cuốn sách có mép sạch. |

### Đánh giá chi tiết từng tiêu chí (thang 100 điểm)

| Mục | Điểm | Nhận xét |
|---|---:|---|
| Hình khớp lời, đúng lúc | 23/25 | Mốc chuyển cảnh khớp chặt lời đọc (Nashville 1925 → Chicago 1949 → NASA → Hubble → phỏng vấn 2017 → mất 2018 → đổi tên 20/05/2020 → Jim Bridenstine → cú lật ngân sách 2021). Trừ nhẹ phần lặp ảnh nguồn ở 00:00–00:26 và chi tiết logo NASA nổi bật lúc đang nhắc cơ quan tình báo ở 01:22. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20/20 | Giọng Konrad rõ, nhạc nền êm và luôn nằm dưới giọng; tại cú lật `[RẼ]` ở 01:31 nhạc cũ dừng gọn có khoảng lặng trước khi câu *„Doch in derselben Mitteilung...“* và nền căng thẳng vào; không có SFX lố hay tiếng hỏng. |
| Chữ trên hình | 15/15 | Tên chương *„Die Mutter von Hubble“* đúng luật (không „KAPITEL“, không số). Cả 3 thẻ thông tin (`Nancy Grace Roman · Astronomin` 00:04, `1925–2018 · Nancy Grace Roman` 00:40, `20.05.2020 · aus WFIRST wird Roman` 00:46) đúng dữ kiện, thời lượng 3,9–4,3 giây, một dòng góc dưới trái đọc rõ, không đè chủ thể hay thanh thời gian. Thanh dòng thời gian `1925 → 20.05.2020` mảnh, gọn ở đáy. Các chú thích kỹ thuật (`NASHVILLE · 1925`, `CHICAGO · 1949`, `HAUSHALT 2021`, `WFIRST`, `SEPT. 2020`) và khung 4 góc (00:13–00:18) đúng chuẩn v5.9, không đè vật, không vòng nét đứt, không chạm nhau. Không có nhãn cấm/nhãn AI/chữ nguồn; logo R hiện liên tục. |
| Chuyển động, điểm cắt, không rác tư liệu | 11/15 | Nhịp dựng ổn, không cảnh dưới 1 giây, không cảnh tư liệu quá 12 giây, không nhiễu băng hay rác đài. Trừ 4 điểm cho các lỗi nhẹ về mép cắt răng cưa cuốn sách (01:32), ghép lệch sáng lơ lửng (01:22), crop cận Jim Bridenstine (01:03), và cắt nền/lặp ảnh mở đầu (00:00–00:26). |
| Đúng thời đại, đúng vật | 15/15 | Đúng người (Nancy Grace Roman trẻ/lớn tuổi, Jim Bridenstine), đúng tàu/gương (gương Hubble, tàu và quang học Roman); không sai thời đại hay sai vật. |
| Giọng đọc đúng | 10/10 | Đọc đúng toàn bộ tên riêng, ngày tháng, năm và từ ghép tiếng Đức (*Nancy Grace Roman*, *Nashville*, *Goddard*, *WFIRST* „Weh-Först“, *Jim Bridenstine*, *Haushaltsentwurf*…), khớp [lexicon_ok.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/lexicon_ok.md), không nuốt chữ, không lặp chữ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
