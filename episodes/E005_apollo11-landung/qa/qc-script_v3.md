# Báo cáo cổng kịch bản (`qc-script`) – E005 (Apollo 11)

## 1. Đánh giá nhanh theo 7 yêu cầu
1. **Dữ kiện (`facts.md`)**: Nhìn chung khớp tốt với nguồn ALSJ, Garman, Eyles, Koos, Nixon. Tuy nhiên có **1 lỗi nặng** (ch08 gắn chức danh „Der Ingenieur“ cho Paul Fjeld — không có trong `facts.md` và sai nghề nghiệp thực tế vì ông là sử gia/người chú thích tư liệu Apollo, không phải kỹ sư) và **4 câu thiếu dòng căn cứ trong `facts.md`** (ch03 ×2, ch06, ch07) cùng 1 chỗ giản lược thiếu „pro Achse“ (ch08).
2. **Lời hứa tiêu đề & con số trong 60 giây đầu**:
   - Tiêu đề đã chốt: *„Apollo 11: Der 26-Jährige, der trotz Alarm ‚Go‘ sagte“*.
   - **Câu trả lời hứa (trước mốc 75%)**: được trả cụ thể tại **ch04 (~48% kịch bản)**: *„Für Garman heißt das: Solange der Alarm nicht ständig kommt, fliegt der Computer weiter… Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond. [O-TON o02]“* và củng cố tại **ch05 (~58%)** với 1201 (*„Same type!“*).
   - **Con số `26` trong 60 giây đầu**: xuất hiện ở từ ~112 (*„Er ist 26 Jahre alt.“*), cộng 4,8 giây của `[O-TON o01]` + `[PAUSE 0.8s]` ước khoảng **56–60 giây** (khá sát mép 60 giây nếu giọng đọc chậm nhẹ; nên rút gọn 10–15 chữ phía trước để rơi chắc quanh 45–50 giây).
3. **Cấu trúc**: Mở giữa cảnh tốt (khoang Eagle, đèn 1202), thang câu hỏi rõ, cú rẽ đều, không lặp chương và không dùng lại `[O-TON]`. Có 2 điểm gãy mạch nhẹ: mở ch06 bằng đại từ *„Er“* ngay sau thẻ chương, và ch10 chen câu Margaret Hamilton ngay trước *„Seine handgeschriebene Liste“* khiến đại từ sở hữu bị lệch người.
4. **Đạo đức**: Không có người chết, không liên quan Quốc xã; công bằng với tổ bay (không đổ lỗi Armstrong ở công tắc radar) và tôn vinh tập thể.
5. **Tiếng Đức & kiểm cảnh báo máy (`qa/script_check.md`)**:
   - Cảnh báo *„Er merkt: Sie sind zu früh dran.“*: **không phải lỗi** — *„Sie“* ở đây là ngôi thứ ba số nhiều (Armstrong & Aldrin), viết hoa đúng chính tả vì mở đầu mệnh đề độc lập sau dấu hai chấm.
   - Nhịp đọc ngắn gọn, tự nhiên; còn lỗi tham chiếu đại từ ở ch10, 2 chỗ viết số `1202`/`1201` không đồng nhất với chữ `Zwölfhundertzwei`/`Zwölfhunderteins` (rủi ro TTS đọc kiểu nghìn), và vài chỗ diễn đạt hơi sát tiếng Anh/chưa tròn nghĩa.
6. **Điều mới so với video tiếng Đức cùng đề**: Rất tốt — đưa đủ mô phỏng 05/07 và lời Koos (OH 2023), kênh thoại phòng sau & băng Dunseith, lệch pha 800 Hz biết từ LM-1 nhưng không sửa (13%), gỡ 2 huyền thoại (nhiên liệu ~45 giây; Bales/mô phỏng không cứu một mình), ống nhiên liệu đóng băng sau hạ cánh, phát biểu Nixon 400.000 người, mốc Hamilton 30/09/2026.
7. **Minh bạch AI**: Đạt — không có câu nào trong lời đọc nhắc tới AI, giọng tổng hợp hay ảnh AI.

*(Tham khảo 6 tiêu chí kênh mẫu luồng v4 — bắt buộc từ E006: 1. Mở giữa cảnh & câu hỏi 60s đầu: 9/10; 2. Thang câu hỏi & cú rẽ: 9/10; 3. Nhân chứng/tài liệu gốc ở cả ba phần: 8/10; 4. Nhân vật sợi chỉ cảm xúc – Bales & tờ giấy Garman: 9/10; 5. Chạm khán giả DACH trong 3 phút đầu – 21:10/21:17 tối Chủ nhật: 8/10; 6. Không liệt kê biên niên ở giữa tập: 9/10.)*

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch08: *„Der Ingenieur Paul Fjeld, der die Landung später Sekunde für Sekunde aufgearbeitet hat, sieht es anders.“* | **Nặng** | **Sai sự thật & không có trong `facts.md`**: `facts.md` chỉ ghi Paul Fjeld là người chú thích bản ghi ALSJ của NASA (F25), không phải kỹ sư („Ingenieur“); thực tế ông là sử gia/nhà nghiên cứu lịch sử tàu đổ bộ Apollo. | *„Paul Fjeld, der die Landung später für die NASA dokumentiert hat, sieht es anders.“* (hoặc *„Der Raumfahrthistoriker Paul Fjeld, der die Landung später im Detail aufgearbeitet hat, sieht es anders.“* và ghi rõ vào `facts.md`) |
| ch10: *„Und Margaret Hamilton, deren Team die Software gebaut hat, ist am 30. September 2026 gestorben, mit 90 Jahren. / Seine handgeschriebene Liste hat er aufgehoben. 2001 erzählt er: Eine Kopie hat er noch immer, unter einer Plastikfolie.“* | Nhẹ | **Lệch tham chiếu đại từ**: *„Seine … er“* (của ông ấy) đứng ngay sau câu về Margaret Hamilton (giống cái), gây hẫng cho người nghe; đồng thời đặt lời kể năm 2001 sau câu Garman mất năm 2016 bị ngược trình tự thời gian. | Đưa phần tờ giấy của Garman lên trước khi ông mất, và đặt câu Margaret Hamilton xuống sau: *„Jack Garman steigt bei der NASA bis in die Führungsebene auf. Seine handgeschriebene Liste hebt er auf – 2001 erzählt er, eine Kopie liege noch immer unter einer Plastikfolie. 2016 stirbt er, mit 72 Jahren. Und Margaret Hamilton, deren Team die Software gebaut hat, ist am 30. September 2026 gestorben, mit 90 Jahren.“* |
| ch03: *„Garman hilft ihnen nach eigener Erinnerung dabei, Computerfehler zu erfinden.“* | Nhẹ | **Thiếu căn cứ trong `facts.md`**: chi tiết này chưa có dòng nào trong `facts.md`. | Bỏ câu này, hoặc bổ sung trích dẫn chính xác từ `[GAR]` kèm số trang vào `facts.md` trước khi giữ nguyên câu tiếng Đức. |
| ch03: *„Im Nebenraum dachte man sich zuerst nichts dabei. Für sie war es nur eine Übung.“* | Nhẹ | **Thiếu căn cứ trong `facts.md`**: F29 chỉ có *„it scared everybody to death“* và F62 ghi Kranz rất không vui, chưa có phản ứng phòng sau. | Bổ sung dẫn chứng `[GAR]` vào `facts.md`, hoặc sửa bám sát F29/F62: *„Es war nur eine Übung. Aber im Kontrollraum hat der Abbruch alle zu Tode erschreckt. Vor allem den Flugdirektor.“* |
| ch06: *„Aldrin schaut kaum nach draußen. Er hat die Augen auf den Instrumenten. Er liest Armstrong die Zahlen vor. Höhe. Sinkrate. Vorwärtsgeschwindigkeit.“* | Nhẹ | **Thiếu căn cứ đầy đủ trong `facts.md`**: `facts.md` chỉ mới ghi F44 (*„40 feet, down 2 1/2“*) và F71 (*„Ease her down“*), chưa có chi tiết *„schaut kaum nach draußen“* và *„Vorwärtsgeschwindigkeit“*. | Bổ sung 1 dòng nguồn `[ALSJ]` vào `facts.md` cho vai trò đọc thông số của Aldrin (đây là sự thật lịch sử, chỉ thiếu dòng trong bảng `facts.md`). |
| ch07: *„Und dann sagt Aldrin etwas, das es in keiner Simulation so gab.“* | Nhẹ | **Thiếu căn cứ trong `facts.md`**: `facts.md` (F44, F47) không nêu chi tiết mô phỏng chưa từng có bụi Mặt Trăng. | Bổ sung nguồn vào `facts.md`, hoặc sửa bám sát F47: *„Und dann meldet Aldrin etwas, das den Moment plötzlich greifbar macht.“* |
| ch00: *„Er ist 26 Jahre alt.“* (từ ~112, ước ~56–60 giây) | Nhẹ | **Sát ngưỡng 60 giây đầu** cho con số của tiêu đề; nếu giọng đọc chậm nhẹ sẽ trượt qua mốc 60 giây. | Rút gọn 10–15 chữ ở đoạn trước (ví dụ gộp 2 câu *„Die Antwort muss von der Erde kommen. In Houston schauen Dutzende Ingenieure auf ihre Bildschirme.“* thành *„In Houston schauen Dutzende Ingenieure auf ihre Bildschirme.“*) để *„26 Jahre alt“* rơi chắc quanh 48–52 giây. |
| ch00: *„Und ein Blatt Papier, beschrieben mit der Hand.“* | Nhẹ | Diễn đạt tiếng Đức hơi cứng (*„beschrieben mit der Hand“*). | *„Und ein von Hand beschriebenes Blatt Papier.“* |
| ch02: *„Und das Landeradar unten am Rumpf fängt den Boden ein. Und zeigt einen Unterschied zum Computer.“* | Nhẹ | Lặp từ *„Und“* đầu hai câu liền nhau; *„fängt den Boden ein“* (bắt lấy mặt đất) nghe không tự nhiên cho radar. | *„Unten am Rumpf erfasst das Landeradar den Boden – und zeigt einen Unterschied zum Computer.“* |
| ch04: *„Dann meldet der Computer 1202: kein Fach mehr frei.“* & ch05: *„1201 bedeutet fast dasselbe.“* | Nhẹ | **Không đồng nhất cách viết số cho TTS**: các chỗ khác đều viết chữ (*„Zwölfhundertzwei“*, *„Zwölfhunderteins“*), riêng hai chỗ này để chữ số — Konrad dễ đọc thành *„eintausendzweihundertzwei“*. | *„Dann meldet der Computer Zwölfhundertzwei: kein Fach mehr frei.“* và *„Zwölfhunderteins bedeutet fast dasselbe.“* |
| ch06: *„Er schaut aus dem Fenster.“* | Nhẹ | Mở đầu chương mới ngay sau `[KAPITEL: Das Geröllfeld]` bằng đại từ *„Er“* dễ gây hẫng sau khoảng lặng thẻ chương. | *„Armstrong schaut aus dem Fenster.“* |
| ch06: *„Statt abzubremsen, stellt er Eagle fast senkrecht und lässt sie über den Krater hinwegfliegen.“* | Nhẹ | *„fast senkrecht“* (gần thẳng đứng, theo trục tàu nghiêng ~6° ở F40) dễ bị khán giả hiểu nhầm như máy bay chúc mũi thẳng đứng lên trời. | *„Statt abzubremsen, hält er Eagle fast aufrecht und lässt sie über den Krater hinwegfliegen.“* |
| ch07: *„Falls an der Fähre etwas nicht stimmt, müssen sie in Minuten wieder hoch.“* | Nhẹ | Hơi dịch sát tiếng Anh (*„in minutes“*). | *„Falls an der Fähre etwas nicht stimmt, müssen sie innerhalb von Minuten wieder hoch.“* |
| ch08: *„Laut Checkliste steht sein Schalter beim Landeanflug aber nicht auf Computer, sondern auf einer anderen Stellung.“* | Nhẹ | Giới từ chưa tự nhiên (*„auf einer Stellung“* → phải là *„in einer Stellung“* hoặc *„auf einer Position“*). | *„Laut Checkliste steht sein Schalter beim Landeanflug aber nicht auf Computer, sondern in einer anderen Stellung.“* |
| ch08: *„Er bekommt bis zu 6400 Zählimpulse pro Sekunde.“* | Nhẹ | F20 ghi *„tới 6.400 xung/giây mỗi trục“* (mỗi trục radar); bỏ *„pro Achse“* làm thiếu chính xác kỹ thuật nhẹ. | *„Er bekommt bis zu 6400 Zählimpulse pro Sekunde – pro Achse.“* |

---

## 3. Đề xuất mục bổ sung cho `core/lexicon.yaml` (tránh lỗi TTS Konrad)
Các từ/tên riêng/viết tắt tiếng Anh dưới đây rất dễ bị giọng tiếng Đức đọc sai hoặc Đức hóa:
- **`GUIDO`** *(rất quan trọng)*: tránh đọc thành tên Đức „Gwi-do“, cần đọc kiểu NASA „Gai-do“ (`/ˈɡaɪdoʊ/`).
- **`MIT`** *(rất quan trọng)*: tránh đọc thành giới từ tiếng Đức „mit“, cần đánh vần tiếng Anh „Em-Ei-Ti“ (hoặc „Em-I-Te“ nhất quán toàn kênh).
- **`Guidance Officer`**, **`the Trench`**, **`Same type`**, **`West Crater`**, **`Kennedy Space Center`**, **`Capcom`**: cụm tiếng Anh xen giữa câu tiếng Đức.
- **Tên riêng dễ bị Đức hóa**: **`Buzz Aldrin`** (*Buzz* tránh đọc „Butz“), **`Michael Collins`** (*Michael* kiểu Anh, tránh „Mi-cha-el“), **`Steve Bales`** (*Bales* `/beɪlz/`, tránh „Ba-les“), **`Gene Kranz`** (*Gene* `/dʒiːn/`, tránh „Ge-ne“), **`Charlie Duke`** (*Duke* tránh „Du-ke“), **`Richard Koos`** (*Koos* `/kuːs/`), **`Lynn Dunseith`** (rất dễ đọc sai), **`Paul Fjeld`** (`/fjɛld/`), **`Ottumwa`** và **`Iowa`** (địa danh Mỹ dễ đọc sai).
- **Số & giờ**: kiểm tra kỹ cách đọc `20:17 Uhr`, `21:17 Uhr`, `6400`, `400.000`, `5. Juli 1969`, `13. August 1969`, `30. September 2026` ở bước giọng; đồng thời đổi `1202`/`1201` sang chữ như bảng trên.

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md` – Kịch bản)

| Mục | Tối đa | Điểm | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 14 | 1 lỗi nặng (chức danh „Ingenieur“ cho Paul Fjeld) + 4 câu thiếu dòng trong `facts.md` + 1 thiếu „pro Achse“. |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 14 | Trả lời hứa rõ ở ch04 (~48%) và ch05 (~58%); số `26` hơi sát mốc 60 giây (~56–60s). |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 | Mạch rất chặt, không lặp chương; trừ 2 điểm cho mở ch06 bằng „Er“ và lỗi ngắt mạch ch10. |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Đạt hoàn toàn. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 16 | Nhịp nói hay; trừ lỗi đại từ ch10, 2 chỗ viết số `1202`/`1201` và vài chỗ diễn đạt chưa mượt. |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Rất giàu tư liệu và góc phản biện mới. |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 | Đạt tuyệt đối. |
| **Tổng** | **100** | **87** | **Còn 1 lỗi nặng nên chưa thể ĐẠT.** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 1
