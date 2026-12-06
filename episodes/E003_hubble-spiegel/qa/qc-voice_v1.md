Đã nghe trực tiếp toàn bộ 9 file âm thanh (`ch00.mp3` – `ch08.mp3`, đủ 44 đoạn) và kiểm tra kỹ từng mốc trong danh sách nghi của `qa/voice_check.md`.

### Tổng quan điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán (18/40):** Số, năm, ngày, giờ và phần lớn tên đã duyệt (`NASA`, `ESA`, `Hubble`, `Roman`, `Perkin-Elmer`, `Danbury`, `Connecticut`, `Lew Allen`, `Dornier`, `Friedrichshafen`, `James Crocker`, `COSTAR`, `STS-61`, `M100`, `Barbara Mikulski`, `Smithsonian`, `NRO`, `Shriver`, `Broome`, `Bowersox`, `Hoffman`, `Thornton`, `Akers`) cùng `Endeavour` (cả 3 lần ở `ch05_1`, `ch05_3`, `ch06_6` đều đọc mượt, nhất quán `/ɛnˈdɛvɐ/`) đều đạt. Tuy nhiên còn **4 lỗi nặng về tên riêng/viết tắt** tập trung ở chương 5–6 (8 đoạn): `Nicollier` bị đọc thành "Nicole G." / "Nikol-dschee", `Musgrave` bị đọc thành "Marsgrave" và vỡ thành "Mars-grei-ju" ở `ch06_6`, `Covey` lệch giữa `ch05_2` ("Kaffi") và `ch05_3` ("Kawwi"), `WFPC2` sai chữ cái ở `ch06_4` ("Wi-Ef-Pe-Ze zwei").
- **Không nuốt chữ, lặp chữ, sót câu (24/25):** Không sót câu, không lặp chữ; chữ `Prozent` mà Whisper báo thiếu ở `ch01_3` thực tế đọc đầy đủ, rõ ràng ("fünfzehn Prozent"). Trừ 1 điểm do `Musgrave` ở `ch06_6` vỡ thừa âm tiết (`-ju`).
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng (15/20):** Giọng đều, không lạc giọng; tuy nhiên `ch03_2` có tiếng thở hít gắt lặp lại ở nhiều ranh giới câu, `ch08_3` có tiếng hít hơi gắt ngay đầu đoạn (0,0 s), và vài chỗ hít hơi hơi rõ ở `ch02_4`, `ch05_2`, `ch08_2`.
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê (14/15):** Ngữ điệu tự nhiên, câu hỏi (`ch02_1`), liệt kê (`ch07_2`) và câu chốt (`ch06_7`, `ch08_3`) tốt.

### Bảng lỗi chi tiết (theo từng đoạn)

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch02_4 | 0,0 s & ~5,5 s | Nhẹ | Tiếng hít hơi nghe khá rõ trước "Es gab Warnzeichen." và "Doch man vertraute…". | Tạo lại đoạn `ch02_4` hoặc cắt nhẹ tiếng thở ở khoảng lặng. |
| ch03_2 | 0,0 s; 1,96 s; 7,02 s; ~11,5 s; ~18,0 s; ~22,0 s | Nhẹ | Tiếng thở hít gắt lặp lại nhiều lần ở hầu hết ranh giới câu trong đoạn, nổi rõ hơn hẳn các đoạn khác. | Tạo lại đoạn `ch03_2` (hoặc cắt tiếng thở gắt ở các khoảng lặng). |
| ch05_2 | 1,66 s | Nặng | Đọc `Covey` thành "Kaffi" (âm `/f/` vô thanh, nghe như "Cuffey"), lệch rõ với `ch05_3` đọc "Kawwi" (âm `/v/`). | Sửa lexicon: `"Covey" → "Kawwi"` (chữ `w` tiếng Đức luôn đọc `/v/`), tạo lại đoạn `ch05_2`. |
| ch05_2 | 4,54 s | Nặng | Đọc `Musgrave` (chưa duyệt trong `lexicon_ok.md`) thành "Marsgrave" (nguyên âm dài nghe như "Mars" do `Mássgrejw` có dấu `á`). | Sửa lexicon: `"Musgrave" → "Massgreyv"` (bỏ dấu `á` và cụm `-jw`), tạo lại đoạn `ch05_2`. |
| ch05_2 | 11,22 s | Nặng | Đọc `Nicollier` (từ `Nikolljee`) thành "Nikol-dschi" (`/niˈkɔldʒiː/`, nghe lẫn sang tên khác "Nicole G.", mất âm `/j/` tiếng Pháp/Đức). | Sửa lexicon: `"Nicollier" → "Nikoljeh"` (hoặc `"Nikol-jeh"` để tránh `-jee` bị đọc kiểu Anh), tạo lại đoạn `ch05_2`. |
| ch05_2 | 13,84 s | Nhẹ | Tiếng hít hơi rõ giữa "1944," và "der erste Astronaut" (260 ms > -32 dB). | Xử lý cùng lúc khi tạo lại đoạn `ch05_2`. |
| ch05_3 | 7,88 s | Nặng | Đọc `Nicollier` thành "Nikol-dschi" ("Nicole G.", âm `/dʒiː/` kiểu Anh). | Sửa lexicon: `"Nicollier" → "Nikoljeh"`, tạo lại đoạn `ch05_3`. |
| ch05_4 | 0,0 s | Nặng | Đọc `Nicollier` thành "Nikol-dschee" (`/niˈkɔldʒeː/`): vừa sai phụ âm `/dʒ/` kiểu Anh, vừa lệch nguyên âm cuối so với 5 lần đọc "Nikol-dschi" ở các đoạn khác. | Sửa lexicon: `"Nicollier" → "Nikoljeh"`, tạo lại đoạn `ch05_4`. |
| ch06_1 | 5,62 s | Nặng | Đọc `Musgrave` thành "Marsgrave". | Sửa lexicon: `"Musgrave" → "Massgreyv"`, tạo lại đoạn `ch06_1`. |
| ch06_1 | 10,54 s | Nặng | Đọc `Nicollier` thành "Nikol-dschi" ("Nicole G."). | Sửa lexicon: `"Nicollier" → "Nikoljeh"`, tạo lại đoạn `ch06_1`. |
| ch06_2 | 0,0 s | Nặng | Đọc `Musgrave` thành "Marsgrave". | Sửa lexicon: `"Musgrave" → "Massgreyv"`, tạo lại đoạn `ch06_2`. |
| ch06_4 | 1,94 s | Nặng | Đọc `Musgrave` thành "Marsgrave". | Sửa lexicon: `"Musgrave" → "Massgreyv"`, tạo lại đoạn `ch06_4`. |
| ch06_4 | 7,0 s | Nặng | Đọc `WFPC2` thành "Wi-Ef-Pe-Ze zwei" (đọc chữ `W` thành "Wi" kiểu Anh, sai và lệch rõ so với `ch04_2` và cách đã duyệt "We-Ef-Pe-Ze zwei"). | Sửa lexicon: `"WFPC2" → "Weh-Ef-Pe-Ze zwei"`, tạo lại đoạn `ch06_4`. |
| ch06_5 | 4,32 s | Nặng | Đọc `Nicollier` thành "Nikol-dschi" ("Nicole G."). | Sửa lexicon: `"Nicollier" → "Nikoljeh"`, tạo lại đoạn `ch06_5`. |
| ch06_6 | 2,76 s | Nặng | Đọc `Musgrave` vỡ âm thành "Mars-grei-ju" (thừa âm tiết `-ju` do cụm `-jw` trong `Mássgrejw`, lệch cả các đoạn khác). | Sửa lexicon: `"Musgrave" → "Massgreyv"`, tạo lại đoạn `ch06_6`. |
| ch06_6 | 19,06 s | Nặng | Đọc `Nicollier` thành "Nikol-dschi" ("Nicole G."). | Sửa lexicon: `"Nicollier" → "Nikoljeh"`, tạo lại đoạn `ch06_6`. |
| ch08_2 | 7,68 s | Nhẹ | Tiếng hít hơi khá rõ sau "NRO," trước "das der NASA" (240 ms > -32 dB). | Tạo lại đoạn `ch08_2` hoặc cắt nhẹ tiếng thở ở khoảng lặng. |
| ch08_3 | 0,0 s | Nhẹ | Tiếng hít hơi gắt ngay đầu đoạn kết trước "Wenn ihr jetzt…" (nghe rất rõ sau khoảng lặng 1,0 s). | Tạo lại đoạn `ch08_3` hoặc cắt tiếng hít hơi đầu đoạn. |

### Các mốc trong `qa/voice_check.md` đã nghe kiểm tra và ĐẠT (không phải lỗi)
- `ch00_3` (7,84 s `Millimeter`), `ch01_1` (11,48 s `Loren Shriver` đọc "Loren Schreiwer" rõ âm `/v/`; 21,4 s `Hubble-Weltraumteleskop`; các khoảng lặng 1,76 s & 3,54 s tự nhiên), `ch01_2` (`Sechzigerjahren`, `Nancy Grace Roman`), `ch01_3` (`15 Prozent` có đọc đầy đủ, rõ ràng), `ch01_5` (`Douglas Broome`), `ch02_1` (`Perkin-Elmer`, `Danbury`, `Connecticut`), `ch02_2` (`Lew Allen`, `Millimeter`), `ch03_1` (`US-Senatorin`, `Techno-Truthahn`, `zweieinhalb`), `ch04_2` (`WFPC2` đọc đúng "We-Ef-Pe-Ze zwei"), `ch04_4` (`US-Optikingenieur`), `ch04_5` & `ch04_6` & `ch06_5` & `ch07_4` (`COSTAR`, `Reinräumen`), `ch05_1` (`Endeavour`, `STS-61`), `ch05_3` (`Endeavour`, `Covey` đọc "Kawwi"), `ch06_6` (`Endeavour`), `ch07_1`–`ch07_4`, `ch08_1` (`2,4-Meter-Spiegel`), `ch08_2`–`ch08_3` (`NRO`, `hundertmal`, `Roman`).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 13
