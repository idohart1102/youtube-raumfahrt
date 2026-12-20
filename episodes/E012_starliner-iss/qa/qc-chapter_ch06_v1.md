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
