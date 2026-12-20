# Sửa nội dung vòng 2 theo phiếu QC — ch09 (E012)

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

## Các cảnh hiện tại của chương ch09
- `s001_ch09` (`981.00-988.73`, dur=`7.73s`): `{"id": "s001_ch09", "ch": "ch09", "at": "ch09", "kind": "clip", "year": 2025, "src": "F30", "in": 72.0}`
- `s028` (`988.73-999.60`, dur=`10.87s`): `{"id": "s028", "ch": "ch09", "at": "ch09_2", "kind": "clip", "year": 2025, "src": "F30", "in": 97.9}`
- `s003_ch09` (`999.60-1005.00`, dur=`5.40s`): `{"id": "s003_ch09", "ch": "ch09", "at": "ch09_3", "kind": "clip", "year": 2025, "src": "F24", "in": 33.85, "infocard": {"type": "time", "text": "31. März 2025 · Pressekonferenz", "at": 0.3}}`
- `s004_ch09` (`1005.00-1024.43`, dur=`19.43s`): `{"id": "s004_ch09", "ch": "ch09", "at": "ch09_3:Presse", "kind": "clip", "year": 2025, "src": "F24", "in": 269.3}`
- `s005_ch09` (`1024.43-1030.04`, dur=`5.61s`): `{"id": "s005_ch09", "ch": "ch09", "at": "ch09_4", "kind": "clip", "year": 2024, "src": "F27", "in": 213.85}`
- `s005_ch09_p2` (`1030.04-1036.22`, dur=`6.18s`): `{"id": "s005_ch09_p2", "ch": "ch09", "at": 1030.04, "kind": "clip", "year": 2024, "src": "F27", "in": 0.05}`
- `s005_ch09_p3` (`1036.22-1042.97`, dur=`6.75s`): `{"id": "s005_ch09_p3", "ch": "ch09", "at": 1036.22, "kind": "clip", "year": 2024, "src": "F01", "in": 599.05}`
- `s029` (`1042.97-1052.63`, dur=`9.67s`): `{"id": "s029", "ch": "ch09", "at": "o10$", "kind": "clip", "year": 2025, "src": "F24", "in": 68.3}`
- `s030` (`1052.63-1064.07`, dur=`11.43s`): `{"id": "s030", "ch": "ch09", "at": "ch09_6", "kind": "clip", "year": 2025, "anchor": {"x": 0.5, "y": 0.12}, "src": "F24", "in": 120.0}`
- `s031` (`1064.07-1069.60`, dur=`5.53s`): `{"id": "s031", "ch": "ch09", "at": "ch09_6:Die#2", "kind": "clip", "year": 2025, "src": "F30", "in": 43.3}`
- `s032` (`1069.60-1077.60`, dur=`8.00s`): `{"id": "s032", "ch": "ch09", "at": "ch09_6:Als#2", "kind": "doc", "year": 2026, "img": "D01", "motion": "in", "focus": {"at": 0.5, "x": 0.5, "y": 0.42, "scale": 2.4}}`
- `s010_ch09` (`1077.60-1090.87`, dur=`13.27s`): `{"id": "s010_ch09", "ch": "ch09", "at": "ch09_7", "kind": "clip", "year": 2024, "src": "F28", "in": 0.0, "push": true}`
- `s140` (`1090.87-1093.33`, dur=`2.46s`): `{"id": "s140", "ch": "ch09", "at": "ch09_7:Erst", "kind": "clip", "year": 2024, "src": "F01", "in": 117.14}`
- `s125_x1` (`1093.33-1095.80`, dur=`2.47s`): `{"id": "s125_x1", "ch": "ch09", "at": 1093.33, "kind": "clip", "year": 2024, "src": "F01", "in": 443.54}`
- `s126` (`1095.80-1104.23`, dur=`8.43s`): `{"id": "s126", "ch": "ch09", "at": "ch09_8", "kind": "clip", "year": 2024, "src": "F14b", "in": 135.7}`
- `s013_ch09` (`1104.23-1114.03`, dur=`9.80s`): `{"id": "s013_ch09", "ch": "ch09", "at": "ch09_8:Die#2", "kind": "still", "year": 2025, "img": "I19", "anchor": {"x": 0.5, "y": 0.35}, "motion": "in"}`
- `s014_ch09` (`1114.03-1121.50`, dur=`7.47s`): `{"id": "s014_ch09", "ch": "ch09", "at": "ch09_9", "kind": "clip", "year": 2024, "src": "F06", "in": 65.0}`
- `s015_ch09` (`1121.50-1127.10`, dur=`5.60s`): `{"id": "s015_ch09", "ch": "ch09", "at": "ch09_9:Wilmore", "kind": "clip", "year": 2024, "src": "F06", "in": 80.0}`
- `s012_ch09` (`1127.10-1132.33`, dur=`5.23s`): `{"id": "s012_ch09", "ch": "ch09", "at": "ch09_9:Wir", "kind": "still", "year": 2026, "img": "P06", "anchor": {"x": 0.5, "y": 0.35}, "motion": "out"}`

## Phiếu QC gốc (`qc-chapter_ch09_v1.md`)

### Trạng thái đọc media
- **`video.mp4`** (`1280×720`, H.264, 30 fps, `151.33 s`, `18.9 MB` — xác nhận qua `ffprobe`): **KHÔNG XEM ĐƯỢC.** Công cụ `read_file` trả về `[video (video/mp4, 18.0 MB); omitted: unavailable]`. Do quy định cấm chạy lệnh shell ngoài `ffprobe` và không được đoán, toàn bộ 4 mục chấm hình ảnh (70/100 điểm) không thể thực hiện trong phiên này.
- **`audio.mp3`** (`MP3`, 48 kHz, stereo, `151.33 s`, `2.4 MB` — xác nhận qua `ffprobe`): **NGHE ĐƯỢC TOÀN BỘ** (00:00–02:31). Đã đối chiếu trực tiếp với `script.de.md` (chương `Die Verantwortung`), `oton.yaml` (`o09`, `o10`) và `lexicon_ok.md`.

---

### Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–02:31 | nặng | Không thể xem trực tiếp `video.mp4` (môi trường báo `omitted: unavailable`). Toàn bộ phần hình (khớp lời, thẻ `s003_ch09`, thanh chương, v5.9, cấm SVG, logo R, điểm cắt, đúng thời đại/vật) và 7 cảnh chuyển từ ảnh ghép v5.3 (`s003_ch09`, `s013_ch09`, `s015_ch09`, `s030`, `s125_x1`, `s126`, `s140`) chưa thể kiểm tra. | Chạy lại phiên `qc-chapter` trên môi trường/công cụ có hỗ trợ đọc trực tiếp `video/mp4` (hoặc cấp quyền tách/xem khung hình hợp lệ). Không được cho qua cổng khi chưa xác minh hình, đặc biệt 7 cảnh chuyển từ ảnh ghép (trong đó `s003_ch09`, `s015_ch09`, `s030`, `s125_x1`, `s126` có cảnh báo lỗi nặng v5.9 / sai người / sai thời điểm). |
| 01:11 | nhẹ | Nhạc nền không có khoảng ngắt hoặc hạ rõ trước khi công bố bước ngoặt (báo cáo ngày 19.02.2026 xếp loại *Type-A Mishap*). | Cân nhắc ngắt nhạc nhẹ hoặc hạ thêm `2–3 dB` khoảng `0,5–1 s` trước câu `Mit dem Bericht vom 19. Februar 2026…` để tạo nhấn cho cú lật. |

---

### Chi tiết phần đã kiểm tra (`audio.mp3`)
- **Âm thanh (19/20):** Nhạc nền acoustic/ambient nhẹ, nằm dưới giọng rõ ràng, không lấn giọng. Nhạc **tắt hoàn toàn** đúng lúc trong cả hai đoạn tiếng gốc: `o09` (00:29–00:43, Butch Wilmore) và `o10` (00:51–01:02, Butch Wilmore). Tiếng gốc rõ, đúng nội dung tiếng Anh trong `oton.yaml`. Không có SFX lố hay màu trailer. Khoảng nghỉ sau `o10` (01:02–01:03.5) khớp `[PAUSE 1.2s]` trước câu hỏi Nhịp 2.
- **Giọng đọc đúng (10/10):** Giọng Konrad đọc khớp đầy đủ từng câu kịch bản `script.de.md` chương `Die Verantwortung` (00:00–02:30), không nuốt chữ, không lặp chữ, không vỡ tiếng. Các con số (`286`, `4.576`, `195 Millionen`, `19. Februar 2026`, `sechs Freiheitsgraden`) và tên riêng (`Wilmore`, `Williams`, `Frank Rubio`, `Johnson Space Center`, `Houston`, `Boeing`, `NASA`, `Jared Isaacman`, `Type-A Mishap`, `Starliner`) đọc đúng theo chuẩn và danh sách đã duyệt trong `lexicon_ok.md`. Ngữ điệu câu hỏi Nhịp 2 (01:03–01:11) tự nhiên.

### Các mục chưa thể chấm (chờ xem `video.mp4`)
- Hình khớp lời, đúng lúc: `0/25` *(chưa xem được)*
- Chữ trên hình (thẻ `s003_ch09`, phụ đề `o09`/`o10`, thanh dòng thời gian `März 2025 → Feb. 2026`, v5.9, cấm SVG): `0/15` *(chưa xem được)*
- Chuyển động, điểm cắt, không rác tư liệu, logo R: `0/15` *(chưa xem được)*
- Đúng thời đại, đúng vật: `0/15` *(chưa xem được)*

*(Lưu ý riêng cho `qc-chapter` khi chạy lại với video: soi kỹ 7 cảnh chuyển từ ảnh ghép v5.3 gồm `s003_ch09`, `s013_ch09`, `s015_ch09`, `s030`, `s125_x1`, `s126`, `s140` — phiên này không đếm các cảnh đó vào số lỗi nặng vì chưa trực tiếp xem được khung hình để xác nhận bản render hiện tại đã sửa hay chưa.)*

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 29; LỖI NẶNG: 1
