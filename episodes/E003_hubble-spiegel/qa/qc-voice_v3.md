Đã nghe trực tiếp toàn bộ 9 file âm thanh (`ch00.mp3` đến `ch08.mp3`, tổng cộng 44 đoạn) và đối chiếu kỹ với kịch bản `script.de.md`, `qa/voice_check.md` và `qa/lexicon_ok.md`.

### Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch06_1 | ~5,7 s | Nặng | Đọc vỡ tên riêng `Musgrave` thành "Marsgrech Vau" (tách chữ `v` trong mục lexicon `Massgrejv` đọc thành tên chữ cái tiếng Đức "Vau", sai hẳn tên và lệch với `ch05_2`) | Sửa lexicon bỏ đuôi `-ejv` (thử `"Musgrave" → "Masgrew"` hoặc `"Massgreyw"` trên câu tiếng Đức đứng riêng), sau đó tạo lại đoạn `ch06_1` |
| ch06_2 | ~0,0 s | Nặng | Đọc tên riêng `Musgrave` thành "Maasgreif" (bị Đức hóa thành âm `/aɪf/` như động từ *greifen*, lệch rõ với `ch05_2`, `ch06_1`, `ch06_6`) | Áp mục lexicon mới cho `"Musgrave"` (như trên) và tạo lại đoạn `ch06_2` |
| ch06_4 | ~2,0 s | Nặng | Đọc tên riêng `Musgrave` thành "Maasgreif" (bị Đức hóa âm `/aɪf/`, nghe hơi tách như "Maas greif", không nhất quán giữa các đoạn) | Áp mục lexicon mới cho `"Musgrave"` (như trên) và tạo lại đoạn `ch06_4` |
| ch06_6 | ~2,8 s | Nặng | Đọc vỡ âm tiết tên riêng `Musgrave` thành 3 âm tiết ngọng "Maas-grey-eif" (do cụm `-ejv` trong `Massgrejv`), sai tên và lệch với các đoạn khác | Áp mục lexicon mới cho `"Musgrave"` (như trên) và tạo lại đoạn `ch06_6` |

*(Ghi chú thêm: ở `ch05_2` giây ~5,4 s, cụm `Story Musgrave` đọc trôi chảy hơn vì có từ tiếng Anh `Story` đứng trước, không bị vỡ tiếng; tuy nhiên khi đổi mục `Musgrave` trong `core/lexicon.yaml`, nên đối chiếu để đảm bảo `ch05_2` nhất quán với 4 đoạn `ch06` vừa tạo lại.)*

### Xác nhận các mục nghi trong `qa/voice_check.md` (không có lỗi)
- **Các mục nghi nặng của Whisper đều ĐẠT khi nghe thật**: `ch03_1` (`2½` đọc chuẩn "zweieinhalb"), `ch05_1` (`STS-61` đọc chuẩn "Es-Te-Es einundsechzig"), `ch06_4` (`WFPC2` đọc chuẩn "Weh-Ef-Pe-Ze zwei"), `ch08_1` (`2,4-Meter-Spiegel` đọc chuẩn).
- **Cảnh báo thiếu từ**: `ch01_3` (~13,2 s) đọc đầy đủ *"mindestens fünfzehn Prozent der Beobachtungszeit"*, không bị sót chữ `Prozent`.
- **Tên riêng khác**: `Nicollier` (`ch05_2`, `ch05_3`, `ch05_4`, `ch06_1`, `ch06_5`, `ch06_6`) đọc rõ và nhất quán "Nikoljeh" ở tất cả các đoạn (cảnh báo `Nicole` / `Nicole hier` ở `ch06_5`, `ch06_6` là do Whisper nghe nhầm). `Endeavour` (`ch05_1`, `ch05_3`, `ch06_6`) đọc rõ, tự nhiên và nhất quán ("En-DEW-wer"). `Covey`, `COSTAR`, `Shriver`, `Broome`, `Lew Allen`, `Roman`, `Dornier`, `Smithsonian`, `NRO`, `M100` đều khớp `qa/lexicon_ok.md` và nhất quán.
- **Tiếng thở/âm rác**: tất cả các mốc máy báo trong `voice_check.md` (và các nhịp hít hơi ở `ch02_4`, `ch03_2`, `ch08_2`) đều là tiếng lấy hơi tự nhiên, nhẹ, không có tiếng thở gắt hay vỡ tiếng.

### Chấm điểm chi tiết
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **24/40** (hỏng toàn bộ 4 lần `Musgrave` ở chương 6, các tên và số khác đạt chuẩn).
- Không nuốt chữ, lặp chữ, sót câu: **23/25** (đủ toàn bộ kịch bản; trừ nhẹ độ vỡ âm tiết tại `ch06_1` và `ch06_6`).
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **19/20**.
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15/15**.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 4
