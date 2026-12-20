# Sửa nội dung vòng 2 theo phiếu QC — ch10 (E012)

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

## Các cảnh hiện tại của chương ch10
- `s001_ch10` (`1132.33-1141.57`, dur=`9.23s`): `{"id": "s001_ch10", "ch": "ch10", "at": "ch10_1", "kind": "clip", "year": 2024, "src": "F15", "in": 616.55}`
- `s002_ch10` (`1141.57-1145.80`, dur=`4.23s`): `{"id": "s002_ch10", "ch": "ch10", "at": "ch10_1:Die#3", "kind": "clip", "year": 2024, "src": "F05", "in": 191.0}`
- `s003_ch10` (`1145.80-1151.00`, dur=`5.20s`): `{"id": "s003_ch10", "ch": "ch10", "at": "ch10_1:Der#3", "kind": "clip", "year": 2024, "src": "F20", "in": 57.38}`
- `s059` (`1151.00-1157.37`, dur=`6.37s`): `{"id": "s059", "ch": "ch10", "at": "ch10_2", "kind": "clip", "year": 2025, "src": "F24", "in": 39.85}`
- `s060` (`1157.37-1169.20`, dur=`11.83s`): `{"id": "s060", "ch": "ch10", "at": "ch10_2:Nach", "kind": "clip", "year": 2024, "src": "F15", "in": 900.0}`
- `s006_ch10` (`1169.20-1176.17`, dur=`6.97s`): `{"id": "s006_ch10", "ch": "ch10", "at": "ch10_3", "kind": "clip", "year": 2024, "src": "F21", "in": 138.92}`
- `s007_ch10` (`1176.17-1184.43`, dur=`8.27s`): `{"id": "s007_ch10", "ch": "ch10", "at": "ch10_3:Um", "kind": "clip", "year": 2024, "src": "F01", "in": 744.5}`
- `s008_ch10` (`1184.43-1191.27`, dur=`6.83s`): `{"id": "s008_ch10", "ch": "ch10", "at": "ch10_4", "kind": "clip", "year": 2023, "src": "F26", "in": 190.15}`
- `s035` (`1191.27-1198.63`, dur=`7.37s`): `{"id": "s035", "ch": "ch10", "at": "ch10_4:Airbus", "kind": "clip", "year": 2023, "src": "F26", "in": 136.2}`
- `s010_ch10` (`1198.63-1202.97`, dur=`4.33s`): `{"id": "s010_ch10", "ch": "ch10", "at": "ch10_4:Beim", "kind": "clip", "year": 2023, "src": "F26", "in": 183.0}`
- `s036` (`1202.97-1212.83`, dur=`9.87s`): `{"id": "s036", "ch": "ch10", "at": "ch10_4:Vergleichen", "kind": "clip", "year": 2023, "src": "F26", "in": 5.0, "era_ok": true}`
- `s012_ch10` (`1212.83-1217.57`, dur=`4.73s`): `{"id": "s012_ch10", "ch": "ch10", "at": "ch10_5", "kind": "clip", "year": 2025, "src": "F24", "in": 300.5}`
- `s037` (`1217.57-1223.13`, dur=`5.57s`): `{"id": "s037", "ch": "ch10", "at": "ch10_5:Wilmore#2", "kind": "clip", "year": 2025, "src": "F24", "in": 5.0}`
- `s014_ch10` (`1223.13-1231.43`, dur=`8.30s`): `{"id": "s014_ch10", "ch": "ch10", "at": "ch10_6", "kind": "clip", "year": 2025, "src": "F19", "in": 97.5}`
- `s015_ch10` (`1231.43-1237.80`, dur=`6.37s`): `{"id": "s015_ch10", "ch": "ch10", "at": "ch10_6:Sie", "kind": "clip", "year": 2024, "src": "F16", "in": 329.0}`
- `s038` (`1237.80-1242.57`, dur=`4.77s`): `{"id": "s038", "ch": "ch10", "at": "ch10_7", "kind": "clip", "year": 2024, "src": "F03", "in": 422.55}`
- `s017_ch10` (`1242.57-1246.37`, dur=`3.80s`): `{"id": "s017_ch10", "ch": "ch10", "at": "ch10_7:Rund", "kind": "clip", "year": 2024, "src": "F02", "in": 2.85}`
- `s127` (`1246.37-1255.97`, dur=`9.60s`): `{"id": "s127", "ch": "ch10", "at": 1246.37, "kind": "clip", "year": 2025, "src": "F22", "in": 38.95}`
- `s039` (`1255.97-1263.56`, dur=`7.59s`): `{"id": "s039", "ch": "ch10", "at": "ch10_8:Aber", "kind": "clip", "year": 2024, "src": "F21", "in": 42.07}`
- `s039_p2` (`1263.56-1271.74`, dur=`8.18s`): `{"id": "s039_p2", "ch": "ch10", "at": 1263.56, "kind": "clip", "year": 2025, "src": "F23", "in": 42.6}`
- `s039_p3` (`1271.74-1280.53`, dur=`8.79s`): `{"id": "s039_p3", "ch": "ch10", "at": 1271.74, "kind": "clip", "year": 2024, "src": "F15", "in": 630.1}`

## Phiếu QC gốc (`qc-chapter_ch10_v1.md`)

Báo cáo chấm nháp chương **ch10 — "Nach heutigem Stand"** (tập E012), kiểm tra trực tiếp trên [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch10_20261219-004309/video.mp4) (1280×720, 30 fps, 148,20 s / 02:28) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch10_20261219-004309/audio.mp3) (48 kHz stereo, 148,20 s). Đã xem toàn bộ hình và nghe toàn bộ tiếng.

### Nhận xét chung
- **Xác nhận 10/10 cảnh chuyển từ ảnh ghép v5.3**: Tất cả các lỗi trong danh sách handoff đều tồn tại trên bản dựng (riêng `s039_p2` có điểm đính chính nhỏ: **logo R có mặt** ở góc trên phải, không bị mất, nhưng bị chữ telemetry của phim nguồn chồng ngay bên dưới). Ngoài ra phát sinh thêm lỗi nặng ở cảnh kết `02:04–02:10` (dùng nhầm Falcon 9 và lặp clip).
- **Giọng đọc & âm thanh**: Rất tốt. Toàn bộ lời đọc khớp 100% kịch bản, tên riêng và thuật ngữ (`Starliner-1`, `ISS`, `Airbus`, `Bremen`, `ArianeGroup`, `Lampoldshausen`, `Artemis eins`, `Butch Wilmore`, `Suni Williams`, `Calypso`) đều đọc đúng theo `lexicon_ok.md`. Chương không có tiếng gốc (O-Ton).
- **Logo R & chữ nền tảng**: Tên chương `Nach heutigem Stand` (00:00–00:02) đúng luật (không `KAPITEL`, không số chương). Thanh dòng thời gian `2026 → 2028` đúng mốc. Không có nhãn `Symbolbild`, `KI-Illustration` hay chữ báo AI. Logo R hiện liên tục từ 00:00 đến 02:27.

### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:08 (`s001_ch10`) | nặng | Sai sự kiện/năm: hình là phòng điều khiển lúc Starliner tách trạm năm 2024, trong khi lời nói NASA cắt giảm hợp đồng từ 6 xuống 4 chuyến vào mùa thu năm 2025. | Thay bằng trang thông báo sửa hợp đồng NASA–Boeing năm 2025 (có chuyển động camera nhẹ) hoặc tư liệu liên quan đúng năm và chỉnh năm sự kiện trong hồ sơ cảnh. |
| 00:13–00:18 (`s003_ch10`) | nặng | Sai tàu hoàn toàn: hình là tên lửa Falcon 9 + tàu Crew Dragon của SpaceX phóng Crew-9 có người năm 2024, trong khi lời nói chuyến Starliner tiếp theo chỉ chở hàng, không chở người. | Thay bằng tư liệu Starliner trên Atlas V (khai `stand_in` nếu dùng chuyến cũ minh họa tương lai) hoặc thông báo NASA về chuyến Starliner chở hàng không người lái. |
| 00:19–00:24 (`s059`) | nặng | Hình không khớp lời ở nội dung kỹ thuật then chốt: hình là Suni Williams nói tại họp báo sau Crew-9, trong khi lời nói Boeing cải thiện tấm chắn nhiệt cụm che động cơ (*Hundehütten*) và đổi vật liệu/cấu trúc gioăng van. | Thay bằng ảnh kỹ thuật NASA/Boeing đúng cụm che động cơ và gioăng van, hoặc cảnh sa bàn/PNG 3D 9router mô tả hai bộ phận này. |
| 00:25–00:36 (`s060`) | nặng | Sai sự kiện/năm chưa khai `stand_in` và cảnh quá tối/đứng hình: hình là Starliner CFT rời ISS ngày 6/9/2024, trong khi lời nói kế hoạch Starliner-1 năm 2027 kiểm chứng gioăng mới; cảnh kéo dài ~12 s cực tối, gần như đứng yên và không nhìn rõ tàu. | Khai `stand_in` vì nói kế hoạch tương lai; đổi sang góc quay Starliner rõ nét hơn (có chuyển động mượt) hoặc chia làm 2 cảnh để tránh chùng nhịp 12 s. |
| 00:37–00:43 (`s006_ch10`) | nặng | Sai tàu hoàn toàn: hình cận cảnh phóng tàu Crew Dragon của SpaceX trên tên lửa Falcon 9, trong khi lời nói tàu Starliner (*die Kapsel*) có thể chở người trở lại sớm nhất năm 2028. | Thay bằng tư liệu phóng/bay của Starliner CFT trên tên lửa Atlas V; khai `stand_in`. |
| 00:44–00:51 | nhẹ | Sắc thái hình hơi lệch lời: lời nói ISS sắp ngừng hoạt động năm 2030 và cửa sổ cho Starliner thu hẹp, nhưng hình là phi hành đoàn cười nói trong lễ rung chuông bàn giao chỉ huy. | Đổi sang cảnh ngoại thất ISS hoặc cảnh Starliner neo tại trạm có sắc thái điềm tĩnh hơn. |
| 00:51–00:52 | nhẹ | Nhạc nền không tắt/hạ rõ trước dấu chuyển mạch `[RẼ]` sang đoạn về mô-đun dịch vụ châu Âu (Orion ESM). | Tạo khoảng ngắt/hạ nhạc nền khoảng 1–1,5 s tại mốc 00:51 rồi cho vào lại nhẹ khi mở câu 00:52. |
| 00:52–01:20 | nhẹ | Lặp góc máy & jump cut: 4 cảnh liên tiếp suốt 29 s đều dùng chung 1 góc máy cố định trên cao xuống phòng sạch thử nghiệm cánh pin, tạo jump cut ở 00:59, 01:06, 01:11; riêng 00:59–01:05 lời nhắc 24 động cơ ArianeGroup nhưng hình vẫn chỉ là cánh pin. | Xen kẽ các góc quay cận/trung cảnh khác nhau của mô-đun Orion ESM tại Bremen và động cơ đẩy/nhà máy thử nghiệm Lampoldshausen. |
| 01:06–01:10 (`s010_ch10`) | nặng | Sai sứ mệnh, sai năm và sai giai đoạn hoạt động: lời khẳng định mô-đun hoạt động đúng kế hoạch trong chuyến bay Artemis I năm 2022, nhưng hình vẫn là cảnh thử nghiệm cánh pin Artemis II năm 2023 trên mặt đất trong phòng sạch. | Thay bằng tư liệu bay thật của Artemis I năm 2022 (ưu tiên cảnh tàu Orion và mô-đun dịch vụ châu Âu đang hoạt động trong không gian). |
| 01:45–01:49 (`s038`) | nặng | Sai giai đoạn sự kiện: lời kết nhắc đến biên bản những phút tiếp cận ngay trước trạm ISS trong báo cáo NASA, nhưng hình là cảnh phóng Starliner CFT từ mặt đất. | Thay bằng cảnh Starliner CFT tiếp cận ISS ngày 6/6/2024 hoặc trang báo cáo NASA thực tế (tháng 2/2026) ghi diễn biến tiếp cận trạm, có chuyển động camera nhẹ. |
| 01:50–01:53 (`s017_ch10`) | nặng | Sai người & sai sự kiện: lời kể Butch Wilmore lái tàu bằng tay cách ISS khoảng 200 m, nhưng hình là Suni Williams đang mặc đồ chuẩn bị trước chuyến bay trên mặt đất. | Thay bằng tư liệu Starliner CFT tiếp cận ISS ngày 6/6/2024 hoặc ảnh Wilmore điều khiển tàu trong khoang/mô phỏng đúng ngữ cảnh (khai `stand_in` nếu là mô phỏng). |
| 01:50–01:53 (`s017_ch10`) | nặng | **LỖI NẶNG v5.9**: Mốc `2028` của thanh dòng thời gian chương đè trực tiếp lên áo trắng của kỹ thuật viên (chủ thể) và bị mờ, khó đọc. | Khi đổi sang cảnh mới theo mục trên, chọn khung có vùng trống tối ở góc dưới phải hoặc thêm dải tối mờ nhẹ dưới đáy khung. |
| 01:54–02:03 (`s127`) | nặng | **LỖI NẶNG CẤM SVG (E011+)**: Toàn bộ sơ đồ tiếp cận ISS (`KEEP OUT SPHERE`) dùng đồ họa nét phẳng 2D / SVG thay vì PNG 3D 9router hoặc ảnh thật NASA/ESA tách nền; đồng thời toàn bộ chữ trên sơ đồ là tiếng Anh (`KEEP OUT SPHERE`, `WAYPOINT 1`, `WAYPOINT 2`, `CONTACT`) thay vì tiếng Đức và giữ tĩnh 10 s. | Dựng lại bằng tư liệu thật đúng lần tiếp cận hoặc sa bàn PNG nền trong (mô hình 3D 9router / ảnh thật NASA tách nền), chuyển toàn bộ nhãn sang tiếng Đức và không kéo tĩnh sang đoạn CTA 01:57–02:03. |
| 01:54–02:03 (`s127`) | nặng | **LỖI NẶNG v5.9**: Biểu tượng tàu Starliner ở dưới đáy sơ đồ nằm sát/chạm trực tiếp thanh dòng thời gian chương, cách đáy thấp hơn rất nhiều so với mức tối thiểu 180 px. | Nâng toàn bộ chủ thể tàu và sơ đồ lên cao hơn sao cho mép dưới chủ thể cách đáy khung ít nhất 180 px. |
| 01:55–02:09 | nhẹ | Nhạc nền dâng hơi lớn dưới giọng đọc ở câu kết/CTA cuối (giọng vẫn nghe rõ nhưng hơi bí). | Hạ nhạc nền thêm 2–3 dB trong khoảng 01:55–02:09, sau đó mới đẩy dần lên từ 02:10 khi dứt lời đọc. |
| 02:04–02:10 | nặng | Sai tàu & lặp clip: đoạn kết tập phim về Starliner lại dùng cảnh SpaceX Falcon 9 trên bệ phóng, đồng thời lặp lại clip từ `00:13–00:18`. | Thay bằng cảnh Starliner hoặc toàn cảnh ISS/Trái Đất (không lặp clip đã dùng trong chương). |
| 02:11–02:18 (`s039_p2`) | nặng | **LỖI NẶNG v5.9**: Các dòng chữ telemetry góc dưới phải (`FOV 01.1`, `HFOV...`, `RNG...`) và vòng tròn reticle góc dưới trái lọt thẳng vào dải 40 px sát đáy. | Phóng to/cắt gọn (crop) bỏ toàn bộ viền chữ telemetry 4 góc, chỉ giữ đốm sáng của tàu và nền mây, hoặc thay bằng cảnh Starliner đáp dù sạch hơn. |
| 02:11–02:18 (`s039_p2`) | nặng | Rác tư liệu đè dưới Logo R: chữ/số telemetry của phim nguồn (`21:49...`, `ERRO...`, `FOCUS`, `IRIS`) nằm chồng trực tiếp ngay bên dưới Logo R ở góc trên phải. *(Đính chính handoff: Logo R **có mặt**, không bị mất).* | Xử lý cùng lúc bằng cách crop bỏ toàn bộ dải telemetry ở góc trên phải hoặc đổi clip sạch. |
| 02:19–02:27 | nhẹ | Vùng End Screen cuối (18 s cuối, 02:11–02:28) không phải nền tối trống chỉ có logo R theo thiết kế; riêng 02:19–02:27 lặp lại y nguyên clip phòng điều khiển sáng đầy màn hình của `s001_ch10` (00:00–00:08), dễ gây rối khi gắn thẻ End Screen. | Làm tối mờ (dim) hoặc chuyển sang nền tối trống đúng thiết kế End Screen (chỉ giữ logo R) trong 15–18 s cuối, không lặp lại clip `s001_ch10`. |

### Chấm điểm theo thang 100 (`docs/qc-checklist.md` — mục Chương)
- **Hình khớp lời, đúng lúc**: **6 / 25** *(nhiều cảnh sai tàu, sai người, sai sự kiện then chốt)*.
- **Âm thanh**: **17 / 20** *(nhạc sạch, giọng rõ; chỉ trừ nhẹ vì không tắt trước `[RẼ]` và dâng hơi cao ở CTA cuối)*.
- **Chữ trên hình & đồ họa v5.9 / Cấm SVG**: **3 / 15** *(dính lỗi cấm SVG, chủ thể chạm thanh chương, mốc 2028 đè chủ thể, chữ lọt 40 px đáy, chữ nguồn đè dưới logo R, chữ tiếng Anh trong sơ đồ)*.
- **Chuyển động, điểm cắt, không rác tư liệu**: **5 / 15** *(cảnh `s060` 12 s tối gần như đứng hình; 29 s phòng sạch lặp 1 góc máy jump cut; rác OSD telemetry ở `s039_p2`; lặp clip Falcon 9 và Mission Control; End Screen chưa để nền tối trống)*.
- **Đúng thời đại, đúng vật**: **3 / 15** *(3 cảnh dùng nhầm Falcon 9/Crew Dragon cho Starliner; sai sứ mệnh Artemis I/II; sai năm hợp đồng và Starliner-1)*.
- **Giọng đọc đúng**: **10 / 10** *(chuẩn xác, khớp kịch bản và `lexicon_ok.md`, không lỗi phát âm hay kỹ thuật)*.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 44; LỖI NẶNG: 14
