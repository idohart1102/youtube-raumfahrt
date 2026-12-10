Đã nghe trực tiếp toàn bộ 10 file âm thanh (`ch00.mp3` đến `ch09.mp3`, gồm 99 đoạn từ `ch00_1` đến `ch09_9`) và kiểm tra kỹ từng mốc trong "Danh sách nghi" của `qa/voice_check.md`.

### Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch07_5 | 21,0 s | Nặng | Cắt cụt đuôi tên viết tắt `PAM` ở cuối câu (`"… kurz PAM."`): chỉ nghe âm `"Peh"` (`P`), mất hẳn `"A-Em"` trước khi chuyển sang `ch07_6`. | Tạo lại đoạn `ch07_5`; đồng thời đổi mục lexicon `"PAM" → "Peh A Em"` (bỏ dấu gạch nối để tránh TTS cắt đuôi sau `"Peh-"`). |
| ch01_13 | 0,0–0,4 s | Nhẹ | Tiếng hít hơi mở đầu đoạn trước chữ `"Klar ist dagegen…"` nghe khá rõ, hơi gắt nhẹ. | Tạo lại đoạn `ch01_13` (hoặc cắt nhẹ / fade-in 0,3 s đầu đoạn khi dựng). |

### Xác nhận các mục đã kiểm tra đạt (từ danh sách nghi & tiêu chí độ thật v5.8)
- **Mục nghi nặng của máy (`ch01_12`, 7,88 s — `KH-11`)**: Nghe trực tiếp đọc rõ `"Ka-Ha-Elf"`, đúng kiểu Đức và khớp `qa/lexicon_ok.md` (không lỗi).
- **Các mục Whisper chép khác khác**: `Bedingung` (`ch01_13`, 4,52 s), `durchgesickerter` (`ch05_5`, 4,58 s), `von Hoerner und Sulger` (`ch07_6`, 14,78 s — nghe đầy đủ `"und"`), `Beta Carinae` (`ch08_5`, 1,58 s — đọc khớp `Beta Karihnä` và nhất quán với `ch07_10`), `Reinraum`, `WFIRST`, `Abell 3128`, `New Norcia`, `HiRISE`, `Shawn Domagal-Goldman`, `Julie McEnery`, `Roman` (`Rohmen`) đều đọc đúng, nhất quán xuyên suốt các chương.
- **Các mốc tiếng thở/âm rác trong `voice_check.md`**: Đã kiểm toàn bộ; các hơi thở giữa câu còn lại đều nhẹ, tự nhiên như người đọc thật, không gắt.
- **Độ thật (v5.8)**: Từ ghép dài và thuật ngữ (`Nancy-Grace-Roman-Weltraumteleskops`, `Spionagesatelliten`, `Nutzlastverkleidung`, `Beobachtungsinstrument`, `Millibogensekunden`, `durcheinanderbringen`) nhấn đúng âm tiết; số, ngày, năm, giờ kiểu Đức (`7:26 Uhr`, `13:26 Uhr`, `0,8 mal 0,4 Grad`, `828`, `186`, `2,5 Terabyte`) chuẩn xác; ngữ điệu câu hỏi, liệt kê và câu chốt rất tự nhiên.

### Chấm điểm theo `docs/qc-checklist.md`
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **30/40** (mất 2 chữ cái cuối của `PAM` ở `ch07_5`)
- Không nuốt chữ, lặp chữ, sót câu: **22/25** (cắt đuôi cuối đoạn `ch07_5`)
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **19/20** (tiếng hít đầu đoạn `ch01_13`)
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **15/15**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 86; LỖI NẶNG: 1
