Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch00_20261206-095908/video.mp4) (1280×720, 30 fps, 105,1 giây) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch00_20261206-095908/audio.mp3) (105,1 giây) của chương `ch00` tập E002, đối chiếu với kịch bản, `oton.yaml`, `qa/lexicon_ok.md`, [review-brief.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/docs/review-brief.md) và [edl.json](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/edl.json).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:20–00:21 | nhẹ | Ở câu *„…liegt eine winzige Insel“* (`s005`, `F04`), hình chủ yếu là máy bay ném bom cất cánh trên đường băng nên chưa bật rõ ý «hòn đảo nhỏ xíu» giữa đại dương. | Đổi sang đoạn quay trên không thấy rõ đảo Johnston nhỏ giữa biển (hoặc dùng đoạn toàn cảnh đảo từ `F01`/`F04` nếu không trùng `s023`). |
| 01:04–01:17 | nhẹ | 4 cảnh liên tiếp (`s016` → `s017` → `s017b` → `s018`) đều dùng cùng kiểu mô phỏng quả địa cầu chấm quỹ đạo của NASA SVS (`F17`/`F16`/`F14`), gây nhảy hình kiểu jump-cut (xa cam → gần cam → xa xanh → giật về xa cam `F17` ở 01:17 gần giống 01:04–01:08); đoạn 01:16–01:17 (*„Moskau weist das zurück“*) bị lặp hình và thiếu chuyển đổi trực quan. | Rút gọn còn tối đa 2 cảnh quỹ đạo mượt (không quay lại `F17` ở `s018`); với câu *„Moskau weist das zurück“* đổi sang ảnh/cảnh khác phù hợp bối cảnh (ví dụ Điện Kremlin `I13` đã có trong [footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/footage.yaml), nếu chưa dùng trùng cận kề). |
| 01:04–01:17 | nhẹ | Chữ chú giải tiếng Anh có sẵn ở góc trái trên của tư liệu NASA SVS (*„Tracked Earth-Orbiting Objects“* suốt 01:04–01:17 và *„Active Satellites“* ở 01:12–01:16) nằm trên video tiếng Đức và tự đổi dòng/mất chữ giữa các điểm cắt. | Cắt nhẹ/zoom khung hoặc che nền đen góc trái trên của clip NASA SVS để bỏ chữ tiếng Anh sẵn có. |
| 01:32–01:34 | nhẹ | Ý mới *„Ein kurzer Hinweis, bevor wir zurückgehen“* (01:32–01:33) vẫn giữ cảnh mây sáng `s021` của câu trước, rồi `s023` (`F01`, `in: 6.34`) mở đầu bằng khoảng 1 giây khung mây xám tím mờ (01:34) trước khi vào cảnh bệ phóng rõ nét ở 01:35. | Dời mốc bắt đầu `s023` sớm lên từ `ch00_5:Ein` và đẩy `in` của `F01` thêm khoảng 1 giây (lên ~7,3 s) để cắt bỏ khung mờ chuyển cảnh ở 01:34. |

### Chấm điểm chi tiết (thang 100)

| Mục | Điểm | Nhận xét |
|---|---|---|
| Hình khớp lời, đúng lúc | 22/25 | Tổng thể khớp rất tốt: sa bàn 400 km (00:46–00:55, dài ~9,5 s trước mốc 2:00) khớp từng vế thành phố / biển / 400 km; phóng Thor, tiếng gốc `o03`, đầu đạn, Telstar đều đúng lúc. Trừ 3 điểm cho 3 chỗ nhẹ ở 00:20–00:21, 01:16–01:17 và 01:32–01:34. |
| Âm thanh | 20/20 | Nhạc nền êm dưới giọng Konrad; tắt sạch trong suốt `o03` (00:29–00:37) rồi vào lại mượt ở 00:38; tiếng gốc rõ ràng, cân mức; SFX tiết chế; khoảng nghỉ `[PAUSE 1.0s]` ở 01:03–01:04 tự nhiên. |
| Chữ trên hình | 13/15 | Logo R 3 màu góc phải trên hiện liên tục từ 00:00 đến hết chương, không bị đè chữ. Nhãn `Honolulu`, `400 km` và phụ đề `o03` đúng lời dịch/người nói trong `oton.yaml`, rõ trên màn hình nhỏ; không có nhãn `Symbolbild` hay chữ báo AI. Trừ 2 điểm do chữ tiếng Anh có sẵn của NASA SVS (01:04–01:17). |
| Chuyển động, điểm cắt, không rác tư liệu | 12/15 | Cảnh mở 00:00–00:05 là hình quả cầu lửa ấn tượng, lần chuyển cảnh đầu ở ~00:05.5–00:06 (đúng cửa sổ 5–8 giây); không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền nhau; không khung đen, nhiễu VHS hay viền đen 4:3. Trừ 3 điểm do 4 cảnh NASA SVS nhảy hình lặp nhau (01:04–01:17) và khung mờ 01:34. |
| Đúng thời đại, đúng vật | 15/15 | Tư liệu 1962 đúng thời kỳ và sự kiện; các cảnh `stand_in` (`s001`, `s003`, `s016`–`s019`) đều khai trong `edl.json` và lời đọc không khẳng định sai sự kiện. |
| Giọng đọc đúng | 10/10 | Giọng Konrad rõ, đều âm sắc; các tên riêng (`Honolulu`, `Hiroshima`, `Florida` đúng sổ đã duyệt), số liệu và năm (`8. Juli 1962`, `1.450`, `1,4`, `400`, `2026`, `US-Militärs`, `US-Regierung`) đọc chuẩn tiếng Đức; ngữ điệu câu hỏi ở 01:20–01:23 tự nhiên; không lặp hay nuốt chữ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
