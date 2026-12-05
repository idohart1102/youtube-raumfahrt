Đã nghe trực tiếp toàn bộ 10 file (`ch00.mp3` đến `ch09.mp3`, đủ 47 đoạn) và nghe kỹ lại toàn bộ các mục trong "Danh sách nghi" của `qa/voice_check.md` (nghe lại lần 2 các file `ch04.mp3`, `ch07.mp3`, `ch08.mp3` để xác nhận).

### 1. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---:|---|---|---|
| ch08_3 | 19,5 s | Nặng | Tiếng hỏng (lỗi méo/vỡ âm kỹ thuật TTS, nguyên âm bị kéo giật và rè nhẹ ngay trên từ *"Flug"* trong cụm *"mitten im simulierten Flug Programm 01 auf"*). | Tạo lại đoạn `ch08_3` (văn bản và từ điển phát âm giữ nguyên). |
| ch07_2 | 4,7 s | Nhẹ | Tiếng hít hơi lấy nhịp hơi rõ sau cụm *"was es ersetzen kann."* trước câu *"Die kleinen Steuerdüsen..."*. | Không bắt buộc tạo lại nếu không sửa thêm; có thể xử lý nhẹ lúc trộn tiếng hoặc tạo lại đoạn `ch07_2` nếu muốn sạch tuyệt đối. |

### 2. Kết quả đối chiếu "Danh sách nghi" trong `qa/voice_check.md`
Toàn bộ 35 mục nghi của máy (kể cả 6 mục nghi nặng `‼`) đều **đọc đúng khi nghe thực tế**, không phải lỗi:
- **6 mục nghi nặng (`‼`)**:
  - `ch03_3` (0,34 s & 1,7 s): đọc rõ ràng, đúng chuẩn tiếng Đức *"Um sieben Uhr einundfünfzig Ortszeit"* (Whisper gộp thành `7.51` nên báo sai).
  - `ch04_3` (7,96 s) & `ch06_4` (0,6 s): đọc *"Ortszeit Houston"* tự nhiên, đúng theo `core/lexicon.yaml`.
  - `ch08_5` (9,2 s & 10,64 s): đọc chuẩn *"Um neun Uhr einundfünfzig Ortszeit Houston"* (Whisper gộp thành `9.51` và đối chiếu với chữ gốc *"Houstoner Zeit"*).
- **Tên riêng, viết tắt, số, năm, từ ghép còn lại**:
  - `Borman` (*Bormen*), `Anders` (*Änders*), `Lovell`, `George Low` (*Dschordsch Loh*), `McDivitt` (*Mäk-Diwitt*), `Michael Collins` (*Maikel Kollins*), `Deke Slayton` (*Diek Sleyton*), `Joe Laitin` (*Joe Leyton* ở `ch06_4` nhất quán cả 2 lần), `Margaret Hamilton`, `Lauren`, `Houston`: phát âm chuẩn, tự nhiên và nhất quán xuyên suốt toàn tập.
  - `LM-3`, `LTA-B`, `TLI`, `MIT`, `TIME`, `USS Yorktown`, `Saturn V`, `Sond 5`, `Genesis`, `Transearth Injection`, `KI-Illustrationen`, `US-...`, `Programm 01`, `Bordtonband`, `Rat`, `Magen-Darm-Virus?`: đều đọc đúng, không nuốt chữ hay lạc giọng.
  - Các đoạn mới tạo lại (`ch04_2`, `ch06_4`) sạch, ngữ điệu câu hỏi và câu kể tốt; chỉ riêng `ch08_3` dính 1 lỗi tiếng hỏng như nêu ở bảng trên.

### 3. Chấm điểm theo `docs/qc-checklist.md`
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **40/40**
- Không nuốt chữ, lặp chữ, sót câu: **23/25** (trừ 2 điểm do biến dạng âm trên từ *"Flug"* ở `ch08_3`)
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **12/20** (trừ 7 điểm cho lỗi nặng tiếng hỏng ở `ch08_3`, 1 điểm cho tiếng hít hơi hơi rõ ở `ch07_2`)
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15/15**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 90; LỖI NẶNG: 1
