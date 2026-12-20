# Sửa nội dung vòng 2 theo phiếu QC — ch06 (E012)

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

## Các cảnh hiện tại của chương ch06
- `s001_ch06` (`584.53-592.60`, dur=`8.07s`): `{"id": "s001_ch06", "ch": "ch06", "at": "ch06_1", "kind": "clip", "year": 2024, "src": "F14b", "in": 30.0}`
- `s002_ch06` (`592.60-597.07`, dur=`4.47s`): `{"id": "s002_ch06", "ch": "ch06", "at": "ch06_1:Die#2", "kind": "clip", "year": 2024, "src": "F14b", "in": 130.0}`
- `s003_ch06` (`597.07-601.10`, dur=`4.03s`): `{"id": "s003_ch06", "ch": "ch06", "at": "ch06_1:Wilmore", "kind": "clip", "year": 2024, "src": "F02", "in": 8.03}`
- `s110` (`601.10-608.93`, dur=`7.83s`): `{"id": "s110", "ch": "ch06", "at": "ch06_1:Bill", "kind": "still", "year": 2021, "img": "P03", "motion": "in", "anchor": {"x": 0.5, "y": 0.45}}`
- `s137` (`608.93-611.32`, dur=`2.39s`): `{"id": "s137", "ch": "ch06", "at": "o03", "kind": "clip", "year": 2025, "src": "F30", "in": 19.04}`
- `s137_x1` (`611.32-613.70`, dur=`2.38s`): `{"id": "s137_x1", "ch": "ch06", "at": 611.32, "kind": "clip", "year": 2024, "src": "F02", "in": 12.44}`
- `s133_b` (`613.70-616.10`, dur=`2.40s`): `{"id": "s133_b", "ch": "ch06", "at": 613.7, "kind": "clip", "year": 2024, "src": "F01", "in": 725.54}`
- `s133_b_x1` (`616.10-618.50`, dur=`2.40s`): `{"id": "s133_b_x1", "ch": "ch06", "at": 616.1, "kind": "clip", "year": 2024, "src": "F05", "in": 187.04}`
- `s133_c` (`618.50-620.66`, dur=`2.16s`): `{"id": "s133_c", "ch": "ch06", "at": 618.5, "kind": "clip", "year": 2024, "src": "F05", "in": 196.91}`
- `s133_c_x1` (`620.66-622.83`, dur=`2.17s`): `{"id": "s133_c_x1", "ch": "ch06", "at": 620.66, "kind": "clip", "year": 2025, "src": "F18", "in": 22.24}`
- `s112` (`622.83-624.70`, dur=`1.87s`): `{"id": "s112", "ch": "ch06", "at": 622.83, "kind": "clip", "year": 2024, "src": "F02", "in": 0.05}`
- `s006_ch06` (`624.70-629.77`, dur=`5.07s`): `{"id": "s006_ch06", "ch": "ch06", "at": "ch06_2", "kind": "clip", "year": 2024, "src": "F28", "in": 89.6}`
- `s007_ch06` (`629.77-635.17`, dur=`5.40s`): `{"id": "s007_ch06", "ch": "ch06", "at": "ch06_2:Auf", "kind": "clip", "year": 2024, "src": "F03", "in": 118.05}`
- `s008_ch06` (`635.17-642.83`, dur=`7.67s`): `{"id": "s008_ch06", "ch": "ch06", "at": "ch06_2:Für#2", "kind": "clip", "year": 2025, "src": "F23", "in": 30.0}`
- `s018` (`642.83-650.03`, dur=`7.20s`): `{"id": "s018", "ch": "ch06", "at": "ch06_2:Bewiesen", "kind": "clip", "year": 2024, "src": "F17", "in": 38.32}`
- `s019` (`650.03-659.53`, dur=`9.50s`): `{"id": "s019", "ch": "ch06", "at": "ch06_3", "kind": "clip", "year": 2024, "src": "F01", "in": 320.0}`
- `s043` (`659.53-665.27`, dur=`5.73s`): `{"id": "s043", "ch": "ch06", "at": "ch06_3:Für#2", "kind": "clip", "year": 2024, "src": "F20", "in": 26.07}`
- `s044` (`665.27-673.03`, dur=`7.77s`): `{"id": "s044", "ch": "ch06", "at": "ch06_3:Ihre", "kind": "still", "year": 2022, "img": "I27", "motion": "in"}`
- `s020` (`673.03-680.20`, dur=`7.17s`): `{"id": "s020", "ch": "ch06", "at": "ch06_4", "kind": "clip", "year": 2024, "src": "F21", "in": 131.0}`
- `s014_ch06` (`680.20-688.23`, dur=`8.03s`): `{"id": "s014_ch06", "ch": "ch06", "at": "ch06_4:Stattdessen", "kind": "clip", "year": 2024, "src": "F17", "in": 131.5}`
- `s113` (`688.23-695.30`, dur=`7.07s`): `{"id": "s113", "ch": "ch06", "at": "ch06_5", "kind": "still", "year": 2024, "img": "P04", "motion": "in"}`
- `s138` (`695.30-697.90`, dur=`2.60s`): `{"id": "s138", "ch": "ch06", "at": "o04", "kind": "clip", "year": 2024, "src": "F20", "in": 33.04}`
- `s138_x1` (`697.90-700.50`, dur=`2.60s`): `{"id": "s138_x1", "ch": "ch06", "at": 697.9, "kind": "clip", "year": 2024, "src": "F20", "in": 40.51}`
- `s134_b` (`700.50-703.05`, dur=`2.55s`): `{"id": "s134_b", "ch": "ch06", "at": 700.5, "kind": "clip", "year": 2024, "src": "F20", "in": 7.34}`
- `s134_b_x1` (`703.05-705.60`, dur=`2.55s`): `{"id": "s134_b_x1", "ch": "ch06", "at": 703.05, "kind": "clip", "year": 2024, "src": "F20", "in": 44.07}`
- `s115` (`705.60-709.70`, dur=`4.10s`): `{"id": "s115", "ch": "ch06", "at": 705.6, "kind": "clip", "year": 2024, "src": "F06", "in": 7.08}`

## Phiếu QC gốc (`qc-chapter_ch06_v1.md`)

# Báo cáo kiểm nháp chương `ch06` ("Einstimmig") — Tập E012

## 1. Tình trạng mở & kiểm tra media
- **Hình ảnh — [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch06_20261219-002654/video.mp4): KHÔNG XEM ĐƯỢC.**
  - Khi mở trực tiếp bằng công cụ đọc file, hệ thống trả về: `[video (video/mp4, 16.5 MB); omitted: unavailable]`.
  - Theo lệnh cấm không chạy lệnh shell ngoài `ffprobe` và nguyên tắc không đoán khi không xem được, **toàn bộ 4 mục chấm hình ảnh và 18 cảnh chuyển từ ảnh ghép v5.3 chưa được kiểm chứng trực tiếp**.
  - Thông số kỹ thuật từ `ffprobe`: hợp lệ, dài `00:02:05.17` (`125.17 s`), `1280×720`, H.264 (High, `yuv420p`, `bt709`, `30 fps`, `930 kb/s`, `3755` khung), kèm luồng âm thanh AAC stereo `48 kHz` (`163 kb/s`), dung lượng `17.26 MB` (`16.5 MiB`).
- **Âm thanh — [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch06_20261219-002654/audio.mp3): ĐÃ NGHE TOÀN BỘ (`00:00` – `02:05`).**
  - Thông số kỹ thuật từ `ffprobe`: hợp lệ, dài `00:02:05.16` (`125.16 s`), MP3 stereo `48 kHz`, `128 kb/s`, dung lượng `2.00 MB`. Khớp thời lượng với `video.mp4`.

---

## 2. Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–02:05` | **nặng** | **Chặn kiểm tra hình ảnh:** không mở xem được `video.mp4` (`omitted: unavailable`), nên không thể xác minh hình khớp lời, chữ trên hình, phụ đề tiếng gốc hiển thị, tên chương, thanh dòng thời gian, logo R, điểm cắt, luật v5.9/cấm SVG, cũng như 18 cảnh chuyển từ ảnh ghép v5.3. | Chạy lại phiên `qc-chapter` trên môi trường/phiên có hỗ trợ đọc trực tiếp stream video MP4 (hoặc cấp quyền/đầu vào ảnh khung tách sẵn cho người chấm) để kiểm chứng đầy đủ phần hình ảnh. |
| `00:24–00:39` | **nặng** | **Tiếng gốc `o03` (Bill Nelson) thiếu câu cuối so với `oton.yaml`:** trên `audio.mp3`, đoạn phát biểu dừng lại ở *"…is a result of a commitment to safety."* và **không có** câu *"Our core value is safety, and it is our North Star."* Trong khi đó, `oton.yaml` (`o03.sub`) vẫn ghi *"…Bekenntnisses zur Sicherheit – unser Grundwert und unser Polarstern."* (chưa xem được phụ đề thực tế trên `video.mp4`, nhưng nếu dựng từ `oton.yaml` sẽ xảy ra lệch phụ đề–tiếng gốc). | Tăng `dur` của `o03` trong `oton.yaml` (hiện `15.4 s`) thêm khoảng 4–5 giây từ nguồn `F14b` để lấy trọn câu *"Our core value is safety, and it is our North Star."* (và cập nhật lại mốc chương), **hoặc** nếu chủ đích chỉ lấy đến *"safety."* thì cắt bỏ vế *"– unser Grundwert und unser Polarstern."* khỏi `o03.sub` và `o03.en`. |

*(Lưu ý: không có lỗi phát âm/lời đọc nào phát hiện trong `audio.mp3`. Riêng việc lời đọc mở đầu ngay tại `00:00` không đủ cơ sở kết luận lỗi vì không thấy tên chương trên hình.)*

---

## 3. Kiểm tra chi tiết phần âm thanh đã nghe (`audio.mp3`)
- **Khớp kịch bản (`[KAPITEL: Einstimmig]`):** khớp đủ từng câu từ *"In Houston kommt die Führung der NASA am 24. August 2024…"* (`00:00`) đến *"…fasst die Abwägung in einem Satz zusammen."* (`01:50`). Không lặp chữ, không nuốt chữ, không vỡ tiếng hay lạc giọng.
- **Phát âm & `lexicon_ok.md`:** mọi tên riêng/con số đều khớp chuẩn đã duyệt hoặc đọc rõ tự nhiên (*Houston*, *NASA*, *24. August 2024*, *Starliner*, *Wilmore*, *Williams*, *ISS*, *Bill Nelson*, *Challenger*, *Columbia*, *Boeing*, *Crew Dragon*, *Endeavour*, *Crew-8* / *"Crew acht"*, *SpaceX*, *Crew-9* / *"Crew neun"*, *Steve Stich* / *"Steve Stitch"*).
- **Trộn âm (nhạc nền & SFX):**
  - Nhạc nền đệm đều dưới giọng Konrad (`00:00–00:24` và `00:40–01:50`), không lấn giọng.
  - Nhạc tắt sạch trước và trong cả hai đoạn tiếng gốc `o03` (`00:24–00:39`) và `o04` (`01:50–02:04`), vào lại mượt sau đó.
  - SFX tiết chế, không có tiếng lố màu trailer hay nhiễu đột ngột.
- **Tiếng gốc `o04` (Steve Stich, `01:50–02:04`):** rõ tiếng, trọn câu (*"I wouldn't necessarily call it trust. I would call it a technical disagreement where we get, uh, a group of engineers together and they disagree on the risk level of what could potentially happen to the thrusters."*), khớp `oton.yaml`.

---

## 4. Các mục hình ảnh & 18 cảnh chuyển từ ảnh ghép v5.3 chưa thể xác minh
Do không xem được `video.mp4`, toàn bộ 18 cảnh được chuyển từ vòng ảnh ghép v5.3 (bao gồm các cảnh đã bị gắn `LỖI NẶNG v5.9` đè chữ thanh chương, logo nguồn dưới logo R, sai tàu/sai sự kiện/sai ngày) **chưa được kiểm tra và giữ nguyên trạng thái chưa xác minh**:
- `s003_ch06`, `s006_ch06`, `s007_ch06`, `s008_ch06`, `s019`, `s020`, `s043`, `s044`, `s110`, `s112`, `s115`, `s133_b`, `s133_c_x1`, `s134_b`, `s134_b_x1`, `s137`, `s138`, `s138_x1`.

*(Không tính 18 cảnh này vào số lỗi nặng đã xác nhận trực tiếp để tránh đoán; cần soi trực tiếp từng cảnh khi có môi trường xem được `video.mp4`.)*

---

## 5. Bảng chấm điểm (`docs/qc-checklist.md` — mục Chương)
*(70/100 điểm thuộc 4 mục hình ảnh tạm giữ `0` do không xem được `video.mp4`, không cấp điểm khống.)*

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 0 | Không xem được `video.mp4` |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 15 | Mix & tắt nhạc đạt; trừ 5 đ do `o03` thiếu câu cuối so với `oton.yaml` và chưa kiểm được phụ đề hiển thị |
| Chữ trên hình | 15 | 0 | Không xem được `video.mp4` |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 0 | Không xem được `video.mp4` |
| Đúng thời đại, đúng vật | 15 | 0 | Không xem được `video.mp4` |
| Giọng đọc đúng | 10 | 10 | Đã nghe trọn `audio.mp3`, khớp kịch bản và `lexicon_ok.md` |
| **Tổng** | **100** | **25** | Chưa đủ điều kiện duyệt do chặn hình ảnh + lỗi `o03` |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 25; LỖI NẶNG: 2
