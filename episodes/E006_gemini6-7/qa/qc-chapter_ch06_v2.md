Báo cáo kiểm nháp chương **ch06 („Ein Objekt auf Polarbahn“)** – tập **E006** (lượt chấm lại có phạm vi – lượt 2; đã xem toàn bộ `video.mp4` 153,87 s và nghe toàn bộ `audio.mp3` 153,86 s).

### 1. Rà soát các lỗi lượt trước & cảnh đã đổi / cảnh kề
- **Đã hết (không đưa vào bảng lỗi):**
  - `00:59–01:06` (`s080`, đã đổi – từng là lỗi nặng): Đã thay bằng sa bàn cửa sổ khoang Gemini + kèn harmonica Hohner sạch sẽ, không còn biểu tượng vòng tròn chấm trắng xoay/watermark góc phải trên, khớp nội dung bảo tàng Smithsonian và nhạc cụ đầu tiên ngoài không gian.
  - `00:48–00:49` (`s_ch06_06`, đã đổi – từng là lỗi nhẹ): Chữ `Baden-Württemberg` đã được làm sáng (mờ vào ở 00:48, hiện sáng rõ màu xanh bạc ở 00:49), đọc được tốt trên nền xanh đậm.
- **Còn lỗi từ lượt trước:** `01:22–01:25` (**nặng**, dù `s_ch06_12` nằm trong danh sách đã đổi nhưng hình trong bản render vẫn bị lật ngược ngang `22U / PSAW`), cùng 6 lỗi nhẹ ở các cảnh chưa sửa (`00:00–00:16`, `00:19–00:21`, `00:50–00:58`, `01:11–01:14 & 02:09–02:12`, `02:00–02:02`, `02:27–02:33`).
- **Cảnh kề:** `s037` (00:36–00:40), `s_ch06_09` (01:07–01:10), `s_ch06_13` (01:26–01:33, Stafford chào tay phải đúng chiều) đều đạt. Riêng `s_ch06_11` (01:15–01:22) dùng cảnh chuẩn bị trước phóng (áo kỹ thuật `MC DONNELL`, đội mũ bảo hiểm) chen giữa mạch hạ cánh–trục vớt (ghi nhận mức nhẹ).
- **Thành phần đạt chuẩn toàn chương:** Tên chương `Ein Objekt auf Polarbahn` sạch; logo R có mặt liên tục suốt chương; thanh dòng thời gian (`16. Dezember 1965 → 18. Dezember 1965`) gọn, không đè phụ đề; thẻ `00:03.5` và `00:41.7` (`Little Lady · 8 Töne`) đúng `facts.md` và bổ sung thông tin mới; phụ đề tiếng gốc `o03` (02:00–02:07) đúng 2 dòng, không ngoặc kép, có `Flugkontrolle Houston · 1965` đọc rõ và nhạc nền tắt sạch; giọng đọc Konrad rõ ràng, khớp toàn bộ `qa/lexicon_ok.md`.

---

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 01:22–01:25 | nặng | **(Còn lỗi lượt 1 – `s_ch06_12`)** Clip cần cẩu đưa khoang Gemini 6A lên tàu sân bay USS Wasp vẫn bị lật ngược ngang (mirror): tấm biển màu cam ở góc trên bên trái vẫn hiện chữ ngược rõ rệt (`22U / PSAW` thay vì `USS WASP`) ngay khi lời đọc *„Flugzeugträgers USS Wasp“*. | Kiểm tra lại tham số lật ngang (`hflip`) và xóa cache render của cảnh `s_ch06_12` rồi render lại bản đúng chiều để chữ `USS WASP` đọc xuôi. |
| 00:00–00:16 | nhẹ | **(Còn lỗi lượt 1)** Một ảnh tĩnh chụp Trái Đất từ quỹ đạo vẫn kéo dài liên tục ~16,5 giây (vượt ngưỡng 12 giây gây chùng nhịp). | Cắt chuyển ở khoảng 00:08–00:10 sang một ảnh/clip quỹ đạo hoặc góc nhìn buồng lái Gemini khác. |
| 00:19–00:21 | nhẹ | **(Còn lỗi lượt 1)** Nhạc nền vẫn chạy đều qua nhịp rẽ `[RẼ]` (*„Dann, statt einer Positionsmeldung: Musik.“*), chưa ngắt nghỉ trước cú rẽ. | Ngắt/hạ nhạc nền về im lặng ~1 giây ở 00:19–00:20 trước chữ *„Musik“* rồi vào lại nhạc nhẹ. |
| 00:50–00:58 | nhẹ | **(Còn lỗi lượt 1 – `s038`)** Hình khớp lời yếu: lời dẫn trích Stafford kể hai phi hành gia tập thổi kèn và giấu *„den Leuten am Boden“* (đội mặt đất), nhưng hình vẫn là khán giả mặc đồ bơi trên bãi biển cạnh ô tô giơ ống nhòm nhìn trời. | Đổi sang cảnh phòng điều khiển mặt đất hoặc tư liệu Schirra–Stafford luyện tập/chuẩn bị trước chuyến bay. |
| 01:11–01:14, 02:09–02:12 | nhẹ | **(Còn lỗi lượt 1)** Hai thẻ thông tin mốc (`10:28 Uhr · Westatlantik` và `18. Dezember 1965 · 9:05 Uhr`) vẫn lặp lại nguyên giờ/ngày/nơi lời đọc đang nêu cùng lúc, không thêm thông tin mới. | Bổ sung một chi tiết mới từ `facts.md` (vd. tàu vớt `USS Wasp` hoặc tổng thời gian bay), hoặc lược bớt nếu không có thông tin mới. |
| 01:15–01:21 | nhẹ | **(Cảnh kề `s_ch06_11`)** Lời đang kể kết thúc chuyến bay và trục vớt trên biển (*„Nach gut 25 Stunden… Die Crew bleibt in der Kapsel“*), nhưng hình là tư liệu phi hành gia đội mũ bảo hiểm lên khoang trước khi phóng cùng nhân viên mặc áo `MC DONNELL` trong phòng trắng. | Thay bằng tư liệu khoang Gemini 6A trên biển/lúc hạ cánh hoặc cảnh đội tàu USS Wasp tiếp cận khoang để liền mạch thời gian với `01:11` và `01:22`. |
| 02:00–02:02 | nhẹ | **(Còn lỗi lượt 1)** Đầu đoạn tiếng gốc `o03` vẫn có gần 3 giây tiếng rè/nhiễu nền khá rõ trước khi giọng Houston bắt đầu nói *„Mark…“* (từ 02:03). | Cắt gọn ~1,5–2 giây đoạn nhiễu dẫn đầu của `o03` (giữ trọn câu *„Mark… endurance record“*) và căn lại khớp hình. |
| 02:27–02:33 | nhẹ | **(Còn lỗi lượt 1)** Lặp tư liệu gần như trùng hệt khoảnh khắc vừa chiếu ở 02:16–02:20 (Lovell vuốt râu bằng tay phải, Borman giơ tay trái vẫy chào trên boong USS Wasp cùng đúng các nhân vật xung quanh, chỉ khác góc/màu). | Thay 02:27–02:33 bằng một cảnh khác chưa dùng của Gemini 7 trên boong tàu hoặc tư liệu Skylab (1973) khớp câu kết. |

---

### 3. Bảng điểm (thang 100 – mục „Chương“)
- **Hình khớp lời, đúng lúc:** 22 / 25 *(đã sửa tốt `s080`; còn yếu ở `00:50–00:58` và lệch bối cảnh trước phóng ở `01:15–01:21`)*
- **Âm thanh:** 18 / 20 *(còn nhạc chưa ngắt ở `00:19–00:21` và nhiễu đầu `o03` ở `02:00–02:02`)*
- **Chữ trên hình:** 14 / 15 *(chữ `Baden-Württemberg` đã đạt; còn 2 thẻ mốc lặp lời ở `01:11` và `02:09`)*
- **Chuyển động, điểm cắt, không rác tư liệu:** 12 / 15 *(đã sạch rác góc phải trên ở `00:59–01:06`; còn ảnh tĩnh 16,5 s ở `00:00–00:16` và lặp khoảnh khắc ở `02:27–02:33`)*
- **Đúng thời đại, đúng vật:** 11 / 15 *(còn 1 lỗi nặng lật ngược chữ `22U / PSAW` ở `01:22–01:25`)*
- **Giọng đọc đúng:** 10 / 10

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 1
