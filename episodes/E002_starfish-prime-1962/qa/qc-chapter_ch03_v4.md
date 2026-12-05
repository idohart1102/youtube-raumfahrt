### Báo cáo kiểm nháp chương `ch03` — Tập `E002` (lượt chấm lại có phạm vi)

Đã mở xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch03_20261205-234745/video.mp4) (`00:00–02:08`) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch03_20261205-234745/audio.mp3).

---

### 1. Tình trạng lỗi lượt trước & các cảnh đã đổi / cảnh kề
- **`00:49–00:58` (Lỗi nặng cũ ở `s097`, cụm cảnh đổi `s096`–`s100`) — ĐÃ HẾT** *(không đưa vào bảng lỗi)*:
  - `s096` (`00:46.7–00:48.6`, cảnh kề) nối liền sang `s097` (`00:48.6–00:51.1`, đã đổi): nền trời đêm bừng sáng giữ liên tục qua hết câu *„Mitten in der Nacht wird es hell“* (giữa đêm trời bừng sáng), không còn bị cắt tối ngược về khung Mauna Loa hay đứng hình.
  - `s099` (`00:51.1–01:00.0`, đã đổi): thay bằng 3 khung hình động tư liệu 1962 trong trạm quan sát/theo dõi tối đèn (sĩ quan bước qua dãy màn hình tròn, cận tay ghi chép sổ cạnh máy `148`, vòm gương quang học quan sát bầu trời), khớp lời *„steht ein Beobachter auf dem Atoll Kwajalein. Er notiert, was er sieht“* (một người quan sát đứng trên đảo san hô Kwajalein, ông ghi lại những gì nhìn thấy), đúng thời đại, không rác tư liệu, không nhãn cấm.
  - `s100` (`01:00.0–01:01.4`, cảnh kề): cắt mượt vào chớp trắng lóe sáng đúng câu *„Ein weißer Blitz“* (một tia chớp trắng), nối gọn sang cầu sáng mở rộng ở `01:01`.
- **6 lỗi nhẹ lượt trước** (`00:08–00:09`, `00:19–00:27`, `00:28–00:29`, `01:05–01:09`, `01:19–01:30`, `01:58`): đều **còn nguyên**, giữ nguyên mức **Nhẹ** trong bảng dưới đây.
- **Lỗi mới ở cảnh đã đổi và cảnh kề (`s096`, `s097`, `s099`, `s100`)**: không có.
- **Lỗi nặng mới toàn chương**: không có.
- **Lỗi nhẹ mới ở cảnh không đổi (`nhẹ-hoãn`)**: không có (`0/3`).
- **Âm thanh, chữ trên hình và giọng đọc**: nhạc nền dưới giọng rõ ràng, hạ/tắt gọn ngay trước điểm rẽ `[RẼ]` (`01:18–01:21`), không SFX quá tay; chữ tên chương `KAPITEL 3 — Nachthimmel über Honolulu` (`00:00–00:02`) rõ nét, không có nhãn `Symbolbild` hay chữ báo AI; giọng Konrad đọc đúng kịch bản, số liệu và các tên đã duyệt trong `qa/lexicon_ok.md` (`Kwajalein`, `Kauai`, `Honolulu`, `Johnston`, `Thor`, `Hawaii`).

---

### 2. Bảng lỗi còn lại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:08–00:09` | Nhẹ | **Lỗi cũ còn nguyên**: cuối cảnh toàn cảnh đảo Johnston (`00:09`) vẫn lọt ~1 giây khung chuyển mờ sang bản đồ tiếng Anh bị cắt cụt chữ ở mép (`KE`, `CHRISTMA...`); lời đọc *„Auf Johnston startet die Thor“* (trên đảo Johnston tên lửa Thor rời bệ) nhưng không có hình phóng tên lửa. | Cắt bỏ ~1 giây cuối trước khi bản đồ mờ hiện lên; ghép cảnh phóng tên lửa Thor ban đêm vào đúng mốc `00:08–00:10`. |
| `00:19–00:27` | Nhẹ | **Lỗi cũ còn nguyên (`s088s`)**: lời kể về tàu nghiên cứu Liên Xô không mời mà tới (*„Ein sowjetisches Forschungsschiff. Auch Moskau will sehen, was hier passiert.“* — một tàu nghiên cứu Liên Xô, cả Moskva cũng muốn xem điều gì xảy ra ở đây), nhưng hình là bản đồ lưu trữ tiếng Anh nối mạng trạm theo dõi của Mỹ (`FAIRBANKS`, `CALIF.`, `HAWAII`, `FIJI`, `SAMOA`…), không có tàu biển/tàu nghiên cứu; hai ô chữ mép trái bị cháy sáng trắng không đọc được và lặp bộ bản đồ vừa lọt ở `00:09` lẫn dùng lại ở `01:39–01:43`. | Thay `s088s` (`00:19–00:27`) bằng tư liệu tàu biển/tàu nghiên cứu thời 1962 trên biển (khai `stand_in` nếu khác chiếc cụ thể, không thêm nhãn lên hình) hoặc cảnh quan sát ban đêm trên biển. |
| `00:28–00:29` | Nhẹ | **Lỗi cũ còn nguyên (`s092`)**: hình nhân viên đội mũ lưỡi trai, đeo kính râm và tai nghe đứng ngoài trời **ban ngày nắng sáng**, lệch bối cảnh ban đêm (23h giờ Hawaii) của vụ thử Starfish Prime. | Thay 2 giây `00:28–00:29` bằng cảnh trạm theo dõi/phòng điều khiển trong nhà nối mượt sang `00:30–00:32` hoặc cảnh radar/bầu trời đêm. |
| `01:05–01:09` | Nhẹ | **Lỗi cũ còn nguyên**: cảnh đám mây nổ có vệt khói vòng xoắn màu đen ở `01:05–01:09` lặp lại y nguyên đoạn tư liệu đã dùng ở `00:33–00:37`. | Giữ cảnh vệt khói vòng xoắn ở `01:05–01:09` (khớp câu *„Ringe… wie eingefroren“* — những vòng tròn như đóng băng) và thay đoạn `00:33–00:37` bằng một góc quay chớp nổ/cầu lửa khác chưa dùng. |
| `01:19–01:30` | Nhẹ | **Lỗi cũ còn nguyên (`s104`)**: ~12 giây nền trời đỏ cam gần như tĩnh nối ngay sau `01:10–01:18`, tạo thành ~21 giây liên tục xem nền trời đỏ cam; mất cú đổi hình ở `[RẼ]` (`01:19–01:21`) và lệch lời kể khoảng 300 đèn đường ở Honolulu tắt, chuông báo động réo (`01:22–01:30`). | Thay `s104` (`01:19–01:30`) bằng tư liệu đường phố/đèn đường đô thị ban đêm thập niên 1960 (khai `stand_in`, lời giữ nguyên không khẳng định đúng cảnh Honolulu đêm đó) để mở nhịp `[RẼ]`. |
| `01:58` | Nhẹ | **Lỗi cũ còn nguyên (`s113`)**: cảnh hai kỹ thuật viên đeo tai nghe tại bàn máy chỉ dài ~1 giây (dưới ngưỡng 1,5 giây), gây hơi giật. | Kéo dài cảnh lên tối thiểu 2 giây (bớt ~1 giây ở cảnh kề) hoặc bỏ hẳn để nối thẳng `01:55–01:57` sang `01:59`. |

---

### 3. Bảng điểm hiện tại của chương (`ch03`)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc (25) | 18 | Đoạn `00:47–01:00` đã sửa rất khớp lời; còn lệch ở `00:08–00:09`, `00:19–00:27`, `01:19–01:30`. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ (20) | 19 | Nhạc cân bằng dưới giọng, ngắt gọn trước `[RẼ]` (`01:18–01:21`), không lỗi trộn tiếng. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được (15) | 13 | Tên chương rõ, không nhãn cấm; trừ nhẹ chữ bản đồ bị cắt mép (`00:09`) và cháy sáng (`00:19–00:27`). |
| Chuyển động, điểm cắt, không rác tư liệu (15) | 10 | Hết đứng hình nặng ở `00:49–00:58`; còn lặp clip (`01:05–01:09`), 21s trời đỏ (`01:10–01:30`), cảnh ngắn ~1s (`01:58`) và đuôi chuyển mờ (`00:09`). |
| Đúng thời đại, đúng vật (15) | 14 | Tư liệu nhất quán thập niên 1960, kể cả `s099` mới; trừ nhẹ cảnh ban ngày nắng sáng ở `00:28–00:29`. |
| Giọng đọc đúng (10) | 10 | Đọc tròn chữ, đúng số liệu và đúng các tên đã duyệt trong `qa/lexicon_ok.md`. |
| **Tổng** | **84 / 100** | **0 lỗi nặng**, 6 lỗi nhẹ cũ, 0 lỗi `nhẹ-hoãn`. |

KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0
