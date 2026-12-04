# Nhu cầu khán giả: phim tài liệu lịch sử vũ trụ tiếng Đức (DE/AT/CH)

## 1. Phương pháp, ngày, giới hạn

- **Ngày chạy:** 2026-12-04. Công cụ: vidIQ MCP.
- **Số lệnh vidIQ:**
  - 24 lệnh trả phí đã gửi, 23 lệnh bị trừ tiền. Lệnh discover "soviet space program" không có dữ liệu nên được hoàn tiền.
  - 2 lệnh bị từ chối vì quá giới hạn chạy song song, không bị trừ tiền.
  - 1 trang raw nối tiếp miễn phí, cùng các lệnh poll miễn phí.
- **comment_insights, language "de":**
  - discover (khai thác bình luận): 4 lệnh, gồm "space history documentary", "apollo moon landing", "soviet space program" và "space shuttle disasters".
  - validate (kiểm ý tưởng): 9 lệnh.
  - raw (lấy bình luận thô): 1 lệnh, xếp theo lượt thích, thêm 1 trang nối tiếp.
- **keyword_research:** 10 lệnh ở chế độ research, country DE.
- **Độ phủ của từng nhóm kênh (cohort) [FACT]:**

| Niche truyền vào | Kênh trong nhóm | Kênh có bình luận tiếng Đức | Bình luận khớp | Luồng đã phân tích |
|---|---|---|---|---|
| space history documentary | 38 | **2–3** | 19–33 | 10–19 |
| apollo moon landing | 27 | 12 | 1.575–2.156 | 183–240 |
| space shuttle disasters | 119 | 5 | 69 | 19 |
| space exploration (lệnh validate Voyager) | 251 | 14 | 1.237 | 239 |
| soviet space program | 30 | 0 | 0 | không có dữ liệu, đã hoàn tiền |

- **[INFERENCE] Đọc kết quả cần thận trọng.**
  - Nhóm "apollo moon landing" thực chất là các kênh khoa học phổ thông tiếng Đức. Bình luận nhắc Tim Gabel, Harald Lesch, Tim Vollert, Sirvan.
  - Nhóm đó không phải kênh lịch sử vũ trụ thuần.
  - Bình luận tiếng Đức ở ngách hẹp "lịch sử vũ trụ" được vidIQ đánh chỉ mục rất ít.
  - Vì vậy các kết luận dưới đây là **tín hiệu định tính**, không phải số đo thị trường.
- **Ghi chú của vidIQ về cách đọc (chép lại nguyên ý):**
  - Chỉ tính các bình luận đã được đánh chỉ mục; chỉ mục bỏ qua bình luận ít lượt thích.
  - Cân nhu cầu theo số **luồng và kênh khác nhau**, không theo số bình luận.
  - `analysisIsSampled = true`: kết quả lấy từ một mẫu, không phải toàn bộ.
  - `insufficient_evidence` (không đủ bằng chứng) nghĩa là có quá ít bình luận khớp để đánh giá. **Không có nghĩa ý tưởng dở.**
  - `adjacentEvidence` (bằng chứng lân cận) cho thấy nhu cầu liên quan, không phải nhu cầu cho chính ý tưởng. Chỉ `directEvidence` (bằng chứng trực tiếp) mới ủng hộ ý tưởng.
  - Raw: chưa lọc theo ngách, xếp theo lượt thích nên không đại diện. Bộ lọc ngôn ngữ chỉ xét theo hệ chữ viết, và nhãn ý định (intent) chỉ là gợi ý của mô hình.
  - Từ khóa: giá trị null nghĩa là chưa biết, không phải 0.
  - `searchDemandGrowthPct` null thường có nghĩa là mức thay đổi nằm trong khoảng ±30%.
  - `topMarkets` chỉ liệt kê 3 nước đứng đầu.

## 2. Yêu cầu của khán giả, xếp hạng

| # | Yêu cầu | Bằng chứng [FACT] | Trích dẫn (DE → VI) |
|---|---|---|---|
| 1 | **Nghe tiếng gốc (O-Ton) kèm phụ đề, không lồng tiếng AI** | 3 luồng, 1 kênh, 17 lượt thích (discover). Lệnh validate Apollo nâng lên 5 luồng, 40 lượt thích. | "Bitte ohne KI Synchronisation. Originalton mit Untertitel…" → *Xin đừng lồng tiếng AI, tiếng gốc kèm phụ đề.* / "bitte keine KI Stimmen mehr… wieder die Original Zitate zu hören" → *đừng dùng giọng AI nữa, cho nghe lại câu nói gốc.* |
| 2 | **Đề tài lịch sử cụ thể, mở rộng sang nước khác** | 3 luồng, 1 kênh, 184 lượt thích (tập trung ở 1 kênh) | "Solch eine Geschichte zu anderen Ländern wäre bestimmt cool" → *chuyện kiểu này về nước khác chắc hay.* Có yêu cầu đề tài DDR (Đông Đức) với 134 lượt thích. |
| 3 | **Nội dung dài, chuyên sâu (podcast, phỏng vấn 3 giờ)** | 3 luồng, 2 kênh, 32 lượt thích | "Fast schon schade dass es 'nur' knapp 3 Stunden ging" → *tiếc là chỉ gần 3 tiếng.* |
| 4 | **Làm tiếp phần sau, chuỗi nhiều phần** | 1 luồng, 32 lượt thích (đề cập đơn lẻ) | "kannst du nicht noch einen Teil 4/3 machen?" → *làm thêm phần nữa được không?* |
| 5 | **Người xem lớn tuổi, có trải nghiệm thật** (tín hiệu lân cận, lấy từ lệnh validate Voyager) | 4 luồng, 2 kênh (có Sternenakte), 32 lượt thích | "Ich habe 1977 den Start miterlebt" → *tôi đã chứng kiến lần phóng 1977.* / "Ich bin 79… seit Sputnik 1" → *tôi 79 tuổi, mê vũ trụ từ Sputnik 1.* / "Raumfahrt in den 60er war das spannendste Jahrzehnt" → *thập niên 60 là thời hấp dẫn nhất.* |

**[INFERENCE]**
- Mục 1 và mục 5 khớp trực tiếp với định dạng của kênh: tư liệu NASA thật, giọng phi công và trung tâm điều khiển gốc kèm phụ đề Đức.
- Mục 2 (DDR, chuyện của nước khác) ủng hộ góc kể riêng cho khán giả Đức, ví dụ Sigmund Jähn và Interkosmos.

## 3. Điều khán giả phàn nàn, xếp hạng

| # | Phàn nàn | Bằng chứng [FACT] | Trích dẫn (DE → VI) |
|---|---|---|---|
| 1 | **Nội dung, hình ảnh, giọng do AI tạo ("KI-Slop")** | Discover Apollo: 4 luồng, 2 kênh, 66 lượt thích. Discover Shuttle: 2 luồng, 1 kênh, 24 lượt thích. Validate Apollo: 5 luồng, 2 kênh, 114 lượt thích. Tổng sau khi bỏ trùng: khoảng 9–10 luồng, 4 kênh. | "Nach dem AI slop am Anfang schalte ich… ab" → *thấy rác AI ở đầu là tắt.* / "Die KI generierten Clips sind ja grauenhaft" → *clip AI kinh khủng.* / "Wieder nur KI generiert" → *lại toàn AI.* / "KI nervt." → *AI phát bực.* |
| 1b | Sắc thái: **chấp nhận AI nếu ít, công khai rõ và đúng sự thật** | 2 luồng, 45 lượt thích | "okay, solange es… vorab gesagt wird (nur unten ne Einblendung fände ich nicht ausreichend)" → *được, miễn nói trước; chỉ chèn chữ nhỏ bên dưới là chưa đủ.* / "Ihr müsst nur aufpassen, dass das alles auch korrekt ist" → *chỉ cần cẩn thận cho đúng.* |
| 2 | **Tiêu đề, thumbnail giật tít (clickbait)** | 4 luồng, **3 kênh**, 31 lượt thích. Đây là chủ đề trải rộng nhất. | "Also der Titel ist schon etwas click-bait 🙄" → *tiêu đề hơi câu view.* / "du hast es nicht nötig, oft stark übertriebene Videotitel… zu nutzen" → *bạn không cần tiêu đề phóng đại.* |
| 3 | **Nhạc nền lấn lời** | 3 luồng, 1 kênh, 26 lượt thích (video lịch sử vũ trụ, 11/2026) | "Warum müssen Dokumentationen 'musikalisch' so gestört werden?" → *sao phim tài liệu phải bị nhạc phá thế?* / "Nach einer Minute… genervt weitergeklickt" → *được một phút là bực, chuyển video.* |
| 4 | **Dài và vào đề chậm** | 3 luồng, 1 kênh, 18 lượt thích | "4:45 Bis jetzt noch nicht zur Sache gekommen!" → *4:45 rồi mà chưa vào chuyện.* / "Meine Aufmerksamkeit schwindet ab ca. der Hälfte" → *đến nửa video là mất tập trung.* |
| 5 | Thiên kiến chính trị | 2 luồng, 2 kênh, 10 lượt thích | Lạc đề với kênh. Bài học: giữ giọng trung lập. |

## 4. Kiểm ý tưởng

| Ý tưởng | Nhóm kênh | Kết luận vidIQ [FACT] | Bằng chứng trực tiếp | Bằng chứng lân cận | Đọc kết quả [INFERENCE] |
|---|---|---|---|---|---|
| a. Apollo 13 kể từng phút, tiếng và hình gốc | space history doc | insufficient_evidence | 0 | 0 | Dữ liệu bình luận không đủ. Kiểm lại trong nhóm Apollo (gộp với ý f) ra **adjacent**: người xem đòi tiếng gốc thay giọng AI (5+5 luồng). Từ khóa mạnh, xem mục 5. |
| b. Challenger 1986: lời cảnh báo bị phớt lờ | space history doc | insufficient_evidence | 0 | 0 | Bình luận không đủ. Tìm kiếm tăng: "challenger disaster" +73%, "challenger explosion" +73%, "rogers commission" +88%. |
| c. Soyuz 11 | space history doc | insufficient_evidence | 0 | 0 | Nhóm "soviet space program" không có bình luận tiếng Đức nào. Từ khóa tiếng Đức gần bằng 0, bản tiếng Anh "soyuz 11" khoảng 88 nghìn lượt mỗi tháng trên toàn cầu. |
| d. Cháy và va chạm trên Mir 1997 | space history doc | insufficient_evidence | 0 | 0 | Từ khóa nhỏ: "mir space station" khoảng 16 nghìn lượt mỗi tháng, +31%. |
| e. Phi hành gia Đức (Jähn, Merbold, D1) | space history doc | insufficient_evidence | 0 | 0 | "kosmonaut" +109%, có yêu cầu đề tài DDR (134 lượt thích). Đề tài có góc Đức độc quyền nhưng ít người tìm kiếm. |
| f. Cháy Apollo 1 (tròn 60 năm, 27/01/2027) | space history doc + apollo | insufficient → adjacent | 0 | Phàn nàn về AI, đòi tiếng gốc | "apollo 1 disaster" +45%, "apollo 1 explosion" +100%. Có lịch kỷ niệm. |
| g. Voyager tròn 50 năm (2027) | space exploration | **adjacent_evidence** | 0 | 4 luồng, 2 kênh, 32 lượt thích: hoài niệm năm 1977 | Lân cận khá rõ nhưng **Sternenakte đã làm Voyager**. AGENTS.md cấm làm lại trừ khi có móc tin tức và góc khác hẳn. Mốc 50 năm có thể là móc đó. |
| h. Bác thuyết "Mondlandung fake" bằng bằng chứng thật | apollo moon landing | **adjacent_evidence** | 0 | 2 luồng, 2 kênh, 8 lượt thích: hoài nghi Mondlandung | Hoài nghi có xuất hiện nhưng hiếm. Từ khóa "mondlandung fake" dưới 750 lượt, "verschwörungstheorie" +81%. |

**Không ý tưởng nào có bằng chứng trực tiếp [FACT].** Theo ghi chú của vidIQ, đó là do thiếu dữ liệu, không phải ý tưởng bị bác.

## 5. Bảng từ khóa (research, country DE)

Các cột:
- **Vol** là điểm lượng tìm kiếm 0–100.
- **Comp** là độ cạnh tranh, càng thấp càng dễ.
- **Overall** là điểm tổng.
- **Tháng** là ước tính lượt tìm mỗi tháng trên toàn cầu.
- **Tăng** là mức thay đổi nhu cầu tìm kiếm.
- **DE** là lượng tìm trong nước Đức.

| Từ khóa | Vol | Comp | Overall | Tháng | Tăng | DE | Ghi chú |
|---|---|---|---|---|---|---|---|
| apollo 13 | 83 | 61 | 65 | 338.238 | null | 9.804 | "apollo 13 explosion" 65/41/63, 23.696, **+91,9%**; "apollo 13 true story" 3.317 |
| mondlandung doku | 53 | **22** | 63 | 3.419 | null | null | "mondlandung" 67/40/64, 30.222; "mondlandung 1969" 55/29/61, 4.870 |
| challenger unglück | 0 | 48 | 21 | <750 | null | null | Người Đức tìm bằng từ tiếng Anh: "challenger disaster" 79/52/67, 196.550, **+73%**; "challenger explosion" 73/33/**71**, 79.960, +73%; "space shuttle challenger" +114% |
| raumstation mir | 0 | 22 | 31 | <750 | null | null | "mir space station" 63/47/59, 16.315, +31% |
| raumfahrt doku | 57 | 32 | 62 | 6.942 | null | null | "doku deutsch" 81/53/68, 275.384, **+74,9%**, DE 54%; "raumfahrt" 63/41/61, 16.835 |
| sigmund jähn | 0 | 52 | 19 | <750 | null | null | "kosmonaut" 57/39/59, 6.674, **+109%**; "erster deutscher im all", "interkosmos" dưới 750 |
| apollo 1 | 78 | 49 | 67 | 169.342 | null | 8.064 | "apollo 1 fire" 66/44/62, 25.269; "apollo 1 disaster" 65/**38**/64, 23.920, +45%; "apollo 1 audio" 63/**15**/**72**, 16.868, −61% |
| sojus 11 | 0 | 34 | 26 | <750 | null | null | "soyuz 11" 74/47/65, 87.694 (UA, PK, US) |
| kosmonauten | 0 | 27 | 29 | <750 | null | null | Kết quả lẫn nhiễu (Kraftklub, Catan). Dùng "kosmonaut" số ít. |
| space shuttle | 83 | 61 | 66 | 391.951 | null | 21.641 | Lấy từ danh sách liên quan, không chạy riêng |
| mondlandung fake *(thêm)* | 0 | 41 | 24 | <750 | null | null | "verschwörungstheorie" 61/52/55, 11.357, **+81%**; "science cops" 63/38/63 |
| apollo 11 | 83 | 67 | 63 | 368.174 | null | 12.111 | Lấy từ danh sách liên quan |
| space history | 84 | 45 | **72** | 396.590 | null | 4.807 | Lấy từ danh sách liên quan |
| weltraum / weltall | 79 / 75 | 44 / 46 | 70 / 66 | 195.020 / 105.736 | null | 73.791 / 40.008 | DE chiếm 37% ở cả hai |

**[INFERENCE]**
- Ở tầng đề tài, người dùng Đức thường gõ **tên sứ mệnh bằng tiếng Anh** (Apollo 13, Challenger, Soyuz) và ghép với "Doku". Các cụm tiếng Đức thuần ("challenger unglück", "sojus 11") gần bằng 0.
- Nên đặt tên sứ mệnh nguyên dạng trong tiêu đề, phần giải thích viết bằng tiếng Đức.
- Cửa dễ nhất có điểm overall cao và cạnh tranh thấp: "mondlandung doku" (22), "challenger explosion" (33), "apollo 1 disaster" (38), "apollo 1 audio" (15).

## 6. Mức phổ biến của các chủ đề và tín hiệu được khen

| Chủ đề | Mức xuất hiện [FACT] | Ghi chú |
|---|---|---|
| Phê phán AI (giọng, hình, lồng tiếng) | Khoảng 9–10 luồng, 4 kênh, khoảng 200 lượt thích cộng dồn, trong 3 lệnh chạy | **Pain point (điểm đau) mạnh và lặp lại nhất.** Xuất hiện ở cả nhóm Apollo lẫn Shuttle. |
| Phê phán clickbait | 4 luồng, 3 kênh | Trải rộng nhất theo số kênh |
| Hoài nghi hoặc thuyết âm mưu Mondlandung | 2 luồng, 2 kênh, trong 183 luồng phân tích (khoảng 1%) | **Ít hơn giả định ban đầu** trong dữ liệu được đánh chỉ mục. Lưu ý: chỉ mục bỏ bình luận ít lượt thích, nên các cuộc cãi trong luồng trả lời có thể bị đếm thiếu. |
| Nhạc nền phiền | 3 luồng, 1 kênh | Tập trung ở 1 video, tháng 11/2026 |
| Quá dài, vào đề chậm | 3 luồng, 1 kênh | Video 35–51 phút |

**Tín hiệu tích cực mà khán giả thưởng:**
- [FACT] Tiếng gốc kèm phụ đề.
- [FACT] Công khai việc dùng AI ngay trong lời, không chỉ chèn chữ.
- [FACT] Đúng sự thật.
- [FACT] Nội dung chuyên sâu dài (3 giờ phỏng vấn vẫn bị chê "ngắn").
- [FACT] Câu chuyện có góc nước khác hoặc DDR.
- [FACT] Hoài niệm của người đã chứng kiến (Sputnik, Apollo, Voyager 1977).
- [FACT] Có ý kiến ngược lại: một người thích lồng tiếng AI tiếng Đức vì không hiểu tiếng Anh và thấy phụ đề làm phân tâm (6 lượt thích). Đây là thiểu số, nhưng nhắc rằng nên có phụ đề Đức rõ, không để chữ dày.

## 7. Hàm ý cho kênh Raumzeugen [INFERENCE]

1. **Lợi thế định vị:** phàn nàn về AI và clickbait chính là khoảng trống của đối thủ.
   - Lấy "100% Archivmaterial, Original-Funkverkehr" (toàn bộ tư liệu lưu trữ, liên lạc vô tuyến gốc) làm lời hứa của kênh. Nói rõ ở đầu video và trong mô tả.
   - Nếu dùng ảnh KI-Illustration, nói ra trong lời đọc, không chỉ ghi chữ nhỏ.
2. **Giọng đọc:** khán giả ghét "KI-Stimmen" (giọng AI). Konrad là giọng ElevenLabs.
   - Rủi ro thật. Đề nghị Sếp cân nhắc kỹ, xem `docs/decisions.md`; em không tự đổi.
   - Ít nhất nên để tiếng gốc NASA hoặc tiếng phi hành gia chiếm nhiều chỗ, kèm phụ đề Đức.
3. **Độ dài 25–30 phút là hợp lý** nếu vào chuyện trong 60 giây đầu. Phàn nàn về độ dài là do vào đề chậm và nhồi nhiều chủ đề, không phải do bản thân độ dài.
4. **Nhạc nền:** để thấp, ít, có đoạn im. Phàn nàn này mới xuất hiện ở đúng ngách (11/2026).
5. **Thứ tự đề tài gợi ý** (dựa trên từ khóa và lịch, vì bình luận chưa đủ):
   - (1) Apollo 1: tròn 60 năm ngày 27/01/2027, từ khóa ít cạnh tranh, có góc tiếng gốc.
   - (2) Apollo 13: lượng tìm lớn nhất, "explosion" +92%.
   - (3) Challenger: tìm kiếm tăng 73–114%.
   - (4) Phi hành gia Đức (Jähn và Merbold): góc Đức độc quyền, "kosmonaut" +109%, tốt cho cộng đồng nhưng lượng tìm nhỏ.
   - (5) Voyager 50 năm: chỉ làm nếu khác hẳn bản của Sternenakte.
   - Soyuz 11 và Mir: dữ liệu yếu, để sau.
6. **Tập bác thuyết âm mưu:** không phải nhu cầu lớn trong dữ liệu (khoảng 1% luồng), và từ khóa rất nhỏ.
   - Thay vì làm cả tập, lồng một đoạn bằng chứng (LRO, đá Mặt Trăng) vào tập Apollo.
   - Làm vậy tránh biến phần bình luận thành bãi cãi nhau.
7. **Tiêu đề:** đúng sự thật, không phóng đại. Clickbait bị chê ở 3 kênh khác nhau, khớp luật cứng số 7.
