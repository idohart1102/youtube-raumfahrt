Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch07_20261205-235842/video.mp4) (03:24, 1280×720) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch07_20261205-235842/audio.mp3) (03:24) của chương **ch07** (*„Ein Lichtstrahl“* — Một tia sáng), chấm lại có phạm vi (bộ máy bản 5).

### 1. Kiểm tra cảnh đã đổi, cảnh kề và các lỗi lượt trước
- **Lỗi nặng lượt trước tại `01:41–01:47` (`s228`, đã đổi) — ĐÃ HẾT (loại khỏi bảng lỗi):**
  - Cảnh hoạt hình vệ tinh Telstar bị lặp đã được thay bằng đoạn hoạt hình tư liệu Chiến tranh Lạnh minh họa quỹ đạo tên lửa/đầu đạn hạt nhân bay qua tầng khí quyển lên không gian, khớp trực tiếp với điều khoản cốt lõi của Điều IV Hiệp ước Không gian 1967 (*„Kein Staat darf Atomwaffen in eine Umlaufbahn um die Erde bringen.“* — Không quốc gia nào được đưa vũ khí hạt nhân vào quỹ đạo quanh Trái Đất).
  - Hoạt hình Telstar nay chỉ còn xuất hiện duy nhất một lần ở đúng đoạn kết về Telstar (`02:46–02:54`).
  - Thẻ chữ `Weltraumvertrag 1967, Artikel IV` (*Hiệp ước Không gian 1967, Điều IV*) đặt đè mượt từ `s226` sang `s228` (`01:39–01:43`), rõ chữ, không chép nguyên văn lời đọc tiếng Đức.
- **Cảnh kề `s226` (`01:32.7–01:40.9`) và `s229` (`01:48.4–01:54.2`):** Đạt, điểm cắt mượt, không rác tư liệu, đúng thời đại và khớp lời.
- **10 lỗi nhẹ từ lượt 3:** Đều còn nguyên (giữ mức `nhẹ` trong bảng dưới đây).
- **Kiểm tra toàn chương (giọng, âm thanh, luật cứng):**
  - Không phát hiện lỗi **nặng** mới hay lỗi **nhẹ-hoãn** mới.
  - Không có nhãn `Symbolbild` (*ảnh minh họa*) hay chữ/lời báo AI.
  - Âm thanh trộn tốt: nhạc nền dưới giọng, tắt gọn ở hai đoạn tiếng gốc (`o01` `00:31–00:46`, `o02` `01:05–01:13`), phụ đề tiếng gốc chính xác theo `oton.yaml`, đoạn kết chuyển guitar êm và giữ ~18 giây nền trống sau màn hình nguồn (`03:06–03:24`) đúng chuẩn màn hình kết.
  - Giọng Konrad đọc rõ, đúng số, năm, ngày và tên riêng trong `qa/lexicon_ok.md`, ngữ điệu câu hỏi *„Und Telstar?“* (*Còn Telstar thì sao?*) tự nhiên.

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:01–00:02 | nhẹ | Tiêu đề chương `KAPITEL 7` (*Chương 7*) / `Ein Lichtstrahl` (*Một tia sáng*) đặt trên nền chớp trắng vụ nổ Tightrope quá sáng, chữ `KAPITEL 7` gần như chìm vào nền, khó đọc trên điện thoại (lỗi vặt #18); đồng thời nhãn `Tightrope, November 1962` (*Tightrope, tháng 11/1962*) không có hộp nền ở 00:00–00:02 rồi sang 00:03 mới nhảy sang dạng có hộp đen. | Tăng lớp phủ tối (gradient/scrim) góc dưới trái trong 00:00–00:03 hoặc dời điểm bắt đầu clip vào sau/trước đỉnh chớp sáng; giữ nhất quán hộp nền cho nhãn thời điểm từ 00:00. |
| 00:03–00:07 | nhẹ | Khung hình trắng xóa hoàn toàn kéo dài 5 giây, không còn chi tiết hình ảnh. | Cắt bớt đoạn trắng xóa, chỉ giữ 1–2 giây đỉnh chớp rồi chuyển sang đoạn sau vụ nổ có hình khối rõ hơn. |
| 00:08–00:10 | nhẹ | Hình không khớp lời: lời nói về đàm phán giữa Washington, Moscow và London (*„Danach verhandeln Washington, Moskau und London.“* — Sau đó Washington, Moscow và London đàm phán), nhưng hình lại là khung giàn phóng/tháp trên bãi thử hạt nhân. | Đổi sang tư liệu ngoại giao/hội nghị hoặc ảnh toàn cảnh thời kỳ 1962–1963 liên quan đàm phán (ví dụ ảnh bàn đàm phán/hồ sơ hiệp ước). |
| 00:11–00:14 | nhẹ | Đặt sớm tài liệu và chữ quá nhỏ: lời mới nói tháng 7/1963 thống nhất ở Moscow nhưng hình chiếu trang thông cáo báo chí Nhà Trắng ngày 26/7/1963 về bài phát biểu của Kennedy; trang dọc đặt nhỏ trên nền đen nên chữ không đọc được trên điện thoại. | Đổi sang ảnh/tư liệu gắn với vòng đàm phán Moscow tháng 7/1963 (hoặc dùng bản thảo bài phát biểu đúng chỗ ở 00:22–00:30 và phóng lớn/zoom cận dòng tiêu đề cho đọc được). |
| 00:54–00:55 | nhẹ | Lặp tư liệu trong cùng chương (lỗi vặt #16): ảnh màu lễ ký phê chuẩn `Washington, 7. Oktober 1963` (*Washington, 7/10/1963*) dùng chớp nhoáng 2 giây ở đây rồi lại dùng y hệt ở 01:24–01:32; mạch lời lúc 00:54 đang nói về bài phát biểu 26/7/1963. | Giữ ảnh `Washington, 7. Oktober 1963` ở đúng vị trí 01:24–01:32; thay 00:54–00:55 bằng ảnh/clip khác về văn bản hiệp ước hoặc Kennedy phát biểu ngày 26/7. |
| 00:56–01:04 | nhẹ | Trang văn bản dọc (`Page 7` — Trang 7) đứng 9 giây trên nền đen, chữ quá nhỏ không thể đọc trên màn hình điện thoại. | Phóng lớn và lia chậm (pan/zoom) vào đúng đoạn trích dẫn câu ngạn ngữ ở cuối trang để người xem đọc được chữ, hoặc rút ngắn và cắt xen ảnh Kennedy. |
| 01:05–01:17 | nhẹ | Cảnh mây trắng đen sau vụ nổ kéo dài 13 giây (vượt ngưỡng 12 giây, lỗi vặt #17), gần giống cảnh nền ở `o01` (00:31–00:48), không ăn nhập với thông điệp „bước đi đầu tiên“ ở `o02`, và 01:15–01:17 gần như trắng mờ mất chi tiết. | Thay một phần cảnh nền từ 01:14–01:17 (hoặc toàn bộ 01:05–01:17) bằng tư liệu gắn với bầu không khí ký kết/bước ngoặt ngoại giao 1963, cắt gọn dưới 10–12 giây/cảnh. |
| 01:54–02:45 | nhẹ | Đồ họa quỹ đạo NASA SVS lặp 4 lần trong 50 giây (01:54–01:55, 02:01–02:05, 02:23–02:25, 02:35–02:45), gây nhảy hình (jump cut) rõ rệt tại 02:39→02:40 khi khung hình đột ngột đổi từ chấm xanh (`Active Satellites`) sang chỉ còn chấm cam (`Tracked Earth-Orbiting Objects`); còn nguyên dòng chú thích tiếng Anh gốc của NASA ở góc trên trái. | Giảm số lần cắt về cùng một đoạn NASA SVS (thay 1–2 chỗ bằng tư liệu quỹ đạo/vệ tinh hiện đại khác), bỏ cú jump cut ở 02:39→02:40 và crop nhẹ/che dòng chữ tiếng Anh gốc của NASA. |
| 02:45 | nhẹ | Chuyển hình hơi trễ: lời đã sang câu hỏi *„Und Telstar?“* (*Còn Telstar thì sao?*) nhưng hình vẫn giữ đồ họa Trái Đất hiện đại thêm gần 1 giây tới 02:46 mới cắt sang Telstar. | Dời điểm cắt cảnh Telstar sớm lên khoảng 0,8–1 giây vào đúng lúc bắt đầu câu *„Und Telstar?“*. |
| 03:00–03:05 | nhẹ | Màn hình nguồn bị lặp chữ tiêu đề `QUELLEN` (*Nguồn*) hai lần ở cột trái (một tiêu đề trên cùng và một dòng `QUELLEN` ngay đầu danh sách cột trái); dòng `Juri D.K., CC by 4.0` viết thường `by` không thống nhất với `CC BY 4.0` ở các dòng khác. | Xóa dòng `QUELLEN` thừa ở đầu cột trái và sửa `CC by 4.0` thành `CC BY 4.0` trong mẫu màn hình nguồn. |

### 3. Bảng điểm (thang 100 — `docs/qc-checklist.md`)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 19/25 | Cảnh then chốt `s228` (01:41–01:47) đã khớp tốt; trừ nhẹ 5 chỗ lệch/trễ nhỏ còn từ lượt 3. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20/20 | Trộn mượt, tắt nhạc đúng lúc có tiếng gốc, phụ đề chuẩn, nhạc kết đẹp. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 11/15 | Thẻ Điều IV và nhãn thời điểm phần lớn rõ; trừ lỗi chói chữ đầu chương, chữ tài liệu nhỏ, chữ tiếng Anh gốc NASA SVS và lỗi lặp `QUELLEN`. |
| Chuyển động, điểm cắt, không rác tư liệu | 11/15 | Các điểm cắt quanh `s226`–`s228`–`s229` mượt; trừ chớp trắng 5 giây, lặp ảnh ký kết, cảnh mây 13 giây và jump cut 02:39→02:40. |
| Đúng thời đại, đúng vật | 15/15 | Đã hết lỗi sai vật ở `01:41–01:47`; toàn bộ tư liệu khớp đúng mốc thập niên 1960 và 2023–2026. |
| Giọng đọc đúng | 10/10 | Đọc chuẩn, tự nhiên, không lỗi phát âm hay nuốt chữ. |
| **Tổng** | **86/100** | **0 lỗi nặng**, 10 lỗi nhẹ cũ (0 lỗi nhẹ-hoãn mới). |

KẾT LUẬN: ĐẠT; ĐIỂM: 86; LỖI NẶNG: 0
