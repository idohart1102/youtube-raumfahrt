### Báo cáo kiểm nháp chương `ch02` (Abstieg) — Tập E005

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch02_20261207-091353/video.mp4) (1280×720, 30 fps, 131,50 s) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch02_20261207-091353/audio.mp3) (131,53 s). Lưu ý giới hạn quan sát: hình được xem theo khung lấy mẫu từng giây (1 fps) nên không đo được chính xác phần mười giây ở điểm cắt ngắn (đã ghi rõ tại mốc 00:50, không đoán).

---

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:09 | nhẹ | Ngược trình tự phóng: 00:00–00:04 (đọc ngày/địa điểm) đã hiện tên lửa Saturn V bay cao trên trời, tới 00:05–00:09 (`Eine Saturn fünf hebt ab`) lại cắt lùi về cảnh tách cần tiếp liệu trên bệ phóng. | Đổi cảnh 00:00–00:04 sang toàn cảnh bệ phóng 39A / cần phóng lúc rời bệ, rồi đưa cảnh tên lửa bay lên vào 00:05–00:09 khớp câu `hebt ab`. |
| 00:17–00:20 | nhẹ | Mốc 00:17 chồng mờ (dissolve) lửng giữa mặt Mặt Trăng và vỏ tàu; 00:18–00:20 (~3 s) cận cảnh mảng vỏ kim loại tàu gần như đứng hình hoàn toàn, khó nhận ra động tác tách tàu Eagle khỏi Columbia. | Cắt bỏ đoạn đứng hình 00:18–00:20 hoặc thay bằng đoạn tư liệu Eagle tách/xoay trước cửa sổ Columbia có chuyển động rõ (nếu là ảnh tĩnh thì thêm chuyển động máy). |
| 00:31–00:46 | nhẹ | Cảnh cửa sổ mô-đun Eagle nhìn xuống Mặt Trăng kéo dài liên tục 16 giây (vượt mốc 12 s dễ gây chùng); từ 00:37–00:46 lời đã chuyển sang mất liên lạc và `Houston verliert die Daten der Fähre` nhưng hình vẫn giữ nguyên cửa sổ Mặt Trăng, tới 00:47 mới cắt về phòng điều khiển. | Cắt sang tư liệu phòng điều khiển Houston / màn hình dữ liệu sớm hơn từ khoảng 00:38–00:42 để khớp lời mất tín hiệu và ngắt chuỗi cảnh >12 s. |
| 00:50 | nhẹ | Cảnh cắt sang nhân viên phòng điều khiển (Gene Kranz) chỉ hiện đúng 1 khung lấy mẫu (khoảng ~1 s) giữa hai cảnh 00:49 và 00:51, tạo cảm giác chớp hình. Không đo được chính xác có dưới 1,0 s hay không từ hình 1 fps. | Kiểm tra thời lượng chính xác trong `edl.json` (bắt buộc ≥ 1,0 s); nên nới lên tối thiểu 2–2,5 s bằng cách lấy bớt phần cửa sổ ở 00:51–00:53. |
| 00:51–01:24 | nhẹ | Kéo dài 34 giây liên tiếp hoàn toàn bằng cùng một góc máy cửa sổ DAC của Eagle với 5 điểm nhảy hình cùng góc (01:02→01:03, 01:12→01:13, 01:17→01:18, 01:19→01:20); đoạn 01:13–01:17 quay lại khung cháy sáng giống hệt 00:51–01:02 tạo cảm giác lặp clip. Chỗ đánh lửa (`Dann zündet das Triebwerk`, 00:58–01:02) và bay lố 6,5 km (`rund sechseinhalb Kilometer weiter`, 01:13–01:19) không có nhịp hình tương ứng, gây chùng nhịp. | Chèn xen kẽ cảnh phòng điều khiển Houston hoặc sa bàn ngắn ở mốc đánh lửa (00:58–01:02) và mốc bay lố 6,5 km (01:13–01:19); tránh nhảy hình liên tiếp giữa hai đoạn cùng góc cửa sổ và tránh dùng lại đoạn cháy sáng giống 00:51–01:02. |
| 01:38–01:44 & 01:49–01:56 | nhẹ | Dùng lại cùng một góc cửa sổ tối đen, thanh giằng mờ nhòe không rõ chủ thể trong 7 giây (01:38–01:44) rồi lặp lại thêm 8 giây (01:49–01:56), đều vượt giới hạn 4 giây cho cảnh nhòe/khó nhận chủ thể. Đặc biệt ở câu đinh `„Es ist ein Zwölfhundertzwei.“` (01:49–01:56), vừa cắt từ bảng DSKY sang lại quay về khung đen mờ thay vì hiện mã `1202`. | Cắt ngắn cảnh cửa sổ tối xuống ≤ 3–4 s; ở 01:49–01:56 giữ tiếp bảng DSKY cho hiện số `1202` trên màn hình phải (hiện đang để trống) hoặc cắt sang cảnh phòng điều khiển Houston lúc nhận báo động. |
| 01:45–01:48 | nhẹ | Bảng DSKY dựng bằng đồ họa vector phẳng đen-trắng (lộ nét máy theo luật sa bàn từ E005) và ô màn hình số bên phải để đen trống suốt cảnh. | Thêm chất liệu/ánh sáng đồng bộ (hoặc dùng ảnh cắt nền DSKY thật + lớp phủ hạt/màu) và cho hiện mã `1202` khi lời đọc tới báo động. |
| 01:57–02:05 | nhẹ | Sơ đồ 4 người `GARMAN — BALES — KRANZ — DUKE` chạy đường nối xuôi từ trái sang phải (Garman → Duke) trong khi lời kể `In Houston schaut Bales auf seine Daten… Er fragt nach hinten` (Bales hỏi ngược về Garman); từ 01:59–02:05 hình đứng yên 6 giây không có điểm nhấn hướng hỏi ngược. | Làm nổi bật riêng Bales (01:57–02:01) rồi chạy mũi tên/đường sáng ngược từ `BALES` sang `GARMAN` ở 02:02–02:05 để khớp nghĩa `fragt nach hinten`. |

---

### Nhận xét nhanh theo từng tiêu chí

1. **Hình khớp lời, đúng lúc (17/25)**: Khớp tốt ở quỹ đạo Mặt Trăng (00:10–00:15), cửa sổ hướng xuống (00:26–00:30), so bản đồ miệng hố (01:03–01:11), Trái Đất hiện trong cửa sổ (01:25–01:29), sa bàn `LANDERADAR` + `≈ 900 M` (01:30–01:37), đèn `PROG` sáng đúng chữ `Warnlampe auf` (01:47), thẻ chuyển `5. JULI 1969` (02:07–02:11). Trừ điểm do các đoạn giữ cửa sổ quá dài bỏ lỡ nhịp lời ở 00:37–00:46, 00:58–01:02, 01:13–01:19 và cắt về khung đen mờ ở câu `Zwölfhundertzwei` (01:49–01:56).
2. **Âm thanh (19/20)**: Nhạc nền êm dưới giọng, không lấn giọng. Nhạc tắt sạch trước tiếng gốc `o10` (00:55–00:57) và vào lại mượt ở 00:58. Tiếng gốc `o10` rõ, nghe rõ câu gốc của Charlie Duke. SFX tiết chế. Chỉ hơi tiếc nhạc chạy đều qua cú bật đèn báo động (01:45) mà không nén/ngắt nhẹ nửa nhịp để tăng kịch tính.
3. **Chữ trên hình (15/15)**: Tên chương `Abstieg` (không có "KAPITEL"/số chương), rõ ràng. Phụ đề `o10` tối đa 2 dòng, không ngoặc kép, dòng `Charlie Duke · 1969` chỉ hiện ở khối đầu, cỡ chữ đọc tốt trên điện thoại, dịch sát bản gốc. Nhãn `LANDERADAR`, `≈ 900 M`, tên sơ đồ và thẻ `5. JULI 1969` gọn, không chép lời. Không có chữ nguồn/credit, không nhãn AI/Symbolbild. Logo chữ **R** góc phải trên xuất hiện liên tục từ 00:00 đến 02:11, không bị chữ đè. Không có chú thích hình khó hiểu (đúng khai báo).
4. **Chuyển động, điểm cắt, không rác tư liệu (7/15)**: Không có nhiễu băng VHS, bảng đo phim, viền đen 4:3 hay logo đài khác. Tuy nhiên bị trừ mạnh do chuỗi cửa sổ Eagle lặp góc máy kéo dài (16 s ở 00:31–00:46 và 34 s nhảy hình 5 lần ở 00:51–01:24), hai đoạn khung tối đen mờ 7 s + 8 s (01:38–01:44, 01:49–01:56), đoạn đứng hình 00:18–00:20 và cú cắt chớp ~1 s ở 00:50.
5. **Đúng thời đại, đúng vật (14/15)**: Toàn bộ tư liệu quay (Saturn V, Mặt Trăng, phim 16mm cửa sổ Eagle, phòng điều khiển Houston 1969) và tạo hình minh họa (mô hình 3D Eagle, sơ đồ DSKY, ảnh thật 4 nhân vật Garman/Bales/Kranz/Duke) đều đúng thời đại 1969 và đúng vật. Tỉ lệ tư liệu thật của chương ước khoảng ~76% (vượt xa sàn riêng 55% / 50% của tập E005). Trừ nhẹ 1 điểm do DSKY 01:45–01:48 còn hơi phẳng nét vector.
6. **Giọng đọc đúng (10/10)**: Đọc chuẩn, tròn chữ, đúng nhịp tiếng Đức tự nhiên xuyên suốt chương; không nuốt chữ, không lặp chữ, không vỡ tiếng. Mọi tên riêng và số (`Saturn fünf`, `Neil Armstrong`, `Buzz Aldrin`, `Michael Collins`, `Eagle`, `Columbia`, `Houston`, `Zwölfhundertzwei`, `Bales`, `16. Juli 1969`, `900 Meter`) khớp hoàn toàn với kịch bản và bảng tên đã duyệt `qa/lexicon_ok.md`.

---

### Bảng tổng điểm
- Hình khớp lời, đúng lúc: **17 / 25**
- Âm thanh: **19 / 20**
- Chữ trên hình: **15 / 15**
- Chuyển động, điểm cắt, không rác tư liệu: **7 / 15**
- Đúng thời đại, đúng vật: **14 / 15**
- Giọng đọc đúng: **10 / 10**
- **Tổng: 82 / 100**

KẾT LUẬN: ĐẠT; ĐIỂM: 82; LỖI NẶNG: 0
