### Báo cáo kiểm nháp chương `ch01` (*Das Ende einer Pause* – "Sự kết thúc của một khoảng lặng"), tập E002

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch01_20261206-101907/video.mp4) (720p, 96,7 giây) và nghe toàn bộ tiếng đã trộn [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch01_20261206-101907/audio.mp3) (96,7 giây), đối chiếu với kịch bản `ch01`, `oton.yaml`, `qa/lexicon_ok.md` và [review-brief.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/docs/review-brief.md).

#### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:13–00:14 và 00:16 | **Nặng** | Thiếu logo `R` bắt buộc ở góc phải trên (nhấp nháy): logo hiện từ 00:00–00:12, biến mất ở 00:13–00:14 (cảnh máy bay cánh quạt B-50), hiện lại ở 00:15, lại biến mất ở 00:16 (cảnh máy bay phản lực B-47) rồi mới hiện đều từ 00:17 đến hết chương. Trái luật logo `R` phải hiện liên tục từ giây đầu tới giây cuối trên mọi khung hình ở E002 bản dựng lại. | Kiểm tra lớp phủ `LogoBug` / bước render của đoạn cảnh 00:13–00:17 và render lại để logo `R` hiện ổn định, liên tục trên toàn bộ khung hình. |
| 00:49–00:50 | Nhẹ | Hình khớp lời chưa thật sát và bị cắt mép chữ tư liệu: lời đọc *„Hier geht es um die Höhe.“* ("Ở đây vấn đề là độ cao"), nhưng hình cắt sang bản đồ phẳng các đảo Thái Bình Dương (`MIDWAY`, `HAWAII`, `JOHNSTON`, `PALMYRA`, `CANTON`); chữ `WAKE` bên trái và `CHRISTMAS` bên phải bị cắt hụt khi crop 16:9. | Đổi đoạn tư liệu 00:49–00:50 sang cảnh gợi độ cao/tầng cao (tên lửa phóng thẳng lên hoặc góc nhìn hướng trời/không gian cùng thời) nếu có trong kho tư liệu tập. |
| 00:51 và 00:55 | Nhẹ | Nghe khá lộ hai tiếng hít hơi ngay trước câu *„Die Militärs haben eine Frage…“* ("Giới quân sự có một câu hỏi…") ở 00:51 và *„Was macht eine Atomexplosion…“* ("Một vụ nổ hạt nhân làm gì…") ở 00:55 do nhạc nền dịu xuống. | Hạ biên độ hoặc thêm fade-in ngắn (~50–100 ms) để dọn hai đoạn hít hơi này ở khâu trộn âm. |
| 01:27–01:30 | Nhẹ | Nhịp cắt hơi nhảy cóc: ở 01:27 lóe lên cảnh tên lửa bốc lửa trên bệ phóng rất ngắn (~1 giây), rồi cắt sang mây lóe sáng (01:28–01:29), rồi lại quay sang tên lửa phóng lên (01:30–01:32). Cần kiểm tra chính xác độ dài shot 01:27 để chắc không dưới 1 giây. | Kiểm tra độ dài shot 01:27 (đảm bảo ≥ 1 giây); nên bỏ shot ngắn 01:27 hoặc gộp liền hai cảnh phóng tên lửa để tránh nhảy hình tên lửa → mây → tên lửa. |

#### Nhận xét nhanh các điểm đạt tốt
- **Hình khớp lời**: Nhịp cắt khớp lời tốt ở các đoạn then chốt, đặc biệt là bản đồ Chiến tranh Lạnh (00:05–00:12), vụ nổ *Dominic* (00:38–00:40), tiêu đề phim tư liệu *FISH BOWL* (00:44–00:46), chuỗi *Radar / Funk / Raketen / blind machen* ("radar / liên lạc vô tuyến / tên lửa / tự làm mù mình", 00:56–01:06), bảng thử nghiệm năm 1958 *Teak / Orange / Yucca* (01:18–01:21) và đám mây nấm ở *„mehr Sprengkraft“* ("sức công phá lớn hơn", 01:33–01:36).
- **Âm thanh & tiếng gốc (`o04`)**: Nhạc nằm gọn dưới giọng, không lấn giọng, tắt hoàn toàn khi phát tiếng gốc `o04` (01:11–01:17) rồi lên lại mượt ở 01:18. Tiếng gốc rõ, phụ đề tiếng Đức và dòng người nói khớp chính xác `oton.yaml`. SFX tiết chế.
- **Chữ trên hình**: Tiêu đề `KAPITEL 1 / Das Ende einer Pause` (00:00–00:03) và nhãn thời điểm `John F. Kennedy, Juli 1962` (00:18–00:23, hợp lệ khi dùng phim tháng 7/1962 cho mốc lời tháng 3/1962, lời không khẳng định đó là chính bài phát biểu tháng 3, không tiền tố "Foto:") đều sạch, dễ đọc. Không có nhãn *Symbolbild* ("ảnh minh họa") hay chữ báo AI.
- **Thời đại & giọng đọc**: Toàn bộ tư liệu đúng giai đoạn 1958–1962, không lọt vật hiện đại, không rác băng VHS hay viền đen 4:3. Giọng Konrad đọc rõ, đúng năm (`1961`, `1962`, `1958`), ngữ điệu câu hỏi tự nhiên; các tên đã duyệt trong `qa/lexicon_ok.md` (*John F. Kennedy*, *USA*, *Dominic*, *Fishbowl*) đọc đúng và nhất quán.

#### Bảng chấm điểm (100 điểm)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 23/25 | Khớp rất tốt tổng thể; trừ nhẹ ở 00:49–00:50 (*Höhe* đi với bản đồ phẳng). |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19/20 | Trộn âm sạch, `o04` tắt nhạc chuẩn; trừ 1 điểm nhẹ cho 2 tiếng hít hơi ở 00:51 và 00:55. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 9/15 | Nhãn, tên chương, phụ đề tốt; trừ nặng do thiếu/nhấp nháy logo `R` ở 00:13–00:14 và 00:16. |
| Chuyển động, điểm cắt, không rác tư liệu | 13/15 | Không rác tư liệu; trừ nhẹ nhịp cắt nhảy cóc ở 01:27–01:30 và chữ bản đồ bị crop mép ở 00:49–00:50. |
| Đúng thời đại, đúng vật | 15/15 | Đúng hoàn toàn thời kỳ 1958–1962 và đúng sự vật. |
| Giọng đọc đúng | 10/10 | Đọc chuẩn, không lặp/nuốt chữ, nhất quán với `qa/lexicon_ok.md`. |
| **Tổng** | **89/100** | Còn 1 lỗi nặng (thiếu/nhấp nháy logo `R` ở 00:13–00:14 và 00:16) nên chưa đạt. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 89; LỖI NẶNG: 1
