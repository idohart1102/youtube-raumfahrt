Báo cáo kiểm nháp chương **ch04 („Zwölfhundertzwei“ – Một nghìn hai trăm linh hai)** của tập **E005**, đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch04_20261207-101047/video.mp4) (128,8 giây, 1280×720) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch04_20261207-101047/audio.mp3) (128,8 giây).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:19–00:25 (tại 00:20, 00:25) | nhẹ | Ghép 3 đoạn tư liệu liên tiếp cùng một góc máy cửa sổ tàu Eagle (00:14–00:35) tạo 2 điểm nhảy hình (jump cut) rõ vì khung vỏ tàu bên trái và thanh cửa sổ bên phải đứng nguyên vị trí. | Chèn xen cảnh phòng điều khiển Houston hoặc cận cảnh thiết bị/bảng điều khiển giữa các đoạn phim cửa sổ Eagle để cắt jump cut. |
| 00:50–00:57 | nhẹ | Nhãn `KEIN FACH FREI` ("Không còn ngăn trống", 00:50–00:53) chép khá sát lời đọc („kein Fach mehr frei“); lúc 00:55–00:57 các khung ô xanh vẽ lại hơi sớm ~1 giây khi lời vẫn đang nói „Er räumt den Tisch ab“ (dọn sạch bàn). | Đổi nhãn thành `ALARM 1202 · VOLL` (thêm mã báo động, tránh chép lời) và dời mốc vẽ lại khung ô xanh sang 00:57–00:58 khớp câu „Er startet neu“ (khởi động lại). |
| 01:09–01:13 | nhẹ | Lặp lại đúng bức ảnh mô-đun bộ nhớ AGC vừa chiếu 28 giây ở 00:36–01:03 (chỉ cách 5 giây), lần này để nguyên nền trắng gắt gây chói mắt và bỏ lỡ hình khớp lời khi lời nhắc „Software-Team am MIT unter Margaret Hamilton“ (đội phần mềm MIT dưới quyền Margaret Hamilton). | Thay bằng ảnh tư liệu phạm vi công cộng NASA về Margaret Hamilton bên chồng mã nguồn Apollo tại MIT (thêm chuyển động camera nhẹ). |
| 01:14–01:25 (đặc biệt 01:15) & 01:34–01:39 | nhẹ | Lỗi hoạt ảnh chữ trên sa bàn chuỗi chỉ huy: tại 01:15 nhãn `DUKE` nháy sáng trắng rồi tối lại ở 01:16 dù lời đang nói về Garman. Các nhãn tên chưa tới lượt (`KRANZ`, `DUKE`) màu xám quá tối, khó đọc trên điện thoại; mép cắt chân dung 4 người thiếu đồng bộ (`GARMAN`/`BALES` cắt đáy thẳng cứng và có viền sáng mảnh ở vai `BALES`, còn `DUKE` cắt chéo cụt tay áo và mờ đáy). | Sửa keyframe highlight của `DUKE` tại 01:15; tăng độ sáng tối thiểu cho tên chưa kích hoạt; đồng bộ cách cắt/fade đáy của cả 4 chân dung và làm mềm mép (`check_cutout.py --soften`). |
| 01:26–01:30 | nhẹ | Hình lệch không khí và lời đọc: lời đang mô tả khoảnh khắc căng thẳng kiểm tra dữ liệu bay („Die übrigen Daten sehen gut aus. Die Fähre fliegt stabil. Das Triebwerk läuft“ – các dữ liệu khác ổn, tàu bay vững, động cơ đang chạy) nhưng hình lại là ảnh 5 nhân viên NASA mặc vest cười tươi nhìn thẳng ống kính chụp ảnh lưu niệm, không đeo tai nghe hay nhìn màn hình. | Thay bằng phim/ảnh tư liệu nhân viên phòng điều khiển Houston đang đeo tai nghe theo dõi màn hình dữ liệu thật của Apollo 11. |
| 01:44–02:03 (tại 01:49, 01:55, 01:59) | nhẹ | Ghép 4 đoạn liên tiếp cùng một góc máy cửa sổ tàu Eagle suốt 20 giây tạo 3 điểm nhảy hình (jump cut) liền nhau và gây chùng nhịp hình ở đoạn cuối chương. | Chèn xen cảnh phòng điều khiển Houston / màn hình dữ liệu ở 01:49–01:54 hoặc 01:59–02:03 (giữ phim cửa sổ Eagle cho tiếng gốc `o03` đã khai `speaker_absent`) để tránh nối jump cut. |
| 02:04–02:08 | nhẹ | Đồ họa hiển thị `VERB 16 / NOUN 68` dùng sơ đồ nét vẽ vector trắng–đen phẳng đặt thành ô chữ nhật trắng gắt trên nền lưới tối, lộ đồ họa máy và lệch đồng bộ màu/hạt phim (chưa đạt luật dựng sa bàn áp dụng từ E005). | Dùng ảnh chụp thật DSKY cắt nền (như tư liệu ở 00:04), áp lớp phủ đồng bộ màu + hạt và chỉ dùng Remotion chiếu sáng số `16` và `68` trên ô hiển thị VERB/NOUN. |

### Đánh giá nhanh các hạng mục đạt tốt & sàn tư liệu
- **Âm thanh**: Nhạc nền êm dưới giọng Konrad, không lấn giọng; tắt sạch ở cả hai tiếng gốc `o02` (01:40–01:43, Charlie Duke) và `o03` (01:55–01:58, Buzz Aldrin); SFX tiết chế; hai đoạn tiếng gốc rõ ràng, phụ đề 2 dòng chuẩn (không ngoặc kép, tên người nói + năm đúng luật và đọc rõ).
- **Giọng đọc**: Khớp kịch bản và sổ duyệt phát âm (`Garman`, `MIT`, `Margaret Hamilton`, `Bales`, `Duke`, `Aldrin`, `Houston`, `Zwölfhundertzwei`, các số `2000`, `27`). Không nuốt chữ, lặp chữ hay vỡ tiếng.
- **Nhãn & logo**: Tên chương `Zwölfhundertzwei` đúng luật (không chữ „KAPITEL“ hay số chương); không có nhãn cấm („Symbolbild“, nhãn AI, chữ nguồn/credit); không có chú thích hình khó hiểu và hình tự rõ; logo R hiện liên tục từ 00:00 đến 02:08 không bị che.
- **Sàn tư liệu thật của E005**: Khoảng 57,5% (~74 s tư liệu thật có chuyển động / 128,8 s), khối minh họa dài nhất là 28 giây (00:36–01:03, dưới ngưỡng 30 s) — đạt sàn riêng của tập (từ khoảng 50–55%).

### Bảng chấm điểm (thang 100)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 20/25 | Tốt ở phần mở, cơ chế 1202, chuỗi chỉ huy và `o02`; trừ điểm ảnh 5 người cười (01:26) và lặp ảnh bộ nhớ thay vì Margaret Hamilton (01:09). |
| Âm thanh | 20/20 | Cân bằng tốt, nhạc tắt đúng chỗ trước và trong `o02`, `o03`, tiếng gốc rõ. |
| Chữ trên hình | 13/15 | Tên chương và phụ đề chuẩn; trừ lỗi nháy `DUKE` (01:15), tên chưa chọn hơi tối, nhãn `KEIN FACH FREI` hơi sát lời. |
| Chuyển động, điểm cắt, không rác tư liệu | 10/15 | Không rác băng hay cảnh <1 s; trừ nhiều jump cut cùng góc máy cửa sổ (00:14–00:35, 01:44–02:03), DSKY phẳng nền trắng (02:04) và mép cắt chân dung chưa đồng bộ. |
| Đúng thời đại, đúng vật | 14/15 | Đúng thời kỳ Apollo 11 và đúng thiết bị; trừ nhẹ 1 điểm do dùng ảnh mô-đun bộ nhớ cố định (core rope) làm nền minh họa phần bộ nhớ làm việc (RAM), dù cùng là phần cứng AGC. |
| Giọng đọc đúng | 10/10 | Chính xác, tự nhiên, khớp danh sách tên đã duyệt. |
| **Tổng** | **87/100** | |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
