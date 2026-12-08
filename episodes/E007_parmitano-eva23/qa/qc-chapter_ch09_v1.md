### Báo cáo kiểm nháp chương `ch09` („Ein Schnorchel im Helm“) · Tập E007

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch09_20261208-221627/video.mp4) (1280×720, 30 fps, 03:13.77) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch09_20261208-221627/audio.mp3) (48 kHz, 03:13.75), đối chiếu với kịch bản chương 9, [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md) và bảng từ điển đã duyệt `qa/lexicon_ok.md`.

---

### 1. Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 01:56–02:13 (lặp lại ở 03:01–03:07) | **nặng** | **Sa bàn vẽ sai vị trí ống thở (`Schnorchel`) và luồng khí**: trên ảnh mặt cắt mũ có sẵn ống ruột gà trắng ở ngay trước miệng, nhưng đường vẽ đồ họa `Schnorchel` (01:57–02:07) và mũi tên luồng khí xanh (02:08–02:13; 03:01–03:07) lại chạy từ dưới cằm cắt ngang qua má lên tận giữa trán, chấm nhãn `Schnorchel` đặt giữa trán — hoàn toàn lệch khỏi ống thở thật. Ngoài ra, mũi tên trắng ở 02:10–02:13 chỉ thẳng từ trên đỉnh đầu xuống trán không có dấu loại trừ, dễ gây hiểu nhầm luồng khí đi từ trên xuống. | Chỉnh lại tọa độ đường vẽ, chấm `Schnorchel` và mũi tên luồng khí xanh trong component Remotion để bám đúng dọc ống thở ruột gà trắng từ thân áo lên trước miệng; ở 02:10–02:13 bỏ mũi tên từ trên xuống hoặc thêm dấu gạch chéo loại trừ rõ ràng. |
| 02:46 và 02:49 | **nặng** | **Rác tư liệu (vỡ khung hình / nhiễu nặng)**: trong đoạn video ngoài ISS (02:44–02:49), tại mốc 02:46 toàn khung bị vỡ hạt nhiễu tuyết đen-trắng gần kín màn hình; tại mốc 02:49 khung hình tiếp tục vỡ khối/nhòe bóng ma (macroblocking/lỗi giải mã khung) nặng ngay trước khi cắt sang 02:50. | Cắt bỏ hai đoạn lỗi tại 02:46 và 02:49, chọn đoạn sạch khác trong clip gốc EVA-27 hoặc thay bằng tư liệu sạch của chuyến EVA-27 (Gerst/Wiseman). |
| 03:08–03:13 | **nặng** | **Sai nhân vật ở câu kết chương**: lời đọc nhắc đích danh đồng khóa ESA của Gerst (*„was seinem Jahrgangskollegen passiert ist“* — tức Luca Parmitano), nhưng ảnh cận mặt phi hành gia trong mũ EMU lại mang **cờ Mỹ** rõ trên vai trái và gương mặt bên trong là **Chris Cassidy** (NASA, có tóc đen ngắn), không phải Luca Parmitano (cờ Ý, đầu trọc). | Thay ảnh 03:08–03:13 bằng ảnh thật của chính Luca Parmitano trong bộ đồ EMU (có cờ Ý / đúng gương mặt Parmitano) thuộc Expedition 36. |
| 02:05–02:07 | nhẹ | **Chữ trong sa bàn khó đọc do đè chủ thể**: dòng nhãn màu xanh nhạt `Luftzufuhr aus Rumpf` đặt đè trực tiếp lên ống thở ruột gà màu trắng sáng, làm phần chữ `Luftzu...` mất tương phản, rất khó đọc trên màn hình điện thoại. | Dời nhãn `Luftzufuhr aus Rumpf` sang vùng nền xanh tối bên phải ống thở kèm đường dẫn ngắn (hoặc tăng tương phản/đổ bóng nền). |
| 02:14–02:17 | nhẹ | **Hình khớp lời yếu & nghi vấn sai thời đại**: lời nói về quy trình kiểm tra tấm đệm HAP áp dụng *từ sau 2013* (*„Zur Routine gehört seitdem eine Kontrolle des Polsters“*), nhưng ảnh chỉ chiếu nữ phi hành gia **Peggy Whitson** (`P. WHITSON`) đứng mỉm cười tạo dáng cạnh mũ EMU còn đóng kín vỏ bọc bảo vệ trắng (không kiểm tra đệm); đồng phục xanh vai xám là kiểu thập niên 2000 (nhiều khả năng ảnh Expedition 5/16 trước 2013 — thời điểm chưa có HAP). | Kiểm tra lại năm chụp ảnh trong `footage.yaml`; nên thay bằng tư liệu thật từ sau 2013 cho thấy phi hành gia/kỹ thuật viên chuẩn bị hoặc kiểm tra bên trong mũ EMU có HAP. |
| 03:07 | nhẹ | **Nhãn `HAP-Check` xuất hiện quá muộn**: trên cảnh sa bàn 03:00–03:07, chữ `HAP-Check` mãi tới 03:07 mới hiện ra rồi 03:08 cắt sang cảnh mới (chưa tới 1 giây, không kịp đọc). | Dời mốc hiện `HAP-Check` sớm lên khoảng 03:04 (đúng lúc lời đọc *„auf Feuchtigkeit am Nacken geprüft“*) để hiện đủ ~3 giây. |
| 01:08 | nhẹ | **Nhạc nền chưa hạ/ngắt trước mốc `[RẼ]`**: kịch bản có mốc `[RẼ]` trước câu *„Und auch am 16. Juli gab es ein frühes Zeichen“*, nhưng nhạc nền vẫn chạy đều qua mốc này tới tận ~01:17 mới lắng xuống. | Hạ hoặc ngắt nhẹ nhạc nền (fade out 0,5–1 s) ngay trước 01:08 rồi vào lại ở 01:09–01:10. |
| 00:27–00:32; 02:53–02:59 | nhẹ | **Thanh dòng thời gian hơi chìm trên nền sáng**: dòng `Oktober 2014 · Gerst` (00:27–00:32 trên nền mây trắng) và `Februar 2014 · Bericht` (02:53–02:59 trên nền vai áo trắng) có độ tương phản thấp. | Tăng nhẹ độ tối dải gradient mép dưới (bottom vignette) hoặc tăng nhẹ bóng chữ cho thanh dòng thời gian. |

---

### 2. Kiểm tra riêng các hạng mục bắt buộc

- **Tên chương (00:00–00:03)**: `Ein Schnorchel im Helm` — đúng luật (chỉ tên chương, không có „KAPITEL“ hay số chương), đọc rõ trên nền tối.
- **Thẻ thông tin trên hình**:
  - `01:12.2` `[time]` `12:35 UTC · ISS` (3,4 s): khớp `facts.md` (F17+F18: 11:57 + 38 phút = ~12:35 UTC), mang thông tin mới (lời chỉ nói „Nach 38 Minuten“), một dòng gọn góc dưới trái, không đè thanh dòng thời gian hay logo R (nền logo bàn điều khiển phía sau hơi nhiều màu nhưng vẫn đọc được). **Đạt.**
  - `02:39.9` `[person]` `Alexander Gerst · ESA-Astronaut, 38` (3,5 s): khớp `facts.md` (F53: sinh 03.05.1976 → 38 tuổi ngày 07.10.2014), đặt trên đúng hình Alexander Gerst, rất rõ nét, không đè thanh chương hay logo R. **Đạt.**
- **Thanh dòng thời gian chương**: `Februar 2014 · Bericht → Oktober 2014 · Gerst` — khớp `facts.md` (F42, F53), mảnh gọn, không kiểu slide, chạy suốt từ sau tên chương (~00:04) tới hết chương (chỉ hơi chìm nhẹ trên nền trắng ở 2 đoạn nêu trong bảng).
- **Chú thích hình khó hiểu (`caption`)**: không có; các cảnh tư liệu đều tự rõ.
- **Logo R & nhãn cấm**: logo R có mặt liên tục ở góc phải trên xuyên suốt từ 00:00 đến 03:13; không có nhãn `Symbolbild`, không có nhãn báo AI, không có chữ nguồn/credit.
- **Âm thanh & Giọng đọc**: không có tiếng gốc (O-Ton) trong chương này. Nhạc nền giữ mức hợp lý dưới giọng, không lấn giọng; SFX chuyển cảnh ở 01:42–01:43 tiết chế. Giọng Konrad đọc trọn vẹn, tự nhiên, không nuốt/lặp chữ, không vỡ tiếng; mọi tên riêng và số/ngày/năm (`Chris Hansen`, `ISS-Programms`, `20. Dezember 2013`, `26. Februar 2014`, `49`, `HAP`, `Rick Mastracchio`, `Michael Hopkins`, `Alexander Gerst`, `Blue Dot`, `Reid Wiseman`, `ESA-Astronaut`) đúng chuẩn `qa/lexicon_ok.md`.

---

### 3. Bảng điểm (theo `docs/qc-checklist.md` mục „Chương“)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 14 | 25 | Trừ do sa bàn lệch vị trí Schnorchel/luồng khí, ảnh Peggy Whitson lệch ý kiểm tra HAP, và sai người ở câu kết chương |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 | 20 | Nhạc sạch dưới giọng, SFX tiết chế; trừ nhẹ vì chưa hạ/ngắt nhạc trước `[RẼ]` 01:08 |
| Chữ trên hình (tên chương, thẻ, nhãn, thanh dòng thời gian) | 11 | 15 | Hai thẻ thông tin & tên chương đạt tốt; trừ do chữ `Luftzufuhr aus Rumpf` bị đè nền trắng, `HAP-Check` hiện quá muộn (<1 s) và thanh thời gian hơi chìm trên nền sáng |
| Chuyển động, điểm cắt, không rác tư liệu | 9 | 15 | Nhịp cắt và logo R ổn; trừ nặng do vỡ khung/nhiễu nặng ở 02:46 và 02:49 |
| Đúng thời đại, đúng vật | 8 | 15 | Trừ nặng do sai người ở 03:08–03:13 (Chris Cassidy cờ Mỹ thay vì Parmitano), sai vị trí chi tiết sa bàn, và nghi vấn thời đại ảnh Peggy Whitson |
| Giọng đọc đúng | 10 | 10 | Không lỗi đọc tên, số, năm; khớp `qa/lexicon_ok.md` |
| **Tổng cộng** | **71** | **100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 3
