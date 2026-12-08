### Tóm tắt kiểm tra `facts.md` (E006 — Gemini 6A & 7)

- **Tổng số dòng kiểm tra**: 68 (`F01`–`F68`) → **59 ĐÚNG**, **8 NGHI** (`F20`, `F29`, `F38`, `F39`, `F45`, `F50`, `F57`, `F68`), **1 SAI** (`F59`).
- **Bản của nguồn đã đối chiếu**:
  - `[SP4203]` Barton C. Hacker & James M. Grimwood, *On the Shoulders of Titans: A History of Project Gemini* (NASA SP-4203, 1977), bản PDF chính thức NASA History đăng lại tháng 03/2023 (`https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf`; NTRS `https://ntrs.nasa.gov/citations/19780012208`) — bản chính thức hiện hành, không có bản tác giả sửa mới hơn.
  - `[GLVDEV]` Walter D. Smith (Martin Marietta), *Gemini Launch Vehicle Development*, Gemini Midprogram Conference (NASA SP-121, 23–25/02/1966; NTRS `https://ntrs.nasa.gov/citations/19660020347`) — bản chính thức NASA.
  - `[OH-STAF]` Thomas P. Stafford, NASA JSC Oral History Project, phỏng vấn William Vantine & Michelle Kelly (15/10/1997; `https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm`) — bản chính thức JSC; `facts.md` ghi thiếu tên đồng phỏng vấn Michelle Kelly.
  - `[NASM-JB]` Smithsonian NASM (`https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica`) — bản trực tuyến chính thức hiện hành.
  - `[GT06]` NASA JSC *GT06_TEC.PDF* (1965) — `facts.md` chưa đọc trực tiếp, chỉ trích qua `[SP4203]` và `[WP-6A]`.
- **Đối chiếu `raw.md` và `brief.md`**:
  - `facts.md` đã lọc tốt các chi tiết chưa xác minh hoặc trái nguồn từ `raw.md` (câu gán cho Kraft, câu "fly by the seat of your pants" gán cho Schirra, `1,24 s`, nắp nhựa 2 xu, gốc Thụy Sĩ, Bochum/Raisting, 3,5 cm, cửa hàng tạp hóa).
  - **Lỗi đã lan sang `brief.md`**: `F59` ghi *"Gemini 7 sau khi Gemini 6A về: còn gần 3 ngày"* là **SAI** phép tính thời gian so với chính `F57` (Gemini 6A hạ cánh 16/12, 10:28:50 EST) và `F60` (Gemini 7 hạ cánh 18/12, 09:05:04 EST) → thực tế chỉ còn **46 giờ 36 phút (~1,94 ngày = gần 2 ngày)**, khớp `raw.md` F39 ("gần 2 ngày"). `brief.md` chương 6 đã chép theo lỗi *"còn gần 3 ngày"* → Opus cần sửa cả `facts.md` (`F59`) và `brief.md`.

---

### Bảng kiểm tra từng dòng (`F01`–`F68`)

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng tên gọi đổi từ Gemini VI sang Gemini VI-A và callsign radio. `[GT06]` chưa đọc trực tiếp. |
| F02 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng mục tiêu GATV 5002. |
| F03 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng ngày phóng gốc 25/10/1965. |
| F04 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 267). |
| F05 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn chính thức (`[SP4203]` tr. 267; `raw.md` bổ sung 10:00:04 EST). Nên thêm trang NASA Gemini VI-A. |
| F06 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 268–269). Cách diễn đạt thận trọng (không khẳng định chắc chắn "nổ") là tốt. |
| F07 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 268). Khớp lịch sử trạm Carnarvon báo "No joy". |
| F08 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 269–272). Đúng tên Walter Burke và John Yardley. |
| F09 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 273–274). Ngày 28/10/1965 đúng là thứ Năm. |
| F10 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng biệt danh "Spirit of '76". |
| F11 | ĐÚNG | https://www.nasa.gov/mission/gemini-vii/ ; https://en.wikipedia.org/wiki/Gemini_7 | Khớp giờ 14:30:03 EST = 19:30:03 UTC, 04/12/1965, LC-19, Borman & Lovell. |
| F12 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 275; `[AX-6]` chỉ chép lại). Đúng câu nói của Guenter Wendt. |
| F13 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_7 | Đúng bộ đồ G5C và việc Lovell rồi Borman cởi đồ. |
| F14 | ĐÚNG | https://www.astronomy.com/space-exploration/the-ultimate-in-social-distancing-nasas-gemini-7-mission/ ; https://drewexmachina.com/2020/03/26/gemini-7-two-weeks-in-the-front-seat-of-a-volkswagen | Khớp câu gốc của Borman (cũng có trên PBS: *"about the size of the front seat of an old Volkswagen Beetle, a little bit smaller than that"*). |
| F15 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://ntrs.nasa.gov/citations/19660020347 | Khớp NTRS 19660020347 (bản chính thức NASA SP-121, 25/02/1966): GLV-6 dựng lại ngày 05/12/1965. |
| F16 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 283). Đúng mốc ngày (04/12 + 8 ngày = 12/12). |
| F17 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 283). Quy đổi 150 tấn Mỹ ≈ 136 tấn mét chính xác. |
| F18 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng Chủ nhật 12/12/1965, 9:54 sáng EST. |
| F19 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://ntrs.nasa.gov/citations/19660020347 | Đúng mốc 1,2 s phích cắm rơi kích hoạt đồng hồ. Việc loại bỏ số `1,24 s` là chuẩn xác. |
| F20 | NGHI | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Con số "about 1.5 seconds" chỉ có ở nguồn thứ cấp `[WP-6A]`, `[SP4203]` không ghi số giây tắt máy. Đề xuất kiểm tra MSC-G-R-66-2 hoặc chỉ dùng "Sekundenbruchteile später" (như ghi chú `facts.md`). |
| F21 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 283). Đúng tên và chức danh Kenneth Hecht. |
| F22 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 283). Đúng lời trích Schirra. |
| F23 | ĐÚNG | https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm | Một nguồn (`[OH-STAF]`, bản JSC 15/10/1997). Đúng chi tiết Al Bean nhìn màn hình và không hô liftoff. |
| F24 | ĐÚNG | https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm | Một nguồn (`[OH-STAF]`). Đúng là câu của Stafford (bản ghi JSC: *"we knew in the seat of our pants... we hadn't lifted off"*). |
| F25 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng quy tắc kéo vòng chữ D. |
| F26 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | 20 g có ở `[SP4203]` tr. 285; 800 ft (~240 m) khớp tài liệu kỹ thuật ghế phóng Weber (nguồn `facts.md` chỉ ghi `[WP-6A]` cho 800 ft, nên bổ sung nguồn kỹ thuật). |
| F27 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 285). Đúng lời trích Schirra. |
| F28 | ĐÚNG | https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm ; https://en.wikipedia.org/wiki/Gemini_6A | Khớp nguyên văn phỏng vấn Stafford 1997 (15–16 psi oxy nguyên chất, "two Roman candles", China Lake dùng nitơ). |
| F29 | NGHI | https://en.wikipedia.org/wiki/Gemini_6A | Một nguồn thứ cấp (`[WP-6A]`), câu không có chú thích nguồn gốc riêng. Cần bổ sung nguồn sơ cấp hoặc chỉ giữ ở mức suy luận mềm như đã ghi chú. |
| F30 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 284). Đúng mốc còn 6 ngày (12/12 → 18/12). |
| F31 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 283–284). |
| F32 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 284). |
| F33 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 284). Đúng tên Merritt Preston và dự kiến 4 ngày. |
| F34 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm | Ba nguồn khớp nhau: lực đẩy đã sụt trước khi phích cắm rơi. |
| F35 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng mốc 7 giờ tối 12/12, kỹ sư Aerojet tháo kiểm tra suốt đêm. |
| F36 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng mốc 9 giờ sáng 13/12, Charles Mathews, nắp chắn bụi nhựa ở cổng nạp oxy hóa máy sinh khí động cơ số 2. |
| F37 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 285). Xác nhận đúng nhà máy Martin ở Baltimore và chi tiết làm việc bằng gương soi và bằng tay. |
| F38 | NGHI | https://en.wikipedia.org/wiki/Gemini_6A | Một nguồn thứ cấp (`[WP-6A]` dẫn báo cáo Martin *Launch Vehicle No. 6 Flight Evaluation*), chưa đối chiếu trực tiếp báo cáo gốc. |
| F39 | NGHI | https://en.wikipedia.org/wiki/Gemini_6A | Một nguồn thứ cấp (`[WP-6A]` dẫn báo cáo Martin *Launch Vehicle No. 6 Flight Evaluation*) cho hai mốc kỹ thuật quan trọng T+2,2 s và T+3,2 s (khác nhẹ với `raw.md` 3,3–3,4 s), chưa đọc trực tiếp báo cáo gốc. |
| F40 | ĐÚNG | https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/StaffordTP/StaffordTP_10-15-97.htm | Một nguồn (`[OH-STAF]`). Đúng quan điểm hồi tưởng của Stafford. |
| F41 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng kết luận kiểm tra phích cắm và bổ sung dây an toàn. |
| F42 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 285). Đúng rút 96 giờ còn 72 giờ → 15/12. |
| F43 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng 15/12/1965, 8:37:26 EST (13:37:26 UTC), lời Schirra. |
| F44 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng quỹ đạo 161 × 259 km và khoảng cách 1.992 km. |
| F45 | NGHI | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Nguồn lệch cự ly khóa radar (434 km ở `[SP4203]`/`[WP-6A]` vs 246 dặm / ~396 km ở `[AX-6]`). Dùng "gut 400 Kilometer" như ghi chú là an toàn. |
| F46 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng mốc 5 giờ 4 phút và câu "Sirius" của Schirra ở khoảng 100 km. |
| F47 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng mốc 14:33 EST (19:33 UTC), 15/12/1965, dừng cách ~120 ft (~40 m), Kraft & Gilruth châm xì gà. |
| F48 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 288). Đúng lời trích Schirra. |
| F49 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng Vostok 3 & 4 (12/08/1962), khoảng cách gần nhất ~5–6,5 km, không có khả năng cơ động quỹ đạo. |
| F50 | NGHI | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Khoảng cách 0,30 m–90 m và hơn 3 vòng là ĐÚNG, nhưng thời lượng bay biên đội lệch trong chính `[WP-6A]` (270 phút vs 5 giờ 19 phút). Dùng "mehr als drei Erdumrundungen" là an toàn. |
| F51 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Một nguồn (`[SP4203]` tr. 288). Đúng lời đối thoại Borman–Schirra. |
| F52 | ĐÚNG | https://www.nasa.gov/image-detail/amf-s65-64040/ ; https://spaceflighthistories.com/post/beat-army-5-fun-facts-about-gemini-6a | Đúng ảnh S65-64040, trận Army–Navy 27/11/1965 hòa 7–7, học viện của 4 phi hành gia. |
| F53 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica | Đúng sáng 16/12 (GET 23:57:30 ≈ 08:35 EST), người nói là Stafford. `[GT06]` chưa đọc trực tiếp. |
| F54 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica | Đúng chuyện Frances Slaughter buộc chuông vào giày Stafford. |
| F55 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica | Đúng Michael Kapp tặng kèn ngày 08/12/1965, mẫu Hohner "Little Lady" 4 lỗ / 8 nốt. |
| F56 | ĐÚNG | https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica ; https://en.wikipedia.org/wiki/Hohner | Đúng Hohner thành lập 1857 tại Trossingen, trao tặng NASM năm 1967, và lời trích Stafford (trên *Smithsonian Magazine*). |
| F57 | NGHI | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Hai nguồn chính thức lệch thời gian bay: phép trừ chính xác (15/12 13:37:26 UTC → 16/12 15:28:50 UTC) là **25 giờ 51 phút 24 giây**, trong khi `[SP4203]` tr. 291 in nhầm thành **25 giờ 15 phút 58 giây** (lỗi đảo số). Đề xuất theo 25 h 51 min 24 s hoặc dùng "gut 25 Stunden". |
| F58 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Gemini_6A | Đúng truyền hình trực tiếp qua Early Bird / Intelsat I từ USS Wasp (trạm ITT). Lưu ý nhỏ: **cả Schirra và Stafford** đều ở lại trong khoang khi cẩu lên boong (không chỉ mình Schirra). |
| F59 | **SAI** | https://www.nasa.gov/mission/gemini-vii/ ; https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | **SAI phép tính ngày**: ghi *"sau khi Gemini 6A về: còn gần 3 ngày"* nhưng Gemini 6A hạ cánh 16/12 10:28:50 EST (`F57`) và Gemini 7 hạ cánh 18/12 09:05:04 EST (`F60`) → chỉ còn **46 giờ 36 phút (~1,94 ngày = gần 2 ngày)** (khớp `raw.md` F39). Cần sửa cả `facts.md` lẫn `brief.md` chương 6 thành "gần 2 ngày" (hoặc "khoảng 2 ngày rưỡi" nếu tính từ tối 15/12 lúc tách tàu). Chi tiết hỏng động cơ, pin ngày 12, sách *Roughing It* & *Drums along the Mohawk* là ĐÚNG. |
| F60 | ĐÚNG | https://www.nasa.gov/mission/gemini-vii/ ; https://en.wikipedia.org/wiki/Gemini_7 | Khớp mọi số liệu và phép trừ: 18/12/1965, 09:05:04 EST (14:05:04 UTC), USS Wasp, 206 vòng, 330 h 35 min 01 s. |
| F61 | ĐÚNG | https://en.wikipedia.org/wiki/Gemini_7 | Một nguồn thứ cấp (`[WP-7]`). Dữ kiện Soyuz 9 (6/1970) và Skylab 2 (1973) đúng; nên bổ sung nguồn NASA. |
| F62 | ĐÚNG | https://en.wikipedia.org/wiki/Apollo_8 | Một nguồn thứ cấp (`[WP-BIO]`). Đúng Apollo 8 tháng 12/1968 (Borman, Lovell, Anders); nên bổ sung NASA Bio. |
| F63 | ĐÚNG | https://en.wikipedia.org/wiki/Wally_Schirra ; https://en.wikipedia.org/wiki/G%C3%BCnter_Wendt | Đúng Apollo 7 (10/1968), duy nhất bay Mercury–Gemini–Apollo, đòi thuê lại Wendt. |
| F64 | ĐÚNG | https://en.wikipedia.org/wiki/Thomas_P._Stafford | Một nguồn thứ cấp (`[WP-BIO]`). Đúng Gemini 9A (1966) và Apollo 10 (1969); nên bổ sung NASA Bio. |
| F65 | ĐÚNG | https://en.wikipedia.org/wiki/G%C3%BCnter_Wendt ; https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf | Đúng ngày sinh 28/08/1923 (Berlin), mất 03/05/2010, sang Mỹ 1949, tuổi tháng 12/1965 = 42, quá khứ Luftwaffe. |
| F66 | ĐÚNG | https://en.wikipedia.org/wiki/Wally_Schirra ; https://en.wikipedia.org/wiki/Thomas_P._Stafford ; https://en.wikipedia.org/wiki/Frank_Borman ; https://en.wikipedia.org/wiki/Jim_Lovell | Một nguồn thứ cấp (`[WP-BIO]`). Khớp ngày sinh và phép tính tuổi tháng 12/1965 (Schirra 42, Stafford 35, Borman 37, Lovell 37); nên bổ sung NASA Bio. |
| F67 | ĐÚNG | https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; https://en.wikipedia.org/wiki/Wally_Schirra | Đúng Sigma 7 (1962) và chuyến bay đầu tiên của Stafford. |
| F68 | NGHI | https://en.wikipedia.org/wiki/Gemini_6A | Một nguồn thứ cấp (`[WP-6A]` dẫn *Air & Space* 09/1998), chưa đối chiếu bài gốc. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 88; LỖI NẶNG: 1.
