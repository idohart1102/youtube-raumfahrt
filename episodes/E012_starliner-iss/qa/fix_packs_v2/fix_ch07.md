# Sửa nội dung vòng 2 theo phiếu QC — ch07 (E012)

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

## Các cảnh hiện tại của chương ch07
- `s045` (`709.70-719.77`, dur=`10.07s`): `{"id": "s045", "ch": "ch07", "at": "ch07_1", "kind": "clip", "year": 2024, "src": "F27", "in": 200.0}`
- `s116` (`719.77-726.77`, dur=`7.00s`): `{"id": "s116", "ch": "ch07", "at": "o05", "kind": "clip", "year": 2024, "src": "F29", "in": 163.28, "stand_in": "Kontrollraum Houston, CFT Juni 2024 (Funkspruch 31.08.2024 ohne Kamerabild)"}`
- `s117` (`726.77-732.63`, dur=`5.86s`): `{"id": "s117", "ch": "ch07", "at": 726.77, "kind": "still", "year": 2024, "img": "P01", "motion": "in", "stand_in": "Butch Wilmore an Bord der ISS, Juni 2024"}`
- `s046` (`732.63-736.83`, dur=`4.20s`): `{"id": "s046", "ch": "ch07", "at": "ch07_2", "kind": "clip", "year": 2024, "src": "F01", "in": 650.0}`
- `s058` (`736.83-751.83`, dur=`15.00s`): `{"id": "s058", "ch": "ch07", "at": "ch07_2:Die#4", "kind": "clip", "year": 2024, "src": "F27", "in": 400.0}`
- `s021_ch07` (`751.83-756.70`, dur=`4.87s`): `{"id": "s021_ch07", "ch": "ch07", "at": "ch07_3", "kind": "clip", "year": 2024, "src": "F15", "in": 1200.0}`
- `s022_ch07` (`756.70-764.03`, dur=`7.33s`): `{"id": "s022_ch07", "ch": "ch07", "at": "ch07_3:Eine", "kind": "clip", "year": 2024, "src": "F28", "in": 97.9, "stand_in": "ISS-Andockring aus CFT-Kamerafeed Juni 2024, nicht das Abdocken"}`
- `s023_ch07` (`764.03-767.60`, dur=`3.57s`): `{"id": "s023_ch07", "ch": "ch07", "at": "ch07_3:Suni", "kind": "still", "year": 2024, "img": "I16"}`
- `s118` (`767.60-772.47`, dur=`4.87s`): `{"id": "s118", "ch": "ch07", "at": "o06", "kind": "clip", "year": 2019, "src": "F08", "in": 139.92}`
- `s025_ch07` (`772.47-777.03`, dur=`4.57s`): `{"id": "s025_ch07", "ch": "ch07", "at": "ch07_4", "kind": "clip", "year": 2024, "src": "F16", "in": 244.5}`
- `s008` (`777.03-784.20`, dur=`7.17s`): `{"id": "s008", "ch": "ch07", "at": "ch07_4:Dann", "kind": "clip", "year": 2024, "src": "F15", "in": 2105.0}`
- `s027_ch07` (`784.20-788.30`, dur=`4.10s`): `{"id": "s027_ch07", "ch": "ch07", "at": "ch07_4:Für", "kind": "clip", "year": 2024, "src": "F29", "in": 158.61}`
- `s023` (`788.30-792.67`, dur=`4.37s`): `{"id": "s023", "ch": "ch07", "at": "ch07_4:Es", "kind": "clip", "year": 2024, "src": "F15", "in": 5.0}`
- `s029_ch07` (`792.67-798.53`, dur=`5.87s`): `{"id": "s029_ch07", "ch": "ch07", "at": "ch07_4:Mit", "kind": "clip", "year": 2024, "src": "F15", "in": 1206.0}`
- `s030_ch07` (`798.53-803.57`, dur=`5.03s`): `{"id": "s030_ch07", "ch": "ch07", "at": "ch07_5", "kind": "clip", "year": 2024, "src": "F16", "in": 354.9}`
- `s033` (`803.57-808.57`, dur=`5.00s`): `{"id": "s033", "ch": "ch07", "at": "ch07_5:Airbags", "kind": "still", "year": 2024, "img": "I28", "motion": "in"}`
- `s032_ch07` (`808.57-814.43`, dur=`5.87s`): `{"id": "s032_ch07", "ch": "ch07", "at": "ch07_5:Die", "kind": "still", "year": 2024, "img": "I05"}`
- `s033_ch07` (`814.43-815.83`, dur=`1.40s`): `{"id": "s033_ch07", "ch": "ch07", "at": "ch07_6", "kind": "clip", "year": 2024, "src": "F27", "in": 185.0}`
- `s024` (`815.83-820.60`, dur=`4.77s`): `{"id": "s024", "ch": "ch07", "at": "ch07_6:Williams", "kind": "clip", "year": 2024, "src": "F27", "in": 837.7}`
- `s119` (`820.60-825.27`, dur=`4.67s`): `{"id": "s119", "ch": "ch07", "at": "o07", "kind": "clip", "year": 2024, "src": "F27", "in": 420.05}`
- `s036_ch07` (`825.27-831.20`, dur=`5.93s`): `{"id": "s036_ch07", "ch": "ch07", "at": "ch07_7", "kind": "clip", "year": 2024, "src": "F20", "in": 69.23}`
- `s120` (`831.20-834.30`, dur=`3.10s`): `{"id": "s120", "ch": "ch07", "at": "ch07_7:Zena", "kind": "still", "year": 2024, "img": "P08", "motion": "in"}`
- `s121` (`834.30-837.43`, dur=`3.13s`): `{"id": "s121", "ch": "ch07", "at": 834.3, "kind": "still", "year": 2019, "img": "P09", "motion": "out", "anchor": {"x": 0.5, "y": 0.35}}`
- `s038_ch07` (`837.43-841.77`, dur=`4.33s`): `{"id": "s038_ch07", "ch": "ch07", "at": "ch07_7:Die#2", "kind": "clip", "year": 2024, "src": "F21", "in": 195.0}`
- `s039_ch07` (`841.77-845.80`, dur=`4.03s`): `{"id": "s039_ch07", "ch": "ch07", "at": "ch07_7:Nick", "kind": "still", "year": 2024, "img": "I17"}`
- `s047` (`845.80-858.23`, dur=`12.43s`): `{"id": "s047", "ch": "ch07", "at": "ch07_8", "kind": "still", "year": 2024, "img": "I23", "motion": "out"}`

## Phiếu QC gốc (`qc-chapter_ch07_v1.md`)

Đã kiểm tra trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch07_20261219-002654/video.mp4) (1280×720, 30 fps, 148,53 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch07_20261219-002654/audio.mp3) (48 kHz, stereo, 148,53 s) của chương **ch07 ("Calypso fliegt allein")** tập **E012**.

- **Lưu ý độ kiểm tra**: Xem trọn vẹn khung hình và nghe rõ toàn bộ âm thanh, không có đoạn nào bị hỏng không đọc được.
- **Đối chiếu 9 cảnh chuyển từ ảnh ghép v5.3**: Xác nhận **cả 9/9 cảnh** đều còn lỗi như cảnh báo (đã liệt kê cụ thể trong bảng dưới). Ngoài ra phát hiện thêm **1 lỗi nặng mới** tại `01:19–01:22` (bảng chờ livestream `STARTING SOON` toàn khung).
- **Điểm đạt**: Tên chương đúng luật (không có "KAPITEL"/số chương), không dùng nhãn báo AI hay `Symbolbild`, không có cảnh SVG, nhạc nền cân bằng dưới giọng và tắt sạch ở cả 3 tiếng gốc (`o05`, `o06`, `o07`), giọng đọc tiếng Đức khớp hoàn toàn `lexicon_ok.md` (*Hjuuston, Ge-Pe-Ess Signal, Pressekonferenz selbst, Sina Kardmän, Crew neun*…).

### Bảng lỗi chi tiết (theo mốc giây trong chương)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:16`, `00:27–00:41`, `01:46–01:55` | nhẹ | Logo NASA TV (kèm chữ `• LIVE` ở `00:10–00:16`) nằm ngay góc phải trên, chồng trực tiếp dưới logo chữ **R** của kênh (rác tư liệu/chữ tư liệu dưới logo). | Phóng nhẹ (~108–112%) và dịch `anchor` để cắt loại logo NASA / `• LIVE` khỏi góc phải trên. |
| `00:10–00:22` | nhẹ | **O-TON o05**: Phụ đề xuất hiện sớm ~5 s (từ `00:10` khi mới chỉ có tiếng ping sonar, tới `00:15` CAPCOM mới nói). Ngoài ra từ `00:17–00:22`, ảnh Butch Wilmore đội đèn pin cười tươi bị lệch sắc thái so với mạch bí ẩn/tiếng động lạ. | Dời mốc hiện phụ đề sát lúc CAPCOM bắt đầu nói (`~00:15`) hoặc thêm chú thích ngắn tiếng ping ở đầu; đổi ảnh `00:17–00:22` sang ảnh nghiêm túc/tập trung hơn (hoặc cảnh phòng điều khiển/trạm). |
| `00:23–00:26` (`s046`) | **nặng** | **Sai sự kiện/thời điểm & sai sắc thái**: Cảnh đón tổ bay Starliner lên ISS tháng 6/2024 (cười đùa, ôm nhau, mặc đồ xanh Boeing), trong khi lời kể về đoạn ghi âm lan truyền tháng 9/2024 và làn sóng đồn đoán trên mạng; chưa khai `stand_in`. | Thay bằng dạng sóng/màn hình bản ghi âm gốc Space-to-Ground 2 hoặc cảnh mô tả phù hợp bối cảnh tháng 9/2024 (tránh cảnh ăn mừng tháng 6). |
| `00:27–00:41` | nhẹ | Một cú máy họp báo ISS kéo dài ~15 s (vượt ngưỡng 12 s), gây chùng nhịp. | Chèn thêm 1–2 cảnh cắt xen phù hợp (ví dụ cận cảnh loa/micro hoặc nội thất mô-đun) để chia nhỏ thời lượng cảnh. |
| `00:47–00:53` (`s022_ch07`) | **nặng** | **Sai sự kiện & không khớp lời then chốt**: Cận cảnh tối vòng ghép nối từ lần tiếp cận tháng 6/2024 (kèm logo NASA + `• LIVE` dưới logo R), không thể hiện loạt xung đẩy tách ISS và lùi ra tháng 9/2024 như lời mô tả. | Thay bằng tư liệu NASA thật ghi Starliner tách ISS và lùi ra ngày 6/9/2024; nếu thiếu footage thì dựng sa bàn 3D (PNG nền trong) đúng tàu và đúng chiều rời trạm. |
| `00:58–01:02` (`s118`) | **nặng** | **Sai sự kiện & sai thời điểm**: Tư liệu phòng điều khiển thử động cơ Starliner năm 2019 (hai kỹ sư mặc áo sơ mi kẻ) chạy ngay dưới **O-TON o06** năm 2024 thông báo tàu đang trên đường trở về. | Thay bằng cảnh Starliner rời ISS hoặc phòng điều khiển Houston thực sự phụ trách chuyến về ngày 6–7/9/2024. |
| `00:58–01:02` | nhẹ | **O-TON o06**: Âm thanh bị cắt cụt đầu câu tiếng Anh (*"…again crossed the approach ellipsoid moments ago…"*) và vế này không có trong phụ đề tiếng Đức. Giọng phát ngôn là **nữ**, nhưng nhãn người nói ghi giống đực `Sprecher, NASA · 2024`. | Chỉnh điểm vào (`in`) của `o06` sát cụm *"Starliner is now on its journey home"* (hoặc bổ sung trọn câu tiếng Anh và dịch đủ phụ đề); sửa nhãn thành `Sprecherin, NASA · 2024`. |
| `01:03–01:06` (`s025_ch07`) | **nặng** | **Sai giai đoạn/sai vật & gây hiểu nhầm**: Ảnh hồng ngoại khoang Starliner đang hồi quyển sau khi mô-đun dịch vụ đã tách; điểm sáng nhiệt lớn dễ khiến người xem hiểu nhầm là động cơ mô-đun dịch vụ đang quá nhiệt. (Đồng thời chữ HUD `03:56:00.5` đè dưới logo R và `Sept. 2024` nằm lọt vào vòng tròn HUD góc dưới trái.) | Thay bằng tư liệu mô-đun dịch vụ Starliner trước khi tách hoặc mô hình 3D kỹ thuật (PNG nền trong) đúng cấu hình, chỉ rõ vị trí động cơ ở mô-đun dịch vụ. |
| `01:07–01:14` | nhẹ | Cảnh tối đen kéo dài 8 s, gần như toàn khung chỉ có 1 chấm sáng nhỏ xíu (không nhận ra chủ thể, không minh họa được 12 động cơ điều khiển của khoang tàu). | Thay bằng cảnh rõ hơn của khoang Starliner hoặc sa bàn 3D kỹ thuật (PNG nền trong) minh họa cụm 12 động cơ khoang tàu; rút ngắn nếu giữ cảnh đêm. |
| `01:15–01:18` (`s027_ch07`) | **nặng** | **Sai sự kiện/thời điểm**: Cảnh phòng điều khiển Houston từ sự kiện ghép nối tháng 6/2024 (trên màn hình lớn vẫn hiện góc máy tiếp cận tháng 6, kèm logo NASA + `• LIVE` dưới logo R), không phải chuyến về tháng 9/2024; chưa khai `stand_in`. | Thay bằng cảnh phòng điều khiển NASA trong chuyến trở về ngày 6–7/9/2024 (ưu tiên đoạn theo dõi quỹ đạo/định vị). |
| `01:19–01:22` | **nặng** | **Rác tư liệu nặng & không khớp lời**: Bảng chờ livestream tiếng Anh `LAUNCH AMERICA / NASA'S BOEING STARLINER / UNDOCKING / STARTING SOON…` chiếm 100% khung hình trong 4 s, trong khi lời đang kể về lỗi thứ ba mới phát sinh trên chính khoang tàu khi trở về. | Cắt bỏ hoàn toàn đoạn bảng chờ này; thay bằng tư liệu khoang Starliner trên quỹ đạo hoặc mô hình 3D kỹ thuật (PNG nền trong) minh họa khoang tàu/động cơ. |
| `01:23–01:28` | nhẹ | **Lặp tư liệu**: Dùng lại đúng đoạn clip Starliner bị cháy sáng ở cổng ghép nối đã xuất hiện tại `00:42–00:46`; đồng thời chưa khớp ý "động cơ giữ ổn định khoang khi hồi quyển". | Đổi sang đoạn tư liệu khác (hoặc sa bàn 3D khoang tàu giai đoạn hồi quyển) để tránh lặp clip trong cùng chương. |
| `01:34–01:38` (`s033`) | **nặng** | **Không khớp lời then chốt**: Hình là đội mặt đất đứng nghe phổ biến ban đêm, không cho thấy túi khí giảm chấn hay khoảnh khắc Calypso hạ cánh an toàn tại White Sands như lời đọc. | Thay bằng tư liệu hạ cánh thật đêm 6/9/2024 (giờ New Mexico), ưu tiên cảnh khoang Calypso tiếp đất hoặc nằm trên các túi khí sau khi hạ cánh. |
| `01:39–01:44` (`s032_ch07`) | **nặng** | **LỖI NẶNG v5.9**: Chữ mốc `Sept. 2024` của thanh dòng thời gian chương đè trực tiếp lên phần dưới vỏ tàu Starliner (ảnh thu hồi đúng tàu, đúng thời điểm). | Giữ ảnh nhưng thu nhỏ/bố cục lại khung (hoặc nâng chủ thể / thêm dải tối nền trống phía dưới) để `Sept. 2024` không chạm vào vỏ tàu. |
| `01:45` | nhẹ | **Lỗi điểm cắt / rác tư liệu**: Lọt khung hình intro/chuyển cảnh lạ (tàu Crew Dragon trên bệ phóng bị hòa trộn/nhòe) ngay trước khi vào cảnh họp báo ISS ở `01:46`. | Cắt bỏ 1–2 s đầu của clip họp báo để vào thẳng cảnh Suni Williams và Butch Wilmore rõ nét. |
| `01:51–01:55` | nhẹ | **O-TON o07**: Đuôi tiếng gốc bị cắt ngang giữa cụm *"It's just—"* (chưa dứt câu). | Cắt gọn `dur` của `o07` kết thúc ngay sau *"…here in space."* để không bị hụt tiếng. |
| `02:05–02:07` (`s121`) | **nặng** | **LỖI NẶNG v5.9**: Chữ mốc `Sept. 2024` của thanh dòng thời gian chương chạm và đè lên phần áo phi hành gia Stephanie Wilson (đúng người theo P09). | Thu nhẹ/điều chỉnh bố cục ảnh để `Sept. 2024` nằm trên vùng nền trống, không chạm vào áo nhân vật. |
| `02:12–02:15` | nhẹ | Chữ mốc `Sept. 2024` hơi chạm mép áo/vai Suni Williams ở góc dưới trái; ảnh tập thể 11 người khiến Nick Hague và Alexander Gorbunow (đứng phía sau bên trái) kém nổi bật khi lời gọi tên. | Cân nhắc đổi sang ảnh riêng 2 người (Hague & Gorbunow) khi gọi tên; nếu giữ ảnh nhóm thì căn lại để `Sept. 2024` không chạm người. |
| `02:16–02:28` (`s047`) | **nặng** | **Sai trạng thái & không khớp lời then chốt**: Hình là tàu Crew Dragon Freedom còn nằm trên bệ phóng bên bờ biển (kéo dài ~13 s), trong khi lời kể tàu đã ghép nối ISS và mô tả 2 ghế trống cùng 2 bộ đồ SpaceX may đo bên trong khoang. | Chia làm 2 cảnh: đổi đoạn đầu sang tư liệu Freedom ghép nối ISS ngày 29/9/2024; khi lời chuyển vào trong khoang thì cắt sang tư liệu nội thất khoang Crew-9 (2 ghế trống / bộ đồ). |

### Chấm điểm (theo `docs/qc-checklist.md` mục "Chương")
- **Hình khớp lời, đúng lúc**: 10 / 25
- **Âm thanh (nhạc dưới giọng, tắt đúng chỗ, SFX, tiếng gốc)**: 18 / 20
- **Chữ trên hình (tên chương, phụ đề, thanh chương, v5.9)**: 7 / 15
- **Chuyển động, điểm cắt, không rác tư liệu**: 7 / 15
- **Đúng thời đại, đúng vật**: 4 / 15
- **Giọng đọc đúng**: 10 / 10
- **Tổng điểm**: **56 / 100**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 56; LỖI NẶNG: 10
