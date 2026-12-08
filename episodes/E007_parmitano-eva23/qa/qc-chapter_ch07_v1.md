Báo cáo kiểm nháp chương **ch07 („Eine Woche vorher“)** của tập **E007** (`parmitano-eva23`), đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch07_20261208-220344/video.mp4) (86,5 s, 1280×720, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch07_20261208-220344/audio.mp3) (86,5 s, 48 kHz, stereo).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:06–00:17, 00:24–00:28, 00:40–01:09 | nhẹ | Thanh dòng thời gian chương (`9. Juli 2013 · EVA-22` / `16. Juli 2013 · EVA-23`) có chữ trắng mảnh; khi nền bên dưới là trang báo cáo PDF trắng hoặc phần thân ISS sáng (00:40–00:47), phần chữ `EVA-22` và `16. Juli 2013 · EVA-23` bị chìm, rất khó đọc ở cỡ điện thoại. | Thêm dải nền mờ tối (gradient scrim) đủ đậm sát mép dưới cho thanh dòng thời gian hoặc tăng đổ bóng chữ. |
| 00:13.5–00:17 | nhẹ | Thẻ thông tin `EMU 3011 · 0,5 bis 1 Liter` đúng sự thật và đúng khung giờ, nhưng nửa sau (`0,5 bis 1 Liter`) nằm trực tiếp lên nền trang PDF trắng có chữ đen nên kém tương phản, hơi đè chữ tài liệu; đồng thời thẻ loại `[craft]` đặt trên trang văn bản chứ không có hình bộ đồ EMU 3011. | Tăng độ đậm hộp nền tối của thẻ cho dễ đọc trên nền sáng; nếu có thể, dời thẻ sang cảnh có hình bộ đồ EMU hoặc chốt gió. |
| 00:18–00:23 | nhẹ | Hình khớp lời hơi yếu: lời đang giải thích giả thuyết cũ (*Parmitano cúi người trong chốt gió làm cằm/thân trên đè vào van cắn của túi nước*), còn hình là clip Parmitano mặc áo polo đứng cầm micro phát biểu câm (miệng nói không có tiếng gốc) trước cờ Ý trên ISS. | Đổi sang tư liệu Parmitano trong bộ đồ EVA/chốt gió Quest (đúng giai đoạn EVA-22) hoặc cảnh không phải miệng nói câm. |
| 00:29–00:35 | nhẹ | Ngược sắc thái và kém khớp lời: lời nhắc lại cuộc gọi bộ đàm căng thẳng đầu tiên của Parmitano (*„Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“*), nhưng hình lại là ảnh tĩnh hai nhân viên đeo tai nghe trong văn phòng (áo khoác vắt ghế) cười rất tươi, người nữ nhìn thẳng ống kính. | Thay bằng tư liệu phòng điều khiển Mission Control nghiêm túc hoặc cảnh EVA ngoài trạm của Parmitano. |
| 00:37–00:39.5 | nhẹ | Trong cảnh minh họa mũ bảo hộ, chữ `Wasser strömt weiter` màu xanh dương sáng đặt trực tiếp lên mảng xám sáng/trắng của hình đầu người trong mũ (đặc biệt từ `strömt`), không có nền đệm/viền tối nên rất khó đọc trên điện thoại. | Đổi vị trí chữ ra vùng nền lưới tối (ví dụ phía dưới mũ hoặc bên phải) hoặc thêm nền hộp tối/tăng tương phản chữ. |
| 00:48–01:09 | nhẹ | Ba trang báo cáo PDF trắng đen nối tiếp nhau liên tục 22 giây (và cả chương có 6/13 cảnh ≈ 45% thời lượng là trang PDF) gây chùng nhịp. Riêng 00:48–00:56 chiếu `Summary of Findings` (nói về nguy cơ tử vong/cháy ở EVA-23) khi lời nói về việc không điều tra sau 9/7 và thay túi nước; 00:57–01:01 chiếu trang thử nghiệm mạch tách nước khi lời nói bộ đồ 3011 bảy ngày sau lại đi ra ngoài. | Thay 00:48–01:01 bằng tư liệu thật về chốt gió Quest, bảo dưỡng bộ đồ EMU 3011 hoặc cảnh chuẩn bị ra ngoài EVA-23; chỉ cắt sang trang báo cáo `Root Causes` từ 01:02 đúng câu *„Im Untersuchungsbericht steht später ein nüchterner Satz.“* |
| 01:15–01:17 | nhẹ | Trước câu rẽ `[RẼ]` (*„Die Warnung war also da.“*), nhạc nền synth trầm vẫn chạy đều, chưa tạo khoảng lặng/ngắt nhạc nhẹ để nhấn câu chuyển ý. | Hạ nhẹ hoặc ngắt nhạc ~0,5–1 s ngay trước câu *„Die Warnung war also da.“* để tăng lực nhấn. |

### Kiểm tra nhanh các mục bắt buộc
- **Chú thích hình khó hiểu**: Không có (khớp danh sách, hình không yêu cầu thêm).
- **Thẻ thông tin & thanh dòng thời gian**: `EMU 3011 · 0,5 bis 1 Liter` (00:13.5–00:17) và thanh `9. Juli 2013 · EVA-22 → 16. Juli 2013 · EVA-23` khớp hoàn toàn kịch bản và dữ kiện, đúng kiểu phim tài liệu, không kiểu slide, không va logo (chỉ gặp lỗi tương phản trên nền sáng như ghi trong bảng).
- **Tên chương & nhãn cấm**: Tên chương `Eine Woche vorher` (00:00–00:02.5) đúng luật (không có chữ „KAPITEL“ hay số chương). Không có nhãn „Symbolbild“, nhãn AI hay dòng nguồn/credit trên hình.
- **Logo R & kỹ thuật dựng**: Logo R hiện diện liên tục ở mọi khung từ 00:00 đến 01:26.5, không bị chữ đè. Không có cảnh dưới 1 s, không có khung đen, không rác tư liệu hay viền 4:3 lỗi.
- **Thời đại & vật thể**: Đúng thời đại ISS 2013, đúng nhân vật (Luca Parmitano, Karen Nyberg), đúng tài liệu MIB và bộ đồ EMU trắng không sọc đỏ của EV2 (00:40–00:47).
- **Giọng đọc & từ điển**: Khớp 100% kịch bản, không nuốt chữ, không lặp chữ, ngữ điệu câu hỏi tốt. Các mục trong `qa/lexicon_ok.md` (`3011` → „dreißig elf“ lúc 00:58; `EVA-22` → „E-Vau-A zweiundzwanzig“ lúc 01:12; `Parmitano`, `Trinkbeutel`) đọc đúng chuẩn đã duyệt.

### Chấm điểm (theo `docs/qc-checklist.md` mục „Chương“)
- Hình khớp lời, đúng lúc: **20/25**
- Âm thanh: **19/20**
- Chữ trên hình: **11/15**
- Chuyển động, điểm cắt, không rác tư liệu: **13/15**
- Đúng thời đại, đúng vật: **15/15**
- Giọng đọc đúng: **10/10**

KẾT LUẬN: ĐẠT; ĐIỂM: 88; LỖI NẶNG: 0
