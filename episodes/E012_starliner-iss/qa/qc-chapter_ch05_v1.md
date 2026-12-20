Đã xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch05_20261219-002654/video.mp4) (1280×720, 30 fps, 107,1 s — đọc qua khung trích 1 fps + tiếng) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch05_20261219-002654/audio.mp3) (107,1 s) của chương **ch05 – Die Thermoskanne** (Bình giữ nhiệt).

### Điểm đạt & kiểm tra nhanh
- **Âm thanh & giọng đọc**: Rất tốt. Giọng Konrad đọc khớp toàn bộ kịch bản `ch05`, không nuốt/lặp chữ, ngữ điệu câu hỏi ở `00:55–00:56` (*„Halten die Triebwerke den Heimweg aus?“*) tự nhiên; tên riêng (*Teflon, Boeing, Calypso, NASA, Wilmore, Williams, Harmony-Modul*) khớp `lexicon_ok.md`. Nhạc nền êm dưới giọng, không lấn, ngắt nhịp `[RẼ]` gọn quanh `00:57`. Chương không có O-Ton.
- **Thành phần khung**: Tên chương `Die Thermoskanne` (`00:00–00:03`) đúng luật (không `KAPITEL`/số chương); thanh dòng thời gian `Juli 2024 → August 2024` mảnh, gọn; **logo R** hiện liên tục suốt chương. Không có chú thích/thẻ thông tin (khớp danh sách).
- **Cấm SVG (từ E011+)**: Cảnh minh họa `00:20–00:26` dùng đồ họa 3D PNG, không có nét/hình tròn/hộp SVG phẳng, chủ thể cách đáy ≥ 180 px.
- **Cảnh kết `01:39–01:46`**: Hình `Calypso` gắn vào mô-đun `Harmony` sắc nét, đúng vật và khớp lời.
- **Lưu ý 10 cảnh chuyển từ ảnh ghép (`LƯU Ý ẢNH GHÉP v5.3`)**: Cả 10 cảnh (`s056`, `s056_b`, `s056_c`, `s056_d`, `s005_ch05`, `s057`, `s062`, `s016`, `s132_b`, `s010_ch05`) đều **xác nhận có lỗi nặng** trong bản render này.

---

### Bảng lỗi chi tiết

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:05 | **nặng** | (`s056`) Hình nền tên chương là cảnh OFT-2 diễn tập lùi 180 m khỏi ISS kèm bảng chữ tiếng Anh `DEMO 6` chiếm ~40% khung bên phải (vượt trần 15%), không khớp lời đang nói về van cấp chất ôxy hóa (*Oxidator-Ventil*). | Thay bằng cận cảnh tư liệu cụm van/động cơ Starliner hoặc mô hình 3D kỹ thuật 9router chuẩn cấu tạo van cấp chất ôxy hóa; loại bỏ bảng `DEMO 6`. |
| 00:06–00:09 | **nặng** | (`s056_b`) Rác tư liệu nghiêm trọng: toàn bộ khung là bảng đầu băng (slate) Boeing tháng 5/2019 chứa tên, SĐT và email liên hệ báo chí (chiếm ~70% khung, sai năm), không có hình vòng đệm Teflon hay cảnh thử động cơ. | Cắt bỏ hoàn toàn bảng đầu băng. Thay bằng cận cảnh mô hình 3D/tư liệu kỹ thuật vòng đệm Teflon khi lời nhắc *Teflon*, sau đó chuyển sang đoạn thử bắn động cơ thật. |
| 00:10–00:11 | nhẹ | Cảnh lắp ráp khoang Starliner năm 2019 khớp lời yếu (lời nói vòi phun bắn liên tiếp gây tích nhiệt), bị kẹp ngắn (2 s) giữa bảng đầu băng và họp báo. | Nối liền cảnh thử động cơ/minh họa 3D từ `00:06` hoặc đổi sang cảnh động cơ khai hỏa liên tục. |
| 00:12–00:17 | **nặng** | (`s056_c`) Hình họp báo NASA (người nói mấp máy môi, không O-Ton) không khớp lời ở câu then chốt: vòng đệm Teflon nóng lên, phồng ra, bị ép biến dạng và làm hẹp đường nhiên liệu. | Thay bằng tư liệu kiểm tra đúng vòng đệm hoặc mô hình 3D kỹ thuật (PNG nền trong qua 9router, đối chiếu tài liệu NASA/Boeing) minh họa vòng đệm trước và sau khi biến dạng nhiệt. |
| 00:18–00:19 | **nặng** | (`s056_d`) **LỖI NẶNG v5.9**: thanh dòng thời gian và chữ `Juli 2024` / `August 2024` đè trực tiếp lên mép dưới vỏ tàu Starliner (góc cận logo Boeing/cờ Mỹ của tư liệu lắp ráp 2019). | Đổi góc máy rộng/đẩy bố cục vỏ tàu lên hoàn toàn phía trên thanh chương, hoặc thay bằng cảnh khớp trực tiếp với *Treibstoff* (nhiên liệu) / đường ống. |
| 00:20–00:26 | nhẹ | Minh họa 3D PNG ống dẫn và bong bóng đạt chuẩn không SVG và thoáng đáy, nhưng vẽ kiểu van tay quay công nghiệp (*Handrad*) thay vì van điện từ nhỏ của tàu vũ trụ; chuyển động trong 7 s hơi tĩnh. | Cập nhật asset 3D sang dạng van điện từ tàu vũ trụ đúng thực tế (kèm `refs` tài liệu) và tăng nhẹ chuyển động dòng chất lỏng/bong bóng khí. |
| 00:27–00:31 | **nặng** | (`s005_ch05`) Màn hình theo dõi cảm biến cập trạm OFT-2 (LIDAR, đồ thị, chữ `LAUNCH AMERICA` chiếm toàn khung) không khớp lời về cụm `Hundehütten` được bọc cách nhiệt giữ ấm đường ống; vi phạm chữ tiếng Anh > 15% khung. | Thay bằng tư liệu cận cảnh cụm động cơ `doghouse` trên mô-đun dịch vụ Starliner hoặc mô hình 3D kỹ thuật thể hiện lớp bọc cách nhiệt và đường ống bên trong. |
| 00:32–00:37 | nhẹ | Hình kỹ sư đeo tai nghe ngồi cạnh máy in văn phòng khớp lời yếu ở đoạn giải thích ẩn dụ trung tâm của chương (*Thermoskanne* – bình giữ nhiệt giữ hơi nóng khi bắn liên hồi). | Thay bằng cảnh minh họa 3D/sa bàn nhiệt lượng tích tụ bên trong `Hundehütte` (ẩn dụ bình giữ nhiệt). |
| 00:38–00:43 | nhẹ | Lặp bối cảnh nhà xưởng lắp ráp Starliner 2019 (lần thứ 3 trong 43 giây, sau `00:10` và `00:18`); góc toàn cảnh xa không thấy các động cơ lớn nằm cạnh `Hundehütte`. | Đổi sang cận cảnh mô-đun dịch vụ Starliner cho thấy cụm động cơ lớn cạnh các hộp `doghouse` hoặc tiếp nối mô hình 3D. |
| 00:44–00:57 | **nặng** | (`s057`) Hình ảnh nhiếp ảnh gia/người xem đứng ngắm bầu trời và vệt khói phóng tên lửa không khớp lời then chốt về thử nghiệm động cơ đơn lẻ và việc chưa thử toàn bộ `Hundehütte` theo chu trình nhiệt thật trước chuyến bay. | Thay bằng tư liệu thử động cơ Starliner tại White Sands / trước chuyến bay, kết hợp hình kỹ thuật cấu tạo `Hundehütte`. |
| 00:44–00:57 | nhẹ | (`s057`) Cảnh ảnh kéo dài ~13,4–14 giây, vượt ngưỡng tối đa 12 giây/cảnh tư liệu, gây chùng nhịp. | Cắt chia thành 2–3 cảnh (mỗi cảnh ~4–5 s) khi thay tư liệu thử động cơ và câu hỏi chuyển đoạn `00:54–00:57`. |
| 00:58–01:04 | **nặng** | (`s062`) Sai vật: phi hành gia thao tác máy in 3D kim loại (`Metal 3D Printer` của ESA, có nhãn `Sealed Box` / `CLASS 4 LASER`) bên trong ISS, không phải đợt thử bắn động cơ Starliner gắn tại trạm sau 7 tuần. | Thay bằng tư liệu Starliner đang gắn tại ISS trong đợt thử động cơ ngày 27/7/2024 hoặc phòng điều khiển/tài liệu kỹ thuật NASA về kết quả thử 27/28 động cơ. |
| 01:05–01:08 | **nặng** | (`s016`) Sai giai đoạn: cảnh flycam tòa nhà lắp ráp/bãi phóng `ULA` trên mặt đất trước ngày phóng, không khớp lời báo kết quả thử lực đẩy động cơ Starliner trên quỹ đạo cuối tháng 7/2024. | Thay bằng hình Starliner gắn tại ISS cuối tháng 7/2024 hoặc tài liệu NASA/Boeing thể hiện kết quả thử lực đẩy. |
| 01:09–01:11 | **nặng** | (`s132_b`) Sai vật: cụm thiết bị khoa học nhiều ô tròn ngoài ISS (NICER) thay vì tàu Starliner `Calypso` mà lời đang nhắc; kèm **logo NASA** của nguồn tư liệu nằm ngay sát bên dưới/bên trái logo R của kênh. | Đổi sang tư liệu NASA/Boeing quay đúng tàu `Calypso` đang cập ISS; phóng cắt nếu nguồn có logo góc. |
| 01:12–01:13 | nhẹ | Ảnh chân dung PR cười tươi của Wilmore & Williams (2 s) hơi mang tính poster/studio (nền cờ Mỹ + Trái Đất) so với mạch điều tra; hơi ngắn. | Cân nhắc thay bằng ảnh tư liệu thật của hai phi hành gia trên ISS trong giai đoạn tháng 7–8/2024 (tự nhiên hơn, không cần quá nghiêm trọng). |
| 01:20–01:27 | nhẹ | Cảnh cận quan chức NASA mấp máy môi trong họp báo không có O-Ton kéo dài 8 s dưới đoạn mô tả rủi ro kỹ thuật (đốt phanh tái nhập khí quyển, tách mô-đun dịch vụ). | Xen kẽ mô hình 3D kỹ thuật hoặc tư liệu quỹ đạo minh họa thao tác đốt phanh/tách mô-đun dịch vụ thay vì giữ họp báo tắt tiếng 8 s. |
| 01:28–01:32 | **nặng** | (`s010_ch05`) Sai thời điểm chưa khai `stand_in`: tư liệu Starliner rời ISS không người lái ngày 6/9/2024 đặt trong chương tháng 7–8/2024; ngoài ra hình quay cận vòng/cửa ghép nối không thể hiện cảnh tàu rời xa không còn trạm ISS để chờ/nổ lại. | Dùng cảnh Starliner/ISS đúng giai đoạn tháng 7–8/2024 hoặc minh họa tàu đơn độc trên quỹ đạo; nếu bắt buộc giữ clip 6/9/2024 cho câu giải thích chung thì phải khai `stand_in` (và không gắn nhãn lên hình). |
| 01:33–01:38 | nhẹ | Cảnh cận quan chức NASA mấp máy môi không O-Ton (6 s) đặt dưới câu đẩy kịch tính (*„keinen zweiten Versuch“*); cảnh họp báo bị lặp 3 lần trong 25 s (`01:14`, `01:20`, `01:33`). | Thay bằng tư liệu thật của Wilmore và Williams trên ISS hoặc góc máy tàu Starliner ở quỹ đạo để tăng sức nặng cảm xúc. |

---

### Bảng điểm (theo `docs/qc-checklist.md` – Chương)
| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 4 / 25 | Hầu hết các đoạn kỹ thuật then chốt sai hình (`s056`, `s056_b`, `s056_c`, `s005_ch05`, `s057`, `s062`, `s016`, `s132_b`, `s010_ch05`). |
| Âm thanh | 19 / 20 | Nhạc dưới giọng, trộn sạch, nhịp nghỉ tốt, không O-Ton. |
| Chữ trên hình | 7 / 15 | Tên chương, thanh thời gian, logo R đúng; nhưng vướng lỗi nặng v5.9 đè vỏ tàu (`s056_d`) và nhiều bảng chữ tiếng Anh từ nguồn (`DEMO 6`, slate Boeing, `LAUNCH AMERICA`). |
| Chuyển động, điểm cắt, không rác tư liệu | 5 / 15 | Rác tư liệu nặng (`s056_b` slate + email/SĐT), logo NASA (`s132_b`), cảnh `s057` > 12 s, lặp bối cảnh lắp ráp 2019 ba lần. Không có cảnh < 1 s. |
| Đúng thời đại, đúng vật | 3 / 15 | Sai vật (`Metal 3D Printer`, NICER), sai giai đoạn (`ULA` bãi phóng, slate 2019, `s010_ch05` 6/9/2024 chưa khai `stand_in`). |
| Giọng đọc đúng | 10 / 10 | Khớp kịch bản, phát âm chuẩn theo `lexicon_ok.md`, ngữ điệu tự nhiên. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 48; LỖI NẶNG: 10
