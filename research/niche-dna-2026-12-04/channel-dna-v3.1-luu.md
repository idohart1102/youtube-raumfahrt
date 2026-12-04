# DNA kênh Raumzeugen (bản 3.1, Sếp duyệt 2026-12-04)
Bản 3.1 thay bản 2.1 cùng ngày. Mục 6 (giọng văn, cách kể, nhịp kể) được viết lại theo video tham chiếu của đối thủ chính, theo yêu cầu của Sếp, rồi sửa sau QC của Gemini. Đã qua 5 vòng QC: tự soát, người soát độc lập, Gemini 4 (hai lượt) và đối chiếu bằng vidIQ. Nhật ký QC ở `research/niche-dna-2026-12-04/qc-log.md`. Sếp giao việc viết lại ngày 2026-12-04.

Căn cứ: thư mục `research/niche-dna-2026-12-04/`, gồm:
- `tong-hop.md`
- `topic-map.md`
- `duration-benchmark.md`
- `script-dissections.md`
- `audience-demand.md`
- `dna-validation.md`

Cùng với `docs/reference-dna.md` (mục 3 và 3b).

Nhãn độ tin cậy:
- **[D]** dữ liệu từ nhiều kênh.
- **[S]** tín hiệu mỏng: 1-2 điểm dữ liệu hoặc 1 kênh.
- **[Q]** quyết định thiết kế của mình.
- **[T]** giả thuyết đang thử, xét lại ở mục 13.

Các file đi kèm, cùng hiệu lực với DNA. Nếu mâu thuẫn thì file chuyên đề thắng ở phần chuyên đề của nó:
- `AGENTS.md`: luật cứng 1-10.
- `docs/title-thumbnail-rules.md` (v4.2, **Sếp duyệt 2026-12-04**): tiêu đề, thumbnail, ảnh AI trên thumbnail, ghi công.
- `docs/card-rules.md`: thẻ trên hình.
- `docs/footage-sources.md`: kho tư liệu và giấy phép.

## 0. Điều gì quyết định view (đọc trước)
Thứ tự ảnh hưởng theo dữ liệu hiện có:
1. **Đề tài và góc kể.** **[D]**
   - Cùng một kênh, cùng khuôn kịch bản, view vẫn chênh khoảng 120 lần (Kosmos Archiv: 604 đến 71,6k view).
   - Cùng phong cách đóng gói, view chênh hàng trăm lần (Akte Ernstfall: 397 đến 335k, `title-thumbnail-rules.md` mục 0).
   - Đề lõi (Apollo, Challenger) thắng. Đề ngách (nhện, âm thanh lạ sau Mặt Trăng) thua dù kịch bản chấm điểm cao hơn (`dna-validation.md`).
2. **Đóng gói** (tiêu đề và thumbnail). **[S]** Theo `title-thumbnail-rules.md`: có 6 lần đổi tiêu đề hoặc thumbnail mà view sau đó tăng gấp đôi. Đây là tương quan, có thiên lệch sống sót (không biết bao nhiêu lần đổi mà view giảm).
3. **Kịch bản là sàn chất lượng, không phải động cơ tăng trưởng.** **[S]**
   - Chấm mù 10 video theo checklist kịch bản thì tương quan với view gần bằng 0 (Spearman -0,08).
   - Mẫu nhỏ: n=10, 6 video cùng một kênh, một người chấm. Kết luận đúng là "chưa thấy checklist dự đoán được view", chưa phải "kịch bản không quan trọng".
   - Kịch bản tồi làm hỏng video (xin đăng ký sớm, xưng "Sie", sai đơn vị, lặp chương). Kịch bản tốt không tự cứu được một đề yếu.

Hệ quả cho cách làm:
- Thời gian dành cho **chọn đề** (mục 4) và **đóng gói** (mục 10) phải ngang với thời gian viết.
- Kịch bản theo mục 6: một tầng **đạt/trượt bắt buộc**, cộng một tầng **hướng dẫn linh hoạt**.

## 1. Lời hứa của kênh
- **Tiếng Đức**: „Originalaufnahmen. Originalton. Geprüfte Geschichte." (Tư liệu gốc. Tiếng gốc. Lịch sử đã kiểm chứng.)
  - Không dùng "echte Aufnahmen", vì đó là chữ ký của Tiefe & Ferne (`title-thumbnail-rules.md` 2.1).
  - "Originalton" chỉ đúng khi tập có băng gốc. Câu hứa này nói về **tư liệu**. Giọng kể là giọng tổng hợp và nói rõ như vậy (mục 11).
- Mỗi tập kể trọn **một chuyện có thật** của ngành vũ trụ, xoay quanh một quyết định, một lỗi hoặc một chi tiết người xem chưa biết.
- Kênh **không** làm tin tức, không đồn đoán, không làm chuyện người ngoài hành tinh, không bịa lời trích.

## 2. Khán giả
- **[S]** Phần lớn có vẻ là người lớn tuổi ở Đức, Áo, Thụy Sĩ. Bình luận ở video thắng kể kỷ niệm về năm 1969 và 1986, nhớ Sputnik và Voyager 1977. Chưa có số nhân khẩu học.
- **[D]** Họ ghét:
  - Giọng AI và ảnh AI ("KI-Slop", tức rác AI): lời chê mạnh nhất, khoảng 10 chuỗi bình luận ở 4 kênh.
  - Giật tít (4 chuỗi, 3 kênh).
- **[S]** Họ cũng khó chịu với nhạc nền to, vào đề chậm, kể lặp, sai năm và sai đơn vị đo. Mỗi điều mới thấy ở 1-2 kênh.
- **[S]** Họ muốn:
  - Tiếng gốc (O-Ton) có phụ đề (5 chuỗi nhưng cùng 1 kênh).
  - Chiều sâu.
  - Góc Đức có thật, kể cả góc DDR (Đông Đức).
- **[S]** Ở một số video Apollo của kênh AI (Kosmos Archiv), người tin thuyết Mặt Trăng giả chiếm nhiều bình luận nhiều like. Ở nhóm 12 kênh khoa học phổ thông thì hiếm (khoảng 1%). Vẫn chuẩn bị sẵn bình luận ghim có bằng chứng cho tập Apollo.

## 3. Định vị và khác biệt
| Đối thủ | Họ mạnh ở | Họ yếu ở | Raumzeugen khác ở |
|---|---|---|---|
| Sternenakte | Chuyện lạ, tiêu đề hai vế, ăn sóng đề tài | 9-12 phút, giọng AI, thumbnail AI, ngừng đăng từ 21/11 | Dài và sâu hơn, tư liệu thật |
| Kosmos Archiv | Apollo 25-40 phút, góc Đức trong tiêu đề | Ảnh AI sai thời đại, bị chê giật tít | Hình đúng thời đại, tiếng gốc NASA, ghi nguồn |
| Akte Ernstfall | Thảm họa 30 phút, tư liệu NASA/NARA (theo mô tả, hình chưa kiểm), chương rõ, ghi nguồn | Đề rộng (tai nạn mọi loại), giọng AI | Chuyên vũ trụ, tiếng gốc có phụ đề, đồ họa dữ liệu |
| Tiefe & Ferne | Tư liệu thật, khoảng 1,5k sub, 2 video trên 100k | Ít video | Kể dài kiểu điều tra. Không chép khuôn "echte Aufnahmen" |
| Kênh AI giật tít (Beweis, KOSMISCHER ALARM…) | Số lượng | "NASA bestätigt", nội dung bịa | Kiểm dữ kiện, ghi nguồn từng tập |

Giọng của mình cũng là giọng tổng hợp. Vì vậy điểm khác biệt **không** nằm ở giọng, mà ở:
1. **[Q]** Video tư liệu thật chiếm từ 80% thời lượng (luật 1). Không có ảnh AI về người và sự kiện trong thân video (mục 8).
2. **[Q]** Tiếng gốc có phụ đề tiếng Đức ở mọi tập có băng.
3. **[Q]** Kiểm dữ kiện, ghi nguồn trong mô tả, có màn hình ghi nguồn cuối video.
4. **[Q]** Góc Đức, Áo, Thụy Sĩ có thật ở khoảng 1/3 số tập.

## 4. Đề tài
### Trụ cột (tỉ trọng 10 tập đầu, **[Q]**)
| Trụ cột | Tỉ trọng | Ví dụ | Bằng chứng |
|---|---|---|---|
| A. Thảm họa và suýt hỏng của NASA/ESA | khoảng 40% | Apollo 13, Apollo 1, Columbia, Gemini 8, cứu Skylab 1973 | **[S]** Challenger 32 phút của Akte Ernstfall được 51k view, gấp 1,9 lần mức thường của kênh. Trong danh sách video vượt trội 6 tháng qua không thấy phim tài liệu tiếng Đức nào về Apollo 13 hay Columbia (không có nghĩa là không có video nào, chỉ là không có video nào vượt trội) |
| B. Apollo và chuyện phi hành gia | khoảng 30% | Chuyện ít người biết, có tư liệu thật | **[D]** Cụm đề mạnh nhất trong mẫu: trung vị 19,9k view, breakout trung vị 8,5 lần, 14 video. Riêng đề Duke đã bão hòa |
| D. Chuyện lạ có thật và tàu thăm dò | khoảng 30%, thường là dạng 12-15 phút | Thí nghiệm lạ, đồ vật, tàu thăm dò | **[S]** Nhện Skylab 679k (Sternenakte), Venera 422k (Astro-Tim): 2 video ở 2 kênh. Các hit 340k-980k của ngách (cả Leonov, Komarov thuộc trụ cột A) đều dài 9-13 phút, từ kênh đã lớn hoặc ăn đúng sóng. Đó là bằng chứng cho dạng ngắn, không riêng cho trụ cột D |

**Lớp phủ C: góc Đức, Áo, Thụy Sĩ.** Khoảng 1/3 số tập, đặt lên A, B hoặc D. Chỉ tính khi người, nơi hoặc công nghệ DACH nằm trong chính biến cố. Ví dụ:
- Spacelab D1 1985.
- Cháy trạm Mir 1997 (phải kiểm Reinhold Ewald trong `facts.md`).
- Sigmund Jähn.

Bằng chứng mới ở mức **[S]**: cặp Apollo 71,5k/3k khác nhau ở góc Đức, nhưng còn khác ở 2-3 điểm khác và thuộc hai kênh khác nhau.

**Đề Liên Xô:**
- Phim Cục Lưu trữ Mỹ "Soviets in Space" (CC0) dùng được cho thập niên 1960 (`footage-sources.md`).
- Phim Roscosmos và phim Liên Xô chưa rõ giấy phép thì không dùng.
- Chỉ nhận đề nếu kiểm kê kho đạt bộ lọc 2 bên dưới.

### Bộ lọc chọn đề: đạt cả 5 mới làm
1. **Tên neo hoặc móc**: đạt ít nhất 1 trong 3 điều kiện ở `title-thumbnail-rules.md` mục 0 (tên neo lớn, móc DACH gắn biến cố, thiên thể quen thuộc cộng tư liệu hiếm).
2. **Kho tư liệu đủ, có dư**: cảnh video hợp pháp dùng được, chưa trùng, phải **gấp ít nhất 1,25 lần** số phút video cần dùng. **[Q]**
   - Bản 25 phút cần 20 phút video, nên kho phải có ít nhất 25 phút.
   - Bản 30 phút cần 24 phút video, nên kho phải có ít nhất 30 phút.
   - Tiếng gốc chạy trên ảnh tĩnh **không tính** là video.
   - Kho không đủ thì làm bản 12-15 phút.
3. **Cổng nhu cầu**, kiểm bằng vidIQ trước khi viết. **[Q]**
   - Chạy `vidiq_outliers` theo tên đề, ngôn ngữ `de`, và tra từ khóa.
   - Ghi vào `research/<mã tập>/demand.md`.
   - **Có cầu**: trong 12 tháng có ít nhất **2 video** tiếng Đức hoặc tiếng Anh cùng đề, vượt trội từ 3 lần, ở **2 kênh khác nhau**. Không tính kênh giật tít AI (nhãn AI, "NASA bestätigt" và tương tự).
   - **Chưa bão hòa**: trong 6 tháng có **không quá 3 video** tiếng Đức vượt trội cùng **góc kể** (ví dụ "Duke verrät…"). Bão hòa thì đổi góc hoặc bỏ.
   - Tên neo lớn (bộ lọc 1) không thay được cổng này. Có chữ "Apollo" không có nghĩa là đề có cầu (ví dụ video Apollo 10 chỉ 1,4k view).
4. Có **một nhân vật để thương** và **một câu hỏi lớn** trả lời được bằng tài liệu.
5. Không nằm trong danh sách không làm (mục 15).

**Cộng điểm khi xếp lịch:**
- Có băng ghi âm gốc.
- Có mốc kỷ niệm trong 2-6 tuần tới. Các mốc năm 2027 (kiểm ngày trong `facts.md`):
  - 60 năm Apollo 1 (27/01).
  - 60 năm Soyuz 1 (phóng 23/04, rơi 24/04).
  - 70 năm Sputnik (04/10).
  - 70 năm Laika (03/11).
  - 50 năm phóng Voyager (20/08 và 05/09). Voyager là đề Sternenakte đã làm, chỉ nhận khi có góc khác hẳn.
- Từ khóa:
  - **[D]** Tên sứ mệnh tiếng Anh có lượng tìm lớn ("apollo 13", "challenger explosion"; đây là số toàn cầu).
  - Một số cụm tiếng Đức cũng lớn: "mondlandung" khoảng 30k/tháng, "raumfahrt doku" khoảng 6,9k, "mondlandung doku" khoảng 3,4k.
  - Các cụm hẹp như "sojus 11", "raumstation mir" dưới 750 lượt.

## 5. Định dạng
- **Dạng dài [T]**: 16:9, **25-30 phút**. Đây là dạng chính trong giai đoạn thử, theo hướng Sếp đặt.
  - **[D]** 86 video 20-35 phút ở 6 kênh (trong mẫu 13 kênh): trung vị gấp khoảng 1,03-1,13 lần trung vị của kênh, tức không bị phạt cũng không được thưởng rõ.
  - Có kênh lớn được thưởng (SENKRECHTSTARTER, WELT Space, Urknall: khoảng 1,4 lần), có kênh bị phạt (Mars Chroniken: 0,76 lần). Các kênh này đều có người dẫn.
  - **[S]** Chưa có kênh faceless dùng tư liệu thật nào lớn nhờ dạng 25-30 phút.
- **Dạng ngắn [T]**: 12-15 phút, bắt buộc có trong giai đoạn thử để làm nhóm đối chứng. Dùng cho trụ cột D, hoặc khi kho tư liệu chỉ đủ cho dạng ngắn.
- **Số chữ**: tính ở **khoảng 128 chữ/phút, đã gồm khoảng nghỉ** (khoảng đích 120-135, mục 6.4). **[S]** Video tham chiếu đọc 126 chữ/phút. Konrad phải đo thật từ bản pilot.
  - Dạng dài trừ thêm khoảng 1,5 phút cho tiếng gốc (tối đa khoảng 100 giây), màn hình ghi nguồn và màn hình kết.
  - 25 phút: khoảng 3.000 chữ. 27 phút: khoảng 3.250. 30 phút: khoảng 3.650.
  - Dạng ngắn 13 phút: khoảng 1.600. Video tham chiếu có 1.488 chữ trong 11:47.
- **Chương**: dạng dài 7-12 chương, dạng ngắn 4-6 chương. Tên chương ngắn, cụ thể. Mốc chương ghi trong mô tả. Chèn quảng cáo giữa video ở điểm ngắt chương, không cắt ngang cao trào.
- **Nhịp đăng [Q]**: 1 tập mỗi tuần, xen kẽ dạng dài và dạng ngắn khi cần. Đăng 18:00 giờ Đức.
  - Trước khi công khai tập 1 phải có **2 tập dự trữ**.
  - Không đăng dồn rồi bỏ. **[S]** Sternenakte ngừng đăng sau 25 ngày.
- **Cảnh [Q]**: trung bình 3-6 giây. Cảnh có tiếng gốc được dài hơn.

## 6. Kịch bản: giọng văn, cách kể, nhịp kể
**Chuẩn tham chiếu**: video nhiều view nhất của đối thủ chính, Sternenakte "Die NASA schickte eine Spinne ins All…" (NASA gửi một con nhện lên vũ trụ…), 679k view, 11:47. Phân tích và số đo ở `research/niche-dna-2026-12-04/style-reference-spinne.md`.

Cách đọc mục này:
- Mình học **tay nghề**: nhịp câu, cách dựng tò mò, cách đổi hướng. **Không chép câu chữ hay khuôn cú pháp** (luật trong `AGENTS.md`, 6.1 mục 8).
- **[S]** Chuẩn lấy từ 1 video (đối chiếu thêm video Voyager cùng kênh và 10 video chấm mù). Giọng văn **không** phải lý do chính khiến video đó viral; đề tài và sóng mới là lý do chính (mục 0). Đây là sàn tay nghề.
- Các con số dưới đây là **khoảng tham chiếu đo từ video 12 phút**, không phải chỉ tiêu. Số cho dạng dài là **[T]** ngoại suy, chưa đo trên video 25-30 phút nào. Sửa lại sau 3 tập dài.

### 6.0 Bản sắc giọng Raumzeugen: khác Sternenakte ở đâu
Tên kênh là "nhân chứng vũ trụ". Giọng kênh là giọng **người dẫn một cuộc điều tra điềm tĩnh**, đưa người xem tới gần các **nhân chứng**: băng ghi âm gốc, nhật ký sứ mệnh, biên bản, người còn sống.

| | Sternenakte (tham chiếu) | Raumzeugen |
|---|---|---|
| Nhân vật trung tâm | Con vật, đồ vật dễ thương | Con người ra quyết định dưới áp lực |
| Chất liệu chứng cứ | Lời kể lại, ảnh | **Tiếng gốc, tài liệu gốc**, được trích có nguồn |
| Sắc thái | Ấm, tinh nghịch, hài nhẹ | Ấm, chính xác, tiết chế. Hài rất ít |
| Điểm nhấn kết | Hình ảnh thơ | Một câu nói thật, hoặc một hệ quả còn thấy được hôm nay |

### 6.1 Tầng đạt/trượt: trượt một mục là viết lại
1. **Không xin đăng ký, like, bấm chuông trong lời đọc ở 2 phút đầu.** Lời mời đăng ký để ở mô tả và bình luận ghim. **[S]** Video tham chiếu không có CTA trong lời. Bản chép thua 3k xin đăng ký ở 1:21.
2. **Xưng hô**: mặc định kể **ngôi thứ ba**.
   - **[Q]** Gọi thẳng người xem bằng **"ihr"** (các bạn) tối đa 1-3 lần mỗi tập, gồm cả câu nói rõ giọng tổng hợp (mục 11), và chỉ ở chỗ nối câu chuyện với trải nghiệm của người xem.
   - **Không xưng "Sie"**, không đổi xưng hô. **[D]** 10/10 video thắng không xưng "Sie".
   - **[S]** Video tham chiếu kể ngôi thứ ba và chỉ gọi người xem 1 lần ("du").
3. **Không lặp chương**, không kể cùng một chuyện hai lần. **[S]** Đây là lỗi của video thua 9,9k.
4. **Bản địa hóa sạch**: hệ mét, °C, km/h, tên riêng đọc đúng (thử TTS trước), ngày tháng đọc rõ.
5. **Tiêu đề hứa gì thì trả bằng một điều cụ thể trước mốc 75%.** Con số trên tiêu đề phải xuất hiện trong 60 giây đầu (`title-thumbnail-rules.md` 2.1).
6. **Mọi lời trích có nguồn trong `facts.md`.** Không trích từ kênh YouTube khác. Lời trích ngắn, có phân tích bối cảnh (§51 UrhG).
7. **Câu đầu tiên đặt người xem vào giữa một cảnh** có thời điểm, nơi chốn hoặc con số. Không chào, không "Willkommen", không tóm tắt video.
8. **Không chép câu và khuôn cú pháp đặc trưng của đối thủ**, kể cả khi thay vài chữ. Danh sách cấm (lấy từ video tham chiếu, bổ sung khi mổ thêm):
   - "Damit hätte die Geschichte enden können." (Câu chuyện đáng lẽ đã có thể kết thúc ở đây.)
   - "Und damit sind wir wieder bei der Szene vom Anfang." (Và thế là ta quay lại cảnh lúc đầu.)
   - "Und ganz ehrlich…" (Và thật lòng mà nói…)
   - "[X] ist nicht hier, weil … [X] ist hier, weil …" ([X] ở đây không phải vì…, mà vì…)
   - "ein Name, den in Deutschland kaum jemand kennt" (một cái tên ở Đức hầu như không ai biết)
   - "Die eigentliche Frage war also nicht mehr …, sondern …" (câu hỏi thật không còn là…, mà là…)
   - Các khuôn tiêu đề của Sternenakte (`title-thumbnail-rules.md` 2.1 mục 9).

   Kỹ thuật thì được dùng, nhưng phải viết câu của mình (6.3, 6.4).
9. **Đạo đức** (luật 5 và 6): xem mục 7.

### 6.2 Giọng văn
| # | Luật | Khoảng tham chiếu | Video tham chiếu |
|---|---|---|---|
| 1 | **Thì hiện tại kể chuyện** (Präsens) cho diễn biến. Quá khứ cho đánh giá, phân tích, hậu chuyện | Diễn biến chính ở Präsens | "öffnet", "fragt", "hebt ab" (mở, hỏi, cất cánh) |
| 2 | **Câu ngắn.** Giọng đọc TTS nghe tự nhiên hơn với câu ngắn | Trung bình 8-10 chữ. Khoảng 1/4 số câu dài ≤5 chữ. Câu ≥20 chữ hiếm | 8,6 chữ; 28% câu ≤5 chữ; 1 câu ≥20 chữ |
| 3 | **Câu thông tin, rồi câu cụt chốt lại.** Câu cụt mang cảm xúc hoặc cú lật | Dùng đều, không thành tật | "Sie tut es nicht." (Nó không làm.) |
| 4 | **Bộ ba**: liệt kê ba vế để tạo nhịp | Thỉnh thoảng | "Kein Muster, keine Speichen, keine Spirale." (Không hoa văn, không nan, không xoắn ốc.) |
| 5 | **Điệp khúc**: một vế ngắn lặp ở 2 chỗ, gắn với nhân vật | Tối đa 1 điệp khúc mỗi đơn vị câu chuyện (6.3) | "…Judith schon." (…Judith thì có.) |
| 6 | **Nhân vật có tên, có vai.** Gọi tên thay đại từ khi có thể. Nhân cách hóa máy móc có liều lượng. Người đã mất thì gọi bằng tên thật, không đặt biệt danh, không tô vẽ | Tên nhân vật chính xuất hiện đều suốt tập | Arabela 17 lần; "der Star" (ngôi sao), "die Ersatzspielerin" (cầu thủ dự bị) |
| 7 | **So sánh đời thường** để tạo hình ảnh | Khoảng 6 lần mỗi 12 phút | "fast wie ein Tagebuch" (gần như một cuốn nhật ký) |
| 8 | **Con số ít mà đắt.** Mỗi con số kèm nghĩa của nó. Không chồng quá 2 con số trong một câu (ngày + khoảng cách ở cảnh mở là được). Không đọc dồn số liệu | | 3.400 đề xuất → 25; 180 → 103 mg |
| 9 | **Hài khô, rất ít**, theo bản sắc 6.0. Đề thảm họa (K1): tối đa 1-2 chỗ và **chỉ trước biến cố**. Không bao giờ hài ở đoạn có nạn nhân | Tham chiếu có 4-5 chỗ trong 12 phút. Raumzeugen ít hơn | "Astronauten-Steak für eine Spinne" (bít-tết phi hành gia cho nhện) |
| 10 | **Giọng nói, không phải giọng văn viết.** Câu được mở bằng "Und", "Doch", "Dann", "Also" (và, nhưng, rồi, vậy). Lời bình của người kể hiếm, 2-3 lần mỗi tập | | 2 lời bình trong cả video |

**Câu sáo bị cấm** (giọng kênh giật tít):
- "Doch dann geschah etwas Unglaubliches" (rồi chuyện khó tin xảy ra).
- "Was dann passierte, ist unfassbar" (điều xảy ra sau đó không thể tin nổi).
- "Die Antwort wird euch schockieren" (câu trả lời sẽ khiến các bạn sốc).
- "Bleibt bis zum Ende dran" (hãy xem đến cuối).

### 6.3 Cách kể: thang câu hỏi
**Đơn vị câu chuyện.** Video tham chiếu dài khoảng 12 phút, kể trọn **một thang câu hỏi 4 bậc**:
1. Nhện có chăng được mạng không?
2. Nó học và sống thế nào?
3. Trọng lực đã làm gì với mọi mạng nhện?
4. Không có trọng lực thì dùng gì thay?

Mỗi bậc được trả lời xong thì bậc sau mở ra, câu hỏi sau lớn hơn câu hỏi trước.

**Mỗi tập là một thang câu hỏi**, viết trước khi viết lời, ghi vào đầu kịch bản:
- Dạng ngắn 12-15 phút: 1 đơn vị, 3-4 bậc.
- **Dạng dài 25-30 phút [T]: 2-3 đơn vị, tổng khoảng 6-9 bậc.** Mỗi đơn vị có một câu trả lời rõ. Chỗ nối giữa các đơn vị thường là một "kết thúc giả" (tổng 2-4 lần, 6.4).
  - Đề chỉ có một sự kiện (ví dụ Apollo 1): đơn vị 1 là "chuyện gì đã xảy ra"; đơn vị 2 là "vì sao" (những cảnh báo, những quyết định); đơn vị 3 là "điều gì đã thay đổi" (hệ quả còn thấy hôm nay).
  - **Không kéo dài bằng cách kể chậm.** Không đủ bậc câu hỏi thì làm dạng ngắn.

**Các mốc chung cho mọi kiểu cấu trúc (K1-K4, mục 6.5)**:
| Mốc | Dạng ngắn | Dạng dài | Việc phải làm | Video tham chiếu |
|---|---|---|---|---|
| **Mở giữa cảnh** | 0-7% | 0-4% | Präsens, thời điểm, nơi chốn, người hoặc vật trung tâm trong 15 giây đầu. Một chi tiết ngược kỳ vọng. Kết bằng một **nhận định** gợi tò mò hoặc một lời hứa, không đặt câu đố | Kết bằng một nhận định mỉa: thí nghiệm trông như một ý tồi |
| **Đảo khung và câu hỏi lớn** | 7-15% | 4-8% | Chuyển từ cảnh sang người và lý do đứng sau, rồi đặt câu hỏi lớn | Cô học sinh 17 tuổi và câu hỏi của cô (khoảng 13%) |
| **Câu nói rõ giọng tổng hợp** | ngay sau mốc trên | ngay sau mốc trên | 1 câu, viết theo giọng kênh, ở chỗ chuyển cảnh tự nhiên (mục 11). Không chen vào cảnh mở | — |
| **Bối cảnh, cơ chế, góc DACH** | 15-35% | 8-30% | Cơ chế mô tả như xem tận mắt, kết bằng điều sắp bị thử thách. Góc DACH dẫn bằng một câu, có giai thoại người thật, rồi **nối lại vào mạch chính**, không thành khối riêng | Peter Witt ở Tübingen về sau chính là người phân tích mạng nhện |
| **Khép vòng mở đầu** | khoảng 40% | cuối đơn vị 1 | Quay lại đúng cảnh mở. Thời gian kể gặp thời gian thật | Ở 41% |
| **Trả lời một bậc, rồi kết thúc giả** | khoảng 50% | cuối mỗi đơn vị | Hồi hộp bằng chờ đợi hoặc im lặng, rồi trả lời rõ, có chứng cứ (ưu tiên tiếng gốc). Sau đó mở bậc mới bằng câu của mình | Đêm tối, không ai nhìn, đèn bật thì mạng đã thành (ở 50%) |
| **Mất mát** (nếu có) | 20-40 giây | 30-60 giây | Ngắn, dữ kiện có nguồn, không nhạc bi. Kết bằng một hình ảnh dịu (luật 5, mục 7) | 30 giây, số cân nặng, bảo tàng Smithsonian |
| **Lật lớn** | 70-85% | 65-85% | Mở từ chuyện riêng ra điều người xem từng thấy hoặc từng tin. Đây là chỗ hợp để dùng "ihr" | Trọng lực "viết" vào mọi mạng nhện |
| **Bậc cuối** | 85-97% | 85-96% | Phát hiện sau đó, người còn sống hôm nay, hoặc hệ quả hiện tại | ISS 2011, ánh đèn thay chỗ trọng lực |
| **Kết** | 97-100% | 96-100% | Dưới 30 giây. Chậm lại. Quay về câu hỏi hoặc hình ảnh ban đầu. Không CTA trong lời | Câu cuối gói lại bằng hình ảnh trung tâm |

Ghi chú:
- **Hook dài bao lâu**: mặc định mở giữa cảnh trong khoảng 30-60 giây rồi đảo khung, như video tham chiếu (47 giây). Đề lớn, nhiều tầng như Apollo được kéo tới khoảng 140 giây. **[S]** Video thắng của Kosmos Archiv có hook 95-135 giây.
- **Câu hỏi mời bình luận**: không bắt buộc trong lời, đặt ở bình luận ghim. Chỉ đưa vào lời khi đề gắn với ký ức tập thể của khán giả (1969, 1986), đặt ở câu áp chót, trước câu gói cuối.

### 6.4 Nhịp giữ chân
| Thiết bị | Khoảng tham chiếu | Video tham chiếu |
|---|---|---|
| **Cú rẽ nhỏ** (Doch / Aber / allerdings, tức nhưng / tuy nhiên; đổi hướng; hé lộ) | **Khoảng 30-60 giây một cú.** Đây là động cơ chính | Khoảng 20 cú trong 11:47 (35-40 giây một cú) |
| **Câu hỏi thật** (có dấu "?") | Ít mà đắt, mỗi câu là một bậc của thang câu hỏi. Dạng ngắn 3-5 câu, dạng dài **[T]** 6-10 câu | 4-5 câu |
| **Vòng mở bằng câu khẳng định** (ví dụ báo rằng có một chi tiết sắp lộ ra) | Ưu tiên hơn câu hỏi | Phần lớn các vòng mở |
| **Kết thúc giả** | Dạng ngắn 1-3 lần. Dạng dài **[T]** 2-4 lần (khoảng 1 lần mỗi đơn vị). Đề thảm họa tối đa 2 lần | 1 lần nói thẳng (6:09) và 2 chỗ ngắt tương tự |
| **Đổi sắc thái cảm xúc** | Khoảng 1-2 phút một lần | Tò mò → thương → cười → hồi hộp → thán phục → lo → mất mát → kinh ngạc → may mắn → lắng |
| **Tốc độ đọc** (tính cả khoảng nghỉ) | 120-135 chữ/phút (mục 5). Chậm lại ở cảnh mất mát và lúc kết | Trung bình 126; phút cuối 79 |
| **Khoảng lặng** **[Q]** | 1-1,5 giây sau cú lật và trước câu kết | — |

**Kiểm tự động trước khi chạy TTS [Q]**: dùng script đo kịch bản tiếng Đức, ghi kết quả vào nhật ký tập. Các số này để soát, không phải để chấm điểm:
- Độ dài câu trung bình, % câu ≤5 chữ, số câu ≥20 chữ.
- Số dấu "?" trên mỗi phút.
- Số câu **có chứa** "doch", "aber", "allerdings", "jedoch", "sondern" ở bất kỳ vị trí nào trên mỗi phút. Đây chỉ là ước lượng cho cú rẽ; người viết tự đánh dấu thêm `[RẼ]` cho cú rẽ không có từ khóa.
- Có "Sie" xưng hô không. Có câu sáo bị cấm (6.2) hay khuôn cấm (6.1 mục 8) không.

### 6.5 Bốn kiểu cấu trúc: xoay vòng (luật 8)
Thang câu hỏi và các mốc chung (6.3) dùng cho mọi tập. Bốn kiểu dưới đây là **xương sống câu chuyện**. Hai tập liền nhau không dùng cùng kiểu, và mỗi tập ghi kiểu đã dùng trong nhật ký.

| Kiểu | Hợp với | Xương sống | Lưu ý |
|---|---|---|---|
| **K1 Đếm ngược** | Thảm họa (Apollo 1, Challenger, Columbia) | Mở ở phút trước biến cố → lùi về những cảnh báo bị bỏ qua → từng quyết định → biến cố (kể ngắn, tôn trọng) → điều tra → điều đã thay đổi | Hài tối đa 1-2 chỗ, chỉ trước biến cố. Kết thúc giả tối đa 2 |
| **K2 Giải cứu** | Suýt hỏng (Apollo 13, Gemini 8, cứu Skylab) | Sự cố → 3-4 vấn đề nối tiếp, mỗi vấn đề một giải pháp → lời giải cuối → người trong cuộc hôm nay | Mỗi vấn đề là một bậc câu hỏi |
| **K3 Câu hỏi lớn** | Chuyện vì sao, thí nghiệm lạ (giống video tham chiếu) | Câu hỏi → các bậc câu hỏi lớn dần → câu trả lời thật → điều nó nói về thế giới của người xem | Dễ giống Sternenakte nhất, nên soát kỹ 6.1 mục 8 |
| **K4 Chân dung** | Con người, góc DACH (Jähn, Ewald) | Một khoảnh khắc của nhân vật → đời trước sứ mệnh → sứ mệnh → biến cố → người đó sau này | Thang câu hỏi xoay quanh lựa chọn của nhân vật |

### 6.6 Đoạn mẫu giọng Raumzeugen
Đoạn mở khoảng 50 giây, kiểu K2, đề Apollo 13. Dữ kiện đã được Gemini đối chiếu sơ bộ: nổ ở 55:54:53 giờ bay, cách Trái Đất khoảng 321.000 km, nổ khoảng 93 giây sau khi bật quạt khuấy, hạ cánh ở 142:54 giờ bay. Viết để minh họa giọng; **phải kiểm từng dữ kiện trong `facts.md` trước khi dùng thật**.

> Montagabend in Houston, der 13. April 1970. Apollo 13 ist seit fast 56 Stunden unterwegs. Die Erde liegt mehr als 300.000 Kilometer hinter ihr. Die Crew hat gerade eine Fernsehübertragung beendet. Kaum ein Sender hat sie gezeigt. Der Flug zum Mond ist Routine geworden. Dann kommt aus Houston eine kleine Bitte. Jack Swigert soll die Tanks umrühren. Er legt die Schalter um. Eineinhalb Minuten lang passiert nichts. Dann ein Knall. Das Raumschiff ruckt. Auf den Anzeigen fällt ein Wert nach dem anderen. Swigert funkt nach unten.
> `[O-TON: Apollo 13 Air-to-Ground, Swigert | DE: „Okay, Houston, wir hatten hier ein Problem."]`
> Drei Männer. Ein Raumschiff, das seinen Sauerstoff verliert. Und fast vier Tage bis nach Hause.

Dịch ý: Tối thứ Hai theo giờ Houston, 13/4/1970. Apollo 13 đã bay gần 56 giờ, Trái Đất đã ở xa phía sau hơn 300.000 km. Tổ bay vừa xong một buổi truyền hình mà hầu như không đài nào phát, vì bay lên Mặt Trăng đã thành chuyện thường. Rồi Houston nhờ một việc nhỏ: Jack Swigert khuấy các bình chứa. Anh gạt công tắc. Một phút rưỡi không có gì xảy ra. Rồi một tiếng nổ. Con tàu giật mạnh. Trên màn hình, chỉ số này đến chỉ số khác tụt xuống. Swigert gọi về mặt đất. *(tiếng gốc: "Okay, Houston, chúng tôi vừa gặp sự cố ở đây.")* Ba người. Một con tàu đang mất oxy. Và gần bốn ngày nữa mới về tới nhà.

Kỹ thuật trong đoạn mẫu:
- Präsens (thì hiện tại kể chuyện), câu ngắn, bộ ba câu cụt. Mỗi câu tối đa 2 con số. Ghi rõ giờ Houston, vì theo giờ Đức lúc đó đã là thứ Ba 14/4.
- Con số có nghĩa.
- Nhân chứng là tiếng gốc, có nói rõ ai đang nói (6.7). Đúng câu gốc "we've had a problem", không dùng câu sai của phim.
- Kết hook bằng một nhận định, không phải câu hỏi.
- Không câu nào lấy từ đối thủ.

### 6.7 Viết quanh tiếng gốc
- Đánh dấu trong kịch bản: `[O-TON: nguồn, mốc giờ | phụ đề DE: "…"]`.
- Trước đoạn tiếng gốc, lời kể nói ai đang nói và trong hoàn cảnh nào. Sau đoạn tiếng gốc, lời kể nói ý nghĩa của câu đó, không dịch lại từng câu.
- Tiếng gốc là "nhân chứng" của kênh (6.0), dùng ở chỗ trả lời một bậc câu hỏi hoặc ở cú lật.
- Phụ đề tiếng Đức dịch sát nghĩa (`title-thumbnail-rules.md` 2.2, K9).
- Tập không có băng gốc thì dùng âm thanh thật của sự kiện, và lời trích in trên hình theo `card-rules.md`.

### 6.8 Bản giao cho dựng
- Mỗi kịch bản có bản lược tiếng Việt để Sếp duyệt ý (`AGENTS.md`).
- Đầu kịch bản ghi: kiểu cấu trúc (K1-K4), thang câu hỏi, các cặp cài trước và trả sau.
- File kịch bản chia theo chương, mỗi câu một dòng. Có các dòng `[O-TON …]`, `[PAUSE 1.5s]`, `[KAPITEL: Tên]`, `[RẼ]`.
- Viết tắt có cách đọc trong từ điển phát âm: ESA đọc "E-S-A", NSDAP đọc từng chữ.
- Cắt lượt TTS theo chương.

## 7. Đạo đức
- **Người chết (luật 5)**:
  - Dùng "Unglück", "Tragödie" (tai nạn, bi kịch). Không tả thi thể. Không dùng cảnh nổ cận làm điểm nhấn.
  - **Không phát âm thanh ghi lại lúc tổ bay chết.** Ví dụ những giây cuối của Apollo 1, hay âm thanh trong khoang Challenger nếu có. **[Q]**
  - Được nói rằng băng đó tồn tại, và được trích **một câu ngắn bằng phụ đề** nếu thật cần cho câu chuyện, kèm nguồn. Không lấy băng đó làm móc tiêu đề hoặc thumbnail (K9).
- **Quốc xã (luật 6)**:
  - Phê phán rõ trong lời: lao động cưỡng bức ở Mittelbau-Dora, đảng viên NSDAP và SS.
  - Không gọi von Braun là "Genie" (thiên tài).
  - Tiêu đề theo `title-thumbnail-rules.md` 2.1 mục 8.
- **Bình luận**: xóa bình luận tô hồng Quốc xã hoặc phủ nhận tội ác. Với người tin thuyết Mặt Trăng giả, trả lời bình tĩnh bằng bằng chứng, có link, không chế giễu.

## 8. Hình
- **Luật 1**: video tư liệu chuyển động từ 80% thời lượng. Một nguồn cắt thành nhiều cảnh, mỗi đoạn dùng một lần.
- **Luật 3**: đúng thời đại. Cảnh minh họa ghi "Symbolbild".
- **Ảnh AI trong thân video [Q]**:
  - Chỉ dùng khi không có tư liệu (luật trong `AGENTS.md`), cho thứ không thể có ảnh như sơ đồ ý tưởng hay cảnh bên trong máy móc.
  - **Không tạo người thật nhận diện được** và không dựng như thật một khoảnh khắc lịch sử. **[S]** Đây là chỗ đối thủ bị chê nặng: phi hành gia mất mũ trên Mặt Trăng, von Braun sai mặt.
  - Ghi "KI-Illustration".
- Ảnh AI trên **thumbnail** theo `title-thumbnail-rules.md` 3.2, gồm cả việc bật nhãn khi dựng như thật một sự kiện.
- **Không dùng AI để làm nét, tô màu hay "phục chế" tư liệu gốc.** **[Q]** Lý do: giữ đúng lời hứa "Originalaufnahmen" và tránh rơi vào diện nội dung bị chỉnh sửa.
- Đồ họa dữ liệu (quỹ đạo, dòng thời gian, so sánh) chỉ ở chỗ lời khó hình dung.
- **Thẻ** theo `card-rules.md`. Ánh xạ 5 hồi của card-rules (mở đầu, chuẩn bị, cao trào, cú lật, kết) sang các mốc ở 6.3: mở giữa cảnh và đảo khung → bối cảnh, cơ chế, góc DACH → các lần trả lời bậc và mất mát → lật lớn → bậc cuối và kết.
  - Ngân sách thẻ cho 25-30 phút chưa có, đang chờ Sếp (mục 16).
  - **Không đặt thẻ khi đang chạy phụ đề tiếng gốc.**
- **Phụ đề tiếng gốc**: chữ trắng, nền đen mờ, giữa phía dưới. Lần đầu xuất hiện ghi tên người nói và năm.
- Màu và chữ:
  - Nền `#05080f`. Xanh băng `#8fd3ff` cho thông tin, đỏ `#ff5a4f` cho nguy hiểm hoặc sai, trắng `#e9eef5`.
  - Font trong video (thumbnail dùng Barlow Condensed theo `title-thumbnail-rules.md`): Avenir Next cho chữ chính, Menlo cho nhãn, Georgia nghiêng cho lời trích.
  - Phải kiểm giấy phép thương mại khi render vào video trước tập 1. Nếu không rõ thì đổi sang font OFL tương đương (mục 16).
  - Lời trích nghiêng, ngoặc kép „…".
- Không dùng màu cam hoặc vàng hổ phách, thẻ "?" của Sternenakte, hay khuôn của Tiefe & Ferne.
- Tư liệu cũ giữ màu gốc, phủ một lớp hạt nhẹ.
- **Cuối video**: màn hình ghi nguồn (`card-rules.md` mục 5), rồi màn hình kết 15-20 giây dẫn tới 1 tập cùng trụ cột. Khi chưa có tập cùng trụ cột (tập 1, tập mở đầu trụ cột) thì dẫn tới tập mới nhất kèm nút đăng ký.

## 9. Âm thanh
- Giọng Konrad (`vYm4B0DErmDBF04R0grX`, `eleven_v3`, stability khoảng 0,55), theo quyết định 2026-12-03.
  - **Rủi ro [D]**: lời chê mạnh nhất của ngách là chê AI, có cả giọng AI. Phương án đang chờ Sếp (mục 16).
- **Tiếng gốc**: tập có băng NASA dùng **3-5 đoạn, mỗi đoạn 5-20 giây**, có phụ đề. Áp luật đạo đức ở mục 7.
- **Nhạc nền [Q]**:
  - Nằm dưới giọng 18-20 dB, có ducking (hạ nhạc khi có giọng). Không dùng violin bi lụy kéo dài.
  - **[S]** Nhạc to bị chê ở 1 video. Lời chê nhạc violin có ở 1 bình luận.
- Chèn khoảng lặng 1-1,5 giây sau cú lật và trước câu kết.
- Hiệu ứng âm thanh có chủ đích, ưu tiên âm thật của NASA.
- Âm lượng thành phẩm -14 LUFS.

## 10. Đóng gói và trang tập
- **Tiêu đề và thumbnail** theo `title-thumbnail-rules.md` v4.2 (Sếp duyệt 2026-12-04, xem `decisions.md`). Làm theo skill `dong-goi` (Sếp chốt ngày 2026-12-04):
  - **Trước khi viết kịch bản**: chốt góc kể, tiêu đề (chọn từ 2-3 phương án) và ý thumbnail. Xuất "phiếu lời hứa" để kịch bản trả đúng lời hứa của tiêu đề.
  - **Sau khi dựng**: dựng thumbnail thật từ đúng tư liệu đã dùng trong video. Đối chiếu tiêu đề với video thật.
  - **Sau khi đăng**: sửa theo mục 2.4 của file nguyên tắc.
- **Mô tả**:
  - 2 dòng đầu tóm câu chuyện, không lặp tiêu đề.
  - Mốc chương.
  - "Quellen" (nguồn) gồm báo cáo, sách, kho lưu trữ.
  - "Bild- und Tonmaterial" (tư liệu hình và tiếng) kèm giấy phép. Ghi công CC đủ 4 ý kèm "bearbeitet" (đã chỉnh sửa) theo `title-thumbnail-rules.md` 3.2.
  - Lời trích nguyên văn kèm người nói và nguồn (§63 UrhG).
  - Dòng nói rõ giọng tổng hợp (mục 11).
  - Lời mời đăng ký đặt ở cuối.
- **Phụ đề CC**: tải lên file `.srt` tiếng Đức xuất từ mốc thời gian từng từ, không để YouTube tự tạo.
- **Danh sách phát**: một danh sách cho mỗi trụ cột, một danh sách cho góc DACH.
- **Bình luận ghim**: nguồn chính kèm link. Ở tập Apollo thêm bằng chứng đổ bộ là thật (ảnh LRO chụp các bãi hạ cánh).
- **Danh mục video**: Bildung (giáo dục). **[Q]**

## 11. Kiểm dữ kiện và minh bạch
- Mỗi con số, ngày tháng, lời trích có nguồn trong `research/<mã tập>/facts.md`. Không có nguồn thì không đưa vào lời.
- **Nói rõ việc dùng giọng tổng hợp [Q]**:
  - **Nói bằng lời một câu ngắn** ngay sau mốc "đảo khung và câu hỏi lớn" (6.3), trước chương đầu. Không chen vào cảnh mở. Ví dụ: „Die Stimme, die euch durch diesen Film führt, ist synthetisch. Die Aufnahmen und Tondokumente sind original." (Giọng dẫn các bạn đi qua phim này là giọng tổng hợp. Hình và băng ghi âm là bản gốc.) Câu này viết lại cho mỗi tập, không lặp nguyên văn.
  - Thêm một dòng chữ trên hình cùng lúc ("Erzählstimme: synthetisch", tức giọng kể: tổng hợp), và một dòng trong mô tả.
  - **[S]** Bằng chứng (2 chuỗi bình luận, 45 like): khán giả chấp nhận AI "miễn nói trước", và "nur unten ne Einblendung fände ich nicht ausreichend" (chỉ chèn chữ nhỏ bên dưới là chưa đủ).
- **Nhãn "altered or synthetic content" của YouTube [Q]**:
  - Bật khi có ảnh AI dựng như thật một người hoặc sự kiện có thật (thường chỉ ở thumbnail, theo `title-thumbnail-rules.md`).
  - Giọng kể tổng hợp không giả giọng người thật thì không bắt buộc bật. Đã nói rõ bằng hai cách ở trên.
  - Phải kiểm lại chính sách YouTube hiện hành trước tập 1 (mục 16).
- **Gemini 4 duyệt** bản 480p trước khi đăng. Dạng dài thì **cắt thành 3 đoạn khoảng 9-10 phút** để duyệt, vì Gemini hay lỗi với phim dài (`footage-sources.md`).
  - Mỗi đoạn gửi kèm **toàn bộ kịch bản**, để Gemini đối chiếu xuyên đoạn.
  - Gemini soi: ảnh sai thời đại, khớp hình với lời, lỗi đọc, đơn vị và tên riêng, luật mục 7.
  - Lặp chương và lời hứa của tiêu đề được kiểm thêm trên **toàn bộ kịch bản** bởi người viết, trước khi dựng.

## 12. Vận hành kênh
- **Impressum** (thông tin pháp nhân bắt buộc ở Đức cho kênh thương mại): đặt link trong phần giới thiệu kênh **trước khi công khai tập 1** (§5 DDG). Cần Sếp cung cấp thông tin pháp nhân (mục 16).
- **Trước khi công khai**: tải lên ở chế độ riêng tư, chờ YouTube kiểm bản quyền (Content ID) xong mới đặt lịch.
  - Nếu tư liệu phạm vi công cộng bị khiếu nại nhầm: phản đối, kèm link nguồn gốc NASA hoặc NARA đã lưu trong bảng nguồn của tập.
- **Nhật ký tập** `research/<mã tập>/log.md`:
  - Kiểu cấu trúc đã dùng.
  - Trụ cột.
  - Phương án tiêu đề và thumbnail.
  - Số đo ở ngày 7 và ngày 28.
- **Lịch sản xuất [Q]**: góc kể, tiêu đề, ý thumbnail (`dong-goi` giai đoạn 1) → kịch bản và `facts.md` → kiểm kê kho tư liệu → TTS → `edl.json` → dựng → thumbnail thật (`dong-goi` giai đoạn 2) → Gemini duyệt → đăng riêng tư kiểm bản quyền → công khai.
  - Định mức giờ công cho tập 25-30 phút đo ở 2 tập đầu.

## 13. Đo lường và cổng xét lại
- Ghi CTR, % thời lượng xem trung bình, AVD, view/ngày, sub/1.000 view, tỉ lệ bình luận ở ngày 7 và ngày 28.
- **Cổng xét định dạng [T]**:
  - Sau **3 tập dài và 2 tập ngắn**, so hai dạng trên cùng các số đo, thêm **tổng giờ xem ở ngày 28**.
  - Để không lẫn hiệu ứng đề tài với độ dài: ít nhất **1 tập ngắn thuộc trụ cột A hoặc B**, không để toàn bộ tập ngắn rơi vào trụ cột D.
  - Với n=5, kết quả chỉ là tín hiệu hướng. Ghi rõ trong nhật ký.
  - **Ngưỡng tạm [Q]**, Sếp có thể chỉnh: giữ dạng dài làm dạng chính nếu ở ngày 28 dạng dài có **% thời lượng xem từ 30%** và **view/ngày không thấp hơn 70% của dạng ngắn**.
  - Không đạt thì chuyển dạng chính về 12-15 phút. Đề đặc biệt có kho tư liệu dày vẫn làm dạng dài.
- **Mốc tham chiếu [S]** để so, không phải mục tiêu:
  - Video lịch sử 20-40 phút ở kênh 4-64k sub đạt trần khoảng 50-72k view trong mẫu.
  - Like/view ở kênh giọng AI khoảng 0,4-0,9%, có video tới 2,8%. Kênh có người dẫn 2-4,5%.

## 14. Rủi ro chính sách YouTube và cách giảm
| Rủi ro | Cách giảm |
|---|---|
| Nội dung rập khuôn, không chân thực (luật 8) | Xoay vòng 4 kiểu cấu trúc (6.5), thang câu hỏi riêng cho từng đề (6.3). Mỗi tập có nghiên cứu riêng (`facts.md`) và một "điều mới" ghi trong nhật ký: điều mà các video khác cùng đề chưa nói |
| Nội dung tái sử dụng (tư liệu phạm vi công cộng) | Lời kể phân tích liên tục, đồ họa và phụ đề do mình làm. Không để tư liệu chạy dài quá 20 giây mà không có lời hoặc phụ đề, trừ khoảnh khắc lặng có chủ đích |
| Quảng cáo bị hạn chế (đề thảm họa, Quốc xã) | 60 giây đầu không mô tả cái chết chi tiết. Không đặt từ "KZ", "SS" trên tiêu đề. Thumbnail không có cảnh nổ hoặc thi thể (`title-thumbnail-rules.md`) |
| Bản quyền bên thứ ba | Universal Newsreel và CC BY-SA ghi rõ trong bảng nguồn. Phỏng vấn có bản quyền chỉ trích ngắn theo §51 UrhG |

## 15. Không làm
- Đề Sternenakte đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện Skylab, SpaceX), trừ khi có móc mới và góc khác hẳn.
- Đề Duke "verrät endlich…" và mọi khuôn câu, khuôn thumbnail của đối thủ (`title-thumbnail-rules.md` 2.1 mục 9).
- Đề bão hòa giật tít: "NASA bestätigt Signal", James Webb "erschreckend", Beteigeuze "Erde in Gefahr" (luật 7).
- Thuyết âm mưu, người ngoài hành tinh, UFO làm đề chính. Gỡ huyền thoại chỉ làm bên trong một tập có đề thật.
- Ảnh AI về người thật, khoảnh khắc lịch sử trong thân video. AI phục chế tư liệu gốc. Tư liệu chưa rõ bản quyền. Reupload.
- Bản tin ngắn dưới 5 phút. Shorts chưa làm cho tới khi có quyết định riêng.

## 16. Chưa chốt (chờ Sếp)
1. ~~Duyệt bản 3.1~~: Sếp đã duyệt ngày 2026-12-04. Cổng xét định dạng ở mục 13 vẫn áp dụng.
2. **Giọng đọc**:
   - (a) Giữ Konrad, tăng tiếng gốc và nói rõ là giọng tổng hợp bằng lời, trên hình và trong mô tả (đang áp dụng).
   - (b) Thuê người đọc tiếng Đức cho dạng dài.
3. Thông tin pháp nhân cho Impressum.
4. Nguồn nhạc nền. Giấy phép font. Bộ mẫu Remotion cho chương, phụ đề tiếng gốc, nhãn nguồn, màn hình kết.
5. Kiểm lại chính sách nhãn nội dung tổng hợp của YouTube ngay trước tập 1.
6. Đề tập 1. Nếu chọn Apollo 1 thì phải đăng khoảng giữa tháng 1/2027, tức còn khoảng 6 tuần, mà cần 2 tập dự trữ.
7. Các file đi kèm đã sửa ngày 2026-12-04 theo bản 3.1: `AGENTS.md` (nhiệm vụ, bộ máy, luật 5, 11, 12) và `channel-page.md` (bỏ "rund zehn Minuten"). Còn lại: `docs/card-rules.md` cần thêm ngân sách thẻ cho dạng dài. Đổi file này phải hỏi Sếp.
