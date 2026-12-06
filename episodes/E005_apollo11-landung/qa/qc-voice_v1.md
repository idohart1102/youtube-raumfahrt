Đã nghe trực tiếp toàn bộ 11 file âm thanh (`ch00.mp3` đến `ch10.mp3`) và đối chiếu kỹ từng mục trong danh sách nghi của `qa/voice_check.md`, `script.de.md` và `qa/lexicon_ok.md`.

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch01_6 | 3.3–4.3 s | Nặng | Đọc sai tên riêng **"Gene Kranz"** thành 2 âm tiết kiểu "Dschi-ne / Gi-ne Kranz" (bật âm `-e` cuối, khác hẳn cách đọc 1 âm tiết tiếng Anh đã duyệt). | Thêm vào lexicon: `"Gene Kranz" → "Dschin Kranz"` (thử nghe trước khi chốt), rồi tạo lại đoạn `ch01_6`. |
| ch03_7 | 0.0–1.0 s | Nặng | Đọc sai tên riêng **"Gene Kranz"** thành 2 âm tiết tiếng Đức **"Ge-ne Kranz"** (/ˈgeːnə/, giống từ *Gene* = các gen di truyền), đồng thời lệch rõ so với lần đọc ở `ch01_6`. | Dùng cùng mục lexicon `"Gene Kranz" → "Dschin Kranz"` ở trên, rồi tạo lại đoạn `ch03_7`. |
| ch07_4 | 0.0 s | Nặng | Sót hoàn toàn từ **"Armstrong"** ở đầu câu (audio bắt đầu thẳng bằng *"Hat einen Platz gefunden."* = *"Đã tìm thấy một chỗ."*, mất chủ ngữ). | Tạo lại đoạn `ch07_4`. |
| ch02_11 | 0.0 s | Nhẹ | Tiếng hít hơi khá mạnh ở ngay đầu đoạn trước *"In Houston"* (*Ở Houston*). | Có thể giữ hoặc tạo lại đoạn `ch02_11` / cắt nhẹ đầu đoạn lúc trộn âm. |
| ch06_6 | 3.8 s, 10.8 s | Nhẹ | Tiếng hít hơi khá rõ trước câu *"Armstrong sieht ihn..."* và *"Am Ende setzt er..."*. | Không bắt buộc; có thể giảm nhẹ lúc xử lý âm thanh hoặc tạo lại nếu muốn sạch hơn. |
| ch09_3 | 0.0 s | Nhẹ | Tiếng hít hơi khá rõ ở ngay đầu đoạn trước *"Und auch die Übung..."*. | Có thể cắt nhẹ đầu đoạn khi trộn âm hoặc tạo lại đoạn `ch09_3`. |
| ch10_3 | 0.0 s | Nhẹ | Tiếng hít hơi rõ ở ngay đầu đoạn trước *"Nixon nennt ihn..."*. | Có thể cắt nhẹ đầu đoạn khi trộn âm. |
| ch10_4 | 0.0 s | Nhẹ | Tiếng hít hơi rõ ở ngay đầu đoạn trước *"Steve Bales bleibt..."*. | Có thể cắt nhẹ đầu đoạn khi trộn âm. |

### 2. Xác nhận các mục trong danh sách nghi của `qa/voice_check.md` là ĐẠT (cảnh báo giả của Whisper)
- **Tên riêng đã duyệt trong `qa/lexicon_ok.md`**: `Steve Bales` / `Bales` (*Behls*), `Jack Garman` / `Garman` / `Garmans` (*Garmen(s)*), `Charlie Duke` / `Duke` / `Dukes` (*Tschaarli Djuk(s)*), `Buzz Aldrin` / `Aldrin` (*Olldrin*), `Eagle` (*Iegel*), `Richard Koos` / `Koos` (*Ritschard Kuhs*), `West Crater` (*West Krehter*), `Same type` (*Ssehm taip*), `Lynn Dunseith` (*Linn Danssies*), `Ottumwa, Iowa` (*Ottamwa, Aiowa*), `GUIDO` (*Gaido*), `Capcom` (*Käpp-Komm*), `MIT` (*Em-Ai-Ti*), `Margaret Hamilton` (*Margret Hämilton*), `Richard Nixon` / `Nixon` (*Ritschard Nixen*), `Houston` (*Hiuston*), `Columbia` (*Kolumbia*) đều đọc đúng và nhất quán theo cách đã duyệt.
- **Số, năm, ngày, giờ**: `Zwölfhundertzwei` (1202), `Zwölfhunderteins` (1201), `Saturn fünf` (Saturn V), `sechseinhalb` (6,5), `tausendmal` (1.000 lần), `dreißig` (30), `zwanzig` (20), `20:17 Uhr` / `21:17 Uhr`, `26-Jährigen` (người 26 tuổi), `30. September 2026` đều đọc chuẩn kiểu Đức.
- **Các mục báo thiếu / khác của Whisper**:
  - `ch08_6` (1.86 s, 7.36 s): đọc đầy đủ và rõ cả hai từ **"Prozent"** (*phần trăm*; Whisper chỉ ghi ký hiệu `%`).
  - `ch06_6` (11.2 s): đọc đúng *"setzt er Eagle..."* (*ông hạ Eagle...*), không nhầm thành *"der Igel"* (*con nhím*).
  - `ch06_7` (14.4 s): đọc rõ **"Rat"** (*lời khuyên*), không bị nhầm thành *Rad* (*bánh xe*).
  - `ch04_4` (*Fächer frei*), `ch05_8` (*Leitungen hallen*), `ch06_2` (*Landestütze*), `ch08_2` (*Hardware-Ingenieure*), `ch08_3` (*Rendezvous-Radar*), `ch08_8` (*Apollo-Journal*), `ch09_3` (*weitergeflogen*): đều đọc rõ, đúng chính tả và ngắt nghỉ tự nhiên.
- **Các mốc nghi tiếng thở/âm rác còn lại** (`ch00_1`, `ch00_3`, `ch01_1`, `ch01_3`, `ch02_1`, `ch02_2`, `ch02_6`, `ch02_10`, `ch03_1`, `ch03_3`, `ch04_5`, `ch04_9`, `ch05_5`, `ch05_6`, `ch06_4`, `ch06_7`, `ch07_1`, `ch07_13`, `ch08_2`, `ch08_8`, `ch08_9`, `ch09_3` 6.66 s, `ch09_4`, `ch10_1`, `ch10_2`): nghe trực tiếp là hơi thở lấy nhịp nhẹ, tự nhiên, không gắt và không có âm rác.

### 3. Chấm điểm chi tiết (`docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **30/40** (trừ lỗi đọc sai và lệch nhau của *"Gene Kranz"* ở `ch01_6` và `ch03_7`).
- Không nuốt chữ, lặp chữ, sót câu: **17/25** (trừ lỗi sót mất từ *"Armstrong"* đầu câu `ch07_4`).
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **17/20** (âm sắc ổn định, không lạc giọng; trừ nhẹ vài chỗ hít hơi rõ ở đầu đoạn).
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15/15** (tự nhiên, đúng trọng âm và ngữ điệu tiếng Đức).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 3
