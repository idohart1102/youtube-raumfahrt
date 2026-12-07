### Tóm tắt đối chiếu tổng thể (`facts.md` vs `raw.md`, `brief.md` và nguồn chính thức)

- **Nguồn trích dẫn**: Toàn bộ 10 nguồn chính ở phần đầu `facts.md` đều có thật và nội dung khớp (bao gồm phỏng vấn NASA OHP của Jack Garman 2001, Richard Koos 24/08/2023, bài sửa của Don Eyles trên `doneyles.com`, diễn văn Richard Nixon 13/08/1969, và cáo phó Margaret Hamilton trên MIT News 10/2026). Tuy nhiên, `[WB]` và `[WG]` là Wikipedia — nên ưu tiên thay bằng nguồn sơ cấp NASA JSC Oral History Project và cáo phó NASA.
- **Đối chiếu `raw.md`**: Các mốc GET trong `facts.md` bám sát bản ghi `[ALSJ]` hơn `raw.md` (ví dụ `raw.md` bị lệch mốc ở `"60 seconds"` `102:45:12` thay vì `102:45:02`, `"Picking up some dust"` `102:44:45` thay vì `102:45:17`, và gán câu báo `1201` cho Armstrong thay vì Aldrin). Ngược lại, `raw.md` có 2 chi tiết kỹ thuật từ *Apollo 11 Mission Report* (MSC-00171) chính xác hơn `facts.md`: thời điểm đánh lửa PDI thật là `102:33:05.2` (so với lời hô `102:33:11` ở F04) và đỉnh tức thời nhịp tim Armstrong là `156` nhịp/phút trên biểu đồ Fig. 12-1 (so với `150` ở F46).
- **Đối chiếu `brief.md`**: `brief.md` vẫn còn dòng cũ *"800 Hz lệch pha biết từ LM-1 mà không sửa"*, chưa cập nhật theo bản sửa `LM-3` tại F22 của `facts.md` (Opus/MrBeast đã ghi nhận video đã giao kho không dựng lại).
- **Quy đổi giờ, ngày, đơn vị**: Đúng toàn bộ (`16/07/1969 13:32:00 UTC + 102:45:40 = 20/07/1969 20:17:40 UTC = 21:17:40 MEZ` vì Tây Đức năm 1969 không dùng giờ mùa hè; ngày 20/07/1969 đúng là Chủ nhật; các quy đổi ft/m, ft/s–km/h, lb/kg, 2K word ≈ 4 KB đều chính xác).

---

### Bảng kiểm từng dòng `facts.md`

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ ; https://ntrs.nasa.gov/citations/19700011707 | Đúng ngày 16/07/1969 13:32:00 UTC, bệ 39A KSC, Saturn V và 3 phi hành gia. Khớp `raw.md` F01. |
| F02 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Đúng tên gọi Eagle (LM-5), Columbia (CSM-107), Collins ở lại quỹ đạo. |
| F03 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:28:08–102:28:51` (Duke chuyển lệnh "Go for powered descent" qua Collins do mất tín hiệu). |
| F04 | NGHI | https://ntrs.nasa.gov/citations/19700011707 ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Trong ALSJ, `102:33:11` là mốc lời hô *"Ignition"*; còn thời điểm đánh lửa vật lý (PDI) theo *MSC-00171* Table 5-I (và `raw.md` F18) là `102:33:05.2` GET. Nên ghi rõ phân biệt để tránh nhầm 6 giây. |
| F05 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Chạm đất `102:45:39.9` (~`102:45:40`) GET = `20:17:40 UTC` = `21:17:40 MEZ` (UTC+1). Thời lượng 12 phút 29–35 giây ≈ 12,5 phút. |
| F06 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp nguyên văn câu nói và mốc `102:45:58` trên ALSJ. Khớp `raw.md` mục 2.3. |
| F07 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp nguyên văn câu nói lắp *"Twan... Tranquility"* của Charlie Duke lúc `102:46:06`. |
| F08 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp các mốc mất liên lạc và nhờ Collins chuyển lời trong ALSJ (`102:18:25`, `102:22:37`, `102:33:41`, `102:37:35`). |
| F09 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ lúc `102:36:11`. |
| F10 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp phân tích quỹ đạo trong chú thích ALSJ `102:36:21` (vượt ~6,6 km, trong đó ~0,6 km do Armstrong lái tay qua bãi đá West Crater). |
| F11 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:38:11`–`102:38:25` (Delta-H = -2.900 ft). |
| F12 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ: `102:38:26` *"Program Alarm"*, `102:38:30` *"It's a 1202"*. |
| F13 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp ALSJ `102:38:42` (`raw.md` F22 ghi `102:38:48` là mốc phiên bản khác, ALSJ chuẩn ghi `102:38:42`). |
| F14 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Duke báo *"We're Go on that alarm"* lúc `102:38:53`, đúng 27 giây sau `102:38:26`. |
| F15 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:39:14` (Aldrin nhận ra báo động xuất hiện khi bật `16/68`). |
| F16 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:42:08`. |
| F17 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ: `102:42:19` Aldrin gọi *"Program Alarm... 1201"* (Armstrong lặp lại `1201` lúc `102:42:24`), Duke đáp lúc `102:42:25`. Chính xác hơn `raw.md` F25. |
| F18 | ĐÚNG | https://www.doneyles.com/LM/Tales.html ; https://ntrs.nasa.gov/citations/19700011707 | Tổng 5 lần báo động trong hạ cánh: bốn `1202` và một `1201`. |
| F19 | ĐÚNG | https://www.doneyles.com/LM/Tales.html ; https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Đúng định nghĩa `1202` (no core sets), `1201` (no VAC areas) và cơ chế khởi động lại mềm BAILOUT. |
| F20 | ĐÚNG | https://www.doneyles.com/LM/Tales.html ; https://ntrs.nasa.gov/citations/19700011707 | Đúng nguyên nhân: công tắc RR ở `SLEW` (hoặc `AUTO`), hai nguồn 800 Hz không đồng pha, gửi tới 6.400 xung/giây mỗi trục. |
| F21 | ĐÚNG | https://www.doneyles.com/LM/Tales.html ; https://ntrs.nasa.gov/citations/19700011707 | Đúng mức ~13% thời gian tính toán CPU (MSC-00171 Section 14.3 cũng ghi ~13%). |
| F22 | ĐÚNG | https://www.doneyles.com/LM/Tales.html | Đã tự đính chính chuẩn xác sang `LM-3` (Apollo 9) theo bản tác giả Don Eyles sửa (George Silver phát hiện khi thử LM-3). **Lưu ý**: `brief.md` vẫn còn ghi chữ cũ `LM-1`. |
| F23 | ĐÚNG | https://www.doneyles.com/LM/Tales.html ; https://www.nasa.gov/history/afj/compessay.html | Đúng thông số AGC Block II: 2K word (2.048) RAM ghi được và 36K word (36.864) ROM cố định. |
| F24 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp nguyên văn phỏng vấn NASA OHP của Jack Garman (27/03/2001). |
| F25 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp chú thích `102:35:38` của Paul Fjeld (Journal Contributor của ALSJ), khớp kết luận minh oan tổ bay trong `raw.md` Mâu thuẫn 2. |
| F26 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts ; https://historycollection.jsc.nasa.gov/JSCOHP/ | Đúng ngày sinh 07/10/1942 (Ottumwa, Iowa), 26 tuổi lúc hạ cánh (Nixon xác nhận *"26 years of age"*), vào NASA 12/1964, trực Gemini 10 năm 23 tuổi. Nên bổ sung link NASA OHP thay cho Wikipedia `[WB]`. |
| F27 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://historycollection.jsc.nasa.gov/JSCOHP/ | Đúng vai trò GUIDO ở hàng đầu (Trench) trong MOCR và thẩm quyền khuyến nghị Go/Abort. |
| F28 | ĐÚNG | https://www.nasa.gov/image-feature/apollo-era-hero-john-jack-garman-dies ; https://historycollection.jsc.nasa.gov/JSCOHP/ | Đúng ngày sinh 11/09/1944 (Oak Park, Illinois), 24 tuổi lúc hạ cánh (tháng 7/1969), mất 20/09/2016 ở tuổi 72. |
| F29 | ĐÚNG | https://lens.monash.edu/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible ; https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Đúng ngày 05/07/1969 (11 ngày trước phóng 16/07/1969), khớp lời kể Garman OHP 2001 và bài Monash Lens / Smithsonian. |
| F30 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp lời kể của Jack Garman về yêu cầu của Gene Kranz sau buổi mô phỏng. |
| F31 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp nguyên văn phỏng vấn Garman 2001 (*"I still have a copy of it. It's handwritten, under a piece of plastic"*). |
| F32 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp lời kể Garman về trao đổi trên kênh phòng sau với Bales. |
| F33 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp Garman OHP và bản ghi ALSJ `102:42:25` (*"Same type. We're Go."*). |
| F34 | ĐÚNG | https://historycollection.jsc.nasa.gov/JSCOHP/ | Khớp trích dẫn Bales trong sách Murray & Cox (*Apollo: The Race to the Moon*, 1989). Nên dẫn thẳng Murray & Cox (1989) thay vì qua Wikipedia `[WB]`. |
| F35 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp trích dẫn phỏng vấn Garman (tr. 25). |
| F36 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp nguyên văn giai thoại về Lynn Dunseith (*"Oh, my god"*, *"to point out that it's a team effort"*) trong phỏng vấn Garman 2001. |
| F37 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Khớp ALSJ (P64 bắt đầu quanh `102:41:35–37`, tàu dựng thẳng, Armstrong thấy vùng đá West Crater). |
| F38 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:43:10`. |
| F39 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp *Apollo 11 Preliminary Science Report* và chú thích ALSJ (West Crater đường kính ~165 m, tảng đá 2–3 m; `raw.md` F27 làm tròn ~180 m, con số ~165 m của ALSJ chuẩn hơn). |
| F40 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp chú thích ALSJ `102:43:26` (nghiêng ~6°, tốc độ ngang ~58 ft/s ≈ 64 km/h). |
| F41 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:43:58–102:44:00`. |
| F42 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp chú thích Fjeld trong ALSJ (đèn báo nhiên liệu 5,6%, đếm ngược 94 giây tới mốc Bingo còn 20 giây để đáp hoặc hủy). |
| F43 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ: Duke hô *"60 seconds"* lúc `102:45:02`, *"30 seconds"* lúc `102:45:31`; chạm đất `102:45:40` (sau 9 giây). Chính xác hơn `raw.md` F32. |
| F44 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ `102:45:17` (*"40 feet, down 2 1/2. Picking up some dust."*). Chính xác hơn `raw.md` F31. |
| F45 | ĐÚNG | https://ntrs.nasa.gov/citations/19700011707 ; https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp *MSC-00171* Section 9.4.1 (còn ~770 lb, tương đương ~45 giây bay gồm ~20 giây cho hủy). Khớp `raw.md` F36. |
| F46 | ĐÚNG | https://ntrs.nasa.gov/citations/19700011707 ; https://apolloinrealtime.org/11/ | Đúng 150 nhịp/phút (đỉnh tức thời trên biểu đồ MSC-00171 Fig. 12-1 là 156 nhịp/phút) và là mức cao nhất trong các chỉ huy Apollo khi hạ cánh (Shepard 110, Young 105, Scott 97, Cernan 97). |
| F47 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp lời kể của Jack Garman (tr. 25) về cảm giác khi nghe Aldrin nói *"dust"*. |
| F48 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts | Khớp ngày 13/08/1969 tại Los Angeles, giải Group Achievement Award cho Bales, Huân chương Tự do cho 3 phi hành gia và câu nói *"Stop / Wait / Go"* của Nixon. |
| F49 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp phỏng vấn Garman (tr. 24). |
| F50 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf ; https://www.doneyles.com/LM/Tales.html | Khớp Garman OHP (tr. 26) và Don Eyles về việc nhóm phần cứng MIT Instrumentation Lab tìm ra nguyên nhân. |
| F51 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Ngày 20/07/1969 đúng là Chủ nhật; 20:17:40 UTC = 21:17:40 MEZ (Tây Đức 1969 không có giờ mùa hè). |
| F52 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:42:13` (*"3000 at 70"*) và `102:42:24` (*"2000 at 50"*); quy đổi ~900 m và ~600 m đúng. |
| F53 | ĐÚNG | Phép quy đổi toán học chuẩn | `2.900 ft` = 883,9 m (≈ 880 m); `58 ft/s` = 63,6 km/h (≈ 64 km/h); `770 lb` = 349,3 kg (≈ 350 kg). Đúng hết. |
| F54 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Đúng vai trò Gene Kranz (Flight Director) và Charlie Duke (CAPCOM). |
| F55 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf | Khớp phép so sánh của Jack Garman (tr. 22) về chu kỳ tính toán 2 giây. |
| F56 | ĐÚNG | https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts | Khớp nguyên văn bài phát biểu của Nixon ngày 13/08/1969 (*"for the whole 400,000"*). |
| F57 | ĐÚNG | https://www.nasa.gov/history/afj/compessay.html | `2.048 × 16 bit` = 4.096 byte = 4 KB; ảnh điện thoại 3–5 MB ≈ 750–1.250 lần (≈ 1.000 lần). Đúng. |
| F58 | ĐÚNG | https://www.nasa.gov/mission/apollo-11/ | Apollo 11 thực hiện đốt động cơ vào quỹ đạo Mặt Trăng (LOI) ngày 19/07/1969 (17:21:50 UTC). Đúng. |
| F59 | NGHI | https://en.wikipedia.org/wiki/Steve_Bales ; https://historycollection.jsc.nasa.gov/JSCOHP/ | Dữ kiện nghề nghiệp cha mẹ (lao công trường học, thợ làm đẹp) khớp các bài tiểu sử thứ cấp; tuy nhiên chức danh sau này ở JSC trong hồ sơ NASA/Wikipedia còn ghi là *Assistant Director of Mission Operations* / *Deputy Director of Operations*. Chỉ dẫn Wikipedia `[WB]` là yếu — nên bổ sung trích dẫn trực tiếp từ NASA OHP Steve Bales (22/08/2001). |
| F60 | ĐÚNG | https://www.nasa.gov/image-feature/apollo-era-hero-john-jack-garman-dies | Khớp thông cáo cáo phó chính thức của NASA năm 2016 (từng giữ chức CIO của Johnson Space Center, *"former senior NASA executive"*). |
| F61 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Đúng cơ chế đèn *Contact Light* (que dò dưới chân đáp) và mốc tắt động cơ `102:45:43`. |
| F62 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Khớp phỏng vấn NASA OHP ngày 24/08/2023 của SimSup Richard Koos (tr. 11–12). |
| F63 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Khớp nguyên văn lời Koos trong OHP 2023 (*"You had two cues, and you didn't use them"* — AGS và máy chính khớp nhau, bình thường). |
| F64 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Khớp OHP 2023 của Koos (tr. 12) về việc soạn luật nhiệm vụ trước ngày bay vì không còn buổi mô phỏng lại. |
| F65 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf | Khớp quan điểm của Koos (tr. 13–14) gỡ huyền thoại *"mô phỏng cứu cuộc hạ cánh"*. |
| F66 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp nguyên văn bản ghi ALSJ `102:26:55–102:27:09` (*"500 alarm"*, *"That wasn't an alarm; that was a code"*). |
| F67 | ĐÚNG | https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007 | Xác nhận MIT News công bố Margaret Hamilton mất ngày 30/09/2026, hưởng thọ 90 tuổi; đúng vai trò lãnh đạo nhóm phần mềm tại MIT Instrumentation Lab. |
| F68 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:47:06–12` (*"Stay for T1"*). |
| F69 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp sự cố hậu hạ cánh trong ALSJ (nhiên liệu Aerozine-50 đóng băng trong bộ trao đổi nhiệt khi xả heli siêu lạnh, áp suất tăng gần 1 giờ trước khi tự tan). |
| F70 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp trích dẫn lời Armstrong trong chú thích ALSJ `102:42:32`. |
| F71 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ: Armstrong `102:44:25`, Aldrin `102:43:52`, và vị trí Little West Crater (~60 m phía đông điểm đáp). |
| F72 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ: bay úp theo dõi mốc, `102:36:46` lật ngửa (*"Rolling over"*), `102:38:04` radar bắt sóng, `102:38:20` Aldrin thấy Trái Đất thẳng cửa sổ trước. |
| F73 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp ALSJ `102:39:01` (*"6 plus 25, throttle down"*) và `102:39:38` (*"Better than the simulator"*). |
| F74 | ĐÚNG | Phép tính từ F01 & F12 | `13:32:00 UTC + 102:38:26 = 20:10:26 UTC = 21:10:26 MEZ` → *"kurz nach neun Uhr abends"*. Đúng. |
| F75 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html ; https://ntrs.nasa.gov/citations/19700011707 | Khớp chú thích ALSJ `102:43:22` và *MSC-00171* Table 5-I (chuyển sang P66 bán tự động, Attitude Hold). |
| F76 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html | Khớp bản ghi ALSJ `102:43:07–102:45:32` (Aldrin đọc liên tục thông số đồng hồ cho Armstrong nhìn ra ngoài). |

---

### Ghi chú xử lý cho Opus
1. **2 dòng `NGHI` (không có `SAI`)**:
   - **F04**: Nên ghi chú thêm mốc đánh lửa vật lý `102:33:05.2` (MSC-00171 Table 5-I) bên cạnh mốc lời hô *"Ignition"* `102:33:11` (ALSJ) để giữ độ chuẩn xác tuyệt đối.
   - **F59** (và các dòng chỉ dẫn `[WB]`/`[WG]` như F26, F34): Bổ sung/thay thế nguồn Wikipedia bằng nguồn sơ cấp NASA JSC Oral History Project (*Stephen G. Bales*, 22/08/2001) và kiểm lại chính xác chức danh quản lý sau này của Bales tại JSC.
2. **Đồng bộ `brief.md`**: Dòng *"800 Hz lệch pha biết từ LM-1"* trong `brief.md` đã cũ so với bản đính chính `LM-3` ở F22 `facts.md` (chỉ cần lưu ý nếu tái sử dụng tư liệu, vì video đã giao kho).

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0.
