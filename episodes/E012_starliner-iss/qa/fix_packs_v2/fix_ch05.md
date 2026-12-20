# Sửa nội dung vòng 2 theo phiếu QC — ch05 (E012)

## Nhiệm vụ
Đọc phiếu QC bên dưới và `catalog_v2.md` (CHỈ chứa tư liệu sạch chưa dùng).
Xuất DUY NHẤT một khối ` ```json ... ``` ` dạng `{"<scene_id>": <object cảnh mới HOẶC mảng object nếu tách>}` cho các cảnh bị **lỗi nặng** (và lỗi nhẹ dễ sửa như bỏ thẻ sai, thêm `EDT`, chỉnh `anchor`/`y`).
### Luật BẮT BUỘC:
1. **CHỈ chọn clip/ảnh từ `catalog_v2.md`** (hoặc giữ nguyên clip/ảnh cũ và chỉ sửa `anchor`/`hero`/`infocard`/`in`). Đảm bảo `in + dur <= end` của shot/group và `in + dur <= thật - 0.12`.
2. **KHÔNG thêm `stand_in` vào cảnh có tên riêng trong câu lời** (F4 v5.2 chặn: NASA, ISS, Boeing, SpaceX, Starliner, Calypso, Wilmore, Williams, Crew-9, Artemis, CNN, Teflon, Oberpfaffenhofen...). Đặt `year` bằng đúng năm của nguồn trong `catalog_v2.md`.
3. **KHÔNG dùng `reuse_ok`**, **KHÔNG dùng `kind: "oton"`**, **KHÔNG dùng SVG**, **KHÔNG dùng `P11-P17`**.
4. **Cảnh bị lỗi `v5.9` chữ đè chủ thể:** nếu là `hero` trên `s002_ch00` đổi `pos` sang `"bl"` (chỉ hỗ trợ `"bl"` hoặc `"tl"`). Nếu là `s011_ch01` cutout Starliner đáy < 180px, nâng `y` của layer chủ thể lên (giảm `y`, vd `0.38`) hoặc giảm `w`/`scale`. Nếu là `infocard` đè người/tàu (`s010_ch02`, `s108`, ...), bỏ `infocard` hoặc sửa text (`20. Mai 2022`).
5. **Cảnh mở chương** phải dài ≥ 3.2s. Cảnh tách mới đặt `at` = số giây chính xác (nằm trong khoảng `[start+1.6, end-1.6]`), `id = orig_id + "_r2"`.
6. **KHÔNG ghi file, KHÔNG chạy Bash, KHÔNG read_file ảnh/video.**

## Các cảnh hiện tại của chương ch05
- `s056` (`477.43-483.40`, dur=`5.97s`): `{"id": "s056", "ch": "ch05", "at": "ch05_1", "kind": "clip", "year": 2022, "src": "F13", "in": 244.05}`
- `s056_b` (`483.40-487.60`, dur=`4.20s`): `{"id": "s056_b", "ch": "ch05", "at": 483.4, "kind": "clip", "year": 2019, "src": "F08", "in": 4.05}`
- `s109` (`487.60-489.40`, dur=`1.80s`): `{"id": "s109", "ch": "ch05", "at": 487.6, "kind": "clip", "year": 2019, "src": "F09", "in": 29.1, "stand_in": "Starliner Servicemodul von unten, Montage 2019"}`
- `s056_c` (`489.40-495.40`, dur=`6.00s`): `{"id": "s056_c", "ch": "ch05", "at": 489.4, "kind": "clip", "year": 2024, "src": "F14", "in": 181.55, "stand_in": "Kontrollraum Heißfeuertest Servicemodul 2019"}`
- `s056_d` (`495.40-497.83`, dur=`2.43s`): `{"id": "s056_d", "ch": "ch05", "at": 495.4, "kind": "clip", "year": 2019, "src": "F09", "in": 14.98, "stand_in": "Starliner Kapsel über Servicemodul, Montage 2019"}`
- `s002_ch05` (`497.83-504.00`, dur=`6.17s`): `{"id": "s002_ch05", "ch": "ch05", "at": "ch05_1:Zugleich", "kind": "illus", "year": 2024, "illus": {"method": "c", "layers": [{"img": "e012_bg_studio_dark", "role": "bg", "x": 0.5, "y": 0.5, "w": 1.0}, {"img": "e012_oxline_vapor_bubbles_3d", "role": "subject", "x": 0.5, "y": 0.42, "w": 0.62}]}, "illus_method": "c", "illus_reason": "Oxy hóa bay hơi thành bọt khí trong ống, không có tư liệu; mặt cắt 3D ống dẫn có bọt khí."}`
- `s005_ch05` (`504.00-508.97`, dur=`4.97s`): `{"id": "s005_ch05", "ch": "ch05", "at": "ch05_2", "kind": "clip", "year": 2024, "src": "F01", "in": 249.05}`
- `s004_ch05` (`508.97-512.80`, dur=`3.83s`): `{"id": "s004_ch05", "ch": "ch05", "at": "ch05_2:Beim", "kind": "clip", "year": 2019, "src": "F08", "in": 132.05}`
- `s004_ch05_b` (`512.80-515.80`, dur=`3.00s`): `{"id": "s004_ch05_b", "ch": "ch05", "at": 512.8, "kind": "clip", "year": 2019, "src": "F08", "in": 136.45}`
- `s061` (`515.80-521.60`, dur=`5.80s`): `{"id": "s061", "ch": "ch05", "at": "ch05_2:Die#6", "kind": "clip", "year": 2019, "src": "F09", "in": 19.3}`
- `s057` (`521.60-535.00`, dur=`13.40s`): `{"id": "s057", "ch": "ch05", "at": "ch05_3", "kind": "still", "year": 2024, "img": "I04", "motion": "in"}`
- `s062` (`535.00-542.82`, dur=`7.82s`): `{"id": "s062", "ch": "ch05", "at": "ch05_4", "kind": "clip", "year": 2024, "src": "F17", "in": 47.41}`
- `s016` (`542.82-546.80`, dur=`3.98s`): `{"id": "s016", "ch": "ch05", "at": 542.82, "kind": "clip", "year": 2024, "src": "F05", "in": 10.61}`
- `s132_b` (`546.80-549.82`, dur=`3.02s`): `{"id": "s132_b", "ch": "ch05", "at": 546.8, "kind": "clip", "year": 2025, "src": "F18", "in": 61.2}`
- `s008_ch00` (`549.82-551.83`, dur=`2.01s`): `{"id": "s008_ch00", "ch": "ch05", "at": 549.82, "kind": "still", "year": 2024, "img": "I08", "motion": "in", "anchor": {"x": 0.5, "y": 0.15}}`
- `s008_ch05` (`551.83-557.83`, dur=`6.00s`): `{"id": "s008_ch05", "ch": "ch05", "at": "ch05_5", "kind": "clip", "year": 2024, "src": "F14", "in": 376.8}`
- `s009_ch05` (`557.83-565.13`, dur=`7.30s`): `{"id": "s009_ch05", "ch": "ch05", "at": "ch05_5:Unklar", "kind": "clip", "year": 2024, "src": "F14", "in": 5.0}`
- `s010_ch05` (`565.13-570.47`, dur=`5.33s`): `{"id": "s010_ch05", "ch": "ch05", "at": "ch05_5:Bei#3", "kind": "clip", "year": 2024, "src": "F15", "in": 1219.55}`
- `s011_ch05` (`570.47-576.30`, dur=`5.83s`): `{"id": "s011_ch05", "ch": "ch05", "at": "ch05_5:Mit", "kind": "clip", "year": 2024, "src": "F14", "in": 360.0}`
- `s016_ch01` (`576.30-584.53`, dur=`8.23s`): `{"id": "s016_ch01", "ch": "ch05", "at": "ch05_6", "kind": "still", "year": 2024, "img": "I03", "motion": "out"}`

## Phiếu QC gốc (`qc-chapter_ch05_v1.md`)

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
