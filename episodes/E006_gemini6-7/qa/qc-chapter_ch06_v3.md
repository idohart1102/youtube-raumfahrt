Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch06_20261209-002623/video.mp4) (00:00–02:33) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch06_20261209-002623/audio.mp3) của chương `ch06` (*Ein Objekt auf Polarbahn*), đối chiếu với kịch bản, [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/facts.md), `oton.yaml` và `qa/lexicon_ok.md`.

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:50–00:58 | nặng | Hình không khớp lời và sai hoàn toàn đối tượng/ngữ cảnh: lời trích Stafford kể việc hai người tập chơi nhạc 2–3 lần và không nói với „den Leuten am Boden“ (đội kiểm soát mặt đất NASA), nhưng hình suốt 9 giây là nhóm người cởi trần mặc quần bơi/đồ đi biển đứng cạnh ô tô trên bãi biển cầm ống nhòm nhìn trời. | Đổi toàn bộ đoạn 00:50–00:58 bằng tư liệu thật cảnh Schirra và Stafford chuẩn bị/tập luyện cùng nhau ở Cape, rồi cắt sang cảnh phòng điều khiển mặt đất ở nửa sau câu „den Leuten am Boden…“. |
| 01:15–01:21 | nặng | Sai thời điểm và sai bối cảnh (hình không khớp lời): ngay sau cảnh Gemini 6A hạ cánh xuống biển Đại Tây Dương (01:11–01:14), khi lời kể „Nach gut 25 Stunden und 16 Erdumrundungen. Die Crew bleibt in der Kapsel…“ (thu hồi trên tàu sân bay), hình lại chiếu cảnh **trước khi phóng tại bệ phóng** (hai phi hành gia đội mũ cứng trắng ngồi trong khoang, nhân viên kỹ thuật mặc áo trắng in chữ „MC DONNELL“ đứng ngoài cửa sập bắt tay). | Thay đoạn 01:15–01:21 bằng tư liệu thật quá trình thu hồi Gemini 6A trên biển/tàu USS Wasp (thợ lặn buộc phao, tàu tiếp cận khoang, hoặc kéo dài/đổi góc cảnh cẩu khoang lên boong). |
| 00:00–00:16 | nhẹ | Cảnh mở chương quá dài (17 giây liên tục, vượt ngưỡng 12 giây) chỉ dùng một bức ảnh chụp Trái Đất từ quỹ đạo zoom rất chậm, gây chùng nhịp trong đoạn kể bản tin UFO. | Rút cảnh ảnh Trái Đất xuống khoảng 7–9 giây, chèn thêm 1–2 cảnh tư liệu quỹ đạo / góc nhìn từ buồng lái Gemini trong đoạn 00:08–00:16. |
| 00:21–00:35 | nhẹ | Lỗi tách nền (cutout) trên sa bàn: bên trong vòng dây đeo màu xanh của asset chùm chuông nhỏ (`Glöckchen`) bên phải còn sót nguyên một mảng nền trắng lớn rất lộ trên nền tối khoang tàu; ngoài ra chữ `„Jingle Bells“` ở đỉnh giữ hơi lâu (tới hết 00:35 khi lời đã chuyển sang chuyện buộc chuông vào giày). | Xóa nền trắng bên trong vòng dây ở file PNG chùm chuông, làm mềm mép (`check_cutout.py --soften`), rút thời gian hiện chữ `„Jingle Bells“` kết thúc khoảng 00:27–00:30 rồi render lại cảnh. |
| 00:59–01:06 | nhẹ | Xuất hiện nhãn lặp `GEMINI 6A · 1965` cỡ lớn ở giữa trên cùng (không nằm trong danh sách thẻ, lặp lại sứ mệnh/năm đã nêu ở 00:03.5); đồng thời lời nhắc „Mundharmonika und Glöckchen“ nhưng hình chỉ có cây kèn (thiếu chùm chuông) và lặp nền khoang tàu của 00:21–00:35. | Bỏ nhãn `GEMINI 6A · 1965`; bổ sung cả chùm chuông (đã xử lý tách nền) cùng cây kèn hoặc đổi sang ảnh tư liệu hiện vật bảo tàng phù hợp. |
| 01:33–01:47 | nhẹ | Một cú máy tư liệu quay thân tàu Gemini 7 kéo dài 15 giây (vượt mức 12 giây) trong khi lời kể liên tiếp 3 ý kỹ thuật (còn gần 2 ngày, 2 động cơ đẩy hỏng, pin nhiên liệu yếu). | Cắt đôi đoạn 01:33–01:47 (mỗi cảnh 7–8 giây), đổi sang góc quay khác của Gemini 7 trên quỹ đạo hoặc cảnh cận/minh họa hệ thống ở khoảng 01:40. |

### Soi thẻ thông tin, thanh dòng thời gian, tiếng gốc và giọng đọc
- **Thẻ thông tin trên hình**:
  - `00:03.5` `"16. Dezember 1965 · Gemini 6A"` (3,5 s): đúng `facts.md` (F53, F57), gọn ở góc dưới trái, hợp lệ trong 8 giây đầu, không che chủ thể hay va logo. Lưu ý nhỏ là ngày `16. Dezember 1965` trùng ngay với mốc trái của thanh dòng thời gian bên dưới (và lời vừa đọc ngày 16/12).
  - `00:41.7` `"Little Lady · 8 Töne"` (3,5 s): đúng `facts.md` (F55), mang thông tin mới (`8 Töne` không có trong lời), đúng vật dưới thẻ, rất gọn. ĐẠT.
  - `01:10.9` `"10:28 Uhr · Westatlantik"` (3,5 s): đúng `facts.md` (F57), gọn ở góc dưới trái, không che chủ thể. ĐẠT.
  - `02:08.7` `"18. Dezember 1965 · 9:05 Uhr"` (3,5 s): đúng `facts.md` (F60), bổ sung năm 1965, gọn, không đè phụ đề tiếng gốc (kết thúc ở 02:07). ĐẠT.
- **Thanh dòng thời gian chương**: `16. Dezember 1965 → 18. Dezember 1965` đúng `facts.md`, mảnh gọn sát mép dưới, không giống slide, không va thẻ hay phụ đề. ĐẠT.
- **Tiếng gốc (`o03`, 02:00–02:07)**: nhạc nền tắt sạch trước khi vào băng radio và lên lại mượt ở 02:08; tiếng Anh rõ; phụ đề 2 dòng không ngoặc kép, khớp `oton.yaml`, dòng người nói `Flugkontrolle Houston · 1965` đúng chuẩn vai trò + nguồn + năm và đọc rõ ở cỡ điện thoại. ĐẠT.
- **Âm thanh & Giọng đọc (Konrad)**: nhạc nền luôn dưới giọng, SFX tiết chế; giọng đọc tự nhiên, phát âm chính xác toàn bộ tên riêng, ngày giờ, con số và thuật ngữ (`Gemini 6/6A/7`, `Little Lady`, `Hohner`, `Trossingen`, `Baden-Württemberg`, `Borman`, `Mark Twain`, `Roughing It`, `Drums along the Mohawk`, `Houston`, `Sojus 9`, `USA`, `Skylab`) theo `qa/lexicon_ok.md`, không nuốt chữ hay lỗi âm sắc. ĐẠT.
- **Logo R & Chữ cấm**: logo R hiện đủ ở mọi khung 00:00–02:33; không có chữ báo AI, nhãn `Symbolbild` hay chữ nguồn/credit. ĐẠT.

### Chấm điểm theo thang `docs/qc-checklist.md` (Chương)
- Hình khớp lời, đúng lúc: **13 / 25**
- Âm thanh (nhạc, SFX, tiếng gốc): **20 / 20**
- Chữ trên hình (tên chương, thẻ thông tin, thanh timeline, phụ đề, nhãn): **13 / 15**
- Chuyển động, điểm cắt, không rác tư liệu: **11 / 15**
- Đúng thời đại, đúng vật: **12 / 15**
- Giọng đọc đúng: **10 / 10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 2
