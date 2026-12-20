# Báo cáo chấm lại `qc-chapter` — E012 `ch06` („Einstimmig“) — Lượt 2 (có phạm vi)

## 1. Phạm vi kiểm tra được & không kiểm tra được
- **Âm thanh ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch06_20261219-015212/audio.mp3)):** **Đã nghe trực tiếp toàn bộ** (`00:00–02:05`, MP3, 48 kHz, stereo, 125,16 s, 2.003.859 byte qua `ffprobe`).
- **Hình ảnh ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch06_20261219-015212/video.mp4)):** **KHÔNG mở xem được** (`read_file` trả về `[video (video/mp4, 16.2 MB); omitted: unavailable]`). Kiểm tra bằng `ffprobe` cho thấy file hợp lệ (H.264, 1280×720, 30 fps, AAC 48 kHz stereo, 125,17 s, 16.957.645 byte). Theo luật phiên chấm (không chạy lệnh shell ngoài `ffprobe`, không đoán khi không xem được), toàn bộ phần hình ảnh — gồm 4 cảnh đã đổi (`s137`, `s155`, `s133_c_x1`, `s150`), 6 cảnh kề, và 17 cảnh chuyển từ ảnh ghép v5.3 — **chưa thể xác minh**.

---

## 2. Đối chiếu lỗi lượt trước (2/2 lỗi nặng còn nguyên)
1. **`00:00–02:05` (nặng) — Chặn kiểm tra hình ảnh:** **CÒN LỖI.** Môi trường/công cụ đọc file vẫn trả `omitted: unavailable` với `video.mp4`.
2. **`00:24–00:39` (nặng) — Tiếng gốc `o03` (Bill Nelson) thiếu câu cuối so với `oton.yaml`:** **CÒN LỖI.** Trên `audio.mp3` bản hiện tại, Bill Nelson vẫn dừng ngay sau *"…is a result of a commitment to safety."* và **không có** câu *"Our core value is safety, and it is our North Star."* Trong khi `oton.yaml` (`o03.sub` và `o03.en`) vẫn giữ nguyên vế *"– unser Grundwert und unser Polarstern."* (và không xem được `video.mp4` để kiểm tra xem phụ đề render thực tế đã được cắt bớt hay chưa).

---

## 3. Bảng lỗi hiện tại

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–02:05` | **nặng** | **Chặn kiểm tra hình ảnh (còn từ lượt 1):** không mở xem được `video.mp4` (`omitted: unavailable`), nên không thể kiểm chứng hình khớp lời, 4 cảnh đã đổi (`s137`, `s155`, `s133_c_x1`, `s150`) và 6 cảnh kề, phụ đề tiếng gốc hiển thị thực tế, tên chương, thanh dòng thời gian `24. Aug. 2024 → Entscheidung`, logo R, điểm cắt, luật v5.9 / cấm SVG, cũng như 17 cảnh chuyển từ ảnh ghép v5.3 (`s003_ch06`, `s006_ch06`, `s007_ch06`, `s008_ch06`, `s019`, `s020`, `s043`, `s110`, `s112`, `s115`, `s133_b`, `s133_c_x1`, `s134_b`, `s134_b_x1`, `s137`, `s138`, `s138_x1`). | Chạy lại `qc-chapter` trên môi trường/công cụ hỗ trợ đọc trực tiếp stream video MP4, hoặc trích sẵn ảnh khung (hoặc ảnh ghép) truyền vào thư mục chấm cho người chấm kiểm chứng. |
| `00:24–00:39` | **nặng** | **Tiếng gốc `o03` (Bill Nelson) thiếu câu cuối so với `oton.yaml` (còn từ lượt 1):** âm thanh dừng ở *"…is a result of a commitment to safety."*, không có câu *"Our core value is safety, and it is our North Star."* Trong khi `oton.yaml` (`o03.sub`) vẫn ghi *"…Bekenntnisses zur Sicherheit – unser Grundwert und unser Polarstern."* (cảnh `s137`–`s133_c_x1` nằm trong vùng đổi của lượt này; chưa xác minh được phụ đề render trên hình do không xem được video). | Cắt bỏ vế *"– unser Grundwert und unser Polarstern."* trong `o03.sub` và *"Our core value is safety, and it is our North Star."* trong `o03.en` (nếu chủ đích dừng ở *"safety."*), **hoặc** tăng `dur` của `o03` trong `oton.yaml` (hiện `15.4 s`) thêm ~4–5 s từ `F14b` để lấy trọn câu cuối rồi trộn lại audio và render lại các cảnh tương ứng. |

---

## 4. Ghi nhận phần đã nghe trực tiếp (không phát hiện lỗi mới)
- **Giọng đọc Konrad:** Đọc đúng, đủ, rõ, khớp hoàn toàn kịch bản `ch06` („Einstimmig“), không nuốt chữ, không lặp chữ hay vỡ tiếng. Các tên riêng/thuật ngữ (`Houston`, `NASA`, `Starliner`, `ISS`, `Wilmore`, `Williams`, `Bill Nelson`, `Challenger`, `Columbia`, `Boeing`, `Crew Dragon`, `Endeavour`, `Crew-8`, `SpaceX`, `Crew-9`, `Steve Stich`) khớp `lexicon_ok.md`.
- **Nhạc nền & SFX:** Nhạc nền nằm gọn dưới giọng, không lấn lời; hạ/tắt gọn trước và trong hai đoạn tiếng gốc `o03` (`00:24–00:39`) và `o04` (`01:50–02:03`). SFX tiết chế, không mang màu trailer.
- **Tiếng gốc `o04` (Steve Stich, `01:50–02:03`):** Rõ, khớp đầy đủ với `oton.yaml` (`"…I wouldn't necessarily call it trust. I would call it a technical disagreement where we get a group of engineers together and they disagree on the risk level of what could potentially happen to the thrusters."`).

---

## 5. Bảng điểm (thang 100 — `docs/qc-checklist.md`)

| Mục | Điểm tối đa | Điểm | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 0 | Không xem được `video.mp4` |
| Âm thanh: nhạc, SFX, tiếng gốc | 20 | 15 | Nhạc/SFX/tiếng gốc rõ, tắt nhạc đúng chỗ; −5 do `o03` thiếu câu cuối so với `oton.yaml` và chưa xác minh phụ đề hiển thị |
| Chữ trên hình (v5.9 / cấm SVG) | 15 | 0 | Không xem được `video.mp4` |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 0 | Không xem được `video.mp4` |
| Đúng thời đại, đúng vật | 15 | 0 | Không xem được `video.mp4` |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, khớp kịch bản và `lexicon_ok.md` |
| **Tổng** | **100** | **25** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 25; LỖI NẶNG: 2
