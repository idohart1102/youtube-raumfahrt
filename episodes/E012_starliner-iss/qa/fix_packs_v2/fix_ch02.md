# Sửa nội dung vòng 2 theo phiếu QC — ch02 (E012)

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

## Các cảnh hiện tại của chương ch02
- `s106` (`157.23-163.88`, dur=`6.65s`): `{"id": "s106", "ch": "ch02", "at": "ch02_1", "kind": "clip", "year": 2024, "src": "F21", "in": 30.05}`
- `s040_p2` (`163.88-167.18`, dur=`3.30s`): `{"id": "s040_p2", "ch": "ch02", "at": 163.88, "kind": "clip", "year": 2022, "src": "F12", "in": 40.5}`
- `s107` (`167.18-170.53`, dur=`3.35s`): `{"id": "s107", "ch": "ch02", "at": 167.18, "kind": "clip", "year": 2025, "src": "F18", "in": 10.88}`
- `s053` (`170.53-181.40`, dur=`10.87s`): `{"id": "s053", "ch": "ch02", "at": "ch02_1:Beide", "kind": "clip", "year": 2024, "src": "F03", "in": 404.13, "stand_in": "Startrampe CFT 2024, allgemein unter Erklaerung Festpreisvertrag 2014"}`
- `s003_ch02` (`181.40-186.43`, dur=`5.03s`): `{"id": "s003_ch02", "ch": "ch02", "at": "ch02_2", "kind": "clip", "year": 2019, "src": "F10", "in": 180.6, "infocard": {"type": "time", "text": "20. Dezember 2019 · Testflug OFT-1", "at": 0.5}}`
- `s001` (`186.43-193.23`, dur=`6.80s`): `{"id": "s001", "ch": "ch02", "at": "ch02_2:Borduhr", "kind": "clip", "year": 2019, "src": "F10", "in": 765.0}`
- `s005_ch02` (`193.23-199.10`, dur=`5.87s`): `{"id": "s005_ch02", "ch": "ch02", "at": "ch02_2:Ein", "kind": "clip", "year": 2019, "src": "F08", "in": 122.4}`
- `s006_ch02` (`199.10-207.17`, dur=`8.07s`): `{"id": "s006_ch02", "ch": "ch02", "at": "ch02_3", "kind": "still", "year": 2019, "img": "I20", "motion": "in"}`
- `s007_ch02` (`207.17-211.03`, dur=`3.87s`): `{"id": "s007_ch02", "ch": "ch02", "at": "ch02_3:Dieselbe", "kind": "clip", "year": 2024, "src": "F05", "in": 6.07}`
- `s008_ch02` (`211.03-217.17`, dur=`6.13s`): `{"id": "s008_ch02", "ch": "ch02", "at": "ch02_4", "kind": "clip", "year": 2022, "src": "F12", "in": 90.6, "stand_in": "F12 lăn bệ OFT-2 năm 2022 thay bệ năm 2021 (±1 năm); lời không chỉ vào hình"}`
- `s002` (`217.17-222.90`, dur=`5.73s`): `{"id": "s002", "ch": "ch02", "at": "ch02_4:Feuchtigkeit", "kind": "clip", "year": 2022, "src": "F12", "in": 34.2, "stand_in": "OFT-2-Kapsel am Turm 2022, nicht der Ventilfehler 2021"}`
- `s010_ch02` (`222.90-229.70`, dur=`6.80s`): `{"id": "s010_ch02", "ch": "ch02", "at": "ch02_4:Die#3", "kind": "clip", "year": 2022, "src": "F12", "in": 100.8, "infocard": {"type": "time", "text": "19. Mai 2022 · Testflug OFT-2", "at": 0.5}}`
- `s011_ch02` (`229.70-235.77`, dur=`6.07s`): `{"id": "s011_ch02", "ch": "ch02", "at": "ch02_5", "kind": "still", "year": 2020, "img": "I21", "motion": "right"}`
- `s013` (`235.77-240.73`, dur=`4.97s`): `{"id": "s013", "ch": "ch02", "at": "ch02_5:Zudem", "kind": "clip", "year": 2024, "src": "F14", "in": 388.61}`
- `s013_ch02` (`240.73-244.80`, dur=`4.07s`): `{"id": "s013_ch02", "ch": "ch02", "at": "ch02_5:Der#2", "kind": "clip", "year": 2024, "src": "F07", "in": 125.8}`
- `s041` (`244.80-249.93`, dur=`5.13s`): `{"id": "s041", "ch": "ch02", "at": "ch02_6", "kind": "clip", "year": 2024, "src": "F20", "in": 13.63}`
- `s015_ch02` (`249.93-257.27`, dur=`7.33s`): `{"id": "s015_ch02", "ch": "ch02", "at": "ch02_6:Boeing", "kind": "clip", "year": 2024, "src": "F05", "in": 56.3}`
- `s054` (`257.27-261.73`, dur=`4.47s`): `{"id": "s054", "ch": "ch02", "at": "ch02_6:Jede", "kind": "clip", "year": 2024, "src": "F05", "in": 50.28}`
- `s017_ch02` (`261.73-269.20`, dur=`7.47s`): `{"id": "s017_ch02", "ch": "ch02", "at": "ch02_7", "kind": "clip", "year": 2024, "src": "F05", "in": 16.3}`

## Phiếu QC gốc (`qc-chapter_ch02_v1.md`)

### Báo cáo chấm nháp chương `ch02` — *"Der Festpreis"* (E012)

- **Media đã kiểm trực tiếp:** [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch02_20261219-001310/video.mp4) (1280×720, 30 fps, 111,97 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch02_20261219-001310/audio.mp3) (48 kHz, stereo, 111,96 s). Đã xem toàn bộ hình và nghe toàn bộ tiếng; không có phần nào không xem/nghe được.
- **Tình trạng chung:** Toàn bộ 6 cảnh chuyển từ vòng ảnh ghép v5.3 (`s106`, `s040_p2`, `s107`, `s005_ch02`, `s010_ch02`, `s013_ch02`) đều **chưa được xử lý** và vẫn mắc lỗi sai thời đại/sai sự kiện. Ngoài ra, thẻ thời điểm ở `s010_ch02` chạm mép thân tên lửa (lỗi nặng v5.9). Các phần còn lại (giọng đọc Konrad, tên chương, thanh dòng thời gian, thẻ `00:24.7`, logo R liên tục, không nhãn cấm/AI/SVG) đạt tốt.

---

### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:06 (`s106`) | **Nặng** | **Sai thời đại & sai sự kiện:** Hình là vụ phóng SpaceX Falcon 9 (Crew-9, năm 2024), trong khi lời kể sự kiện năm 2014 NASA tìm tàu và trao *hai* hợp đồng (*„Die NASA sucht damals Raumschiffe… und vergibt dafür gleich zwei Aufträge“*). Chỉ chiếu riêng tên lửa SpaceX và lệch 10 năm ngay cảnh mở chương. | Đổi sang tư liệu họp báo, ảnh chụp hoặc thông cáo chính thức của NASA công bố trao hợp đồng Commercial Crew năm 2014; sửa năm sự kiện trong metadata thành 2014. |
| 00:07–00:09 (`s040_p2`) | **Nặng** | **Sai thời đại (chưa khai `stand_in`):** Cận cảnh vỏ tàu Boeing Starliner (tư liệu OFT-2 năm 2022) dùng dưới câu kể hợp đồng 4,2 tỉ USD trao năm 2014 (*„Boeing erhält 4,2 Milliarden Dollar“*). Thời điểm 2014 chưa có thân tàu hoàn thiện này; chưa khai `stand_in`. | Thay bằng ảnh/thông cáo/tài liệu gốc của NASA về khoản hợp đồng 4,2 tỉ USD trao cho Boeing năm 2014 (hoặc tư liệu họp báo 2014) và chỉnh mốc sự kiện về 2014. |
| 00:10–00:12 (`s107`) | **Nặng** | **Sai thời đại & hình nói một đằng lời một nẻo:** Cảnh phi hành gia làm thí nghiệm bên trong ISS (tư liệu Crew-9, 2024/2025), hoàn toàn không liên quan đến hợp đồng 2,6 tỉ USD NASA trao cho SpaceX năm 2014 (*„der jüngere Konkurrent SpaceX 2,6 Milliarden“*). | Đổi sang thông cáo trao hợp đồng năm 2014 (đoạn nêu 2,6 tỉ USD cho SpaceX) hoặc ảnh/tư liệu họp báo Commercial Crew 2014 / Dragon 2 ra mắt năm 2014; sửa năm sự kiện thành 2014. |
| 00:13–00:23 | **Nhẹ** | **Nhịp hơi chùng & minh họa yếu:** Cảnh rộng bệ phóng Falcon 9 (SLC-40) mờ và gần như tĩnh kéo dài ~11 s (sát ngưỡng 12 s) trong khi lời giải thích *cả hai* hợp đồng có giá cố định như người thợ nhận khoán; chỉ hiện một bệ phóng của SpaceX. | Cắt bớt hoặc chèn thêm 1 cảnh chuyển (tài liệu hợp đồng / cặp hình Boeing–SpaceX hoặc cảnh sa bàn/PNG 3D đối chiếu hai tàu nếu cần) để ngắt nhịp và khớp nội dung *"cả hai hợp đồng"*. |
| 00:36–00:41 (`s005_ch02`) | **Nặng** | **Sai thời đại & sai sự kiện:** Cảnh phòng điều khiển với kỹ sư đeo tai nghe theo dõi màn hình (buổi thử đốt động cơ năm 2019), không khớp lời kể về nhóm rà soát NASA–Boeing công bố 80 khuyến nghị năm 2020 (*„Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf“*). | Thay bằng trang tài liệu/thông cáo chính thức công bố 80 khuyến nghị hoặc tư liệu họp báo/cuộc rà soát NASA–Boeing năm 2020; sửa mốc sự kiện thành 2020. |
| 01:06–01:11 (`s010_ch02`) | **Nặng** | **Hình ngược trạng thái & thẻ mốc sai sự kiện:** Lời khẳng định tàu đã *tới trạm* vào năm sau kèm trục trặc động cơ và làm mát (*„Die Station erreicht die Kapsel erst im Jahr darauf…“*), nhưng hình vẫn là tên lửa Atlas V đứng tại tháp phóng ULA dưới mặt đất. Thẻ ghi `"19. Mai 2022 · Testflug OFT-2"` là **ngày phóng**, không phải ngày tới/cập trạm (20. Mai 2022). | Thay bằng tư liệu NASA quay OFT-2 tiếp cận và cập ISS ngày 20/5/2022; sửa nội dung thẻ thành `"20. Mai 2022 · Testflug OFT-2"` (hoặc bỏ nếu cảnh không cần nêu ngày phóng). |
| 01:06–01:10 (`s010_ch02`) | **Nặng** | **LỖI NẶNG v5.9 (thẻ chạm/đè chủ thể):** Đuôi phải của thẻ `"19. Mai 2022 · Testflug OFT-2"` (đoạn chữ `"OFT-2"`) chạm/đè lên mép trái thân trắng của tên lửa Atlas V. | Khi thay cảnh (hoặc giữ bố cục), dời thẻ/lệch khung (`anchor`) để toàn bộ dòng chữ nằm hoàn toàn trong vùng trống, không chạm mép chủ thể. |
| 01:24–01:27 (`s013_ch02`) | **Nặng** | **Sai thời đại & sai sự kiện:** Cảnh huấn luyện CFT năm 2024 trong phòng mô phỏng (Butch Wilmore, Suni Williams cùng huấn luyện viên), không phải sự kiện công bố hoãn vô thời hạn chuyến bay có người lái đầu tiên hồi tháng 6/2023 (*„Der erste Crewflug wird auf unbestimmte Zeit verschoben“*). | Thay bằng tư liệu họp báo NASA/Boeing hoặc tài liệu thông báo hoãn CFT ngày 1/6/2023; chỉnh năm sự kiện trong metadata thành 2023. |
| 01:27–01:28 | **Nhẹ** | **Âm thanh trước cú lật `[RẼ]`:** Khi chuyển từ câu hoãn Starliner sang cú lật SpaceX (*„Bei SpaceX fliegen da schon seit 2020…“*), nhạc nền chạy liền mạch/chỉ đổi nhẹ lớp âm, không ngắt hoặc hạ rõ trước cú lật theo `review-brief.md`. | Hạ nhạc 6–10 dB hoặc ngắt 0,5–1,0 s trước câu *„Bei SpaceX…“* rồi cho vào lại nhịp mới để tạo điểm nhấn cú lật. |
| 01:33–01:51 | **Nhẹ** | **Lặp mô-típ hình cuối chương:** Ba cảnh liên tiếp (~18 s) đều quay ngoại cảnh tên lửa/tháp phóng/tòa nhà ULA VIF (01:33–01:39, 01:40–01:44, 01:45–01:51); riêng tòa nhà ULA VIF lặp lại mô-típ của 00:50–00:53. | Đổi 1–2 cảnh (đặc biệt đoạn 01:33–01:39 nói về khoản lỗ hơn 2 tỉ USD) sang tư liệu họp báo/báo cáo tài chính hoặc góc quay khác trong xưởng để tránh đơn điệu. |

---

### Kiểm tra nhanh các hạng mục đạt
- **Chữ trên hình & thẻ:**
  - Tên chương `"Der Festpreis"` (00:00–00:02): chỉ ghi tên, không có *"KAPITEL"* hay số chương, nền tối dễ đọc.
  - Thẻ `00:24.7` (`s003_ch02`): `"20. Dezember 2019 · Testflug OFT-1"` — đúng sự thật, bổ sung thông tin mới so với lời (*„Ende 2019“*), 1 dòng gọn, không đè tên lửa (tên lửa đã bay khỏi mép trên).
  - Thanh dòng thời gian chương `2014 → 2024` (00:03–01:51): gọn, mảnh, không đè thẻ thông tin.
  - Không có nhãn *"Symbolbild"*, *"KI-Illustration"*, chữ nguồn/credit/watermark hay đồ họa vẽ bằng SVG.
- **Logo R:** Hiện liên tục ở góc phải trên xuyên suốt 00:00–01:51, không bị chữ đè.
- **Giọng đọc (Konrad):** Đọc chuẩn xác, nhất quán, khớp 100% kịch bản `script.de.md`. Các tên riêng/số liệu đã duyệt (`NASA`, `ISS`, `SpaceX`, `Suni Williams`, `Calypso`, `Jacques-Yves Cousteau`, `Salpetersäure`, `4,2 Milliarden`, `2,6 Milliarden`, `80`, `13`, các mốc năm) phát âm rõ, không nuốt/lặp/vỡ tiếng.
- **Chú thích hình khó hiểu & O-Ton:** Chương không có chú thích và không có tiếng gốc (O-Ton).
- **Nhạc & SFX:** Nhạc nằm dưới giọng, không lấn lời; SFX tiết chế.

---

### Chấm điểm (theo `docs/qc-checklist.md` — mục "Chương")

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 10 / 25 | 6 cảnh sai/lệch sự kiện (`s106`, `s040_p2`, `s107`, `s005_ch02`, `s010_ch02`, `s013_ch02`), nặng nhất là `s107` và `s010_ch02`. |
| Âm thanh | 18 / 20 | Giọng rõ, nhạc dưới giọng tốt, SFX tiết chế; chỉ thiếu điểm ngắt/hạ rõ trước cú lật 01:27. |
| Chữ trên hình | 9 / 15 | Tên chương, thanh thời gian, thẻ `00:24.7` và logo R đạt; trừ nặng lỗi thẻ `s010_ch02` (sai mốc ngày sự kiện + chạm mép thân tên lửa v5.9). |
| Chuyển động, điểm cắt, không rác tư liệu | 13 / 15 | Không khung đen, nhiễu, viền 4:3 hay cảnh < 1 s; trừ nhẹ nhịp chùng 00:13–00:23 và lặp mô-típ VIF cuối chương. |
| Đúng thời đại, đúng vật | 4 / 15 | 6 cảnh sai năm/sai thời đại chuyển từ ảnh ghép chưa được sửa. |
| Giọng đọc đúng | 10 / 10 | Chuẩn tên, số, năm, từ ghép; khớp hoàn toàn kịch bản. |
| **Tổng** | **64 / 100** | **7 lỗi nặng, 3 lỗi nhẹ.** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 7
