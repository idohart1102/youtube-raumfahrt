Đã nghe trực tiếp toàn bộ 9 file âm thanh (`ch00.mp3` đến `ch08.mp3`, đủ 44 đoạn) và kiểm tra kỹ từng mục trong "Danh sách nghi" của `qa/voice_check.md`, đặc biệt là 5 đoạn vừa tạo lại (`ch05_2`, `ch06_1`, `ch06_2`, `ch06_4`, `ch06_6`).

### 1. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---:|---|---|---|
| ch02_4 | 0,0 | Nhẹ | Có tiếng hít hơi đầu đoạn hơi rõ trước câu "Es gab Warnzeichen" (không gắt, không vỡ tiếng) | Không cần tạo lại đoạn; cắt ngắn/fade-in nhẹ đầu đoạn (~0,15 s) khi trộn âm |
| ch03_2 | 0,0 | Nhẹ | Có tiếng hít hơi đầu đoạn hơi rõ trước câu "Dazu kommen neue Probleme" (không gắt) | Không cần tạo lại đoạn; cắt ngắn/fade-in nhẹ đầu đoạn (~0,15 s) khi trộn âm |
| ch08_3 | 0,0 | Nhẹ | Có tiếng hít hơi đầu đoạn hơi rõ trước câu "Wenn ihr jetzt..." (không gắt) | Không cần tạo lại đoạn; cắt ngắn/fade-in nhẹ đầu đoạn (~0,15 s) khi trộn âm |

### 2. Xác minh "Danh sách nghi" (`qa/voice_check.md`) và tính nhất quán tên riêng
- **4 chỗ máy đánh dấu nghi nặng (`‼`)**:
  - `ch03_1` (19,68 s, `2½`): đọc đúng "zweieinhalb", khớp `lexicon_ok.md`.
  - `ch05_1` (15,2 s, `STS-61`): đọc rõ "Es-Te-Es einundsechzig", khớp `lexicon_ok.md`.
  - `ch06_4` (7,44 s, `WFPC2`): đọc rõ "Weh-Ef-Pe-Ze zwei", nhất quán với `ch04_2`, khớp `lexicon_ok.md`.
  - `ch08_1` (7,52 s, `2,4-Meter-Spiegel`): đọc đúng "zwei Komma vier Meter Spiegel".
- **Chỗ máy báo thiếu chữ**:
  - `ch01_3` (13,24 s, `Prozent`): nghe trực tiếp đọc đầy đủ và rõ ràng *"mindestens fünfzehn Prozent der Beobachtungszeit"*, không bị sót chữ (Whisper nhận diện sót).
- **Các đoạn vừa tạo lại và tính nhất quán tên riêng**:
  - `Musgrave` (`ch05_2`, `ch06_1`, `ch06_2`, `ch06_4`, `ch06_6`): cả 5 lần đọc rõ và nhất quán, khớp `lexicon_ok.md`.
  - `Nicollier` (`ch05_2`, `ch05_3`, `ch05_4`, `ch06_1`, `ch06_5`, `ch06_6`): cả 6 lần đọc nhất quán "Nikoljeh", khớp `lexicon_ok.md`; riêng `ch06_5` (3,92 s) mà Whisper ghi "Nicole" thực tế nghe rõ đủ 3 âm tiết "Nikoljeh".
  - `Endeavour` (`ch05_1`, `ch05_3`, `ch06_6`, chưa nằm trong `lexicon_ok.md`): cả 3 lần đọc "Endèwwer" rõ ràng, tự nhiên cho khán giả Đức và hoàn toàn nhất quán.
  - `Covey` (`ch05_2`, `ch05_3`), `COSTAR` (`ch04_5`, `ch04_6`, `ch06_5`, `ch07_4`), `Roman` (`ch01_2`, `ch08_1`, `ch08_2`, `ch08_3`), `Shriver` (`ch01_1`), `Broome` (`ch01_5`), `Perkin-Elmer` / `Danbury` / `Connecticut` (`ch02_1`), `Lew Allen` (`ch02_2`), `Bowersox` / `Hoffman` / `Kathryn Thornton` / `Akers` / `Lausanne` (`ch05_2`, `ch06_*`), `Houston` (`ch05_3`), `M100` (`ch07_2`), `Smithsonian` (`ch07_4`), `NRO` (`ch08_2`): đều khớp `lexicon_ok.md` và nhất quán.
- **Các mục tiếng thở/âm rác trong `voice_check.md`** (kể cả `ch05_2` 14,18 s và `ch08_2` 7,68 s): nghe thực tế là nhịp ngắt lấy hơi tự nhiên giữa câu, không gắt, không có tạp âm hay vỡ tiếng.
- **Âm sắc và ngữ điệu**: Giọng Konrad đều giữa các đoạn cũ và mới; câu hỏi (`ch02_1`), câu liệt kê (`ch05_2`, `ch07_2`) và câu chốt (`ch00_4`, `ch06_7`, `ch08_3`) có ngữ điệu chuẩn, tự nhiên.

### 3. Bảng điểm theo `docs/qc-checklist.md`
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **39/40**
- Không nuốt chữ, lặp chữ, sót câu: **25/25**
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **18/20**
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **15/15**

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
