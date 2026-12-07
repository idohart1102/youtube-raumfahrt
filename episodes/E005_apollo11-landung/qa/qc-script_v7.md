# Báo cáo chấm cổng kịch bản (`qc-script`) — E005 (Apollo 11)

## 1. Đánh giá nhanh theo 7 mục cổng kịch bản

1. **Dữ kiện (`facts.md`)**: Rất sạch. Toàn bộ con số, ngày tháng, tên riêng, mốc thời gian và lời trích đều khớp `facts.md` (kể cả F22 đã sửa đúng sang `einer früheren Mondfähre` thay cho bản cũ LM-1). Không có lỗi sai sự thật. Chỉ có **2 chi tiết bối cảnh nhỏ** đúng lịch sử nhưng chưa có dòng nguồn trong `facts.md`:
   - `Zwei Männer stehen darin` (ch00) / `Die beiden Männer stehen` (ch02) — việc phi hành gia đứng trong tàu đổ bộ chưa ghi ở `facts.md`.
   - `Die Fähre ist schneller als geplant.` (ch02) — `facts.md` F09 chỉ ghi qua mốc sớm và hạ cánh dài, chưa nêu rõ nguyên nhân là vận tốc lớn hơn kế hoạch.
2. **Lời hứa tiêu đề (`promise.md`) & 60 giây đầu**:
   - **Con số tiêu đề trong 60 giây đầu**: Tiêu đề `Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte`. Cụm `Er ist 26 Jahre alt.` nằm ở khoảng chữ thứ 99 + 4,8 giây tiếng gốc/nghỉ ≈ **giây thứ 50** (trong 60 giây đầu), đi kèm `Apollo 11`, `Programmalarm / Zwölfhundertzwei`, `Weiter. Oder Abbruch.`.
   - **Trả lời hứa trước mốc 75%**: Được trả cụ thể ngay ở **ch04 (~44% kịch bản)** qua giải thích cơ chế tự khởi động lại ưu tiên của phần mềm MIT và khoảnh khắc quyết định: `„Solange es sich nicht wiederholt, ist es in Ordnung.“ ... Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond. [O-TON o02]`, sau đó củng cố ở **ch05 (~53%)** với `„Same type!“` và đỉnh hạ cánh ở **ch07 (~70%)**.
3. **Cấu trúc**: Mở ngay giữa cảnh báo động 1202, thang câu hỏi rõ ràng, cú rẽ đều tay, không lặp chương. Có **1 lỗi nhẹ về trình tự/nhịp** ở ch06: câu `Am Ende setzt er Eagle rund 60 Meter dahinter ab.` nhảy cóc tới lúc đáp xong trước khi ch07 kể màn đếm ngược nhiên liệu và tìm bãi đáp.
4. **Đạo đức**: Không có người chết trong sự kiện chính; nhắc ngắn gọn và tôn trọng việc Jack Garman (2016) và Margaret Hamilton (2026) qua đời. Không liên quan chủ đề Quốc xã. Không quy lỗi oan cho Armstrong.
5. **Tiếng Đức & kiểm cảnh báo A.9**:
   - Văn phong phim tài liệu tự nhiên, câu gọn (trung bình 7,7 chữ), rất hợp đọc thành tiếng.
   - Xác nhận cảnh báo của máy A.9 ở ch02 (`Er merkt: Sie sind zu früh dran.`): `Sie` ở đây là đại từ ngôi 3 số nhiều ("họ" = Armstrong và Aldrin), viết hoa do đứng sau dấu hai chấm, **không phải** xưng `Sie` với khán giả → không phải lỗi.
   - Có **2 lỗi quy chiếu đại từ** dễ làm người nghe khựng nhẹ (ch00 `einer von ihnen`, ch06 `Augen hat er keine. Er nimmt...`), **1 câu dài hơi** ở ch08, **1 chỗ chuyển thì nhẹ** ở ch09 và vài chi tiết định dạng số cho TTS.
6. **Điều mới so với video tiếng Đức cùng đề**: Rất rõ so với các video tiếng Đức cùng đề (`brief.md`, `promise.md`): buổi mô phỏng cuối 05/07/1969 và câu „hai dấu hiệu“ của Richard Koos (OH 2023), kênh thoại phòng sau và cuộn băng Lynn Dunseith, cơ chế 800 Hz lệch pha lấy 13% năng lực tính toán đã biết từ trước mà không sửa, gỡ 2 huyền thoại (nhiên liệu thực tế ~350 kg / ~45 giây; Bales không làm một mình và Koos phản bác việc „mô phỏng cứu cuộc hạ cánh“), ống nhiên liệu đóng băng sau hạ cánh, bài phát biểu „Stop / Wait / Go“ của Nixon và mốc Margaret Hamilton mất 30/09/2026.
7. **Minh bạch AI**: Không có bất kỳ câu hay từ nào báo AI (giọng tổng hợp, ảnh AI) trong toàn bộ lời đọc. Đạt luật từ E002.

*(Tham khảo thêm 6 tiêu chí kênh mẫu — áp chính thức từ E006: 1. Mở cảnh & câu hỏi lớn 9/10; 2. Thang câu hỏi & cú rẽ 9/10; 3. Tiếng gốc/tài liệu gốc trải đều 3 phần 9/10; 4. Nhân vật sợi chỉ cảm xúc 9/10; 5. Chạm DACH 3 phút đầu 8/10; 6. Không liệt kê biên niên 8,5/10.)*

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: `Die Antwort muss aus Houston kommen. Für diesen Alarm ist einer von ihnen zuständig.` | Nhẹ | Lỗi quy chiếu đại từ (`ihnen` số nhiều không có danh từ số nhiều tương ứng ngay trước đó; câu trước chỉ có `Houston`, dễ nhầm ngược về Armstrong/Aldrin). | `Die Antwort muss aus Houston kommen. Dort sitzen Dutzende Fachleute an ihren Konsolen – doch für diesen Alarm ist nur einer von ihnen zuständig.` (hoặc gọn: `Im Kontrollzentrum in Houston ist ein einziger Mann für diesen Alarm zuständig.`) |
| ch00 & ch02: `Zwei Männer stehen darin...` / `Die beiden Männer stehen...` | Nhẹ | Chi tiết đúng lịch sử (tàu đổ bộ không có ghế) nhưng chưa có dòng căn cứ trong `facts.md`. | Giữ nguyên lời đọc và bổ sung 1 dòng vào `facts.md` (tàu đổ bộ LM không có ghế, hai phi hành gia đứng có dây giữ), hoặc đổi ch00 thành `Zwei Männer sind an Bord, Neil Armstrong und Buzz Aldrin.` |
| ch02: `Die Fähre ist schneller als geplant.` | Nhẹ | `facts.md` F09 chỉ ghi qua mốc sớm và hạ cánh dài, chưa ghi rõ là „nhanh hơn kế hoạch“. | Bổ sung căn cứ vào `facts.md`, hoặc sửa thành `Die Fähre ist zu weit voraus.` |
| ch04: `Doch nur Sekunden später meldet Aldrin etwas, das in Houston niemand hören will.` | Nhẹ | F14 (102:38:53) tới F15 (102:39:14) cách nhau 21 giây; `nur Sekunden später` dễ gợi cảm giác 3–5 giây. | `Doch nur gut zwanzig Sekunden später meldet Aldrin etwas, das in Houston niemand hören will.` |
| ch06: `Augen hat er keine. Er nimmt die Steuerung halb in die Hand.` | Nhẹ | Lỗi quy chiếu đại từ: `er` ở câu trước chỉ máy tính (`der Computer`), sang câu sau `Er` đổi sang chỉ Armstrong khiến người nghe bị khựng. | `Augen hat er keine. Armstrong nimmt die Steuerung halb in die Hand.` |
| ch06: `Am Ende setzt er Eagle rund 60 Meter dahinter ab.` | Nhẹ | Nhảy cóc trình tự/lộ kết quả sớm: nói đã hạ cánh xong ở cuối ch06 trong khi ch07 mới vào đoạn hỏi nhiên liệu 8%, đếm ngược 60/30 giây và tìm bãi đáp. | Bỏ câu này ở ch06 (kết đoạn bằng `Auch über diesen fliegt er hinweg.`), chuyển chi tiết 60 m sang đầu đoạn tìm bãi đáp ở ch07: `Armstrong hat einen Platz gefunden, rund 60 Meter hinter dem kleinen Krater. Glatt, ohne große Steine.` |
| ch08: `Die dreißig Sekunden, die Duke ansagt, zählen bis zu jener Grenze, ab der Armstrong noch zwanzig Sekunden zum Landen hätte.` | Nhẹ | Câu 21 chữ lồng 2 mệnh đề quan hệ (`die...`, `ab der...`), hơi nặng hơi khi đọc to và hơi dùng `hätte` ở hiện tại giả định thay vì quá khứ giả định. | `Die dreißig Sekunden, die Duke ansagt, zählen nur bis zu dieser Grenze. Danach hätte Armstrong immer noch zwanzig Sekunden zum Landen gehabt.` |
| ch08: `2000` (ch04), `6400` (ch08) so với `400.000` (ch10) | Nhẹ | Chưa thống nhất dấu phân cách hàng nghìn theo chuẩn Đức, có thể khiến TTS đọc không đồng đều. | Thống nhất viết `2.000`, `6.400`, `400.000` (hoặc kiểm kỹ phát âm số khi chạy TTS). |
| ch09: `Im Nebenraum lief an diesem Tag ein eigenes Tonband mit. Ein Vorgesetzter, Lynn Dunseith, hört es sich nach der Landung an...` | Nhẹ | Chuyển thì đột ngột từ Präteritum (`lief`) sang Präsens tường thuật (`hört`, `sagt`) giữa hai câu liền kề. | `Im Nebenraum läuft an diesem Tag ein eigenes Tonband mit. Ein Vorgesetzter, Lynn Dunseith, hört es sich nach der Landung an und sagt nur: „Oh mein Gott.“` |

---

## 3. Đề xuất mục thêm/kiểm trong `core/lexicon.yaml` (cho giọng Konrad)

Các từ tiếng Anh, tên riêng, viết tắt và giờ dễ bị TTS Đức đọc lệch hoặc không nhất quán cần khai/kiểm ở bước `giong`:
- **Tên người & địa danh**: `Steve Bales` (/beɪlz/, tránh đọc *Ba-les*), `Jack Garman`, `Gene Kranz` (`Gene` /dʒiːn/, tránh *Ge-ne*), `Charlie Duke` (/djuːk/), `Buzz Aldrin`, `Neil Armstrong`, `Michael Collins` (tránh *Mi-cha-el* kiểu Đức), `Richard Koos` (/kuːs/), `Lynn Dunseith` (rất dễ đọc sai), `Margaret Hamilton`, `Ottumwa` (/əˈtʌmwə/ — rất dễ đọc sai), `Iowa` (/ˈaɪəwə/), `Houston`, `Kennedy Space Center`, `West Crater`.
- **Thuật ngữ / viết tắt tiếng Anh**: `GUIDO` (NASA đọc *Gai-do* /ˈɡaɪdoʊ/, không đọc *Gui-do* kiểu Đức), `Guidance Officer`, `the Trench`, `Capcom`, `Eagle`, `MIT` (thống nhất *Em-Ai-Ti*), `Go`, `Same type`, `Rendezvous-Radar`.
- **Giờ & số**: `20:17 Uhr`, `21:17 Uhr` (kiểm tránh tách số/đọc kiểu Anh), `2.000`, `6.400`, `400.000`, `Saturn fünf` (đã viết bằng chữ nên an toàn cho TTS).

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md`)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 19 | Không có sai sự thật; 2 chi tiết bối cảnh nhỏ (`stehen`, `schneller als geplant`) chưa ghi dòng nguồn trong `facts.md`, 1 cụm `nur Sekunden später` hơi gọn cho 21 s |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 | `26 Jahre alt` ở ~50 s; trả lời hứa cụ thể ở ch04 (~44%) và ch05 (~53%) |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 | Mạch chặt, lôi cuốn; trừ nhẹ 1 câu lộ kết quả hạ cánh sớm ở cuối ch06 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Không có vấn đề |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 | Giọng kể rất tự nhiên; trừ nhẹ 2 lỗi quy chiếu đại từ (`ihnen`, `Er`), 1 câu dài lồng mệnh đề ở ch08, 1 chỗ lệch thì nhẹ ở ch09 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Nhiều tư liệu và góc gỡ huyền thoại mới (Koos OH 2023, băng Dunseith, 800 Hz/13%, nhiên liệu 45 s, ống đóng băng, Nixon) |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 | Sạch hoàn toàn |
| **Tổng** | **100** | **94** | **0 lỗi nặng** (khuyến nghị sửa nhanh 2 lỗi quy chiếu đại từ và câu cuối ch06 trước khi chạy TTS) |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
