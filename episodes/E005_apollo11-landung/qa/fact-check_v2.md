### Báo cáo kiểm chứng `facts.md` — Tập E005 (Apollo 11 – Landeanflug und Alarme 1202/1201)

Toàn bộ 71 dòng dữ kiện (`F01`–`F71`) đã được đối chiếu với nguồn chính thức (NASA ALSJ `a11.landing.html`, *Apollo 11 Mission Report* MSC-00171, NASA JSC Oral History Project của Jack Garman & Richard Koos, bài báo kỹ thuật của Don Eyles, American Presidency Project, MIT News 2026) cũng như đối chiếu với `raw.md` và `brief.md`.

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ ; https://ntrs.nasa.gov/citations/19700011707 | Ngày phóng 16/07/1969 (13:32:00 UTC), bệ 39A KSC, Saturn V và 3 phi hành gia hoàn toàn chính xác. |
| F02 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Tên tàu *Eagle* (LM-5), *Columbia* (CSM-107), Collins ở lại quỹ đạo Mặt Trăng. |
| F03 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Lệnh *Go for powered descent* qua Collins lúc 102:28:08–102:28:51 GET ngày 20/07/1969 khớp ALSJ. |
| F04 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Khớp ALSJ (102:33:11 *Ignition*). Lưu ý đối chiếu `raw.md`/MSC-00171 Table 5-I: thời điểm telemetry đánh lửa là 102:33:05.2 GET (chênh ~6 giây do đồng bộ băng thoại ALSJ). |
| F05 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | 16/07 13:32:00 UTC + 102:45:40 = 20/07/1969 20:17:40 UTC = 21:17:40 MEZ (Tây Đức năm 1969 không dùng giờ mùa hè). Thời lượng PDI–chạm đất ~12,5 phút (12p29s theo ALSJ / 12p35s theo MSC-00171). |
| F06 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Trích dẫn nguyên văn và mốc 102:45:58 GET khớp ALSJ. |
| F07 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Trích dẫn nguyên văn câu trả lời của Charlie Duke và mốc 102:46:06 GET khớp ALSJ. |
| F08 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Các mốc mất tín hiệu và chuyển lời qua Collins khớp ALSJ. |
| F09 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Câu nói của Armstrong và mốc 102:36:11 GET khớp ALSJ. |
| F10 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Chú thích ALSJ 102:36:21 xác nhận đáp dài ~6,6 km (4 dặm), trong đó ~0,6 km do Armstrong lái tay tránh bãi đá quanh West Crater. |
| F11 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Câu báo *Delta-H is minus 2,900* của Aldrin lúc 102:38:11 GET khớp ALSJ. |
| F12 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Mốc 102:38:26 (*Program Alarm*) và 102:38:30 (*It's a 1202*) khớp ALSJ và `raw.md`. |
| F13 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp ALSJ 102:38:42 (`raw.md` ghi 102:38:48 là bị lệch 6 giây so với ALSJ). |
| F14 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Mốc 102:38:53 GET khớp ALSJ; 102:38:53 − 102:38:26 = 27 giây, phép tính đúng. |
| F15 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Câu nói của Aldrin và mốc 102:39:14 GET khớp ALSJ (báo động 1202 thứ hai xuất hiện khi gọi Verb 16 Noun 68). |
| F16 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Lệnh *Go for landing* của Duke lúc 102:42:08 GET khớp ALSJ. |
| F17 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | ALSJ xác nhận 102:42:19 Aldrin nói *"Program Alarm. (Pause) 1201."* (sau đó 102:42:24 Armstrong nhắc *"1201"*), Duke đáp lúc 102:42:25. (`raw.md` ghi nhầm người báo đầu là Armstrong). |
| F18 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm | Tổng 5 lần quá tải (bốn 1202, một 1201) khớp ALSJ, Don Eyles và MSC-00171. |
| F19 | ĐÚNG | http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm ; https://www.doneyles.com/LM/Tales.html | Định nghĩa 1202 (hết *core set*), 1201 (hết *VAC area*) và cơ chế *BAILOUT* hoàn toàn chính xác. Nguồn HTTPS tốt hơn: `doneyles.com/LM/Tales.html`. |
| F20 | ĐÚNG | http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm ; https://ntrs.nasa.gov/citations/19700011707 | Chính xác kỹ thuật (lệch pha 800 Hz, tối đa 6.400 xung/giây). Ghi chú nhỏ cho kịch bản: trên Apollo 11 công tắc thực tế ở nấc `SLEW` theo checklist (cả `SLEW` và `AUTO` đều gây lỗi). |
| F21 | ĐÚNG | http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm ; https://ntrs.nasa.gov/citations/19700011707 | ~13% thời gian tính toán CPU khớp cả Don Eyles lẫn MSC-00171. |
| F22 | ĐÚNG | http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm | Don Eyles xác nhận lỗi lệch pha 800 Hz từng xuất hiện khi thử LM-1 nhưng không được sửa triệt để. |
| F23 | ĐÚNG | http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm ; https://www.nasa.gov/history/afj/compessay.html | 2K từ RAM (2.048 từ) và 36K từ ROM (36.864 từ) chính xác. |
| F24 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Trích dẫn nguyên văn từ NASA JSC Oral History của Jack Garman (27/03/2001) chính xác. |
| F25 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Chú thích Paul Fjeld tại ALSJ 102:35:38 xác nhận tổ bay làm theo quy trình huấn luyện/checklist, không gán lỗi cho Armstrong (khớp yêu cầu độ nhạy trong `brief.md`). |
| F26 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts ; https://en.wikipedia.org/wiki/Steve_Bales | Sinh 07/10/1942 ở Ottumwa (Iowa), 26 tuổi tháng 7/1969, vào NASA 12/1964, trực Gemini 10 (7/1966) năm 23 tuổi đều đúng. Nên bổ sung link NASA JSC Oral History của Stephen G. Bales (22/08/2001) thay vì chỉ dẫn Wikipedia `[WB]`. |
| F27 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://en.wikipedia.org/wiki/Steve_Bales | Vai trò GUIDO ở hàng Trench MOCR và quyền quyết định Go/Abort đúng. |
| F28 | ĐÚNG | https://www.nasa.gov/image-feature/apollo-era-hero-john-jack-garman-dies ; https://en.wikipedia.org/wiki/Jack_Garman | Sinh 11/09/1944 ở Oak Park (Illinois), 24 tuổi tháng 7/1969, mất 20/09/2016 ở tuổi 72 đều chính xác. |
| F29 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf ; https://lens.monash.edu/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible | Ngày 05/07/1969 đúng 11 ngày trước phóng (16/07); Garman năm 2001 quả thực nhớ lùi về tháng 5–6; câu *"it scared everybody to death"* khớp phỏng vấn Garman. |
| F30 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Lời chỉ đạo của Gene Kranz theo lời kể của Garman trong JSC Oral History tr. 21 chính xác. |
| F31 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Chi tiết viết tay danh sách mã báo động đặt dưới tấm nhựa mặt bàn khớp phỏng vấn Garman. |
| F32 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Trao đổi Bales–Garman trên kênh phòng sau khớp phỏng vấn Garman tr. 24. |
| F33 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Chuỗi *"Same type!"* và *"Boom, boom, boom, going up"* khớp Garman tr. 25 và ALSJ 102:42:25. |
| F34 | ĐÚNG | https://en.wikipedia.org/wiki/Steve_Bales | Trích dẫn từ *Apollo: The Race to the Moon* (Murray & Cox, 1989) chính xác; nên dẫn trực tiếp tên sách thay vì chỉ `[WB]`. |
| F35 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Trích dẫn phỏng vấn Garman tr. 25 chính xác. |
| F36 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Chi tiết kênh phòng sau và phản ứng *"Oh, my god"* của Lynn Dunseith khi nghe lại băng khớp phỏng vấn Garman tr. 25–26. |
| F37 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Chương trình P64 bắt đầu khoảng 102:41:35–102:41:37 GET, tàu dựng thẳng dần, Armstrong thấy vùng đá West Crater. |
| F38 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Câu *"Pretty rocky area."* của Armstrong lúc 102:43:10 GET khớp ALSJ. |
| F39 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Chú thích ALSJ ghi rõ đường kính West Crater khoảng **165 m** và tảng đá 2–3 m (`raw.md` ghi 180 m là ước lượng rộng hơn từ một số nguồn khác; 165 m khớp trực tiếp ALSJ). |
| F40 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Góc nghiêng ~6° và tốc độ ngang 58 ft/s (~64 km/h) khớp ALSJ 102:43:26 và chú thích. |
| F41 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Hội thoại *"Okay, how's the fuel?"* / *"Eight percent."* (102:43:58–102:44:00) khớp ALSJ. |
| F42 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Đèn báo nhiên liệu sáng 102:44:31 ở mức 5,6%, bắt đầu đếm ngược 94 giây tới mốc Bingo (20 giây hạ hoặc hủy) khớp ALSJ (`raw.md` ghi 102:44:10 là lệch 21 giây so với ALSJ). |
| F43 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Duke gọi *"60 seconds"* lúc 102:45:02, *"30 seconds"* lúc 102:45:31; chạm đất 102:45:40 = 9 giây sau. Khớp ALSJ (`raw.md` ghi 102:45:12 là sai mốc). |
| F44 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Aldrin báo *"40 feet, down 2 1/2. Picking up some dust."* lúc 102:45:17 GET khớp ALSJ (`raw.md` ghi 102:44:45 là sai mốc). |
| F45 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Còn ~770 lb nhiên liệu, đủ ~45 giây (gồm ~20 giây dự phòng hủy) khớp MSC-00171 và ALSJ. |
| F46 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Nhịp tim Armstrong lúc chạm đất đạt 150 nhịp/phút (biểu đồ y sinh học MSC-00171 Fig. 12-1 ghi đỉnh tức thời tới 156), cao nhất trong các chỉ huy Apollo khi hạ cánh. |
| F47 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Trích dẫn *"for us, it was over"* và *"My god, this is the real thing."* khớp phỏng vấn Garman tr. 25. |
| F48 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts | Bữa tiệc 13/08/1969 tại Los Angeles, Bales nhận Group Achievement Award, trích dẫn nguyên văn của Nixon (*'Stop,' ... 'Wait,' ... 'Go.'*) và Huân chương Tự do cho phi hành gia đều chính xác tuyệt đối. |
| F49 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp phỏng vấn Garman tr. 24. |
| F50 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf ; http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm | Nguyên nhân tìm ra tại MIT Instrumentation Lab (nhóm phần cứng) chính xác. |
| F51 | ĐÚNG | — (kiểm tra lịch & múi giờ) | 20/07/1969 đúng là Chủ nhật; 20:17:40 UTC = 21:17:40 MEZ (UTC+1) ở Tây Đức năm 1969. |
| F52 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | 102:42:13 *"3000 at 70"* (3.000 ft ≈ 914 m, làm tròn ~900 m), 102:42:24 *"2000 at 50"* (2.000 ft ≈ 610 m, làm tròn ~600 m) khớp ALSJ. |
| F53 | ĐÚNG | — (phép quy đổi) | 2.900 ft = 883,9 m (≈ 880 m); 58 ft/s = 63,64 km/h (≈ 64 km/h); 770 lb = 349,3 kg (≈ 350 kg). Đều đúng. |
| F54 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Vai trò Flight Director (Kranz) và CAPCOM (Duke) chính xác. |
| F55 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Hình ảnh ví von chu kỳ 2 giây của Garman khớp phỏng vấn tr. 22. |
| F56 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts | Nguyên văn bài phát biểu Nixon xác nhận *"for the whole 400,000"*. |
| F57 | ĐÚNG | https://www.nasa.gov/history/afj/compessay.html | 2.048 word × 16 bit (15 bit + 1 bit chẵn lẻ) = 4 KB; so sánh với ảnh điện thoại 3–5 MB (~750–1.250 lần, làm tròn ~1.000 lần) hợp lý, chính xác. |
| F58 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ | Apollo 11 vào quỹ đạo Mặt Trăng (LOI) ngày 19/07/1969 (17:21 UTC). |
| F59 | NGHI | https://en.wikipedia.org/wiki/Steve_Bales | Thông tin đúng theo tiểu sử phổ biến (cha lao công trường học, mẹ thợ làm đẹp; sau làm Deputy Director of Operations tại JSC), nhưng nguồn hiện tại **chỉ dẫn Wikipedia `[WB]`**. Opus nên bổ sung nguồn sơ cấp (NASA JSC Oral History của Stephen G. Bales, 22/08/2001) nếu giữ chi tiết gia đình trong kịch bản. |
| F60 | ĐÚNG | https://www.nasa.gov/image-feature/apollo-era-hero-john-jack-garman-dies | Chính bài tưởng niệm NASA (2016) xác nhận Garman là lãnh đạo cấp cao NASA (CIO của JSC trước khi nghỉ hưu năm 2000). |
| F61 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Cơ chế que dò bật đèn *Contact Light* và Armstrong tắt động cơ lúc 102:45:43 GET khớp ALSJ. |
| F62 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Phỏng vấn NASA Oral History của Richard Koos (24/08/2023) tồn tại thật và xác nhận đây là buổi mô phỏng hạ cánh cuối cùng, báo động 1202/1201, Bales hô hủy, Kranz không vui. |
| F63 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Trích dẫn nguyên văn *"You had two cues, and you didn't use them."* và giải thích về hệ thống AGS khớp trực tiếp với phỏng vấn Koos tr. 12. |
| F64 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Khớp phỏng vấn Koos tr. 12 về việc không còn thời gian mô phỏng lại và nhóm Bales/Garman/MIT soạn luật nhiệm vụ trước ngày bay. |
| F65 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Trích dẫn *"Some, I think, mistakenly, think that the simulation saved the landing from an abort"* và lập luận của Koos khớp tr. 13–14. |
| F66 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Aldrin báo mã 500 lúc 102:26:55–102:27:09 và giải thích nhóm mã 500 liên quan radar khớp ALSJ. |
| F67 | ĐÚNG | https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007 | Xác minh thật: MIT News (10/2026) xác nhận Margaret Hamilton (sinh 17/08/1936) qua đời ngày 30/09/2026 ở tuổi 90; vai trò lãnh đạo phần mềm tại MIT Instrumentation Lab chính xác. |
| F68 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Lệnh *"Stay for T1"* lúc 102:47:06–12 và ý nghĩa chuẩn bị sẵn sàng cất cánh khẩn cấp khớp ALSJ. |
| F69 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Sự cố đóng băng nhiên liệu trong ống gần bộ trao đổi nhiệt helium + hiện tượng hồi nhiệt (*heat soakback*) làm tăng áp suất gần một giờ trước khi tự thông là có thật và được ghi trong MSC-00171 / ALSJ 102:47. |
| F70 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Lời trích sau chuyến bay của Armstrong về sườn đông bắc West Crater khớp chú thích ALSJ 102:42:32. |
| F71 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Câu *"Gonna be right over that crater"* (102:44:25, Little West Crater cách ~60 m phía đông điểm đáp) và *"Ease her down"* của Aldrin (102:43:52) khớp ALSJ. |

---

### Đối chiếu với `raw.md` và `brief.md`
- **So với `raw.md`**: `facts.md` có độ chính xác mốc giờ GET cao hơn hẳn `raw.md`. Cụ thể, `raw.md` bị lệch một số mốc GET so với ALSJ (`102:38:48` vs `102:38:42` ở F13; `102:44:10` vs `102:44:31` ở F42; `102:45:12` vs `102:45:02` ở F43; `102:44:45` vs `102:45:17` ở F44; ghi nhầm Armstrong thay vì Aldrin báo 1201 đầu tiên ở F17). Toàn bộ các mốc này trong `facts.md` đều bám đúng ALSJ.
- **So với `brief.md`**: Mọi trụ cột trong `brief.md` (báo động đầu `102:38:26`, Steve Bales 26 tuổi, Richard Koos 2023 *"two cues"* & gỡ huyền thoại, cuộn băng Lynn Dunseith, lỗi 800 Hz biết từ LM-1, 13% CPU, ~45 giây nhiên liệu thật, ống nhiên liệu đóng băng sau đáp, Nixon *"Stop / Wait / Go"*, 21:17 tối Chủ nhật MEZ, Margaret Hamilton mất 30/09/2026, không đổ lỗi cho Armstrong) đều có dòng dữ kiện và nguồn tương ứng trong `facts.md`.
- **Khuyến nghị nguồn tốt hơn cho Opus**:
  1. Xử lý 1 dòng `NGHI` (`F59`): bổ sung link sơ cấp NASA JSC Oral History của Stephen G. Bales (22/08/2001) thay vì chỉ dẫn `[WB]` (Wikipedia). Tương tự, nên thêm nguồn này cho `F26`, `F27` và dẫn trực tiếp sách *Apollo: The Race to the Moon* (Murray & Cox, 1989) cho `F34`.
  2. Link `[EYL]` (`http://www.klabs.org/...`) có bản HTTPS sạch hơn tại `https://www.doneyles.com/LM/Tales.html`.

KẾT LUẬN: ĐẠT; ĐIỂM: 95; LỖI NẶNG: 0.
