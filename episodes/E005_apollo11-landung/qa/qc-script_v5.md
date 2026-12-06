# Báo cáo cổng kịch bản (`qc-script`) – Tập E005 (Apollo 11)

## 1. Bảng lỗi và gợi ý sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: „Die Antwort muss aus Houston kommen. Für diesen Alarm ist einer von ihnen zuständig.“ | Nhẹ | **Tiếng Đức (mơ hồ đại từ)**: „ihnen“ (họ) không có danh từ số nhiều tương ứng ngay trước đó („Houston“ là số ít; danh từ số nhiều gần nhất lại là „Zwei Männer“ = Armstrong & Aldrin). | „Die Antwort muss aus Houston kommen. Dort im Kontrollzentrum ist ein einziger Mann für diesen Alarm zuständig.“ |
| ch00: „Zwei Männer stehen darin…“ & ch02: „Die beiden Männer stehen…“ | Nhẹ | **Thiếu dòng căn cứ trong `facts.md`**: Đúng lịch sử (tàu đổ bộ không có ghế), nhưng `facts.md` chưa có mục ghi chi tiết hai phi hành gia đứng trong khoang. | Giữ nguyên câu tiếng Đức; bổ sung nguồn ALSJ vào `facts.md` (hoặc lược từ „stehen“ nếu không muốn thêm dòng). |
| ch01: „…der Astronaut Charlie Duke.“ | Nhẹ | **Thiếu dòng căn cứ trong `facts.md`**: F54 chỉ ghi Duke là CAPCOM, chưa ghi chức danh phi hành gia (dù đúng sự thật). | Giữ nguyên câu; bổ sung vào F54 trong `facts.md`. |
| ch02: „Sie suchen die Landmarken, die sie vorher auf Karten gelernt haben.“ | Nhẹ | **Tiếng Đức + căn cứ**: Cụm „auf Karten gelernt haben“ hơi gượng tai người Đức; F72 chỉ nêu „landmark tracking“, chưa nêu bản đồ. | „Sie suchen die Landmarken, die sie sich vorher anhand von Karten eingeprägt haben.“ (và bổ sung chi tiết bản đồ vào F72 nếu giữ). |
| ch02: „…vergleicht die Krater unter ihm mit seinen Karten.“ | Nhẹ | **Tiếng Đức (ngữ pháp/văn phong)**: Chủ ngữ là Armstrong nên dùng đại từ phản thân „unter sich“ chuẩn hơn „unter ihm“ (đồng nhất với câu „unter sich vorbeiziehen“ ở đoạn trên). | „Armstrong schaut aus dem Fenster und vergleicht die Krater unter sich mit seinen Karten.“ |
| ch02: „Die Fähre ist schneller als geplant.“ | Nhẹ | **Căn cứ gián tiếp**: F09–F10 chỉ ghi đi qua mốc sớm và hạ cánh dài 6,6 km, chưa nêu trực tiếp „nhanh hơn dự kiến“. | „Die Fähre ist zu weit vorn.“ (hoặc giữ nguyên và bổ sung nguyên nhân vận tốc dư vào F09/F10). |
| ch03: „Im Nebenraum dachte man sich zuerst nichts dabei. Für sie war es nur eine Übung.“ | Nhẹ | **Tiếng Đức (lệch số đại từ)**: Câu trước dùng „man“ (số ít), câu sau chuyển sang „sie“ (số nhiều). | „Im Nebenraum dachten sie sich zuerst nichts dabei. Für sie war es nur eine Übung.“ |
| ch04: „Der Computer rechnet die Navigation in Takten.“ | Nhẹ | **Tiếng Đức (chọn từ)**: Với đối tượng „Navigation“, động từ „berechnet“ tự nhiên hơn „rechnet“. | „Der Computer berechnet die Navigation in Takten.“ |
| ch05: „…nimmt das Triebwerk wie geplant Schub zurück.“ | Nhẹ | **Tiếng Đức (nhịp đọc)**: Thiếu mạo từ nghe hơi khô khi đọc thành tiếng. | „…nimmt das Triebwerk wie geplant den Schub zurück.“ |
| ch06: „Er rechnet nur mit dem Zielpunkt… Augen hat er keine. Er nimmt die Steuerung halb in die Hand.“ | Nhẹ | **Tiếng Đức (mơ hồ đại từ)**: Hai câu trước „Er“ chỉ máy tính, câu sau „Er“ đột ngột đổi sang Armstrong khiến người nghe dễ khựng. | „Armstrong nimmt die Steuerung halb in die Hand.“ |
| ch07: „Aldrin liest weiter die Zahlen. Zwölf Meter. Und dann sagt Aldrin etwas… [O-TON o06]“ | Nhẹ | **Lặp ý sát O-TON**: Phụ đề `[O-TON o06]` mở đầu ngay bằng „Zwölf Meter…“, nên câu dẫn trước bị lặp cụm „Zwölf Meter“. | „Aldrin liest weiter die Zahlen vor. Immer tiefer. Und dann sagt er etwas, das es in keiner Simulation so gab.“ |
| ch07: „Nach der Landung lassen die beiden Druck aus den Tanks ab. … Dann löst sich die Sperre von selbst.“ | Nhẹ | **Căn cứ + từ vựng + nối chương**: (1) F69 chỉ ghi „xả áp“, chưa nêu „aus den Tanks“; (2) „die Sperre“ kém tự nhiên hơn „die Blockade“/„der Pfropfen“ cho nút băng trong ống; (3) đoạn cuối ch07 giải quyết nhanh, sang ch08 mở „Die Fähre steht.“ hơi khựng mạch. | „Nach der Landung lassen die beiden Druck aus den Leitungen ab. … Dann löst sich die Blockade von selbst.“ (và thêm câu chuyển nhẹ đầu ch08: „Die erste Stunde ist überstanden. Aber im Kontrollzentrum will jetzt jeder wissen…“). |
| ch08: „Laut Checkliste steht sein Schalter beim Landeanflug…“ | Nhẹ | **Thiếu dòng căn cứ**: F20/F25 chỉ ghi tổ bay được huấn luyện như vậy, chưa ghi „Checkliste“. | „Wie in der Ausbildung geübt, steht sein Schalter beim Landeanflug nicht auf Computer, sondern in einer anderen Stellung.“ (hoặc bổ sung „Checkliste“ vào F20/F25). |
| ch08: „…als im Landeanflug alle Rechnungen gleichzeitig laufen.“ | Nhẹ | **Tiếng Đức (chọn từ)**: „Rechnungen“ trong tiếng Đức thường gợi nghĩa hóa đơn hoặc phép tính đơn lẻ; với máy tính phải dùng „Berechnungen“. | „…als im Landeanflug alle Berechnungen gleichzeitig laufen.“ |
| ch08: „Im Apollo-Journal der NASA… steht es anders.“ | Nhẹ | **Độ chính xác diễn đạt**: Theo F25, nhận định này là của chú thích viên Paul Fjeld trong Apollo Lunar Surface Journal (trang do NASA lưu trữ), không phải kết luận chính thức của NASA. | „In den Kommentaren des Apollo-Journals der NASA, die die Landung später Sekunde für Sekunde auswerten, steht es anders.“ |
| ch08 (đoạn cuối): „Und noch eine Geschichte hält sich bis heute…“ | Nhẹ | **Cấu trúc chương**: Đoạn gỡ huyền thoại nhiên liệu đặt cuối chương „Der Schalter“ hơi lệch tên chương (dù hợp mạch điều tra hậu hạ cánh). | Có thể giữ nếu thấy hợp nhịp, hoặc gộp phần gỡ huyền thoại sang đầu ch09 / đổi tên ch08 rộng hơn (ví dụ „Die Ursache“). |
| ch09: „Ein Vorgesetzter, Lynn Dunseith…“ | Nhẹ | **Thiếu dòng căn cứ**: F36 không ghi chức vụ „Vorgesetzter“ của Lynn Dunseith (dù đúng lịch sử). | Giữ nguyên câu; bổ sung chức vụ của Dunseith vào F36 trong `facts.md`. |
| Ghi chú đầu `script.de.md` (trên dòng `---`) | Nhẹ | **Lệch ghi chú nội bộ** (không đọc lên): Ghi chú ghi „o01 (1202), o02 (Give us a reading)“, trong khi `oton.yaml` và kịch bản thật dùng `o01` = Give us a reading, `o10` = Go for PDI, `o02` = We're Go. | Cập nhật lại dòng ghi chú đầu file cho khớp `oton.yaml` (không ảnh hưởng bản đọc). |

---

## 2. Thẩm định từng hạng mục

1. **Dữ kiện & cảnh báo A.9 (`qa/script_check.md`)**:
   - Toàn bộ con số cốt lõi (20/07/1969, 21:10/21:17 MEZ, 26 tuổi, 24 tuổi, 11 ngày, 12 phút, 5 báo động, 6,5 km, 900 m, 27 s, 4 KB / 2.000 từ, 6:25, 165 m, 64 km/h, 60 m, 8%, 60 s / 30 s / 9 s, 150 nhịp/phút, 800 Hz, 6.400 xung/s, 13%, 350 kg / 45 s, 13/08/1969, 400.000 người, Hamilton 30/09/2026) và mọi lời trích đều khớp `facts.md`.
   - Không có lỗi sai sự thật; chỉ có một số chi tiết bối cảnh nhỏ đúng lịch sử nhưng chưa có chữ trong `facts.md` (đã liệt kê ở bảng trên).
   - **Cảnh báo máy A.9**: Câu „Er merkt: Sie sind zu früh dran.“ dùng „Sie“ là **đại từ ngôi 3 số nhiều („họ“ = Armstrong & Aldrin)** viết hoa sau dấu hai chấm, **không phải** xưng „Sie“ với khán giả → **hợp lệ**.
2. **Lời hứa tiêu đề (`promise.md`)**:
   - Tiêu đề Sếp chọn: *„Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“*.
   - **Trong 60 giây đầu**: „Apollo 11“ (câu 3), „Programmalarm / Zwölfhundertzwei“ (~giây 25–30), và con số **26** („Er heißt Steve Bales. Er ist 26 Jahre alt.“) xuất hiện ở khoảng giây 45–50.
   - **Trả lời hứa trước mốc 75%**: Được trả cụ thể ngay ở **ch04 (~45% tập)** qua đoạn giải thích bản chất lỗi 1202 (máy tính xóa tác vụ thừa, giữ tác vụ sống còn), lời Garman („Solange es sich nicht wiederholt, ist es in Ordnung.“) và câu **„Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond.“ + `[O-TON o02]`**, sau đó củng cố tiếp ở **ch05 (~54% tập)** với báo động 1201 và `[O-TON o04]`. Đạt rất sớm trước mốc 75%.
3. **Cấu trúc**:
   - Mở giữa cảnh căng thẳng (ch00), nối mượt sang nhân vật/dây chuyền quyết định (ch01), hạ cánh gặp sự cố chồng chất tới điểm nổ 1202 (ch02), hồi tưởng buổi mô phỏng sai lầm (ch03), quay lại hiện tại giải mã 1202 và đẩy kịch tính qua 1201 → West Crater → 60/30 giây → chạm đất (ch04–ch07), rồi điều tra nguyên nhân kỹ thuật, gỡ huyền thoại và kết bằng diễn văn Nixon + hậu vận (ch08–ch10).
   - Không lặp chương; thang câu hỏi và cú rẽ rõ ràng, đều tay.
   - *Chấm tham khảo 6 tiêu chí kênh mẫu (`review-brief.md`, áp bắt buộc từ E006)*:
     1. Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu: **9/10**
     2. Thang câu hỏi và cú rẽ (không quá 2–3 phút thiếu điều mới): **9/10**
     3. Giọng điều tra quanh nhân chứng (tiếng gốc / tài liệu gốc ở cả 3 phần ba; lưu ý 5,5 phút cuối ch08–ch10 chỉ dùng trích dẫn đọc, không còn O-TON): **8/10**
     4. Nhân vật sợi chỉ cảm xúc (cặp Bales – Garman được dừng kể có chiều sâu): **8,5/10**
     5. Chạm khán giả DACH trong 3 phút đầu („In Deutschland ist es kurz nach neun Uhr abends“ ngay câu 2, có nguồn F74): **8/10**
     6. Không kể liệt kê biên niên ở giữa tập: **9/10**
4. **Đạo đức**: Tập không có người chết, không dính Quốc xã; giọng kể công bằng, không đổ lỗi cho Armstrong về công tắc radar (khớp F25) và tôn vinh cả tập thể mặt đất.
5. **Điều mới so với video tiếng Đức cùng đề**: Đầy đủ các mũi nhọn mới đã định ở `brief.md` (buổi mô phỏng cuối & lời Richard Koos 2023; kênh phòng sau & cuộn băng Lynn Dunseith; lỗi 800 Hz biết từ LM-1 nhưng không sửa, ngốn 13% CPU; gỡ huyền thoại nhiên liệu thực ~45 giây và vai trò cá nhân/mô phỏng; ống nhiên liệu đóng băng sau hạ cánh; diễn văn Nixon „Stop / Wait / Go“; mốc Margaret Hamilton mất 30/09/2026).
6. **Minh bạch AI**: Toàn bộ lời đọc tiếng Đức **không có bất kỳ câu hay từ nào báo AI** (giọng tổng hợp, ảnh AI). Đạt tuyệt đối theo luật từ E002.

---

## 3. Đề xuất bổ sung `core/lexicon.yaml` (tránh lỗi đọc TTS Konrad)

Các từ viết tắt, tên riêng tiếng Anh và số dễ bị giọng tiếng Đức đọc lệch (đặc biệt lưu ý `MIT`, `GUIDO`, `Michael Collins`, `Lynn Dunseith`):

- **Viết tắt / thuật ngữ dễ đọc hỏng nhất**:
  - `MIT` (nguy cơ cao bị đọc thành giới từ tiếng Đức „mit“ → cần đọc đánh vần kiểu Anh *Em-Ai-Ti* hoặc kiểu Đức thống nhất *Em-I-Te*)
  - `GUIDO` (đọc kiểu NASA *Gai-do*, tránh đọc thành tên tiếng Đức *Gi-do*)
  - `NASA`, `Capcom`, `Go` (tránh kéo âm *Go* kiểu Đức cứng), `Same type`
  - `the Trench`, `Guidance Officer`, `West Crater`, `Eagle`, `Columbia`, `Rendezvous-Radar`, `Crew`, `Display`, `Software-Team`, `Hardware-Ingenieure`
- **Tên người / địa danh tiếng Anh**:
  - `Neil Armstrong`, `Buzz Aldrin`, `Michael Collins` (rất dễ bị đọc *Mi-cha-el* kiểu Đức!), `Steve Bales`, `Jack Garman`, `Gene Kranz`, `Charlie Duke`, `Richard Koos`, `Margaret Hamilton`, `Lynn Dunseith`, `Richard Nixon`
  - `Houston`, `Ottumwa`, `Iowa`, `Kennedy Space Center`, `Florida`, `Los Angeles`
- **Giờ và số cần soi kỹ ở cổng giọng**:
  - `20:17 Uhr`, `21:17 Uhr`, `6400`, `400.000`, `2001`, `2016`, `2026`, `20. Juli 1969`, `5. Juli 1969`, `13. August 1969`

---

## 4. Bảng chấm điểm (`docs/qc-checklist.md` – Kịch bản)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 | Mọi số liệu, ngày, lời trích khớp; trừ 2 điểm cho vài chi tiết bối cảnh nhỏ chưa ghi dòng nguồn trong `facts.md` |
| Lời hứa của tiêu đề trả trước mốc 75%; con số tiêu đề trong 60 giây đầu | 15 | 15 | Số „26“ ở ~46 s; trả lời hứa rõ ở ch04 (~45%) và ch05 (~54%) |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 18 | Mạch chặt, lôi cuốn; trừ 2 điểm nhẹ ở mối nối cuối ch07→ch08 và đoạn nhiên liệu cuối ch08 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Không có vấn đề đạo đức, kể công bằng |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 17 | Nhịp nói tốt; trừ 3 điểm cho 2 chỗ mơ hồ đại từ („ihnen“, „Er“), vài từ gượng („Rechnungen“, „rechnet“, „auf Karten gelernt“) và lặp „Zwölf Meter“ |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Đủ toàn bộ góc mới và tư liệu mới theo `brief.md` |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 | Không có câu báo AI nào |
| **Tổng** | **100** | **93** | **0 lỗi nặng** (nên chỉnh nhanh các lỗi nhẹ tiếng Đức và cập nhật `lexicon.yaml` trước khi chạy TTS) |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
