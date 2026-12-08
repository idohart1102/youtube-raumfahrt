# Luật thumbnail và tiêu đề cho Raumzeugen: kiểm bằng dữ liệu (2026-12-08)

Báo cáo nghiên cứu, không phải luật. Không sửa `docs/` hay skill. Điểm nào đụng luật Sếp đã chốt chỉ nêu để trình (mục 6). Bản này đã sửa sau 3 vòng QC Gemini 4 Neon High: 5,5 → 7,0 → 8,0 trên 10 (mục 9).

## Bảng tóm tắt

**Ký hiệu nhóm**:
- **W3**: 17 video thắng (≥ 100.000 view) đăng trong 3 năm gần đây.
- **L**: 42 video đối chứng (< 10.000 view).
- **Wn**: 30 video thắng ở kênh < 100.000 người đăng ký, mọi tuổi.

**Ký hiệu thống kê**:
- p: kiểm định Fisher.
- q: p đã hiệu chỉnh BH trong từng bảng (23 phép so).
- "Mã mù": mã hóa lại cảm xúc sau khi trộn ngẫu nhiên và che nhóm (mục 1.2).

Bảng đầy đủ ở `thong-ke.md`.

| # | Luật đề xuất | Bằng chứng | Thay luật nào | Độ tin |
|---|---|---|---|---|
| R1 | Chữ thumbnail khuyên 2-4 từ; trần 6 giữ nguyên | Trung vị (ảnh có chữ): W3 3, L 3,5. ≤ 4 từ: W3 76%, L 71% (p 0,76). Bám mặt bằng chung, không phân biệt thắng thua | Làm rõ §3.1 điểm 3; không hạ trần 6 (Sếp chốt v5.2) | Thấp (thắng/thua) |
| R2a | **Tránh tông sốc hoặc nguy hiểm** trên thumbnail (xác, lửa thiêu, đầu lâu, "TOT" – chết, nổ cận cảnh) | Mã mù: W3 18%, L 55% (p 0,011, q 0,16). W3 kênh nhỏ 0/9, 6 kênh (q 0,06). Đề không chết chóc 0/12 so với 10/23 (p 0,007). Cấp kênh 3/14 so với 20/37 (p 0,06). Hai lần mã khớp, kappa 0,86 | Bác đề xuất cũ "chữ nói cái giá hoặc nguy hiểm" (vế tông); bổ sung §2.3 | **Thấp-trung bình** (tín hiệu bền nhất) |
| R2b | **Ưu tiên gợi sự kỳ thú hoặc tò mò** về một điều lạ có thật | Mã mù: W3 53%, L 21% (p 0,03, q 0,16). Đề không chết chóc và đúng thể loại 5/6 so với 4/23 (p 0,005). Cấp kênh p 0,08. Lần mã đầu (không mù) phóng đại: 65% so với 10%; kappa giữa hai lần 0,62 | Bổ sung §2.3 và plan layer §3.6 | Thấp-trung bình |
| R3 | Một chủ thể chính; tránh ghép nhiều ô hoặc chia đôi | W3 12%, L 26% (p 0,31) | Bổ sung §3.6 (quy ước thiết kế) | Thấp |
| R4 | Mặt người chỉ khi người đó là chuyện, ảnh thật, nét mặt khớp lời hứa | W3 18%, L 40% (p 0,13). Lỗi E003 | Giữ cấm mặt AI; bổ sung §3.3 | Thấp |
| R5 | Không mặc định đặt số lên thumbnail; chỉ khi con số chính là điều lạ | Ảnh có chữ: W3 38%, L 55% (p 0,37). Bảng B và C bằng nhau | Bổ sung §3.1 | Thấp |
| R6 | Tiêu đề 45-70 ký tự (giữ §2.1); không ép ≤ 55 | 45-70: W3 53%, L 52%. ≤ 55: W3 41%, L 52% (p 0,57) | Giữ §2.1; bác đề xuất cũ | Thấp |
| R7 | Tên riêng trong 40 ký tự đầu (giữ §2.1, lý do tìm kiếm) | W3 76%, L 71% (p 0,76): không dự báo CTR. Giữ vì tìm kiếm | Giữ §2.1 | Thấp (về CTR) |
| R8 | Tiêu đề nói xung đột bằng chi tiết cụ thể, không bằng nhãn thảm họa | Nhãn thảm họa: W3 18%, L 29% (p 0,52). Từ xung đột chung (gồm nhãn thảm họa): W3 18%, L 48% (p 0,04, q 0,19); bỏ video ngoài thể loại thì p 0,31. Cùng hướng với R2a, thăm dò | Sửa đề xuất cũ "xung đột ở nửa đầu" | Thấp |
| R9 | (Cấp đề tài) đề chết chóc bão hòa cần góc mới | W3 29%, L 45% (p 0,38). Bỏ video ngoài thể loại: 45% và 45% (p 1,00). Truy vấn lệch về thảm họa | Gửi `topic-compass` (MrBeast) | Thấp |
| R10 | Điểm vidIQ là sàn kỹ thuật; **chưa** có bằng chứng nó dự báo video thắng | Khác kênh: tiêu đề W 81, L 83. Cùng kênh lẫn lộn: Mission Unendlichkeit xếp đúng, Killroy hòa hoặc ngược | **Không đề nghị đổi** ngưỡng Sếp chốt; nêu câu hỏi (mục 6) | Thấp |
| R11 | Kiểm thumbnail trên nhiều thiết bị (168 px cạnh 5 đối thủ, 360 px tối và sáng, TV) | Gợi ý chiếm 65,6% lượt hiển thị, CTR 1,19% (có thể còn do kênh mới) | Mở rộng §3.1 điểm 7 | Thấp (lập luận) |
| R12 | Sửa thumbnail sau đăng theo CTR **từng nguồn**. Ngưỡng tạm: Trang chủ ≥ 1.000 lượt hiển thị và < 4%, hoặc Gợi ý ≥ 3.000 và < 1%. Hiệu chỉnh sau 10 tập | CTR tổng 2,40%; Trang chủ 5,02%; Gợi ý 1,19% | §2.3 "CTR tổng < 4%" (MrBeast duyệt) | Nguyên tắc trung bình; con số thấp |
| R13 | Test & Compare: không bật khi lượt hiển thị 48 giờ đầu dưới khoảng 3.000 (đợt thử 7-14 ngày khó đạt khoảng 7.500 lượt cần để thấy chênh 1 điểm % CTR) | Tính lực kiểm định ở mục 4. YouTube chấm theo tỷ lệ thời gian xem, phương sai lớn hơn, nên thực tế cần nhiều hơn | Bổ sung §2.3 | Nguyên tắc trung bình; con số thấp-trung bình |
| R14 | Sửa tập cũ: lấy CTR theo nguồn từng tập rồi áp R12; E001 không đụng; E004 chờ 48 giờ | Chưa có số theo nguồn của từng tập | Sửa đề xuất cũ mục 4 | Thấp |

## 1. Dữ liệu

### 1.1 Nguồn và cách lấy
- **Credit vidIQ**: lúc bắt đầu 314 (chỉ có gói thêm, kỳ mới 2026-12-19). Đã dùng:
  - khoảng 80 credit để tìm video và kéo số liệu;
  - 85 credit cho 17 tiêu đề;
  - 50 credit cho 5 tiêu đề và 5 thumbnail theo cặp cùng kênh;
  - 10 credit cho 2 tiêu đề E003.
  - **Còn 89.**
- **vidIQ hạn chế**: `outliers` tiếng Đức chỉ phủ 6 tháng và lẫn nhiều video ngoài ngách; `youtube_search` nhiều từ thường rỗng. Danh sách vì vậy chủ yếu lấy bằng **yt-dlp**:
  - 18 truy vấn `ytsearch60`, phụ lục A;
  - danh sách video của kênh.
  - vidIQ `get_videos_by_ids` dùng để lấy chỉ số vượt kênh (breakout).
- **Lọc**: video dài hơn 8 phút, kênh gốc tiếng Đức (`language = de`); đã loại kênh lồng tiếng tự động. Số người đăng ký lấy lại ở ngôn ngữ mặc định, vì chế độ `lang=de` đọc sai "2,5 Mio" thành 25.
- **W (62)**: 32 video ở kênh lớn, 30 ở kênh nhỏ; trung vị tuổi video khoảng 6 năm.
- **L (42)**: phần lớn là kênh faceless mới năm 2026; đã loại 2 video mới hơn 7 ngày.
- **O (4)**: E001-E004.
- **Khung chọn mẫu khác nhau**:
  - 6/17 video W3 là âm mưu, UFO, giải thích chung hoặc tin tức (đến từ vidIQ và danh sách kênh). L không có video loại này (0/42), vì L chủ yếu đến từ truy vấn "Doku" (phim tài liệu) về lịch sử và thảm họa.
  - Bảng B trong `thong-ke.md` bỏ 6 video này để kiểm độ nhạy.

### 1.2 Mã hóa
- **Ảnh**: `hqdefault` được **cắt viền đen 4:3 về 16:9 trước khi đo và mã hóa**.
- **Mã tay**: số từ (chỉ chữ chính; nhãn nhỏ và tên kênh không tính), chữ, quan hệ với tiêu đề, loại chữ, nguồn hình, chủ thể, mặt người, cảm xúc, tương phản, bố cục, số, mũi tên, logo, đỏ.
- **Cảm xúc, lần 1** (không mù, 108 ảnh): **8 nhãn**. Tò mò 16, bí ẩn 5, kỳ thú 13, nguy hiểm 19, sốc 9, căng thẳng 3, vui 9, trung tính 34.
  - Lần này nhãn "kỳ thú" (13) và "bí ẩn" (5) **chỉ được gán cho nhóm W**: dấu hiệu thiên lệch vì người mã hóa biết nhóm.
- **Cảm xúc, lần 2: mã mù**.
  - 59 ảnh W3 và L được trộn ngẫu nhiên, đánh mã B01-B59, không hiện tên kênh, view hay nhóm.
  - Mã theo tiêu chí viết trước khi xem ảnh:
    - **kỳ thú**: mời nhìn một điều lạ, hiếm, đẹp có thật, hoặc đặt câu hỏi cụ thể; không có dấu hiệu chết chóc trội.
    - **sốc hoặc nguy hiểm**: lửa, nổ, rơi, xác, đầu lâu, chữ chết chóc, mặt hoảng sợ.
    - **trung tính**: chân dung, nhãn, vật bình thường, vui.
  - Độ khớp giữa hai lần mã: nhãn "kỳ thú" kappa 0,62 (50/59 trùng); nhãn "sốc hoặc nguy hiểm" kappa 0,86 (55/59 trùng). Vậy nhãn sốc ổn định hơn, nhãn kỳ thú chủ quan hơn.
  - Hạn chế: vẫn là cùng một người và có thể nhớ một số ảnh từ lần 1. Lần 2 chỉ là mù một phần.
- **Đo bằng máy**: độ sáng, độ tương phản, độ rực, tỷ lệ bão hòa, màu chủ đạo, chênh sáng trái và phải.
- **Tiêu đề**: số ký tự phần lõi (bỏ hậu tố sau "|"), mẫu câu, tên riêng (sứ mệnh, tàu, trạm, người, hành tinh; không tính "Mondlandung", "NASA", "Teleskop") trong 40 ký tự đầu, từ xung đột chung (tập cha, gồm cả nhãn thảm họa), nhãn thảm họa riêng (Katastrophe, Desaster, Tragödie, Unglück, tödlich, Tod, tot, Leichen…), đề chết chóc, video ngoài thể loại.
- **Con số**: cột `co_so` tính mọi con số trên ảnh, kể cả nhãn nhỏ (E001: "1968"); `thumb_so_tu` chỉ đếm chữ chính.

### 1.3 Lệch và cách đọc số
- **Tuổi và quy mô**:
  - W3 trung vị 579 ngày, L 90 ngày. View mỗi tháng: W3 16.227, L 64.
  - Chỉ số vượt kênh gần nhau: W3 3,4, L 3,2. Nghĩa là W3 không vượt kênh mình nhiều hơn L; W3 thắng phần lớn nhờ quy mô kênh và tuổi video.
  - Vì vậy mọi khác biệt dưới đây có thể chỉ phản ánh "kiểu đóng gói của kênh đã lớn". Nó không chứng minh kiểu đóng gói đó làm kênh nhỏ lớn lên.
  - Bảng C (W3 kênh nhỏ, n=9) giảm được một phần lệch này.
- **Cụm kênh**: W3 có 17 video từ 14 kênh (đã kiểm tên: NatGeo DE và TheSimplySpace trùng số người đăng ký nhưng là 2 kênh). W3 kênh nhỏ có 9 video từ 6 kênh. L có 42 video từ 37 kênh. Bảng F lấy mỗi kênh một video để kiểm.
- **Đa kiểm định**: q chỉ hiệu chỉnh trong từng bảng (23 phép so; cảm xúc lần 1 không đưa vào); toàn bài có khoảng 120 phép so.
  - **Sau hiệu chỉnh, không đặc điểm nào đạt q < 0,10 ở bảng A.** R2a đạt q 0,06 và R2b đạt q 0,10 chỉ ở bảng C (6 kênh).
  - Điểm tựa của R2 là **sự nhất quán về hướng** qua các bảng A, C, E, F và qua hai lần mã, không phải một giá trị p đơn lẻ. Đó là lý do độ tin dừng ở thấp-trung bình.
  - Các kết quả chỉ đạt ở một bảng (ví dụ bảng D) coi là thăm dò.
- **Kết luận là tương quan.**

## 2. Kết quả chính

### 2.1 Thumbnail, W3 so với L (bảng A; mã mù đánh dấu "mù")

| Đặc điểm | W3 (17) | L (42) | p | q |
|---|---|---|---|---|
| Có chữ | 94% | 90% | 1,00 | |
| ≤ 4 từ | 76% | 71% | 0,76 | |
| Chữ nói cái giá (chỉ ảnh có chữ) | 7/16 (44%) | 24/38 (63%) | 0,24 | |
| Chữ lặp tiêu đề (chỉ ảnh có chữ) | 3/16 | 8/38 | 1,00 | |
| CGI hoặc AI | 47% | 45% | 1,00 | |
| Mặt người | 18% | 40% | 0,13 | 0,43 |
| **Sốc hoặc nguy hiểm (mù)** | **18%** | **55%** | **0,011** | 0,16 |
| **Kỳ thú (mù)** | **53%** | **21%** | **0,028** | 0,16 |
| Kỳ thú (lần 1, không mù) | 65% | 10% | < 0,001 | ngoài BH (thiên lệch) |
| Ghép nhiều ô hoặc chia đôi | 12% | 26% | 0,31 | |
| Số trên ảnh (chỉ ảnh có chữ) | 6/16 | 21/38 | 0,37 | |
| Màu chủ đạo cam | 35% | 19% | 0,20 | |
| Màu chủ đạo vàng | 0% | 26% | 0,02 | 0,16 |
| Logo hoặc tên kênh | 41% | 17% | 0,09 | |

**Độ bền của R2** theo mã mù (sốc hoặc nguy hiểm / kỳ thú):

| Bảng | Sốc hoặc nguy hiểm | Kỳ thú |
|---|---|---|
| A, chính | 18% / 55%, p 0,011 (q 0,16) | 53% / 21%, p 0,028 (q 0,16) |
| B, bỏ video ngoài thể loại (n=11) | 27% / 55%, p 0,18 | 55% / 21%, p 0,056 |
| C, W3 kênh nhỏ (n=9, 6 kênh) | **0% / 55%, q 0,06** | 67% / 21%, q 0,10 |
| E, đề không chết chóc (12 / 23) | **0/12 và 10/23, p 0,007** | **8/12 và 4/23, p 0,007** |
| E, đề không chết chóc và đúng thể loại (6 / 23) | 0/6 và 10/23, p 0,07 | 5/6 và 4/23, p 0,005 |
| E, đề chết chóc (5 / 19) | 3/5 và 13/19, p 1,00 | 1/5 và 5/19, p 1,00 |
| F, mỗi kênh 1 video (14 / 37) | 3/14 và 20/37, p 0,06 | 7/14 và 8/37, p 0,08 |

- **Đọc kết quả**:
  - Ở đề không chết chóc (phần lớn đề của Raumzeugen), video thắng không dùng tông sốc và hay mời nhìn một điều kỳ thú.
  - Ở đề chết chóc, cả hai nhóm đều dùng tông nguy hiểm, nên mẫu không cho kết luận.
- **"Chữ nói cái giá"** (đề xuất cũ): khi chỉ tính ảnh có chữ thì không phân biệt. Bảng A: 44% so với 63%. Bảng B: 70% so với 63%. Bảng C: 75% so với 63%.
  - **Không bác, cũng không ủng hộ.**
  - Điều dữ liệu cho thấy là **tông hình** (R2a), không phải nội dung chữ.
- **Màu**: cam là màu chủ đạo hay gặp ở W3. Bỏ video ngoài thể loại thì cam là 55% so với 19% (p 0,049, q 0,39, chỉ thăm dò). Vàng: 0% so với 26%.
  - Dữ liệu ủng hộ tránh vàng, **không ủng hộ cấm cam**.
- **Số đo máy**: bão hòa W3 0,19, L 0,21; tương phản 0,26 và 0,30. Không khác biệt.

### 2.2 Tiêu đề

| Đặc điểm | W3 | L | p |
|---|---|---|---|
| Trung vị ký tự phần lõi | 62 | 54,5 | |
| 45-70 ký tự | 53% | 52% | 1,00 |
| ≤ 55 ký tự | 41% | 52% | 0,57 |
| Tên riêng trong 40 ký tự đầu | 76% | 71% | 0,76 |
| Có số | 41% | 60% | 0,25 |
| Hai vế | 59% | 50% | 0,58 |
| Câu hỏi | 18% | 12% | 0,68 |
| Có từ xung đột chung (gồm nhãn thảm họa) | 18% | 48% | 0,04 (q 0,19) |
| Có nhãn thảm họa | 18% | 29% | 0,52 |
| Có một từ IN HOA | 29% | 5% | 0,02 (q 0,16) |

- **Tiêu đề của mình**:
  - 4/4 có số, có hai vế, có từ xung đột chung ("blind", "Streik", "Atomwaffe", "kein Rettungsboot"); không tiêu đề nào có nhãn thảm họa.
  - E003 không có tên riêng trong 40 ký tự đầu.
- **Chữ IN HOA một từ** ("FANDEN" – tìm thấy): trái §2.1 và giọng hiến pháp. **Chỉ ghi lại.**
- **"Xung đột ở nửa đầu"**: không kiểm được, vì W3 chỉ có 3 tiêu đề chứa từ xung đột.

### 2.3 Điểm vidIQ có dự báo video thắng không?
Chế độ video dài, không gắn mã video. Chấm lại tiêu đề E003 không gắn mã vẫn được 88, như khi có gắn mã.

**Khác kênh**: trung vị W 81, L 83.

| Nhóm | Tiêu đề (nghĩa) | View | vidIQ |
|---|---|---|---|
| W | Was Taucher in der Kabine der Challenger FANDEN (những gì thợ lặn tìm thấy trong khoang Challenger) | 150K | 86 |
| W | New Horizons hat Pluto zum ersten Mal gesehen – und es ist erschreckend (New Horizons lần đầu thấy Sao Diêm Vương – và thật đáng sợ) | 173K | 86 |
| W | Wie Haben Wir Noch Immer Kontakt Mit Voyager? (sao ta vẫn liên lạc được với Voyager?) | 130K | 81 |
| W | Wie die Apollo-Landestellen wirklich durch ein Teleskop aussehen (bãi đáp Apollo thật sự trông thế nào qua kính thiên văn) | 107K | 80 |
| W | Das Apollo 13 Desaster (thảm họa Apollo 13) | 752K | 69 |
| L | Lebendig verbrannt in nur 18 Sekunden – Die Apollo 1 Katastrophe (thiêu sống trong 18 giây – thảm họa Apollo 1) | 7,9K | 83 |
| L | Apollo 1: Der Test, der in 18 Sekunden tödlich endete (Apollo 1: cuộc thử kết thúc chết người trong 18 giây) | 70 | 87 |
| L | Challenger 1986: Start trotz Eis und klarer Warnung (Challenger 1986: phóng bất chấp băng và cảnh báo) | 6 | 82 |
| L | Hubble – das Teleskop, das unscharf ins All flog (Hubble – kính thiên văn bay vào vũ trụ khi còn mờ) | 5 | 82 |
| L | Sigmund Jähn: Warum der erste Deutsche im All 1978 ein DDR-Bürger war (Sigmund Jähn: vì sao người Đức đầu tiên lên vũ trụ là công dân Đông Đức) | 47 | 87 |

**Cùng kênh**:

| Kênh | Video (view) | Tiêu đề | Thumbnail |
|---|---|---|---|
| Mission Unendlichkeit | Pluto, thắng (173K) | 86 | 95 |
| | Ong (692) | 80 | 60 |
| | Nhện (1.052) | 79 | 88 |
| Killroy McKnallski | Armstrong, thắng (715K) | 80 | 75 |
| | Hubble (7,3K) | 80 | 84 |

- **Lưu ý cặp Killroy**: hai video chênh nhau nhiều năm tuổi.
- **Kết luận**: lẫn lộn, n nhỏ. Không nói được vidIQ dự báo đúng hay sai. Chỉ nói được rằng mức 80-88 không đủ để tách thắng với thua trong ngách này. Khớp ghi nhận cũ ở §3.1 điểm 6.

### 2.4 Bốn thumbnail của mình

| Tập | Chữ (nghĩa) | Số từ | Nguồn | Chủ thể | Cảm xúc | Nhận xét |
|---|---|---|---|---|---|---|
| E001 Apollo 8 | HINTER DEM MOND (phía sau Mặt Trăng), nhãn nhỏ "1968 · MONDORBIT" (quỹ đạo Mặt Trăng) | 3 | ảnh thật (Earthrise) | Trái Đất | trung tính (theo tiêu chí mù sẽ gần "kỳ thú") | Tập khá nhất (297 view, vượt kênh 1,27). Không đụng |
| E002 Starfish | ATOMBOMBE IM ALL – HAWAIIS HIMMEL GLÜHT (bom nguyên tử trên vũ trụ – trời Hawaii rực sáng) | 6 | ghép | bầu trời | trung tính | Chạm trần 6 từ, không có chủ thể rõ. CTR tổng 1,28% |
| E003 Hubble | HUBBLE-RETTUNG (cứu Hubble) | 1 | ảnh thật (Nicollier) | người | vui | **Lệch lời hứa**: tiêu đề nói kính bị mù, ảnh là phi hành gia cười |
| E004 Skylab 4 | SKYLAB 4 · 90 MIN. OHNE FUNK (Skylab 4 · 90 phút mất liên lạc) | 6 | ghép | vật | trung tính | Chạm trần 6 từ. Chưa có số liệu |

- **Điểm tốt**: không bản nào dùng tông sốc (R2a đạt).
- **Điểm thiếu**: chỉ E001 gần "kỳ thú" (R2b).
- **Studio**:
  - CTR kênh 2,40%. Gợi ý chiếm 65,6% lượt hiển thị với CTR 1,19%. Trang chủ CTR 5,02%, hơn 80% số view.
  - Giữ chân người xem 43%. 0 người đăng ký.
- **Cách đọc**: đóng gói không hỏng với người YouTube đã chọn cho xem. CTR tổng thấp chủ yếu vì Gợi ý chiếm phần lớn lượt hiển thị. Lý do có thể là ảnh nhỏ 168 px hoặc kênh mới bị ghép sai tệp người xem; chưa tách được.

## 3. Đánh giá luật hiện tại so với dữ liệu

| Luật hiện tại | Dữ liệu | Kết luận |
|---|---|---|
| §3.1 điểm 0, phép thử 1 giây (Sếp chốt) | Không đo trực tiếp | Giữ |
| §3.1 điểm 3, ≤ 6 từ (Sếp chốt) | ≤ 4 từ không phân biệt thắng thua. Tiefe & Ferne thắng với 7-9 từ ("ECHTES FOTO", ảnh thật) | Giữ; khuyên 2-4 (R1) |
| §3.1 điểm 4, không cam hoặc vàng | Vàng: ủng hộ. Cam: không ủng hộ cấm | Giữ vì bộ áo; ghi để biết |
| §3.1 điểm 6, §3.6 điểm 8, `dat-tieu-de` ≥ 85: ngưỡng vidIQ (Sếp chốt) | Lẫn lộn, n nhỏ | Giữ; nêu câu hỏi (mục 6) |
| §3.6 layer AI | CGI hoặc AI không phải yếu tố (47% và 45%) | Giữ; thêm tông (R2) và "một chủ thể" (R3) vào plan |
| §2.1 45-70 ký tự, tên trong 40 ký tự đầu | Không phân biệt thắng thua; giữ vì tìm kiếm | Giữ |
| §2.3 đổi khi CTR tổng < 4% và > 1.000 lượt hiển thị | Khi Gợi ý chiếm 65% lượt hiển thị, CTR tổng gần như luôn < 4% | Sửa theo nguồn (R12) |

## 4. Phán quyết từng điểm của đề xuất trước (số thứ tự gốc 1-5 và 13)

**Điểm 1 (chữ thumbnail)**: **sửa**.
- "≤ 4 từ": giữ làm mức khuyên, không làm trần.
- "Chữ nói cái giá hoặc nguy hiểm": nội dung chữ không phân biệt thắng thua. Phần "nguy hiểm" ở **tông hình** thì gắn với nhóm thua (R2a). Thay bằng R2a và R2b.
- "Không lặp tiêu đề": không phân biệt (3/16 và 8/38). Giữ như §2.3.
- "Ảnh chứng minh lời hứa": giữ. Lỗi E003 là ví dụ; GPT kiểm khi soi.
- "Tương phản mạnh, kiểu điện ảnh": bỏ khỏi tiêu chí chấm, vì không có khác biệt đo được.

**Điểm 2 (nhiều thiết bị)**: **xác nhận**, độ tin thấp (R11). Chi phí thấp.

**Điểm 3 (tiêu đề)**:
- "≤ 55 ký tự": chưa có bằng chứng, giữ 45-70.
- "Xung đột ở nửa đầu": không kiểm được (n=3). Thay bằng R8 (độ tin thấp).
- "Không giải đáp tò mò": giữ, độ tin thấp.

**Điểm 4 (tập cũ)**: **sửa** (R14).
- E001 giữ.
- E003 là ứng viên số 1 nhờ lỗi lệch lời hứa. Làm khi CTR theo nguồn đạt R12, hoặc khi MrBeast cho optin theo §3.6 điểm 6.
- E002 chỉ xét khi có số theo nguồn.
- E004 chờ 48 giờ.

**Điểm 5 (Test & Compare)**: **xác nhận, có bổ sung** (R13).
- Giả định: p ≈ 2,4%, muốn thấy chênh 1 điểm %, độ tin 95%, lực 80%. Cần khoảng 3.700 lượt **mỗi bản**, tức khoảng 7.500 tổng. Muốn thấy chênh 0,5 điểm % thì cần khoảng 14.700 mỗi bản.
- 48 giờ đầu dưới 3.000 lượt thì một đợt thử 7-14 ngày khó đạt 7.500. Vì vậy không bật.
- YouTube chấm theo tỷ lệ thời gian xem, phương sai lớn hơn CTR, nên thực tế cần nhiều hơn.

**Điểm 13 (sửa theo nguồn Trang chủ)**: **xác nhận, có bổ sung** (R12).
- Thêm nhánh Gợi ý.
- Ngưỡng là tạm thời, hiệu chỉnh sau 10 tập.
- Giữ nhịp ≥ 48 giờ, tối đa 2 vòng (§2.4 điểm 7).

## 5. Bộ luật cuối (đề xuất)
Mỗi luật ghi: nội dung, bằng chứng, độ tin, cách máy kiểm, luật bị thay.

**R1. Số từ.**
- Nội dung: khuyên 2-4 từ chữ chính; trần 6 giữ. Dùng 5-6 từ khi phần thêm là bằng chứng ("ECHTES FOTO") hoặc chữ giải thích bắt buộc (§3.1 điểm 3b).
- Độ tin: thấp.
- Máy kiểm: `check_title.py --thumb` cảnh báo khi 5-6 từ, chặn khi > 6.
- Thay: làm rõ §3.1 điểm 3.

**R2a. Không tông sốc hoặc nguy hiểm.**
- Nội dung: thumbnail không phô xác, lửa thiêu, đầu lâu, nổ cận cảnh, mặt hoảng sợ, chữ chết chóc ("TOT" – chết, "TOD" – cái chết, "TÖDLICH" – chết người, "LEICHEN" – thi thể). Đề có người chết thì vẫn hợp với hiến pháp Điều 3 mục 5 và luật cứng 5 (kể tôn trọng, không phô).
- Bằng chứng: mã mù W3 18%, L 55% (p 0,011; q 0,16); kênh nhỏ 0/9 (q 0,06); đề không chết chóc 0/12 so với 10/23; kappa giữa hai lần mã 0,86.
- Độ tin: thấp-trung bình.
- Máy kiểm:
  - `check_title.py --thumb` **cảnh báo** khi gặp danh sách từ trên. Không đưa "GRUSELIG" (đáng sợ) vào danh sách, vì video Pluto thắng dùng từ này cho một cảnh lạ.
  - GPT soi câu: "ảnh có phô chết chóc, lửa, nổ hay không?"
- Thay: bỏ vế "nguy hiểm" của đề xuất cũ điểm 1.

**R2b. Ưu tiên kỳ thú hoặc tò mò.**
- Nội dung: mời nhìn **một điều lạ có thật** (cảnh hiếm, vật bất thường, câu hỏi cụ thể), ví dụ "WARUM UNSCHARF?" (sao lại mờ?).
- Bằng chứng: mã mù W3 53%, L 21% (p 0,03; q 0,16); đề không chết chóc và đúng thể loại 5/6 so với 4/23; cấp kênh p 0,08. Nhãn chủ quan hơn (kappa 0,62).
- Độ tin: thấp-trung bình.
- Máy kiểm: thêm ô `cam_xuc: ky_thu | to_mo` vào `thumb-plan.yaml`; GPT soi câu "mời nhìn điều lạ gì?"
- Thay: ở §2.3, ưu tiên "điều lạ" trước "cảm xúc, con số hoặc hệ quả".

**R3. Một chủ thể.**
- Nội dung: một chủ thể chính; muốn so trước và sau thì dùng ô nhỏ trong ảnh.
- Độ tin: thấp (quy ước thiết kế).
- Máy kiểm: `thumb-plan.yaml subjects: 1`.
- Thay: bổ sung §3.6.

**R4. Mặt người.**
- Nội dung: chỉ khi người đó là chuyện, ảnh thật, nét mặt khớp lời hứa.
- Độ tin: thấp.
- Máy kiểm: GPT soi.
- Thay: bổ sung §3.3.

**R5. Con số.**
- Nội dung: tối đa một con số, và chỉ khi con số chính là điều lạ.
- Độ tin: thấp.
- Máy kiểm: đếm cụm số, > 1 thì cảnh báo.
- Thay: bổ sung §3.1.

**R6. Độ dài tiêu đề.**
- Nội dung: 45-70 ký tự (giữ).
- Độ tin: thấp.
- Máy kiểm: `check_title.py` (đã có).
- Thay: bác đề xuất cũ "≤ 55".

**R7. Tên riêng sớm.**
- Nội dung: tên riêng trong 40 ký tự đầu (giữ, vì tìm kiếm).
- Độ tin: thấp (về CTR).
- Máy kiểm: `check_title.py --anchor` (đã có).
- Thay: không.

**R8. Xung đột bằng chi tiết.**
- Nội dung: nói xung đột bằng chi tiết cụ thể ("blind", "2 Mikrometer"), không bằng nhãn thảm họa.
- Độ tin: thấp (cùng hướng với R2a, chưa có ý nghĩa thống kê).
- Máy kiểm: regex nhãn thảm họa, cảnh báo.
- Thay: đề xuất cũ "xung đột ở nửa đầu".

**R9. Đề bão hòa.**
- Nội dung: đề chết chóc bão hòa cần góc mới hẳn.
- Độ tin: thấp.
- Máy kiểm: `quet-song` thêm cột "số video < 10K cùng đề trong 6 tháng".
- Thay: không; gửi MrBeast.

**R10. vidIQ.**
- Nội dung: giữ làm sàn kỹ thuật như hiện tại.
- Độ tin: thấp.
- Thay: không. Câu hỏi ở mục 6.

**R11. Nhiều thiết bị.**
- Nội dung: máy tạo ảnh ghép gồm ô 168×94 trong cột 5 thumbnail đối thủ tiếng Đức, ô 360 px trên nền tối và nền sáng, ô 1280 px. Người soi trả lời 2 câu: nhận ra chủ thể không, đọc được chữ không.
- Độ tin: thấp.
- Máy kiểm: đề xuất thêm vào `thumb_layers.py render`.
- Thay: mở rộng §3.1 điểm 7.

**R12. Sửa sau đăng theo nguồn.**
- Nội dung: như bảng tóm tắt; ngưỡng tạm, hiệu chỉnh sau 10 tập.
- Máy kiểm: `dang-tai` ghi CTR theo nguồn vào `so-dong-goi.md`.
- Thay: §2.3 vế CTR tổng (MrBeast duyệt).

**R13. Test & Compare.**
- Nội dung: như mục 4 điểm 5.
- Máy kiểm: `dang-tai` kiểm lượt hiển thị 48 giờ trước khi bật.
- Thay: bổ sung §2.3.

**R14. Tập cũ.**
- Nội dung: như mục 4 điểm 4.
- Độ tin: thấp.

**Giữ nguyên luật Sếp đã chốt**:
- Không logo trên thumbnail.
- Đúng 2 phương án mỗi tập.
- Tên file mang điểm vidIQ.
- Không mặt AI của người thật.
- Không vẽ cảnh chưa từng xảy ra.
- Mọi tiêu đề và chữ thumbnail kèm bản dịch tiếng Việt.

### 5.1 Ba ví dụ cho E003 Hubble
Tiêu đề chấm `vidiq_score_title` (video dài, 2026-12-08). Đổi tiêu đề thật vẫn phải đạt ngưỡng `dat-tieu-de` (≥ 85) và được Sếp duyệt. Mọi số phải có trong `facts.md`.

| | Tiêu đề (nghĩa) | Ký tự | vidIQ | Chữ thumbnail (nghĩa) | Ảnh |
|---|---|---|---|---|---|
| A (khuyên) | Warum das Hubble-Teleskop blind war – wegen 2 Mikrometern (vì sao kính Hubble bị mù – vì 2 micromet) | 57 | **85** | WARUM UNSCHARF? (sao lại mờ?) | Ảnh thật NASA của Hubble tách nền, bên phải. Ô nhỏ là ảnh sao mờ thật chụp năm 1990. Trái tối, chữ trắng, dấu hỏi xanh băng. Một chủ thể, không mặt người, không tông sốc (R2a, R2b, R3, R4, R7) |
| B | Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern (kính thiên văn quan trọng nhất thế giới bị mù – vì 2 micromet). **Tiêu đề đang đăng** | 64 | 88 | FALSCH GESCHLIFFEN (mài sai) | **Toàn thân Hubble** (ảnh thật NASA, nhận ra được ở 168 px). Ô nhỏ là gương chính trong xưởng mài. Tiêu đề không có chữ "Hubble" (ngoại lệ §2.1 đã được duyệt), nên ảnh phải cho thấy rõ đó là Hubble |
| C | Warum Hubbles Spiegel falsch geschliffen war – und wer es übersah (vì sao gương Hubble bị mài sai – và ai đã bỏ sót) | 66 | 81 (dưới 85, chỉ minh họa) | ALLE TESTS: OK (mọi phép thử: đạt) | Hubble lúc thả khỏi tàu con thoi năm 1990 (ảnh thật NASA), trái tối. Chữ là mỉa: dụng cụ thử lắp lệch nên báo đạt. Dẫn nguồn báo cáo điều tra năm 1990 trong `facts.md` |

- **Chấm thêm, không dùng**:
  - "Hubble, das wichtigste Teleskop der Welt, war blind – wegen 2 Mikrometern" (Hubble, kính quan trọng nhất thế giới, bị mù – vì 2 micromet): 86, nhưng 73 ký tự, quá 70.
  - "Wie man ein blindes Teleskop im All repariert – Hubble 1993" (cách sửa kính bị mù trên vũ trụ): 82.
  - "Hubbles erste Bilder waren unscharf – die Jagd nach dem Fehler" (ảnh đầu của Hubble bị mờ – cuộc truy tìm lỗi): 79.
  - "Hubble: 1,5 Milliarden Dollar – und alle Bilder unscharf" (1,5 tỷ đô – và mọi ảnh đều mờ): 76.
  - "Hubble sah nichts – …" (Hubble không thấy gì): 80. **Loại vì sai sự thật**: Hubble vẫn thấy, chỉ mờ.
- **Khuyên**: sửa thumbnail trước (lỗi lệch lời hứa), giữ tiêu đề đã duyệt. Đổi tiêu đề sang A chỉ khi CTR theo nguồn đạt R12 và Sếp duyệt.

## 6. Xung đột với luật Sếp đã chốt (trình, không tự đổi)
1. **Ngưỡng vidIQ** (tiêu đề ≥ 85; PA1 ≥ 80; PA2 ≥ 70). Dữ liệu thăm dò chưa cho thấy điểm này tách được thắng và thua, nhưng cũng chưa đủ để nói nó vô tác dụng.
   - **Không đề nghị đổi ngưỡng.**
   - Câu hỏi để trình, ở mức giả thuyết: khi hai phương án cùng đạt ngưỡng và cách nhau dưới 5 điểm, có cho chọn PA1 theo R2a và R2b thay vì theo điểm không?
   - Muốn chắc hơn: chấm khoảng 20 cặp thắng và thua cùng kênh, cùng độ tuổi (khoảng 200 credit).
2. **Trần 6 từ** (v5.2): đề xuất cũ muốn hạ xuống 4; dữ liệu không ủng hộ. Khuyên giữ 6.
3. **Cấm cam** (§3.1 điểm 4, bộ áo): dữ liệu không đòi cấm cam. Giữ vì bộ áo, chỉ ghi để biết.
4. **Ngưỡng đổi theo CTR tổng** (§2.3): MrBeast quyết (luật cứng 10). Đề nghị đổi sang R12.

## 7. Lỗ hổng đã biết
- **Không có CTR của đối thủ.** View phụ thuộc đề, tuổi video, thương hiệu, thời lượng (W3 17,5 phút, L 13,8 phút).
- **Chỉ một người mã hóa.** Lần mù chỉ mù một phần (có thể nhớ ảnh). Muốn chắc hơn cần người thứ hai mã hóa và đo kappa giữa hai người. Việc này không làm được trong khuôn khổ việc này.
- **Mẫu nhỏ**: W3 chỉ 17 video từ 14 kênh, W3 kênh nhỏ chỉ 9. Khung chọn mẫu của W3 và L khác nhau (mục 1.1).
- **Thiếu số của mình**: chưa có CTR theo nguồn từng tập E001-E004. Ngưỡng R12 và R13 dựa trên 4 video và 375 view.

## 8. Tệp
- `data.csv`: 108 video. Gồm mã hóa, số đo, cờ đề chết chóc, cờ ngoài thể loại, cờ từ xung đột, cờ nhãn thảm họa, cờ tên riêng trong 40 ký tự đầu, cảm xúc lần 1 và cảm xúc mã mù, điểm vidIQ đã chấm.
- `thong-ke.md`: các bảng kiểm định.
  - A: chính.
  - B: bỏ video ngoài thể loại.
  - C: W3 kênh nhỏ.
  - D: Wn.
  - E: phân tầng theo đề.
  - F: mỗi kênh 1 video.
- `grid.jpg`: 20 video thắng nhiều view nhất.
- `qc1.txt`, `qc2.txt`, `qc3.txt`: lời chấm nguyên văn của Gemini 4 Neon High.
- Ảnh thumbnail tải tạm chỉ dùng để phân tích, đã xóa sau khi xong; chỉ giữ `grid.jpg`.

## 9. Sửa sau các vòng QC
**Vòng 1 (5,5/10)**:
- **Lỗi số và mâu thuẫn**: trung vị số từ; phép trừ ngưỡng 25 điểm %; câu "cả 4 trung tính"; số thứ tự điểm 13; credit; ví dụ A trái R7; bỏ "GRUSELIG" khỏi danh sách; R13; R14.
- **Màu**: sửa kết luận về cam.
- **Phân tích thêm**:
  - Kiểm định Fisher kèm BH.
  - Bảng B-E.
  - Đo 45-70 ký tự và vị trí tên riêng.
  - Cắt viền ảnh.
- **vidIQ**: chấm theo cặp cùng kênh, chấm thumbnail, chấm cùng chế độ.
- **Độ tin**: hạ R3, R6, R7, R10.

**Vòng 2 (7,0/10)**:
- **Mẫu số**: tính lại "chữ nói cái giá", "lặp tiêu đề", "số trên ảnh" **chỉ trên ảnh có chữ**. Rút phán quyết "bác chữ nói cái giá". Báo cả bảng B và C.
- **Hạ độ tin**: R5, R8, R9 về thấp. Ghi kết quả bảng B cho R9 (45% và 45%) và cho cam (55% và 19%).
- **Mã mù**: mã hóa lại cảm xúc 59 ảnh W3 và L. Kết quả yếu hơn lần 1: kỳ thú 53% so với 21%, thay vì 65% so với 10%. Tín hiệu bền nhất là "sốc hoặc nguy hiểm". Tách R2 thành R2a và R2b, độ tin thấp-trung bình.
- **Sửa thuật toán**:
  - Cột tên riêng: E003 giờ là N, Gerst là Y, "Mondlandung" không tính. Kết quả W3 59%, L 71% (sau khi sửa regex ở vòng 3: 76% và 71%).
  - Tách cột nhãn thảm họa.
  - Vị trí từ xung đột tính trên phần lõi tiêu đề.
  - Bỏ "geheim" khỏi danh sách từ xung đột, thêm "stürz" và "Schicksal".
  - Sửa ô quan hệ chữ của dòng 17.
- **Bảng F**: kiểm cấp kênh. Giải thích chỉ số vượt kênh, view mỗi tháng và khung chọn mẫu khác nhau.
- **Ví dụ E003**: thêm A đạt 85 vidIQ; ghi C dưới 85 chỉ để minh họa; đổi ảnh của B sang toàn thân Hubble.
- **R13**: nối 3.000 lượt trong 48 giờ với khoảng 7.500 lượt cả đợt thử; thêm lưu ý tỷ lệ thời gian xem.
- **Biên tập**: sửa "9 nhãn" thành 8; ghi rõ q chỉ hiệu chỉnh trong từng bảng.

**Vòng 3 (8,0/10)**:
- **BH**: tính lại BH không có 5 dòng cảm xúc lần 1 và dùng mẫu số ảnh có chữ (23 phép so). q của R2a và R2b ở bảng A thành 0,16, ở bảng C thành 0,06 và 0,10. Viết lại mục 1.3: không đặc điểm nào đạt q < 0,10 ở bảng A; R2 dựa vào sự nhất quán về hướng.
- **Đồng bộ số**: bảng 2.1 và 2.2 khớp với `thong-ke.md`.
- **Sửa regex**: lỗi escape `\b` làm sót "ISS", "Tod" và "tot". Tên riêng trong 40 ký tự đầu giờ là W3 76%, L 71%.
- **Từ xung đột**: thành tập cha của nhãn thảm họa.
- **Kappa và cỡ mẫu**: thêm kappa cho nhãn sốc (0,86); thêm tầng "đề không chết chóc và đúng thể loại" (n=6); xác nhận 14 kênh W3 và 6 kênh W3 nhỏ.
- **Biên tập**: chuyển dòng phân tầng mã mù sang mục E2; ghi quy ước cột `co_so` (E001).
- Sau vòng 3 không chạy QC thêm, theo việc giao (đúng 3 vòng).

**Không theo**:
- Góp ý nhờ người thứ hai mã hóa: việc này không cho dùng thêm agent. Thay bằng lần mã mù của chính người làm và ghi giới hạn.
- Góp ý sửa nhãn cảm xúc dòng 10 (W cũ, không thuộc W3): không ảnh hưởng phân tích chính, giữ nguyên lần 1. Phân tích R2 dùng mã mù.

## Phụ lục A. 18 truy vấn yt-dlp (`ytsearch60`, `lang=de`)
Apollo 13 Doku deutsch · Challenger Unglück Doku · Columbia Absturz Space Shuttle Doku · Mondlandung Doku deutsch · Raumstation Mir Doku · Sojus Unglück Kosmonauten · Hubble Teleskop Geschichte Doku · Wettlauf ins All Doku · Gagarin Doku deutsch · Voyager Raumsonde Doku deutsch · Apollo 11 Landung Doku · Kosmonaut Tragödie Raumfahrt · ISS Notfall Doku · Raumfahrt Katastrophen Doku · Sigmund Jähn Doku · Apollo 1 Feuer Doku · Skylab Doku · Raumfahrt Geschichte Doku deutsch.

Thêm vào đó: danh sách video của các kênh có cặp so, và các tìm kiếm vidIQ `youtube_search`, `outliers`. Ít nhất 7/18 truy vấn là về thảm họa.
