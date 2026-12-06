Đã nghe toàn bộ 11 file giọng (`ch00.mp3` – `ch10.mp3`, 97 đoạn) và đối chiếu trực tiếp từng mục trong danh sách nghi của `qa/voice_check.md` cùng `script.de.md`, `core/lexicon.yaml` và `qa/lexicon_ok.md`.

### 1. Bảng lỗi phát hiện theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch02_11 | 0,0 s | Nhẹ | Tiếng hít lấy hơi khá rõ ngay đầu đoạn (trước "In Houston"). | Cắt/fade-in nhẹ khoảng 0,2–0,3 s đầu đoạn khi trộn âm (không cần tạo lại đoạn). |
| ch05_4 | 0,0 s; 7,5 s | Nhẹ | Hai tiếng hít lấy hơi hơi rõ trước "Also bleibt es beim Go" và trước "Ihr seid Go für die Landung". | Giảm nhẹ/fade tiếng thở khi trộn âm (hoặc giữ nếu nhạc nền che hết, không cần tạo lại đoạn). |
| ch06_6 | 0,0 s; 4,0 s; 10,0 s | Nhẹ | Tiếng hít lấy hơi lặp lại hơi rõ ở đầu đoạn và trước hai câu sau ("Armstrong sieht ihn", "Am Ende"). | Cắt/làm dịu nhẹ tiếng thở khi trộn âm (hoặc tạo lại đoạn nếu thấy lộ sau khi ghép nhạc). |
| ch08_7 | 0,0 s | Nhẹ | Tiếng hít lấy hơi nhẹ ngay đầu đoạn trước "Das Bitterste daran". | Cắt/fade-in nhẹ đầu đoạn khi trộn âm. |
| ch10_1 | 2,2 s | Nhẹ | Tiếng hít hơi nhẹ (~400 ms) trong khoảng nghỉ sau "1969". | Giảm nhẹ khi trộn âm (không gắt, chấp nhận được). |

*(Không có lỗi nặng nào.)*

### 2. Kết quả kiểm các chỗ nghi nặng và điểm cần lưu ý từ `qa/voice_check.md`
- **`ch04_12` (0,58 s) – "Zwölfhundertzwei. Aldrin"**: Đọc rõ và chuẩn "Zwölfhundertzwei. Olldrin" theo `lexicon_ok.md`. Không lỗi.
- **`ch06_2` (6,86 s) & `ch06_4` (4,72 s) – "West Crater"**: Cả hai đoạn đều đọc rõ "West Krehter", nhất quán và khớp `lexicon_ok.md`. Không lỗi.
- **`ch06_6` (11,2 s) – "setzt er Eagle"**: Nghe trực tiếp rõ "setzt er Iegel" (phụ âm cuối "t" của *setzt* nối sang *er* khiến Whisper nhận nhầm thành *der*). Không lỗi.
- **`ch07_4` (1,06 s) – "Nun hat Armstrong einen Platz gefunden"**: Đọc đầy đủ, mạch lạc theo mục lexicon đã sửa, không còn mất chữ đầu "Armstrong". Không lỗi.
- **`ch08_6` (1,86 s; 7,36 s) – "13 Prozent"**: Cả hai lần đều đọc rõ đầy đủ "dreizehn Prozent" (Whisper xuất ký hiệu `%` nên máy so báo thiếu chữ). Không lỗi.
- **`ch10_5` (10,44 s) – "26-Jährigen"**: Đọc mượt, chuẩn "sechsundzwanzigjährigen". Không lỗi.
- **Tên riêng & nhất quán**: `Gene Kranz` (`ch01_6`, `ch03_7`) đều đọc chuẩn "Djihn Kranz"; `Steve Bales`/`Bales` (kể cả `ch09_4`, `ch10_4`), `Jack Garman`, `Charlie Duke`, `Buzz Aldrin`, `Richard Koos`, `Lynn Dunseith`, `Same type`, `Eagle`, `Houston`, `Ottumwa`, `Iowa`, `MIT`, `Margaret Hamilton`, `Richard Nixon` đều nhất quán và khớp `lexicon_ok.md`. Các mốc ngày, giờ, năm và số (`20:17 Uhr`, `21:17 Uhr`, `30. September 2026`, `6400`, `400.000`, `sechseinhalb`) đọc đúng chuẩn tiếng Đức.

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 40/40
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 18/20 (trừ 2 điểm cho vài tiếng hít hơi nhẹ ở các đoạn nêu trên; âm sắc rất đều, không lạc giọng hay vỡ tiếng)
- **Ngữ điệu (câu hỏi, câu chốt, liệt kê)**: 15/15

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
