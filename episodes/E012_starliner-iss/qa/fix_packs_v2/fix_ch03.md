# Sửa nội dung vòng 2 theo phiếu QC — ch03 (E012)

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

## Các cảnh hiện tại của chương ch03
- `s001_ch03` (`269.20-274.17`, dur=`4.97s`): `{"id": "s001_ch03", "ch": "ch03", "at": "ch03_1", "kind": "clip", "year": 2024, "src": "F06", "in": 13.5}`
- `s002_ch03` (`274.17-278.97`, dur=`4.80s`): `{"id": "s002_ch03", "ch": "ch03", "at": "ch03_1:Beide", "kind": "clip", "year": 2024, "src": "F06", "in": 30.8}`
- `s003_ch03` (`278.97-280.50`, dur=`1.53s`): `{"id": "s003_ch03", "ch": "ch03", "at": "ch03_1:dritte", "kind": "clip", "year": 2024, "src": "F06", "in": 46.0}`
- `s004_ch03` (`280.50-284.80`, dur=`4.30s`): `{"id": "s004_ch03", "ch": "ch03", "at": "ch03_1:Wilmore#2", "kind": "clip", "year": 2024, "src": "F07", "in": 134.4}`
- `s005_ch03` (`284.80-290.17`, dur=`5.37s`): `{"id": "s005_ch03", "ch": "ch03", "at": "ch03_2", "kind": "clip", "year": 2024, "src": "F05", "in": 119.8}`
- `s108` (`290.17-293.27`, dur=`3.10s`): `{"id": "s108", "ch": "ch03", "at": "ch03_2:Gordon", "kind": "still", "year": 1964, "img": "P13", "motion": "in", "anchor": {"x": 0.5, "y": 0.3}}`
- `s007_ch03` (`293.27-298.13`, dur=`4.87s`): `{"id": "s007_ch03", "ch": "ch03", "at": "ch03_2:Zwei", "kind": "clip", "year": 2024, "src": "F03", "in": 190.8}`
- `s008_ch03` (`298.13-301.33`, dur=`3.20s`): `{"id": "s008_ch03", "ch": "ch03", "at": "ch03_3", "kind": "clip", "year": 2024, "src": "F05", "in": 149.6, "stand_in": "Atlas V CFT trên bệ (rollout), không gán ngày hủy phóng 6/5"}`
- `s040` (`301.33-304.70`, dur=`3.37s`): `{"id": "s040", "ch": "ch03", "at": "ch03_3:Beim#2", "kind": "clip", "year": 2024, "src": "F03", "in": 292.73, "stand_in": "bảng đếm ngược CFT ngày phóng, không gán ngày hủy 1/6"}`
- `s010_ch03` (`304.70-307.40`, dur=`2.70s`): `{"id": "s010_ch03", "ch": "ch03", "at": "ch03_3:knapp", "kind": "clip", "year": 2024, "src": "F05", "in": 133.0, "stand_in": "video trước phóng, không gán ngày hủy phóng"}`
- `s011_ch03` (`307.40-310.67`, dur=`3.27s`): `{"id": "s011_ch03", "ch": "ch03", "at": "ch03_4", "kind": "clip", "year": 2024, "src": "F29", "in": 152.56}`
- `s004` (`310.67-318.33`, dur=`7.67s`): `{"id": "s004", "ch": "ch03", "at": "ch03_4:Heliumleck", "kind": "clip", "year": 2024, "src": "F03", "in": 41.4}`
- `s013_ch03` (`318.33-323.63`, dur=`5.30s`): `{"id": "s013_ch03", "ch": "ch03", "at": "ch03_4:NASA", "kind": "clip", "year": 2024, "src": "F05", "in": 25.3}`
- `s018_ch01` (`323.63-329.47`, dur=`5.83s`): `{"id": "s018_ch01", "ch": "ch03", "at": "ch03_4:Nach#2", "kind": "still", "year": 2023, "img": "I14", "motion": "out"}`
- `s015_ch03` (`329.47-333.50`, dur=`4.03s`): `{"id": "s015_ch03", "ch": "ch03", "at": "ch03_4:Die#2", "kind": "clip", "year": 2024, "src": "F05", "in": 31.56}`
- `s016_ch03` (`333.50-339.67`, dur=`6.17s`): `{"id": "s016_ch03", "ch": "ch03", "at": "ch03_5", "kind": "clip", "year": 2024, "src": "F03", "in": 600.7, "infocard": {"type": "time", "text": "5. Juni 2024 · 10:52 Uhr · SLC-41", "at": 0.5}}`
- `s017_ch03` (`339.67-349.23`, dur=`9.57s`): `{"id": "s017_ch03", "ch": "ch03", "at": "o02", "kind": "clip", "year": 2024, "src": "F03", "in": 133.87}`
- `s018_ch03` (`349.23-355.10`, dur=`5.87s`): `{"id": "s018_ch03", "ch": "ch03", "at": "ch03_6", "kind": "clip", "year": 2024, "src": "F01", "in": 74.0}`
- `s005` (`355.10-360.90`, dur=`5.80s`): `{"id": "s005", "ch": "ch03", "at": "ch03_6:Während", "kind": "clip", "year": 2024, "src": "F01", "in": 34.16}`
- `s020_ch03` (`360.90-365.80`, dur=`4.90s`): `{"id": "s020_ch03", "ch": "ch03", "at": "ch03_7", "kind": "clip", "year": 2024, "src": "F03", "in": 416.55}`
- `s006` (`365.80-374.67`, dur=`8.87s`): `{"id": "s006", "ch": "ch03", "at": "ch03_7:An#2", "kind": "clip", "year": 2024, "src": "F01", "in": 500.0}`
- `s022_ch03` (`374.67-378.23`, dur=`3.57s`): `{"id": "s022_ch03", "ch": "ch03", "at": "ch03_7:Calypso", "kind": "clip", "year": 2024, "src": "F01", "in": 112.1}`
- `s014` (`378.23-383.63`, dur=`5.40s`): `{"id": "s014", "ch": "ch03", "at": "ch03_7:vier#2", "kind": "clip", "year": 2024, "src": "F01", "in": 390.0}`

## Phiếu QC gốc (`qc-chapter_ch03_v1.md`)

# Báo cáo QC chương `ch03` — *„Ein akzeptiertes Leck“* (Một lỗ rò được chấp nhận) — Tập E012

**Phạm vi & giới hạn kiểm tra:**
- Đã kiểm tra thông số bằng `ffprobe` và xem/nghe trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch03_20261219-001310/video.mp4) (1280×720, 30 fps, 114,433 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch03_20261219-001310/audio.mp3) (48 kHz, stereo, 114,433 s).
- **Lưu ý giới hạn:** (1) Công cụ xem video hiển thị ở mức **1 khung/giây**, nên không thể đo chính xác từng khung (30 fps) cho lỗi siêu ngắn `< 0,5 s` hay thời lượng chính xác dưới `1,0 s` (đặc biệt cảnh `01:49`, cần kiểm lại trong EDL). (2) Gói tài liệu không đính kèm `facts.md`, nên không đối chiếu chéo được giờ `10:52 Uhr` trên thẻ `s016_ch03` trực tiếp với `facts.md` (chỉ đối chiếu với kịch bản và `oton.yaml`).

---

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| `00:02` | **nặng** | **LỖI NẶNG v5.9 (chữ đè chủ thể):** Tên chương *„Ein akzeptiertes Leck“* (một lỗ rò được chấp nhận) nằm đè ngang lên cẳng chân trái của Butch Wilmore khi ông bước cạnh xe (bản thân tên chương đúng luật: không có *KAPITEL* / số chương). | Dời nhẹ điểm `in` của clip, phóng/đẩy khung sang phải để tách Wilmore khỏi vùng chữ, hoặc chọn khung nền khác (cảnh toàn bệ phóng/Atlas V) cho 3 giây đầu hiện tên chương. |
| `00:21–00:23` | **nặng** | **LỖI NẶNG v5.9 (`s108`, từ ảnh ghép):** Thanh dòng thời gian chương và chữ *„Juni 2024“* đè trực tiếp lên vai áo vest của Gordon Cooper (đường thanh cắt ngang vai/ngực). Bản thân chân dung đúng người, đúng thời kỳ, sắc thái phù hợp. | Thu nhỏ chân dung (`scale` nhỏ hơn) và đẩy lên cao hơn để chừa dải nền trống phía dưới vai áo (hoặc thêm khung tối/nền chuyển sắc dưới đáy) sao cho thanh chương không chạm/đè người. |
| `00:24–00:28` | nhẹ | **Rác giao diện nguồn:** Dãy số trắng `4182` (mã camera kỹ thuật NASA trên bệ phóng) hiện rõ ở góc dưới trái, ngay phía trên *„Mai 2024“*. | Phóng cắt nhẹ (`scale` ~108–112% và đẩy khung sang trái/xuống nhẹ hoặc tăng `crop` đáy) để loại bỏ dãy số `4182`. |
| `00:29–00:31` | **nặng** | **Sai thời điểm / không khớp lời (`s008_ch03`, từ ảnh ghép):** Lời kể sự cố van tầng trên ở lần hủy phóng đầu tiên (6/5/2024, diễn ra ban đêm), nhưng hình chiếu cảnh *rollout* (đưa tên lửa ra bệ) / bệ phóng ban ngày nắng gắt. | Thay bằng tư liệu bệ phóng ban đêm hoặc phòng điều khiển đúng buổi hủy phóng ngày 6/5/2024. |
| `00:32–00:35` | **nặng** | **Hình ngược hẳn lời (`s040`, từ ảnh ghép):** Lời nói máy tính mặt đất dừng đếm ngược *„knapp vier Minuten vor dem Start“* (gần 4 phút trước giờ phóng), nhưng hình chiếu to đồng hồ đếm ngược **đang chạy** từ `T-00:00:10` xuống `T-00:00:07` (của ngày phóng thật 5/6). | Thay bằng bản ghi đúng lần dừng đếm ngược ngày 1/6/2024 (quanh mốc `T-3:50`), hoặc cảnh phòng điều khiển/bệ phóng tĩnh đúng sự kiện 1/6 (tuyệt đối bỏ đồng hồ đang đếm xuống `T-10`). |
| `00:36–00:37` | nhẹ | **Đứng thay yếu (`s010_ch03`, từ ảnh ghép):** Đuôi câu lần hủy phóng 1/6 vẫn dùng cảnh *rollout* ban ngày thay vì tên lửa đang trên bệ phóng / phòng điều khiển buổi hủy phóng 1/6 (và lặp kiểu cảnh với `00:29–00:31`). | Đổi sang toàn cảnh bệ phóng hoặc phòng điều khiển đúng buổi hủy phóng ngày 1/6/2024. |
| `00:38–00:40` | **nặng** | **Logo đài truyền hình + sai giai đoạn (`s011_ch03`, từ ảnh ghép):** (1) Logo tròn NASA kèm chữ `LIVE` của nguồn nằm ngay dưới logo R của kênh ở góc phải trên. (2) Cảnh lấy từ buổi tiếp cận/cập ISS tháng 6/2024, sai với giai đoạn phát hiện rò rỉ helium sau lần hủy phóng đầu tiên (tháng 5/2024). | Thay bằng tư liệu phòng điều khiển hoặc đội kỹ thuật Starliner xử lý rò rỉ helium tháng 5/2024 (không còn logo NASA `LIVE`). Nếu vẫn dùng clip nguồn NASA TV thì bắt buộc phóng cắt bỏ sạch vùng logo góc phải trên. |
| `00:41–00:48` | nhẹ | **Rác giao diện nguồn:** Dãy số trắng `41Ø1` (mã camera kỹ thuật NASA) hiện rõ ở góc dưới trái ngay trên *„Mai 2024“*. | Phóng cắt nhẹ (~108–112%) để loại bỏ dãy số `41Ø1`. |
| `01:00–01:03` | nhẹ | **Lặp tư liệu:** Dùng lại cùng một góc máy/clip Atlas V cạnh tháp VIF (có bãi đậu xe bên phải) vừa xuất hiện ở `00:49–00:53` (tạo kiểu cắt A–B–A). | Thay bằng một góc máy/đoạn tư liệu khác của tên lửa trên bệ phóng hoặc cảnh phòng điều khiển/kỹ thuật viên. |
| `01:04–01:09` vs `01:10–01:19` | nhẹ | **Ngược trình tự thời gian:** Ở `01:04–01:09` tên lửa đã bay vút lên giữa trời, sau đó sang `01:10–01:19` lại quay ngược về đứng yên trên bệ phóng để đếm ngược `3, 2, 1, ignition, and liftoff`. | Đổi `01:04–01:09` sang cảnh tên lửa chuẩn bị/khói xả trên bệ phóng ngay trước giờ phóng (hoặc đẩy cảnh đếm ngược trước cảnh bay lên trời). |
| `01:05–01:08` | nhẹ | **Thẻ thông tin `s016_ch03` thiếu múi giờ:** Thẻ `5. Juni 2024 · 10:52 Uhr · SLC-41` đúng mẫu, gọn, mang thông tin mới và không đè chủ thể/logo; tuy nhiên `10:52 Uhr` là giờ địa phương Florida (`EDT`), khán giả DACH dễ hiểu nhầm sang giờ Đức (`MESZ`). | Sửa thành `5. Juni 2024 · 10:52 Uhr EDT · SLC-41` (hoặc `Ortszeit`, giờ địa phương) sau khi xác nhận khớp `facts.md`. |
| `01:10–01:19` | nhẹ | **Âm thanh tiếng gốc `o02`:** (1) Bản nguồn lấy từ clip *Launch Highlights* có **nhạc nền giao hưởng lồng sẵn** khá to chạy dưới tiếng đếm ngược của Lauren Brennecke (dù nhạc nền kênh đã tắt). (2) Ngay đầu `01:10.0` có một mẩu âm bị cắt cụt nhỏ (`"...er"`) trước từ *„Three“*. | Dịch `in` của `o02` sang phải khoảng `0,15–0,25 s` (kèm fade-in 30 ms) để bỏ mẩu âm cụt; ưu tiên thay băng nguồn bằng âm thanh phát sóng trực tiếp sạch (không nhạc nền) hoặc tách giọng (`stem separation`) để hạ nhạc lồng sẵn trong clip highlights. |
| `01:32–01:36` | **nặng** | **Sai hoàn toàn giai đoạn sự kiện (`s020_ch03`, từ ảnh ghép):** Lời kể việc phát hiện lỗ rò thứ tư **sau khi đã cập ISS** và lỗ rò thứ năm một tuần sau đó, nhưng hình lại chiếu cảnh tên lửa đang cất cánh khỏi bệ phóng (đồng thời lặp cảnh phóng lần thứ 3 trong 30 giây). | Thay bằng tư liệu tàu Starliner đã cập vào ISS hoặc phòng điều khiển theo dõi tình trạng rò rỉ trong giai đoạn tháng 6/2024. |
| `01:45` | **nặng** | **Rác đồ họa đài truyền hình:** Thẻ tên người dẫn *„VOICE OF: GARY JORDAN · NASA COMMUNICATIONS“* kèm ảnh chân dung lọt vào khung hình ở góc dưới phải (nằm sát trên *„Juni 2024“*), gây hiểu nhầm và mang tên tổ chức nguồn. | Cắt bỏ ~`1,0–1,5 s` đầu của clip (dời `in` sang `01:46` trở đi, khi thẻ đã biến mất hoàn toàn). |
| `01:45–01:48` | nhẹ | **Khớp lời yếu:** Lời nói *„Calypso hat angedockt“* (Calypso đã cập trạm), nhưng hình chiếu tàu Starliner mới chỉ là chấm nhỏ ở rất xa ISS (chưa cập). | Đổi sang cảnh Starliner đã cập ISS (hoặc kéo dài cảnh cận `01:50–01:53` lên sớm hơn). |
| `01:49` | nhẹ | **Cảnh quá ngắn (`flash-cut`) & chữ dưới logo R:** Cảnh phòng điều khiển chỉ lóe lên ~`1 s` (cần kiểm EDL xem có `< 1,0 s` không — nếu `< 1,0 s` sẽ vi phạm luật cứng 1), cắt ngang giữa câu không rõ mục đích; ngoài ra góc màn hình trắng lớn có chữ nằm sát dưới logo R. | Gỡ bỏ cảnh chèn `01:49`, nối thẳng sang cảnh Starliner đã cập ISS (`01:50–01:53`). |

---

## Kiểm tra các mục không lỗi / đạt chuẩn

- **Logo R:** Có mặt liên tục ở mọi khung hình góc phải trên (ở một số đoạn nền sáng/nhiều dây cáp như `01:11–01:19`, `01:26–01:31`, `01:37–01:44` logo hơi kém nổi nhưng vẫn hiện diện, không báo lỗi).
- **Minh họa & luật cấm SVG:** Chương `ch03` sử dụng 100% ảnh/video tư liệu thật (0 cảnh sa bàn/AI, 0 SVG). Đạt.
- **Chú thích hình & nhãn cấm:** Không có nhãn `Symbolbild`, `KI-Illustration`, chữ nguồn/credit/giấy phép do kênh tự thêm, không có dấu `FALSCH` / `X` đỏ.
- **Phụ đề `o02` (`01:11–01:19`):** Đúng chữ, đúng tên người nói (*Lauren Brennecke · 2024*), tối đa 2 dòng, không ngoặc kép, khớp `oton.yaml`.
- **Giọng đọc Konrad (`audio.mp3`):** Đọc khớp 100% kịch bản `ch03`, tự nhiên, không lặp chữ/nuốt chữ/vỡ tiếng. Các tên riêng và số (*Butch Wilmore*, *61*, *Suni Williams*, *58*, *US Navy*, *Atlas V* đọc *„Atlas fünf“*, *Gordon Cooper*, *Helium*, *Servicemodul*, *NASA*, *Boeing*, *Starliner*, *Cape Canaveral*, *Calypso*) đều đọc đúng theo `lexicon_ok.md`.

---

## Chấm điểm (Thang 100 — `docs/qc-checklist.md`)

| Mục | Điểm | Ghi chú ngắn |
|---|---|---|
| Hình khớp lời, đúng lúc | **13 / 25** | Dính 4 cảnh sai thời điểm/ngược lời nặng (`s008_ch03`, `s040`, `s011_ch03`, `s020_ch03`), ngược trình tự `01:04` vs `01:10`, và `01:45–01:48` chưa cập. |
| Âm thanh | **17 / 20** | Nhạc nền kênh cân bằng tốt, không lấn giọng Konrad. Trừ 3đ do `o02` dính nhạc nền highlights lồng sẵn trong nguồn + cắt cụt đầu `01:10.0`. |
| Chữ trên hình | **8 / 15** | Tên chương, thẻ `s016_ch03`, phụ đề `o02` đúng mẫu. Trừ 7đ do 2 lỗi nặng v5.9 (`00:02` đè chân Wilmore, `00:21–00:23` đè vai Cooper) và thẻ thiếu `EDT`. |
| Chuyển động, điểm cắt, không rác tư liệu | **6 / 15** | Trừ 9đ do logo NASA `LIVE` (`00:38–00:40`), thẻ `GARY JORDAN` (`01:45`), mã camera `4182`/`41Ø1`, lặp cảnh (`00:49` ↔ `01:00`), flash-cut `01:49`. |
| Đúng thời đại, đúng vật | **10 / 15** | Đúng tàu, đúng người, đúng thời đại; trừ 5đ do sai giai đoạn/thời điểm trong sứ mệnh (`s008_ch03`, `s011_ch03`, `s020_ch03`). |
| Giọng đọc đúng | **10 / 10** | Rõ ràng, tự nhiên, khớp kịch bản và `lexicon_ok.md`. |
| **TỔNG** | **64 / 100** | **7 lỗi nặng**, 9 lỗi nhẹ. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 7
