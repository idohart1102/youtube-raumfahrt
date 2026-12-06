### Rà soát lỗi lượt trước
- **Thiếu file media (`video.mp4` và `audio.mp3`)**: **Đã hết** (đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch05_20261206-213609/video.mp4) 720p, 83,4 s và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch05_20261206-213609/audio.mp3) 83,4 s; hình và tiếng đồng bộ, không đưa lại vào bảng lỗi).

### Kiểm tra các cảnh đã đổi và cảnh kề (`00:51.3`–`01:05.4`)
- **`s099` (`00:51.3`–`00:56.1`, cảnh kề)**: Tư liệu thật STS-61 cho thấy cánh tay robot đưa phi hành gia làm việc ngay sát kính Hubble, khớp câu giới thiệu nhiệm vụ điều khiển cánh tay robot của Nicollier. Không có lỗi.
- **`p079` (`00:56.1`–`00:59.6`, đã đổi)**: Toàn cảnh kính Hubble trên quỹ đạo với hai tấm pin mặt trời, sắc nét, đúng vật và khớp câu *„Am 4. Dezember holt Endeavour das Teleskop ein.“* Không có lỗi.
- **`p080` (`00:59.6`–`01:03.3`, đã đổi)**: Góc camera đen trắng NASA áp sát thân và tấm pin mặt trời của Hubble ở cự ly vài mét, khớp câu *„Covey steuert die Raumfähre von Hand bis auf wenige Meter heran.“* Điểm cắt mượt, không nhiễu băng. Không có lỗi.
- **`p081` (`01:03.3`–`01:05.4`, cảnh kề)**: Góc camera đầu cánh tay robot nhắm thẳng vào chốt nắm (grapple fixture) trên Hubble, khớp câu *„Dann greift Nicollier zu.“* Mạch chuyển từ `p079` → `p080` → `p081` liền mạch, tự rõ ràng (không cần chú thích chữ). Không có lỗi.

### Bảng lỗi

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:34.5–00:51.3 | nhẹ-hoãn | Cảnh phi hành đoàn đi dọc hành lang (cảnh không đổi) kéo dài ~16,8 giây (vượt ngưỡng khuyến nghị 12 giây/cảnh tư liệu); đoạn cuối `00:44`–`00:50` các phi hành gia quay lưng đi khuất dần vào cửa trong khi lời đang nói riêng về chuyên môn và sự điềm tĩnh của Claude Nicollier. | Ghi sổ rút kinh nghiệm cho tập sau: cắt ngắn cảnh đi hành lang xuống ≤ 10–12 giây hoặc xen thêm một cảnh tư liệu về Nicollier/cánh tay robot cho nửa sau đoạn tiểu sử. |

### Chấm điểm theo thang 100 (`ch05` – *Der Griff*)
- **Hình khớp lời, đúng lúc**: **23/25** — Chuỗi phóng đêm, chân dung Nicollier, chuỗi tiếp cận–bắt Hubble (`p079`–`p081`), phòng điều khiển Houston và cảnh đặt Hubble vào khoang hàng đều rất ăn khớp; trừ nhẹ đoạn hành lang dài cuối cảnh hơi loãng liên kết hình–lời.
- **Âm thanh**: **19/20** — Nhạc nền nằm dưới giọng Konrad, không lấn; tắt nhạc dứt khoát khi vào tiếng gốc `o02` (`01:10`–`01:15`); tiếng gốc của Covey rõ ràng; SFX tiết chế.
- **Chữ trên hình**: **15/15** — Tên chương `Der Griff` (`00:00`–`00:02`) sạch, không chữ `KAPITEL`/số chương; phụ đề tiếng gốc `o02` (`01:11`–`01:14`) đúng 2 dòng, không ngoặc kép, có `Richard Covey · 1993` đọc rõ cỡ điện thoại; không nhãn cấm, không chữ báo AI, không chữ nguồn/credit.
- **Chuyển động, điểm cắt, không rác tư liệu**: **14/15** — Không khung đen, không nhiễu băng, không viền đen 4:3, không cảnh dưới 1 giây, logo R hiện liên tục góc phải trên; trừ nhẹ độ dài cảnh `00:34.5`–`00:51.3`.
- **Đúng thời đại, đúng vật**: **15/15** — Toàn bộ là tư liệu thật khớp sứ mệnh STS-61 năm 1993, đúng phi hành đoàn, đúng kính Hubble và trung tâm Houston.
- **Giọng đọc đúng**: **10/10** — Đọc trôi chảy, đúng ngày/giờ/số kiểu Đức và khớp hoàn toàn các tên riêng đã duyệt trong `qa/lexicon_ok.md` (`Endeavour`, `STS-61`, `Covey`, `Akers`, `Nicollier`, `Lausanne`, `ESA`, `Houston`), không lặp hay nuốt chữ.

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
