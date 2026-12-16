# Nguyên tắc tiêu đề và thumbnail cho Raumzeugen

> **Bản thống nhất toàn hệ thống — Space Studio Thumbnail Standard v2.1 (Sếp duyệt 2026-12-16, khóa trong `space-studio-core v1.3.0`, áp cho DE từ `E011+`):**
> Toàn văn bộ luật v2.1 nằm tại [`core/rules/title-thumbnail-rules.md`](../core/rules/title-thumbnail-rules.md), **nâng cấp và thay thế hoàn toàn** v2.0 cùng các quy định rời rạc cũ của E008/E009/E010 cho mọi tập DE từ `E011+`: **DNA 6 điểm + Bộ 5 khuôn linh hoạt `T1–T5`** (`T1 Toàn cảnh`, `T2 Bằng chứng`, `T3 Đối chiếu`, `T4 Con số`, `T5 Nhân chứng`), cho phép nền thật NASA/ESA hoặc nền AI hợp bối cảnh (`ai_bg`) giàu chiều sâu, vai `plate` toàn khung không bắt alpha (sàn ≥ 640 px, cấm upscale tạo sinh), hạ mũi tên `thumb-kit` xuống **phụ kiện tùy chọn (mặc định 0 mũi tên, chỉ bật khi có `arrow_reason`, tổng phụ kiện ≤ 1)**, cho phép giữ từ khóa neo chủ đề trong Hook (`topic_anchor_allowed`) để hiểu ngay 1 giây mà vẫn giữ Zero Spoiler (cả chữ lẫn hình) & Curiosity Gap, vùng chữ `bl | tl | bc` (cấm `br`), nhận diện kênh `thumb_brand` DE (**Vàng rực `#FFD400`**, `ice: #8FD3FF`, khung 4 góc `#FFD400`, mặc định `bl`), xoay khuôn (`PA1 != PA2` trừ `same_layout_reason`, không lặp `PA1` tập liền trước), cổng `qc-thumbnail` đính kèm mẫu DNA + mẫu đúng khuôn (`Khớp DNA kênh ≥ 80/100`, `Khuôn hợp chuyện: PASS`, `Phép thử 1 giây: PASS`, chặn Spoiler bằng hình), và giữ nguyên thang điểm vidIQ v2.0 (`≥80` Tốt, `70–79` Đạt, `65–69` chỉ ĐẠT khi Hook Sếp chốt + tối ưu hình ≥ 1 vòng, `<65` Trượt, bỏ qua ghi rõ `vidiq: SKIPPED (<lý do>)`). Các tập DE `E001–E010` giữ lịch sử kiểm định bên dưới.

Bản v6.1. Sếp duyệt ngày 2026-12-05 (v6.1, 2026-12-13, **Sếp chốt**, áp từ **E011+**: quy trình duyệt đầu tập 2 bước bắt buộc trước khi viết kịch bản — **Bước 1 Chọn chủ đề → Bước 2 Chọn đồng thời Tiêu đề & Hook text trên thumbnail** (2 dòng IN HOA chuẩn E008: dòng 1 trắng, dòng 2 vàng rực, kèm nghĩa VI, không lặp chữ tiêu đề), lưu cặp đã chốt vào phiếu lời hứa `promise.md`; khi dựng thumbnail thật, **PA1 bắt buộc giữ đúng Hook text Sếp đã chốt ở Bước 2**, vẫn giao kho đủ cả 2 ảnh thumbnail không chờ Sếp chọn ảnh; v6.0, 2026-12-11, **Sếp chốt**, MrBeast ghi: **thumbnail kiểu E008** (học 4 mẫu triệu view Sếp gửi) là chuẩn bố cục chính thức: chủ thể ảnh thật lớn bên phải, đồ họa chuyển đổi + mũi tên trắng bên trái-trên, hook 2 dòng IN HOA trắng / vàng viền đen góc dưới-trái; bỏ lệnh cấm vàng/cam trên thumbnail (mục 3.8, áp từ E009 và dùng để làm lại thumbnail E009); v5.8, 2026-12-08, **Sếp duyệt hết bộ luật R1-R14** của nghiên cứu dữ liệu `research/thumb-title-rules-2026-12-08/report.md` (108 video, kiểm định Fisher + BH, mã mù), MrBeast ghi: thumbnail khuyên 2-4 từ (trần 6 giữ), không tông sốc/chết chóc, ưu tiên điều lạ có thật, một chủ thể, mặt người chỉ khi là chuyện, tối đa 1 con số, kiểm đa thiết bị (mục 3.7, áp từ E007); tiêu đề giữ 45-70 ký tự và tên trong 40 ký tự đầu, xung đột bằng chi tiết không bằng nhãn thảm họa, đề chết chóc bão hòa cần góc mới (mục 2.1 điểm 14-15, áp từ E008); đổi thumbnail sau đăng theo **CTR từng nguồn** thay CTR tổng, Test & Compare chỉ khi 48 giờ đầu ≥ 3.000 lượt hiển thị, sửa tập cũ theo số từng nguồn (mục 2.3, 2.4 điểm 8, áp ngay mọi tập đã đăng); ngưỡng vidIQ và 2 phương án giữ nguyên; v5.7, 2026-12-08, **Sếp duyệt**, MrBeast ghi: **thumbnail ghép layer AI** từ E006: nền / chủ thể / không khí-ánh sáng / hình mờ, layer AI qua 9router, bên trái tối + hình mờ nhoè phía sau chữ, gradient mượt, plan từ video viral vidIQ, QC tối đa 2 lượt; chủ thể ưu tiên ảnh thật NASA tách nền, không mặt người AI, không vẽ cảnh chưa từng xảy ra, máy kiểm tương phản vùng chữ; **phương án 1 vidIQ ≥ 80, phương án 2 ≥ 70 khi khác hướng rõ** (thay luật cả 2 phương án ≥ 80 từ E006); E001-E005 giữ nguyên trừ tập CTR thấp làm lại (mục 3.6); v5.6, 2026-12-08, **Sếp chốt 2026-12-07**, MrBeast ghi: mã/số kỹ thuật khó hiểu trong tiêu đề và chữ thumbnail phải kèm chữ giải thích, „Alarm 1202“ chứ không để „1202“ trơ một mình (mục 2.1 điểm 6b, 3.1 điểm 3b; máy chặn từ E006); xoay vòng xếp theo cột ngày chốt tiêu đề của sổ đóng gói; v5.5, 2026-12-07, MrBeast chốt (tổng kết E001-E005, A8): sửa thumbnail sau đăng chỉ sau ít nhất 48 giờ, tối đa 2 vòng làm lại mỗi lần sửa, ghi CTR ngày 7/28 của cả 2 phương án (mục 2.4 điểm 7); v5.4, 2026-12-06, **Sếp chốt trực tiếp**: vẫn đúng 2 phương án, nhưng **không chờ Sếp chọn**: trình đủ 2 phương án đạt cổng là **giao kho cả 2** (tên v5.3), **Sếp tự chọn khi đăng**; nháp bị loại dọn ngay khi đã trình; Sếp có ghi lựa chọn thì vẫn tôn trọng (mục 3.5, thay điểm 2-4 của v5.0); v5.3, 2026-12-06, **Sếp chốt trực tiếp**: **tên file thumbnail mang điểm vidIQ và nghĩa tiếng Việt của chữ trên ảnh** cả ở máy và trên kho, thumbnail chưa có điểm vidIQ không vào kho (mục 3.5 điểm 6, mục 5 điểm 6); v5.2, 2026-12-06, **Sếp chốt trực tiếp**, hiệu lực ngay, mọi tập: **phép thử 1 giây** (mục 3.1 điểm 0), chữ chính **tối đa 6 từ** và **được dùng từ khóa chủ đề dù tiêu đề đã có** (mục 2.3, 3.1 điểm 3), **bỏ ô nhãn thời điểm chữ Mono** trên thumbnail (mục 3.1 điểm 5); căn cứ `research/thumbnail-ctr-proposal.md`, các điểm khác của nghiên cứu vẫn chỉ là đề xuất; v5.1, 2026-12-06: thumbnail không mép cứng, lớp tối sau chữ chuyển mượt 25-35% chiều ngang, mục 3.1, Sếp nhận xét, MrBeast chốt; v5.0, 2026-12-06, **Sếp chốt trực tiếp**: mỗi tập đúng 2 phương án thumbnail, phương án 1 là bản MrBeast khuyên, phương án 2 khác hướng rõ, cả 2 qua đủ bước đối chiếu nguyên tắc kênh; **Sếp chọn** trên item của tập, phần thumbnail chưa giao kho tới khi Sếp chọn, bản không được chọn dọn theo luật cứng 13 (mục 3.5); thumbnail không còn do MrBeast quyết; v4.9, 2026-12-06: thứ tự nền thumbnail ảnh thật → asset 9router/minh họa tách nền → ảnh AI khác, cấm mặt người thật do AI vẽ hoặc sửa, ảnh `vidiq_refine_thumbnail` tính là ảnh AI, thiếu credit vidIQ được vào kho với cờ "chưa chấm vidIQ" và chấm bù trước khi đăng, dọn nháp thumbnail bằng `prune.py`; MrBeast quyết thay Sếp; quy trình ở skill `tao-thumbnail`; v4.8, 2026-12-06: mục 1 điểm 6 cho dùng lại cụm mở đầu phổ thông của tiếng Đức, phần ngoặt, con số, chi tiết phải là của mình, ví dụ E003, MrBeast duyệt; v4.7, 2026-12-06: thumbnail không có logo kênh, logo R chỉ ở trong video góc phải trên theo hiến pháp 4.10, MrBeast duyệt thay Sếp; v4.6 bỏ nhãn "Symbolbild" ở góc thumbnail từ E002, MrBeast chốt thay Sếp; v4.3 thêm khuôn K10; v4.4 bỏ chữ "KI-Illustration" trên thumbnail và bỏ ảnh DLR khỏi danh sách nguồn vì DLR dùng CC BY-NC-ND; v4.5 đếm xoay vòng theo từng kênh, màu và font thumbnail theo bộ áo, hết credit vidIQ thì nhắn Sếp nâng gói).

**Đếm theo kênh** (v4.5, Sếp duyệt 2026-12-05): mọi luật xoay vòng ("2 tập trước", "tập ngay trước", "2 tập liền nhau", "mỗi 5 tập") và mọi mốc "10 tập đầu", "30 tập đầu" tính **riêng cho từng kênh (bộ áo, `docs/bo-ao.md`)**, theo **thứ tự chốt tiêu đề** (giai đoạn 1 của `dong-goi`; sổ `research/so-dong-goi.md` ghi ngay lúc đó). Riêng mốc "10 tập đầu" của việc sửa sau đăng (mục 2.3) tính theo **thứ tự đăng** của kênh đó. Đổi file này phải hỏi MrBeast (quyết thay Sếp từ 2026-12-05). **Từ E011+ (v6.1, 2026-12-13)**: sau khi Sếp chốt **chủ đề**, cả **Tiêu đề** và **Hook text trên thumbnail** đều chờ Sếp duyệt đồng thời qua MrBeast trước khi viết kịch bản; **ảnh thumbnail thật** vẫn giao kho cả 2 phương án không chờ duyệt ảnh, **Sếp chọn** 1 trong 2 lúc đăng (v5.4, mục 3.5). Lịch sử QC ở `research/packaging-2026-12-04/qc-log.md`.

Dữ liệu:
- Đợt 1 ở `research/packaging-2026-12-04/dataset.md`: 45 video tiếng Đức cùng ngách trên 100k view, 1 video 82k để đối chứng, 30 thumbnail đã đếm.
- Đợt 2 ở `dataset-2.md`: so sánh video thắng và thua trong cùng kênh ở 6 kênh, 6 lần đổi tiêu đề hoặc thumbnail làm view tăng gấp đôi, kiểm độ tin của điểm vidIQ.
- Thử làm và chấm ở `thumb-test.md`.

## 0. Thứ tự quyết định: chọn góc trước, đóng gói sau

**Trình tự duyệt đầu tập 2 bước bắt buộc (v6.1, Sếp chốt 2026-12-13, áp từ E011+):**
1. **Bước 1 — Chọn chủ đề (`quet-song`)**: lọc đề theo bộ lọc bên dưới (góc kể, dữ kiện thật, bảng cảnh then chốt, mức sàn tư liệu thật nếu ước < 75%) và trình Sếp chốt **chủ đề**.
2. **Bước 2 — Chọn đồng thời Tiêu đề & Hook text trên thumbnail (`dat-tieu-de` / `dong-goi`)**: ngay sau khi Sếp chốt chủ đề, nghiên cứu mẫu vidIQ (cùng ngách, đúng ngôn ngữ, ≥ 100.000 view) và thiết kế đồng bộ bộ đôi:
   - **Tiêu đề** (tiếng Đức + nghĩa VI, 45–70 ký tự, không để tên riêng ít người biết hay mã kỹ thuật đứng trơ).
   - **Hook text trên thumbnail** (2 dòng chữ IN HOA ngắn gọn 2–6 từ đúng chuẩn E008 mục 3.8: dòng 1 trắng, dòng 2 vàng rực, kèm nghĩa VI — không lặp lại chữ tiêu đề, bổ trợ cho tiêu đề theo phép thử 1 giây; có thể kèm 2 hướng PA1 khuyến nghị / PA2 khác hướng rõ).
   Trình Sếp chốt **cả Tiêu đề lẫn Hook text thumbnail** trước khi bước vào viết kịch bản / mở sản xuất tập, rồi ghi cố định cặp đã chốt vào phiếu lời hứa (`promise.md`) để kịch bản bám trọn lời hứa của cả hai.

Trong cùng một kênh, cùng phong cách thumbnail và giọng tiêu đề, view vẫn chênh hàng trăm lần giữa các đề. Ví dụ ở Akte Ernstfall: video Schweinfurt 335k, video diễn tập 397 view. Gói đẹp không cứu được một góc yếu. (Đây là tương quan từ mẫu nhỏ ở 6 kênh, xem `dataset-2.md` mục A.)

**Bộ lọc cho 30 tập đầu.** Đề phải đạt ít nhất 1 trong 3 điều kiện sau:
1. **Tên neo đủ lớn**: sứ mệnh, tàu hoặc người mà khán giả Đức đã biết (Apollo, Challenger, Gagarin, Sojus, ISS, Mondlandung tức cuộc đổ bộ Mặt Trăng). Voyager cũng là tên lớn, nhưng nằm trong danh sách đề Sternenakte đã làm nên không dùng.
2. **Móc DACH gắn với một biến cố cụ thể**: địa danh, công ty, người Đức, Áo, Thụy Sĩ nằm ngay trong xung đột của câu chuyện. Chỉ có chữ "Deutschland" thì không tính.
   - Video có địa danh Đức thắng lớn nhất ở Akte Ernstfall: Schweinfurt 335k, Hessen 86k.
   - NOTLANDUNG: các video về Lufthansa, Hapag-Lloyd, XL Airways Germany đều đạt 2,3-3,8x.
   - Kosmos Archiv: video lớn nhất "…und warum Deutschland mitflog" (và vì sao nước Đức cũng bay theo) đạt 72k, 241x. Nhưng tiêu đề này có cả "Apollo", nên không quy công riêng cho móc Đức được.
3. **Thiên thể quen thuộc cộng tư liệu hiếm hoặc câu móc mạnh.**
   - Thiên thể quen thuộc: Mond, Mars, Venus, Jupiter, Saturn, Pluto (Mặt Trăng, Sao Hỏa, Sao Kim, Sao Mộc, Sao Thổ, Sao Diêm Vương).
   - Ví dụ: Venera 13 đạt 152k ở Tiefe & Ferne; Pluto 173k ở Mission Unendlichkeit; Mission Lucy (Sao Mộc) 437k ở arte.

Phản ví dụ, để thấy giới hạn của bộ lọc:

| Video | View | Vì sao |
|---|---|---|
| Was von Amerika in Deutschland bleibt (những gì của Mỹ còn lại ở Đức) | 798 | Có chữ Đức nhưng không có biến cố |
| Die Nedelin-Katastrophe (thảm họa Nedelin) | 757 | Tên Liên Xô ít người biết |
| Tereschkowa verbarg dies… (Tereshkova đã giấu điều này…) | 282 | Tên lớn nhưng tiêu đề giật và mơ hồ |

**Thử bộ lọc trên 100 đề của `docs/topic-backlog.md`** (ngày 2026-12-04):
- Khoảng 8 đề không đạt điều kiện nào: Voskhod 2 (#10), Nedelin (#24), Intelsat 708 (#25), Genesis (#29), Pioneer (#37), Gaia (#49), Koroljow nếu kể riêng (#60), Buran (#86).
- Khoảng 8 đề khác bị chặn vì trùng đề Sternenakte đã làm: Voyager (#33-36, #96), Opportunity (#42), nhện (#67), SpaceX.
- Hơn 80 đề còn lại đi qua bộ lọc.

Nếu đề không đạt điều kiện nào thì đổi góc. Ví dụ kể Nedelin qua chuyện của Gagarin, kể con tàu ít tên qua phần đóng góp của Đức. Nếu không đổi được thì để đề đó cho sau tập 30, khi kênh đã có người theo dõi.

## 1. Rút ra từ dữ liệu
1. **Tên riêng là điểm neo, không phải thể loại.**
   - Đếm trên 44 tiêu đề: bỏ #8 vì trùng, bỏ #18 vì dưới 100k.
   - 34/44 có tên sứ mệnh, tàu hoặc người (Apollo, Voyager, Challenger…). 24/44 đặt tên đó trong 40 ký tự đầu.
   - Nếu tính cả NASA, Mond, Mars: 39/44 có, 31/44 nằm trong 40 ký tự đầu.
   - Độ dài trung vị khoảng 60 ký tự khi bỏ hậu tố tên kênh hoặc tên loạt phim sau dấu "|", và khoảng 66 nếu tính nguyên văn. Ngắn nhất 22, dài nhất 96.
   - Cụm "raumfahrt doku" chỉ có khoảng 6,9k lượt tìm/tháng ở Đức. Tên cụ thể được tìm nhiều hơn: "apollo 11" 12k, "apollo 13" 9,8k.
   - Số tổng "apollo" (176k) và "mars" (245k) bị nhiễu, vì Apollo còn là tên chuỗi kính mắt và Mars là tên kẹo, nên không dùng làm bằng chứng.
2. **Bốn kiểu chuyện thắng lặp lại:**
   - **Suýt hỏng** (fast gescheitert, beinahe, Rettung): Apollo 13 749k, Terra X 434k, NZZ 224k.
   - **Cái cuối cùng** (letzte Bilder, letzte Mondlandung): Apollo 17 231k, Venera 152k, Opportunity 112k.
   - **Đếm ngược tới thảm họa** (Sekunden vor dem Unglück): Challenger 506k, Columbia 466k.
   - **Gỡ huyền thoại** (Fake?, Mythos): Mondlandung 1,53M, Lesch 978k, Quarks 160k.

   Hai kiểu nhỏ hơn:
   - Con người sau sự kiện: Armstrong "Sie kamen niemals zurück" (họ chưa bao giờ trở về) 715k.
   - Nhập vai theo thời gian thực: "Du landest auf dem Mars: Sieben Minuten…" (bạn đáp xuống Sao Hỏa: bảy phút…) 129k, breakout 2,1x.
3. **Kênh nhỏ thắng nhờ một lời hứa rõ.**
   - Tiefe & Ferne (1,5k sub) có 2 video vượt 100k (2-3x). Cả hai đều nhấn vào tư liệu thật: tiêu đề ghi "echte Aufnahmen" (cảnh quay thật), thumbnail có huy hiệu "ECHTES FOTO" hoặc "ECHTE AUFNAHME".
   - Sternenakte (1k sub) đạt 678k nhờ một chi tiết lạ có thật.

   Đây là tương quan, chưa chứng minh nhân quả. Raumzeugen dùng từ 75% tư liệu thật trở lên, nên lời hứa này là lợi thế có sẵn.
4. **Giật tít có view nhưng không giữ được kênh.**
   - "NASA bestätigt…" (NASA xác nhận) đạt 121k và 203k ở hai kênh rất nhỏ (488 và 2,5k sub). Kênh Beweis có nhãn AI.
   - "…ist IRRE!" (thật điên rồ) đạt 277k ở Kosmos Aktuell (15k sub).
   - Cả 3 kênh đều nhỏ, view không đi kèm sub.
   - Kosmos Archiv: video Apollo tít vừa phải đạt 72k. Các bản "…verrät ENDLICH, was er WIRKLICH gesehen hat" (cuối cùng tiết lộ điều ông THẬT SỰ thấy) có vòng tròn đỏ và câu trích bịa chỉ đạt 2-23k.
   - Giả thuyết (chưa đo trong bộ này): khán giả lớn tuổi, theo bình luận Sternenakte "tôi đã xem lần phóng 1977", quen thẩm mỹ của truyền hình công.
5. **Thumbnail (đếm 30 cái, dataset mục F):**
   - 26/30 có tối đa 4 chữ. 4 cái chữ dài đều là kiểu "câu ngắn trên ảnh thật" (Tiefe & Ferne ×3, arte).
   - 19/30 chỉ có một chủ thể. 11 cái có 2 chủ thể trở lên thường là ghép mặt người với ảnh.
   - Ba nhóm phong cách:
     - **Vật thể dựng hình + 1-2 chữ cực to** (Sternenakte, vince, Mars Chroniken).
     - **Ảnh lưu trữ thật + chữ trắng ở mép dưới** (tagesschau, arte, SWR, NZZ, Tiefe & Ferne).
     - **Mặt người dẫn + mũi tên** (Niklas, Lesch). Raumzeugen không có người dẫn nên loại nhóm này.
6. **Chép công thức câu chữ của tiêu đề thắng ở kênh khác thì không thắng, ít nhất ở các kênh nhỏ trong mẫu** (đợt 2; có thể một phần do kênh còn yếu): "Die NASA schickte Bienen/Spinnen…" (NASA gửi ong/nhện…) của Mission Unendlichkeit được 672 và 1.027 view. "…2.000 Quallen…" (2.000 con sứa) của Kosmos Archiv được 632.
   - "Khuôn" ở đây nghĩa là công thức câu chữ. Cấu trúc chung (ví dụ "câu trích | tên") thì được dùng, nếu câu chữ là của mình.
   - **Cụm mở đầu phổ thông** (v4.8, 2026-12-06, MrBeast duyệt): được dùng lại cụm mở đầu phổ thông của tiếng Đức, không đặc trưng riêng của một kênh nào, ví dụ "Das wichtigste Teleskop der Welt …" (kính thiên văn quan trọng nhất thế giới…), "Das mächtigste …" (… mạnh nhất). Điều kiện:
     - Phần ngoặt, con số và chi tiết phải là của mình, lấy từ nghiên cứu của tập (`facts.md`).
     - Không chép nguyên cả tiêu đề hay vế ngoặt của video mẫu.
     - Khuôn câu đặc trưng của một kênh (ví dụ của Sternenakte, `docs/craft-playbook.md` A.1) và công thức đã cấm ở mục 2.1 vẫn không được dùng.
     - Ví dụ hợp lệ (E003): mẫu „Das wichtigste Teleskop der Welt lief genau zwei Wochen“ (Mars Chroniken) → tiêu đề „Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“ (kính thiên văn quan trọng nhất thế giới bị mù, chỉ vì 2 micromet). Dùng lại cụm mở đầu; vế ngoặt "war blind – wegen 2 Mikrometern" và con số lỗi gương khoảng 2,2 µm là của tập; không lấy "lief genau zwei Wochen". Quy trình ở skill `dat-tieu-de`.
7. **Lặp lại chính khuôn hoặc đề của mình thì view giảm dần**:
   - Apophis: 227k → 104k → 38k.
   - Pluto: 173k → 10k → 6k.
   - Unmögliches Universum: một khuôn đạt 282k, năm biến thể sau chỉ được 1-20k.
8. **Có dấu hiệu câu nói thật trên thumbnail là móc mạnh trong ngách kể thảm họa hàng không** (2 video của NOTLANDUNG, mẫu nhỏ):
   - „Gute Nacht… Wir sterben“ (chúc ngủ ngon… chúng ta chết đây): 244k, 26x.
   - „Das Bauchgefühl sagte: Kehr um…“ (linh cảm bảo: quay lại đi): 187k, 28x.
   - Raumzeugen chỉ học cơ chế này cho tình huống sống sót hoặc suýt hỏng. Câu "Gute Nacht… Wir sterben" là lời của người tử nạn, thuộc loại kênh mình cấm (K9).
9. **Kiểu sửa tiêu đề sau khi đăng mà view/giờ tăng gấp đôi trở lên** (tương quan sau khi đổi, chưa chứng minh nhân quả; nguồn chỉ liệt kê các lần đổi thắng, không biết bao nhiêu lần đổi làm view giảm): đưa tên lên đầu và rút ngắn; bỏ câu hỏi chung chung "was geschah wirklich?" (chuyện gì thật sự đã xảy ra), thay bằng một chi tiết cụ thể; thêm một mốc thời gian cụ thể; treo tình huống thay vì nói luôn cái kết. Xem mục 2.4.

## 2. Tiêu đề

### 2.1 Luật cứng
1. **Độ dài**: 45-70 ký tự. Tên sứ mệnh, tàu hoặc người phải nằm trong 40 ký tự đầu, vì điện thoại cắt khoảng 55-60 ký tự.
   - Với K7 và tên ít người biết, danh xưng neo (điểm 2) nằm trong 40 ký tự đầu là đủ.
   - Với K9 và dạng `[câu móc] | [Tên]`: phần trước dấu "|" dài tối đa 38 ký tự, để tên bắt đầu trước ký tự 42 và hiển thị trọn trong 55 ký tự đầu.
   - Ngoại lệ: thêm hậu tố "– Originalaufnahmen" (tư liệu gốc) thì được dài tới 75 ký tự, miễn phần lõi nằm trong 55 ký tự đầu.
   - Điều kiện dùng hậu tố:
     - Thumbnail là khung hình thật.
     - Video có từ 75% tư liệu thật (từ E003; trước đó 80%).
     - Tối đa 1 trên 3 tập.
   - Không dùng cụm "echte Aufnahmen", vì đó là chữ ký của Tiefe & Ferne.
2. **Tên còn ít người biết** (Jähn, Merbold, Spacelab, Venera) có hai cách:
   - Neo bằng danh xưng trước, ví dụ "Der erste Deutsche im All" (người Đức đầu tiên lên vũ trụ).
   - Dùng dạng `[câu móc] | [Tên] ([năm])`: câu móc đứng trước, tên đứng sau dấu "|".

   Tên riêng vẫn phải có trong tiêu đề.
3. **Mọi lời hứa trong tiêu đề phải đúng với video.** Con số phải có trong `facts.md` và xuất hiện trong 60 giây đầu video.
4. **Cấm các từ sau**:
   - Giật tít: NASA bestätigt, SENSATION, EILMELDUNG, IRRE, schockiert(e) alle, ENDLICH, verrät, "Die Antwort schockierte".
   - Gợi cảnh rùng rợn: Leichen (xác chết), Horror.
   - Thời sự: "jetzt" (bây giờ), "neu" (mới), khi video chủ yếu là lịch sử.
   - Emoji.
5. **Không in hoa cả một từ.** Chỉ viết tắt mới in hoa: NASA, ISS, ESA, DLR, DDR, N1.
6. **Chính tả**, áp cho tiêu đề và thumbnail:
   - Số liệu, năm, khoảng cách, thời lượng viết bằng chữ số (87 Stunden, 13 Jahre).
   - Trong tiêu đề: số người và số lần từ 1 đến 12 viết bằng chữ (drei Männer, zweimal).
   - Trên thumbnail và nhãn: luôn dùng chữ số.
   - Gạch ngang (Gedankenstrich) có cách hai bên " – ". Gạch nối trong từ ghép không có cách ("Mars-Rover").
   - Ngoặc kép kiểu Đức „…“.
   - Umlaut viết đúng, không thay bằng ae/oe/ue.
   - Chữ ß khi in hoa thống nhất viết "SS".
   - Mạo từ phải chia đúng giống của danh từ: der Funkspruch (bức điện vô tuyến), das Signal (tín hiệu), die Kapsel (khoang tàu).
6b. **Mã kỹ thuật kèm chữ giải thích** (Sếp chốt 2026-12-07): mã hoặc số kỹ thuật khó hiểu (mã báo động, tên mã tàu, số hiệu) không đứng trơ một mình mà có từ giải thích đi kèm: „Alarm 1202“, không phải „1202“. Năm và số có đơn vị („400 km“) không thuộc luật này. Áp cho tiêu đề và chữ thumbnail; lời đọc không thuộc luật này. Máy (`sigs.bare_codes`: `meta_check.py`, `status.py thumb-offer`, `check_title.py`) chặn từ E006 khi số >= 3 chữ số hoặc mã chữ + số không có từ thật hay đơn vị đứng sát trong cùng vế; từ đi kèm có thật sự giải thích được hay không thì người chấm lời hứa/gói xét.
7. **Đề có người chết**: dùng Unglück (tai nạn), Tragödie (bi kịch), "die letzten Minuten" (những phút cuối). Không dùng chữ gợi cảnh thi thể.
8. **Đề dính Quốc xã**: tiêu đề phải có góc phê phán, ví dụ "der Preis" (cái giá), "Zwangsarbeit" (lao động cưỡng bức): `V2: Der Preis der Rakete – Zwangsarbeit in Mittelbau-Dora` (57). Tránh "die dunkle Seite", vì đó là nguyên văn tiêu đề của arte. Các chi tiết nặng như "KZ-Häftlinge" (tù nhân trại tập trung) để trong lời đọc, không đưa lên tiêu đề, vì dễ bị hạn chế quảng cáo. Không tôn vinh kiểu "Genie" (thiên tài).
9. **Không làm lại đề Sternenakte đã làm**, không dùng khuôn câu của họ:
   - Không dùng các câu: "ergab keinen Sinn", "Hier ist der Haken", "Hier ist der Grund", "Die gespenstischen letzten Bilder".
   - Không dùng công thức "Die NASA schickte [con vật/vật] ins All. [Câu lật]" (NASA gửi … lên vũ trụ. [câu lật]).
   - Không dùng khuôn của Tiefe & Ferne, ở cả tiêu đề lẫn thumbnail:
     - "Gebaut/Geplant für X Jahre".
     - Tương phản dạng "dự tính → thực tế".
     - "– echte Aufnahmen".
14. **Xung đột bằng chi tiết, không bằng nhãn thảm họa** (R8, v5.8, Sếp duyệt 2026-12-08, áp từ E008): tiêu đề nói xung đột bằng một chi tiết cụ thể ("in 1,5 Litern Wasser", "blind", "2 Mikrometer"), không dựa vào nhãn chung Katastrophe (thảm họa), Desaster, Tragödie (bi kịch), Unglück (tai nạn), tödlich (chết người), Drama. Nhãn vẫn được dùng khi nó là tên gọi đã thành lệ của sự kiện hoặc điểm 7 cần, nhưng phải đi kèm chi tiết. Máy: `check_title.py` **cảnh báo** khi gặp nhãn (danh sách `core/config.yaml pack_v58.title_label_warn`). Độ tin thấp (cùng hướng với R2a).
15. **Đề chết chóc bão hòa cần góc mới** (R9, v5.8, áp từ đợt quét đề sau 2026-12-08): đề thảm họa/có người chết đã có nhiều video tiếng Đức chỉ cần góc mới hẳn (nhân chứng, chi tiết kỹ thuật lạ, điều lạ có thật), không kể lại theo góc quen. `quet-song` ghi cho mỗi đề cột **"số video < 10.000 view cùng đề trong 6 tháng"**; nhiều video thua cùng đề thì phiếu đề phải nêu góc mới. Giữ R6 (45-70 ký tự, điểm 1, không ép ≤ 55) và R7 (tên riêng trong 40 ký tự đầu, vì tìm kiếm).

### 2.2 Mười khuôn của Raumzeugen
- Mỗi khuôn chỉ dùng lại sau ít nhất 2 tập khác khuôn.
- Từ "wirklich" (thật sự) mỗi kênh dùng tối đa 1 lần mỗi 5 tập.
- Các ví dụ dưới đây đã đếm ký tự và kiểm dữ kiện, nhưng chưa phải tiêu đề chốt.

| # | Khuôn | Nghĩa | Hợp với đề | Ví dụ (số ký tự) |
|---|---|---|---|---|
| K1 | `[Tên]: [N Sekunden/Minuten/Stunden], die über [X] entschieden` | N giây/phút/giờ quyết định số phận X | Thảm họa, suýt hỏng | Apollo 13: 87 Stunden, die über drei Leben entschieden (54) |
| K2 | `[Tên]: Der/Die/Das letzte [vật hoặc khoảnh khắc] [chi tiết]` | Cái cuối cùng | Tàu kết thúc, phi vụ cuối | Cassini: Das letzte Signal aus der Saturn-Atmosphäre (52) |
| K3 | `[Tên]: Der/Die [vai trò], [điều lạ có thật]` | Người đã trải qua điều X | Chuyện con người | Sergei Krikaljow: Der Kosmonaut, dessen Land verschwand (55) |
| K4 | `[Tên]: [Biến cố] – gerettet durch [vật hoặc người]` | Gặp biến cố, được cứu nhờ X | Suýt hỏng | Apollo 12: Zweimal vom Blitz getroffen – gerettet durch einen Schalter (70) |
| K5 | `[Tên]: Warum [sự việc nghịch lý]` (không có dấu hỏi) | Vì sao X | Bí ẩn có lời giải | N1: Warum die sowjetische Mondrakete viermal scheiterte (55) |
| K6 | `[Tên]: „[câu nói nổi tiếng]“ – was wirklich geschah` | Câu nói nổi tiếng và điều thật sự xảy ra | Gỡ huyền thoại | Apollo 13: „Houston, wir haben ein Problem“ – was wirklich geschah (66) |
| K7 | `[Danh xưng DACH] [điều bất ngờ]: [Tên]` | Góc Đức, Áo, Thụy Sĩ | 1/3 số tập | Der erste Deutsche im All kam aus der DDR: Sigmund Jähn (55) |
| K8 | `[Tin hôm nay]: Was uns [sứ mệnh cũ] schon [năm] gezeigt hat` | Tin mới và điều sứ mệnh cũ đã cho thấy | Móc tin tức 24-72 giờ | Artemis III: Was uns Apollo 9 schon 1969 gezeigt hat (52) |
| K9 | `„[câu nói thật]“ \| [Tên] ([năm])` | Một câu nói thật từ bộ đàm hoặc từ người trong cuộc | Biến cố có bản ghi chép và **không có người chết** | „Uns ist einfach alles ausgefallen“ \| Apollo 12 (1969) (54; nghĩa: mọi thứ bên chúng tôi đều tắt sạch) |
| K10 | `[Tên] [năm]: [thành tựu hoặc tình huống bình thường] – dann [biến cố]` | Đang bình thường thì biến cố ập tới. Treo tình huống, không nói kết cục | Suýt hỏng, biến cố bất ngờ không có người chết | Armstrong 1966: Die erste Kopplung im All – dann drehte sich alles (66; nghĩa: Armstrong 1966: lần ghép tàu đầu tiên trên vũ trụ, rồi mọi thứ quay tròn) |

Điều kiện dùng K10:
- Căn cứ: kiểu treo tình huống ở mục 2.4 điểm 4. Ví dụ "…Dann stieg der Fluss über die Ufer" (rồi nước sông dâng tràn bờ) tăng view/giờ ×4,7 (`dataset-2.md` mục B; tương quan, một trường hợp). Khuôn này được thêm sau khi chạy thử skill `dong-goi` với đề Gemini 8.
- Vế sau "dann" chỉ nêu biến cố, không nói kết cục (sống, chết, được cứu).
- Biến cố phải xuất hiện trong 60 giây đầu video. Cách gỡ biến cố được trả trước mốc 75%.
- Đề có người chết thì không dùng K10, vì treo hồi hộp quanh cái chết là phô cảnh. Dùng K1 thay vào.

Điều kiện dùng K9:
- **Nguồn**: câu nói phải nằm trong bản ghi chép chính thức (NASA, ESA, DLR, lưu trữ công) hoặc trong một nguồn phỏng vấn gốc.
  - Ghi vào `facts.md`: nguyên văn ở ngôn ngữ gốc (Anh, Nga hoặc Đức), mốc giờ, nguồn.
  - Mô tả video ghi nguyên văn, tên người nói và nguồn trích. Đây là nghĩa vụ ghi nguồn (Quellenangabe) theo §63 UrhG.
  - Trích ngắn với mục đích kể và phân tích thì nằm trong quyền trích dẫn (Zitatrecht, §51 UrhG). Video phải thật sự phân tích bối cảnh câu nói, không dùng câu chỉ để làm mồi.
  - Không cắt câu làm lệch ngữ cảnh.
- **Dịch**: bản dịch tiếng Đức phải sát nghĩa.
  - Thành ngữ thì dịch theo nghĩa, không dịch từng chữ. Ví dụ "everything in the world" dịch thành "einfach alles" (tất cả, sạch sành sanh).
  - Nếu chỉ là diễn ý thì không được đặt trong ngoặc kép.
- **Đạo đức**: chỉ dùng câu trích làm móc (ở tiêu đề hoặc thumbnail) khi biến cố **không có người chết**.
  - Biến cố có người chết thì không dùng câu trích làm móc, kể cả khi người nói sống sót. Ví dụ không dùng câu "Obviously a major malfunction" (rõ ràng là một sự cố nghiêm trọng) của Challenger.
  - Các biến cố thuộc diện cấm: Apollo 1, Challenger, Sojus 1, Sojus 11, Columbia.
  - Trong lời đọc của video thì vẫn được trích, nếu kể một cách tôn trọng.
- **Thumbnail**: nếu tiêu đề đã dùng K9 thì thumbnail không lặp lại câu trích. Dùng con số hoặc hình thay vào.

Kiểm dữ kiện các ví dụ:
- **Apollo 13**: 87 giờ tính từ vụ nổ (khoảng 55:55 giờ bay) tới lúc đáp biển (142:54). Câu thật là "we've had a problem". Tiêu đề cố ý dùng câu trích sai quen thuộc từ phim 1995 ("haben"), rồi video gỡ huyền thoại này.
- **Cassini**:
  - Tới Sao Thổ năm 2004. Sứ mệnh chính dự tính 4 năm.
  - Pha cuối "Grand Finale" gồm 22 vòng bay xuyên giữa vành đai và hành tinh.
  - Ngày 15/9/2017 tàu được chủ động cho bốc cháy trong khí quyển Sao Thổ, vừa bay vừa gửi dữ liệu tới tín hiệu cuối.
  - Không gọi là "Absturz" (rơi vỡ, gợi tai nạn).
- **Krikaljow**: ở trên trạm Mir từ 18/5/1991 tới 25/3/1992, tổng 311 ngày. Liên Xô tan rã tháng 12/1991.
- **Apollo 12**:
  - Bị sét đánh hai lần, ở giây 36,5 và giây 52. Được cứu nhờ công tắc SCE→AUX.
  - Câu ở K9 dịch sát vế cuối lời Pete Conrad trong bản ghi air-to-ground: "Okay, we just lost the platform, gang. I don't know what happened here; we had everything in the world drop out."
  - Viết tập thật thì phải đối chiếu lại với Apollo Flight Journal.
  - Cả ba người trên Apollo 12 đều sống sót.
- "everything in the world" là cách nói nhấn mạnh, nên dịch "einfach alles". "Uns ist … ausgefallen" giữ chủ ngữ "we".
- **N1**: thất bại cả 4 lần phóng (1969-1972). Không phải lần nào cũng nổ.
- **Jähn**: bay tàu Sojus 31 ngày 26/8/1978. Cú lật là người Đức đầu tiên lên vũ trụ đến từ Đông Đức, không phải Tây Đức.
- **K8**: chỉ dùng khi nội dung có liên hệ thật. Apollo 9 (3/1969) thử ghép tàu chỉ huy với tàu đổ bộ trên quỹ đạo Trái Đất. Artemis III bản 2027 là chuyến thử ghép Orion với tàu đổ bộ thương mại, cũng trên quỹ đạo Trái Đất. Phải kiểm lại khi viết tập.

### 2.3 Ghép tiêu đề với thumbnail
- **Từ E011+ (v6.1, Sếp chốt 2026-12-13)**: bộ đôi **Tiêu đề** và **Hook text trên thumbnail** (2 dòng IN HOA chuẩn E008: dòng 1 trắng, dòng 2 vàng rực, 2–6 từ, kèm nghĩa VI) được thiết kế và trình Sếp duyệt **đồng thời ngay sau khi Sếp chốt chủ đề**, trước khi viết kịch bản; lưu cố định vào phiếu lời hứa (`promise.md`) để kịch bản trả trọn lời hứa của cả hai.
- Thumbnail phải cho biết **chủ đề** ngay (phép thử 1 giây, mục 3.1 điểm 0), rồi ưu tiên **một điều lạ có thật** mời người xem nhìn (R2b, v5.8), sau đó mới tới cảm xúc, con số hoặc hệ quả; không tông sốc/chết chóc (R2a, mục 3.7). Tiêu đề mang **ngữ cảnh**: tên sứ mệnh và lời hứa.
- **Từ khóa chủ đề được trùng tiêu đề** (v5.2, Sếp chốt 2026-12-06): chữ thumbnail được dùng từ khóa chủ đề dù tiêu đề đã có, hoặc từ đồng nghĩa phổ thông hơn (ví dụ tiêu đề „Atomwaffe“ (vũ khí hạt nhân), thumbnail „ATOMBOMBE“ (bom nguyên tử)). Ngoài từ khóa chủ đề, chữ thumbnail không chép lại chữ của tiêu đề. Máy kiểm: `check_title.py "<tiêu đề>" --anchor … --thumb "<chữ>" --topic "<từ khóa 1>,<từ khóa 2>"`.
- Ba bộ mẫu, mỗi bộ ứng với một biến thể ở mục 3.4:

  | Biến thể | Tiêu đề | Chữ thumbnail (nghĩa) | Từ khóa chủ đề |
  |---|---|---|---|
  | A. Vật thể | Apollo 12: Zweimal vom Blitz getroffen – gerettet durch einen Schalter | BLITZ IN DIE RAKETE (sét đánh vào tên lửa) | Blitz, Rakete |
  | B. Con người | Sergei Krikaljow: Der Kosmonaut, dessen Land verschwand | KOSMONAUT · 311 TAGE (phi hành gia · 311 ngày) | Kosmonaut |
  | C. Dữ liệu | Cassini: Das letzte Signal aus der Saturn-Atmosphäre | STURZ IN DEN SATURN (lao vào Sao Thổ) | Saturn |

  (Bảng ví dụ viết lại theo v5.2: chữ có từ khóa chủ đề, không còn cột nhãn thời điểm.)
- Con số trên thumbnail và trong tiêu đề phải khớp nhau và khớp `facts.md`.
- **Thử A/B bằng "Test & Compare" (thử nghiệm A/B) của YouTube** (từ v5.0 chỉ khi **Sếp chọn "cả 2"** lúc đăng, mục 3.5; kho có sẵn cả 2 từ v5.4):
  - Các phương án phải khác nhau rõ về ảnh hoặc chữ nhấn, chọn từ các biến thể A/B/C hợp với đề. Đề thuần kỹ thuật không cần ép có chân dung.
  - Dùng đúng 2 phương án của mục 3.5 (v5.0 bỏ mốc "sau 10 tập dùng 3").
  - Trong lúc thử giữ nguyên tiêu đề. Nếu cần đổi tiêu đề theo luật bên dưới, dừng thử trước rồi mới đổi.
  - YouTube chọn bản thắng theo tỷ lệ thời gian xem (watch time share), không theo CTR.
  - Luật xoay vòng ở mục 3.4 tính theo phương án thắng.
  - **Chỉ bật khi đủ lượt hiển thị** (R13, v5.8): lượt hiển thị 48 giờ đầu **dưới khoảng 3.000** thì không bật (đợt thử 7-14 ngày khó đạt khoảng 7.500 lượt cần để thấy chênh 1 điểm % CTR; YouTube chấm theo tỷ lệ thời gian xem nên thực tế cần nhiều hơn). Sếp chọn "cả 2" mà chưa đủ thì đăng PA1, giữ PA2 trong kho cho lần sửa theo nguồn (R12). Skill `dang-tai` kiểm số 48 giờ trước khi bật.
- **Khi nào đổi thumbnail** (R12, v5.8, Sếp duyệt 2026-12-08; thay vế "CTR tổng" của luật cũ 10 tập đầu): đọc CTR **theo từng nguồn lưu lượng** (YouTube Studio → Nguồn lưu lượng) sau ít nhất 48 giờ; đổi khi **Trang chủ (Browse) ≥ 1.000 lượt hiển thị và CTR < 4%**, hoặc **Gợi ý (Suggested) ≥ 3.000 lượt hiển thị và CTR < 1%**. Ngưỡng tạm, hiệu chỉnh sau 10 tập của kênh (theo trung vị từng nguồn). Lý do: CTR tổng trộn nguồn có CTR rất khác nhau (đợt đầu: tổng 2,40%, Trang chủ 5,02%, Gợi ý 1,19%). Ngưỡng ở `core/config.yaml pack_v58.ctr_switch`. Nhịp sửa giữ mục 2.4 điểm 7.
- **Khi nào đổi tiêu đề**:
  - 10 tập đầu: theo cùng ngưỡng CTR từng nguồn như thumbnail (R12), mỗi lần đổi một thứ (đổi thumbnail trước).
  - Từ tập 11: đổi khi CTR thấp hơn trung vị của 10 tập gần nhất từ 30% trở lên, tính tương đối (ví dụ 5% xuống 3,5%).

### 2.4 Sửa tiêu đề và thumbnail sau khi đăng
Rút từ 6 lần đổi làm view/giờ tăng gấp đôi trở lên, là tương quan (`dataset-2.md` mục B). Áp dụng khi tiêu đề chạm ngưỡng đổi ở mục 2.3. Nếu Test & Compare đang chạy thì dừng thử trước rồi mới đổi, và không đổi thumbnail bằng tay lúc đang thử.

1. **Tên lên đầu, cắt phần thừa**: "Der österreichische Geländewagen, den …" (chiếc xe địa hình Áo mà…) đổi thành "Puch Haflinger: Der Geländewagen, …" (×5,2).
2. **Thay câu hỏi chung chung bằng chi tiết cụ thể**: "…– was geschah wirklich?" (chuyện gì thật sự đã xảy ra?) đổi thành "…: Das pinke Auto und die rätselhafte Spur nach Polen" (chiếc xe màu hồng và dấu vết bí ẩn tới Ba Lan) (×2,6).
3. **Thêm một mốc thời gian hoặc con số cụ thể**: "…Was geschah hier vor 51.000 Jahren?" (chuyện gì đã xảy ra ở đây 51.000 năm trước?) (×2,6).
4. **Treo tình huống, không nói luôn cái kết**: "Niemand wollte die störrische Eselin der Witwe. Dann stieg der Fluss über die Ufer" (không ai muốn con lừa cái bướng bỉnh của bà góa; rồi nước sông dâng tràn bờ) (×4,7).
5. **Ví dụ áp vào ngách mình** (giả định):
   - Trước: "Apollo 12: Was beim Start schiefging" (điều gì đã hỏng lúc phóng).
   - Sau: "Apollo 12: Zweimal vom Blitz getroffen – gerettet durch einen Schalter".
   - Áp cách 2 và 3: thay câu chung chung bằng chi tiết cụ thể, thêm con số.
6. **Thumbnail** (đổi khi CTR chạm ngưỡng ở mục 2.3; vẫn giữ giới hạn 6 từ và phép thử 1 giây ở mục 3.1 điểm 0 và 3; câu gợi tình huống không đặt trong ngoặc kép, trừ câu nói thật có nguồn): chữ ngắn hơn và to hơn; chuyển sang một câu hỏi hoặc một câu gợi tình huống; bỏ bớt chi tiết phụ.

7. **Nhịp sửa thumbnail sau đăng** (v5.5, MrBeast chốt 2026-12-07; tổng kết E001-E005, A8): chỉ sửa khi video đã đăng **ít nhất 48 giờ** (đủ lượt hiển thị để đọc CTR); mỗi lần sửa **tối đa 2 vòng** làm lại (mỗi vòng = một lượt nháp mới + chấm vidIQ), vẫn trình đúng 2 phương án theo mục 3.5. Hết 2 vòng chưa có cặp đạt ngưỡng vidIQ (mục 3.6 điểm 8) thì dừng và báo MrBeast; vòng thứ 3 chỉ khi MrBeast duyệt, ghi `log.md` của tập. Ghi **CTR ngày 7 và ngày 28 của cả 2 phương án** (skill `dang-tai` bước 4) vào `research/so-dong-goi.md`. Chưa có máy chặn nhịp này (MrBeast quyết 2026-12-08): người sửa ghi tay vào `log.md` của tập ngày đổi và vòng thứ mấy.

8. **Sửa tập cũ** (R14, v5.8): lấy CTR theo nguồn từng tập rồi áp R12. E001 không đụng. **E003 (Hubble) không làm lại thumbnail tới khi có số CTR theo nguồn chạm R12** (Sếp chốt 2026-12-08; ứng viên số 1 vì ảnh lệch lời hứa; hoặc khi MrBeast cho optin theo mục 3.6 điểm 5.6). E002 chỉ xét khi có số theo nguồn. E004 chờ đủ 48 giờ sau đăng. Làm lại thì theo luật v5.8 mục 3.7 (`thumb_layers.py optin`).

Mỗi lần chỉ đổi một thứ (tiêu đề hoặc thumbnail), rồi chờ 72 giờ mới đánh giá. Ghi lại lần đổi vào ghi chú của tập.

### 2.5 Không lặp chính mình
- Không đăng lại cùng một đề dưới tiêu đề gần giống, trừ khi có móc tin tức mới và góc khác hẳn. Lý do: dữ liệu ở mục 1 điểm 7 cho thấy view giảm dần qua mỗi lần lặp.
- Kể cả khi một khuôn vừa thắng lớn, vẫn giữ luật cách ít nhất 2 tập (mục 2.2), không phá lệ để ăn theo.
- Không ra ba tập liền cùng một kiểu chuyện (ví dụ ba tập "cái cuối cùng").
- Không dùng tiêu đề có dấu "|" (K9 hoặc dạng "[móc] | [Tên]") ở 2 tập liền nhau.

## 3. Thumbnail

> **Từ E009: đọc mục 3.8 trước.** Mục 3.8 (chuẩn bố cục E008, Sếp chốt 2026-12-11) **thay mọi điểm xung đột** ở mục 3.1-3.7 và mục 5: màu chữ, hình mờ, tỉ lệ chủ thể, góc dưới phải, mũi tên, từ khóa chủ đề, xoay vòng A/B/C. Người làm và người chấm (Carbon, GPT) không trượt thumbnail E009+ vì một điểm cũ mà mục 3.8 đã cho phép. Điểm không xung đột thì giữ nguyên.

### 3.1 Thông số và bố cục chung
0. **Phép thử 1 giây** (v5.2, Sếp chốt 2026-12-06, hiệu lực ngay, mọi tập; bắt buộc, làm trước mọi điểm khác):
   - Che tiêu đề, chỉ nhìn ảnh và chữ trên thumbnail ở cỡ nhỏ (168×94) trong 1 giây, người xem vẫn phải **biết video nói về gì** và **nhận ra ngay chủ thể**.
   - Chữ chứa ít nhất 1 **từ khóa chủ đề** người xem phổ thông hiểu (ví dụ Atombombe, Mondlandung, Rakete, Raumstation) hoặc tên riêng đã nổi tiếng (Apollo 13, Challenger). Tên mã chuyên môn ít người biết (Starfish Prime, Fishbowl) không được là từ khóa duy nhất. Con số hay ý trừu tượng đứng một mình („1.450 KM ZU SEHEN“, nhìn thấy từ cách 1.450 km) thì trượt.
   - Chủ thể ảnh nhận ra được: tên lửa, tàu, người, Trái Đất, Mặt Trăng, vụ nổ có hình dạng… Nền chỉ có mây, quầng sáng hay vệt mờ thì trượt.
   - Trượt là làm lại, dù điểm vidIQ cao (E002: P1c vidIQ 87, PA2n vidIQ 80 đều trượt, Sếp nhận xét 2026-12-06).
1. **Thông số file**:
   - Khung 1280×720, PNG hoặc JPG dưới 2 MB.
   - **Để trống góc dưới phải** (khoảng 220×90 px), vì YouTube đặt nhãn thời lượng ở đó.
2. **Nền là ảnh hoặc khung hình lưu trữ thật** (NASA, Cục Lưu trữ Mỹ, nguồn có giấy phép cho phép). Chỉnh màu tối và cắt còn một chủ thể chính. Vị trí chủ thể theo 3 biến thể ở mục 3.4.
   - **Thứ tự ưu tiên nền** (v4.9, MrBeast chốt 2026-12-06): (1) ảnh thật / tư liệu thật có giấy phép, ưu tiên đúng khung hình đã dùng trong video; (2) khi không có ảnh thật phù hợp: asset tạo qua 9router hoặc ảnh minh họa tách nền (ảnh thật hợp pháp tách nền, sa bàn, đồ họa dựng bằng code); (3) ảnh AI khác (mục 3.2).
   - Nền loại (2) và (3) **không được trông như ảnh chụp thật của một sự kiện cụ thể đến mức đánh lừa người xem** (vd giả một khoảnh khắc của sứ mệnh có thật như thể là ảnh chụp tại chỗ). Asset 9router ghi prompt + model trong `images.yaml` và `log.md` như minh họa trong video.
3. **Chữ chính**:
   - **Tối đa 6 từ** (v5.2, Sếp chốt 2026-12-06; đếm theo khoảng trắng); có từ khóa chủ đề theo điểm 0. Một cặp tương phản ("DREI MANN · EIN FILTER") vẫn được.
   - Từ khóa chủ đề được trùng tiêu đề (mục 2.3); ngoài từ khóa chủ đề không lặp chữ đã có trong tiêu đề.
   - **Mã kỹ thuật kèm chữ giải thích** (3b, Sếp chốt 2026-12-07): như mục 2.1 điểm 6b, „ALARM 1202“ chứ không để „1202“ một mình; máy chặn ở `thumb-offer` từ E006.
   - In hoa, cao tối thiểu 110 px. Chữ chiếm tối đa khoảng 30% diện tích.
   - Sau chữ phủ một lớp tối mờ từ 60% trở lên để chữ nổi trên ảnh sáng (Mặt Trăng, mây).
   - **Không mép cứng** (v5.1, Sếp nhận xét E002 PA1 2026-12-06, MrBeast chốt): ảnh nền trải toàn khung; lớp tối đặc khoảng 90-100% sau khối chữ rồi chuyển mượt sang trong suốt trên khoảng 25-35% chiều ngang, không thấy đường ranh; không dán ảnh cắt khung/mặt nạ tròn lên nền đen để lộ mép dọc. Mẫu `render_thumb.py` mặc định làm vậy (bố cục C `scrim`, A/B chuyển mượt ≥ 30%).
   - Font theo bộ áo của kênh. Bộ áo raumzeugen: một font duy nhất là Barlow Condensed ExtraBold (giấy phép OFL, dùng thương mại được), để nhận diện thống nhất. Video dùng font theo `craft-playbook.md` B.1 (tên chương cũng dùng Barlow Condensed).
4. **Màu** theo bộ áo của kênh; nghĩa giữ chung: chữ sáng cộng một màu nhấn, màu đỏ chỉ cho nguy hiểm hoặc con số mất mát. Bộ áo raumzeugen:
   - Trắng `#e9eef5` cộng một màu nhấn xanh băng `#8fd3ff`.
   - Đỏ `#ff5a4f` chỉ cho nguy hiểm hoặc con số mất mát.
   - Không dùng cam hay vàng, vì đó là màu nhận diện của Sternenakte và Tiefe & Ferne (**chỉ còn cho E001-E008; từ E009 mục 3.8 cho chữ vàng ở dòng nhấn**).
5. **Không có ô nhãn thời điểm** (v5.2, Sếp chốt 2026-12-06, hiệu lực ngay; thay "Dấu riêng: nhãn thời điểm" IBM Plex Mono của v4.x-v5.1):
   - Thumbnail không có ô ngày giờ chữ Mono (trông như slide). `render_thumb.py` chặn spec có `label`.
   - Năm hay ngày nào cần cho thông điệp thì nằm trong chữ chính và tính vào giới hạn 6 từ.
   - Nhận diện kênh trên thumbnail nhờ font Barlow Condensed, màu bộ áo và ảnh lưu trữ thật. Nhãn thời điểm **trong video** giữ nguyên theo `card-rules.md`.
6. **Ánh sáng và khoảng trống** (rút ra từ lần thử chấm bằng vidIQ, `research/packaging-2026-12-04/thumb-test.md`):
   - Chủ thể phải sáng. Chỉ làm tối phần nền phía sau chữ, không làm tối cả khung.
   - Chủ thể chiếm 45-55% khung.
   - Chân dung không làm nét quá tay. Ảnh độ phân giải thấp thì làm mềm nhẹ.
   - Chấm bằng `vidiq_score_thumbnail`. Điểm này chỉ đo kỹ thuật: độ nét, độ sáng, độ tương phản, chủ thể có rõ không. Nó **không dự báo view**: video thất bại (397 view) vẫn được 93 điểm, ngang video 335k.
     - **Dưới ngưỡng: bắt buộc sửa** lỗi kỹ thuật mà vidIQ chỉ ra. Ngưỡng ở mục 3.6 điểm 8: phương án 1 dưới 80; phương án 2 khác hướng rõ dưới 70 (từ E006); tối đa 2 lượt sửa mỗi phương án (mục 3.6 điểm 4).
     - **80-84**: xem nhanh các cảnh báo. Đạt bài thử cỡ nhỏ (điểm 7) thì cho qua.
     - **Từ 85 trở lên**: dừng, không tối ưu điểm thêm.
     - Không chỉnh ảnh lưu trữ thật cho giống ảnh AI (bão hòa màu, làm nét quá tay) chỉ để lấy điểm.
7. **Thử cỡ nhỏ**: thu thumbnail về 168×94 px rồi chuyển trắng đen. Phải nhận ra chủ thể và đọc được chữ chính trong 1 giây. Từ E007 kiểm thêm đa thiết bị (168 px giữa 5 đối thủ Đức, 360 px nền tối/sáng, 1280 px; mục 3.7 điểm 7).
8. **Câu nói thật trên thumbnail**. Đây là ngoại lệ của điểm 3 (số từ, cỡ chữ và kiểu viết):
   - Chỉ dùng khi tiêu đề **không** dùng K9.
   - Tối đa 6 từ, đặt trong ngoặc kép Đức „…“. Vẫn phải đạt phép thử 1 giây (điểm 0): câu nói hoặc chủ thể ảnh phải cho biết chủ đề.
   - Font Barlow Condensed ExtraBold Italic, cao tối thiểu 90 px.
   - Viết đúng chữ hoa và chữ thường theo chính tả Đức, không in hoa toàn bộ, để phân biệt câu nói với con số.
   - Áp đủ các điều kiện về nguồn, dịch, pháp lý và đạo đức của K9 (mục 2.2).

### 3.2 Được làm
- **Chân dung thật trong bối cảnh tư liệu lịch sử** (Zeitgeschichte, tức lịch sử đương đại) cho đề về con người.
  - Ảnh phải là ảnh NASA phạm vi công cộng hoặc ảnh có giấy phép rõ.
  - Với người còn sống, chỉ dùng ảnh trong bối cảnh sứ mệnh, không dùng ảnh đời tư.
- **Đồ họa quỹ đạo hoặc sơ đồ khoảng cách** (Remotion), khi chính con số là câu chuyện.
- **Ảnh AI**: chỉ dùng khi đã tìm mà không có ảnh thật có giấy phép.
  - Trước khi dùng AI, tìm theo thứ tự:
    1. Ảnh NASA chụp chung sứ mệnh.
    2. Ảnh RIA Novosti hoặc ảnh Liên Xô trên Wikimedia Commons đã gắn rõ CC BY hoặc CC BY-SA.
    3. Ảnh Bundesarchiv trên Commons (CC BY-SA 3.0 DE).
    4. Ảnh ESA giấy phép CC BY-SA 3.0 IGO (kể cả ảnh ESA có ghi DLR trong credit, ví dụ "ESA/DLR/FU Berlin").
  - Ảnh Roscosmos hoặc phim Liên Xô chưa rõ giấy phép thì **không dùng** (`footage-sources.md`).
  - Ảnh AI phải dựng một cảnh có thật.
  - **Không ghi chữ AI trên thumbnail** (Sếp chốt 2026-12-04, hiến pháp Điều 3 mục 9). Việc dùng ảnh AI ghi trong mô tả video.
  - Bật nhãn nội dung bị chỉnh sửa hoặc tổng hợp (altered/synthetic content) trong YouTube Studio khi ảnh dựng như thật một sự kiện có thật.
  - Không bao giờ ghi "ảnh thật" lên ảnh AI.
  - **Ảnh do `vidiq_refine_thumbnail` vẽ lại tính là ảnh AI** (v4.9, MrBeast chốt 2026-12-06): áp thứ tự nền ở mục 3.1 điểm 2 và điều cấm mặt người thật ở mục 3.3. Không chạy refine trên ảnh có mặt người thật. Được dùng gợi ý bố cục của refine để tự dựng lại thumbnail từ ảnh thật.
- **Không nhãn "Symbolbild" hay nhãn ảnh minh họa nào trên thumbnail** (v4.6, MrBeast chốt 2026-12-05 thay Sếp, thống nhất với việc bỏ nhãn minh họa trên hình từ E002; E001 giữ bản cũ). Thumbnail vẫn không được gây hiểu nhầm: ảnh nền khác vật hoặc khác năm với sự kiện chỉ dùng khi chữ trên thumbnail không khẳng định đó là chính sự kiện.
- **Ghi công ảnh CC** trong mô tả video, gồm đủ 4 ý:
  - Tác giả.
  - Nguồn.
  - Tên đầy đủ giấy phép kèm phiên bản (vd "CC BY 4.0"), **không link** (mô tả không có link nào, Sếp chốt 2026-12-06; sổ tay C.1 mục 11).
  - Ghi chú "bearbeitet" (đã chỉnh sửa), vì thumbnail nào cũng bị cắt, phủ tối, thêm chữ.

  Thiếu ghi công ở Đức có thể bị Abmahnung (thư cảnh cáo đòi bồi thường).
- **Ưu tiên ảnh nền thumbnail** theo thứ tự: phạm vi công cộng (NASA), CC0, CC BY. Chỉ dùng CC BY-SA khi không còn nguồn khác, vì giấy phép này kéo theo nghĩa vụ chia sẻ tương tự cho thumbnail thành phẩm.
- **Đề Liên Xô và Đông Đức**: được giữ chữ Kirin có sẵn trên ảnh. Không dùng cờ Liên Xô hoặc huy hiệu Đông Đức làm đồ họa trang trí.

### 3.3 Cấm
- **Logo kênh trên thumbnail** (Sếp chốt 2026-12-06): không đặt logo R lên thumbnail. Diện tích dành cho một chủ thể và ít chữ; avatar kênh đã nằm cạnh tiêu đề. Logo chỉ ở trong video, góc phải trên (hiến pháp Điều 7, sổ tay B.1).
- Vòng tròn đỏ quanh vật không có thật. Mũi tên chỉ vào khoảng trống.
- Khung tin giả: "EILMELDUNG" (tin khẩn), logo CNN, "LIVE".
- Đặt logo NASA hoặc ESA làm thành phần đồ họa.
  - Lý do: theo luật NASA, logo không được dùng để gợi ý NASA bảo trợ.
  - Logo sẵn có trên bộ đồ bay hoặc thân tàu trong ảnh lưu trữ thì được giữ.
- Ảnh không rõ giấy phép:
  - Ảnh ESA không gắn CC BY-SA 3.0 IGO (theo ESA Standard Licence, chỉ cho dùng phi thương mại).
  - Ảnh DLR hoặc ảnh khác gắn giấy phép NC hoặc ND (cấm thương mại, cấm sửa).
  - Ảnh trên trang NASA nhưng mục Credit ghi công ty hoặc nhiếp ảnh gia riêng (SpaceX, Boeing, hãng ảnh).
- Ảnh tĩnh từ phim truyện và diễn viên (Apollo 13 bản 1995, First Man, Gravity): có bản quyền, lại dễ gây hiểu sai sự thật.
- Câu trích bịa trong ngoặc kép. Câu trích thật phải có nguồn trong `facts.md`.
- Tông sốc/chết chóc (xác, lửa thiêu, đầu lâu, nổ cận cảnh, chữ TOT/TÖDLICH) và mặt người không phải chính câu chuyện hoặc nét mặt lệch lời hứa (v5.8, mục 3.7 điểm 2 và 5).
- **Mặt người thật do AI vẽ hoặc AI sửa** (v4.9, MrBeast chốt 2026-12-06), kể cả qua `vidiq_refine_thumbnail`. Người thật (phi hành gia, nhà khoa học, kỹ sư, chính khách…) chỉ xuất hiện trên thumbnail bằng ảnh thật có giấy phép (chỉnh màu, cắt, làm mềm nhẹ theo mục 3.1 điểm 6 thì được; không đổi nét mặt, biểu cảm, tuổi). Nhân vật minh họa không được giống một người thật cụ thể.
- Ghép mặt người đã chết với cảnh nổ hoặc lửa. Đề thảm họa có người chết thì dùng cảnh trước biến cố (bệ phóng, phi hành đoàn vẫy tay), không dùng cảnh nổ cận.
- Thiết bị sai thời đại, ví dụ ISS trong đề những năm 1960.
- **Ký hiệu Quốc xã trên thumbnail**:
  - Gồm chữ thập ngoặc, Sig-Runen (ký hiệu SS dạng rune), cờ Quốc xã.
  - Cấm tuyệt đối, kể cả khi ký hiệu nằm sẵn trong ảnh lưu trữ: phải cắt bỏ hoặc làm mờ.
  - Lý do: §86a StGB ở Đức và Verbotsgesetz (luật cấm hoạt động Quốc xã) ở Áo.
  - Chân dung Hitler cũng cấm trên thumbnail. Lý do ở đây không phải §86a mà là chính sách kiếm tiền của YouTube và hình ảnh kênh.
  - Trong video chỉ được dùng khi có ngữ cảnh phê phán.

### 3.4 Ba biến thể, xoay vòng
| Biến thể | Bố cục | Dùng khi |
|---|---|---|
| A. Vật thể | Tàu hoặc vật lệch về một bên, chữ ở phía còn lại | Câu chuyện về chiếc máy |
| B. Con người | Chân dung bên trái, chữ bên phải | Câu chuyện về người |
| C. Dữ liệu | Sơ đồ, quỹ đạo, con số lớn | Con số là cú lật |

**Từ E009 bỏ xoay vòng biến thể** (mục 3.8: một bố cục chuẩn, tập khác tập ở chủ thể, đồ họa chuyển đổi và câu hỏi). Với E001-E008: không dùng cùng một biến thể ở 2 tập liền nhau, tính theo phương án Sếp đăng (mục 3.5), hoặc phương án thắng Test & Compare khi Sếp chạy cả 2. Cả 2 phương án giao kho đều phải khác biến thể tập ngay trước cùng kênh, để Sếp đăng bản nào cũng đúng luật xoay vòng.

### 3.5 Hai phương án, Sếp chọn khi đăng (v5.0; v5.4 Sếp chốt 2026-12-06: không chờ Sếp chọn)
1. **Đúng 2 phương án mỗi tập** (quy trình ở skill `tao-thumbnail`):
   - **Phương án 1** là bản MrBeast khuyên: tốt nhất theo điểm vidIQ và bước đối chiếu nguyên tắc kênh.
   - **Phương án 2** là bản thay thế **khác hướng rõ**: khác chủ thể, bố cục (biến thể A/B/C) hoặc cảm xúc. Chỉ đổi màu, đổi chữ, đổi cỡ hay dời chữ thì không tính là khác hướng.
   - **Cả 2** qua đủ bảng đối chiếu nguyên tắc kênh (`tao-thumbnail` mục 5) và đủ cổng (Carbon `thumbnail`, GPT `thumbnail-gpt`, ngưỡng vidIQ theo mục 3.6 điểm 8 hoặc cờ "chưa chấm vidIQ" theo mục 5 điểm 6). Bản trượt không được đem trình làm "phương án 2 cho đủ".
2. **Trình 2 phương án, không hỏi, không chờ** (v5.4): `status.py thumb-offer` khóa cặp (mã băm), soạn `goi-dang/thumb-chon.md` và ảnh ghép `goi-dang/thumb-chon.jpg` (2 ảnh, chữ trên ảnh kèm nghĩa tiếng Việt, điểm vidIQ, lý do, **phương án 1 là bản khuyên**). MrBeast báo Sếp trong báo cáo tập; không đăng câu hỏi chờ trả lời. **Sếp tự chọn khi đăng** (skill `dang-tai`); chọn "cả 2" thì chạy Test & Compare.
3. **Giao kho cả 2** (cổng máy): điều kiện đủ là đã `thumb-offer` đúng 2 phương án, ảnh ở `goi-dang/thumb/` đúng mã băm lúc trình, cả 2 qua cổng (Carbon `thumbnail`, GPT `thumbnail-gpt` ĐẠT) và **có điểm vidIQ trong tên** (điểm 6). Khi đó `deliver.py` giao cả 2 file lên kho Drive với tên v5.3, sổ kho ghi "Thumbnail: 2 phương án (PA1 khuyên), Sếp chọn khi đăng"; `deliver.py published` không chờ lựa chọn. Thiếu điểm vidIQ thì thumbnail giữ ở máy tới khi chấm (`deliver.py thumb`). **Lựa chọn của Sếp không bắt buộc**: nếu Sếp có chọn, `status.py thumb-choice` ghi vào `qa/thumb_choice.json`, ô `thumb_choice` của `qa/signoff.json`, phiếu `goi-dang/thumb-phieu.md`, `log.md`; chọn trước khi giao thì `deliver.py` chỉ giao bản được chọn, chọn sau khi giao thì kho giữ nguyên cả 2.
4. **Dọn** (luật cứng 13): khi đủ điều kiện ở điểm 3, `prune.py` xóa nháp có ô `rejected:` (`thumb-nhap/nhap.yaml`) và ảnh mẫu tải về, ghi `log.md` trước khi xóa (tên file, nguồn, lý do), dòng `nhap.yaml` giữ với `deleted:`. **2 bản đã trình không bao giờ bị xóa** trước khi giao, trừ khi Sếp có ghi lựa chọn: khi đó bản không được chọn bị xóa ở máy (ghi `log.md` trước, `deleted:` trong `qa/thumb_choice.json`). Chưa `thumb-offer` thì `prune.py` không xóa gì của thumbnail. Ý của bản bị loại vẫn nằm trong phiếu để dựng lại khi cần (mục 2.4).
5. Áp từ: mọi tập chưa giao thumbnail vào kho tính từ 2026-12-06 (máy: `core/config.yaml` `thumb_choice.from: 2`); v5.4 hiệu lực ngay, tập đang làm nhận qua `status.py upgrade-core`. Tập chạy trên `core_ver` cũ: xem `docs/decisions.md` ngày 2026-12-06 (luật v5.0, v5.4).
6. **Tên file mang điểm vidIQ và nghĩa tiếng Việt** (v5.3, Sếp chốt 2026-12-06, hiệu lực ngay, mọi tập từ E002):
   - Ở máy: `goi-dang/thumb/PA<n>-<mô tả ngắn>-vidiq<điểm>-vi-<nghĩa tiếng Việt không dấu, nối gạch ngang>.jpg`; trên kho: `<mã tập>_thumb_` + cùng tên (ví dụ `E002_thumb_PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg`, `E002_thumb_PA2-atombombe-strahlung-vidiq81-vi-bom-nguyen-tu-buc-xa-quanh-trai-dat.jpg`). Áp cho cả 2 phương án đã trình và giao kho. Điểm là `vidiq_score_thumbnail` mới nhất đúng bản ảnh đó, làm tròn số nguyên. Nghĩa là nghĩa tiếng Việt của chữ trên ảnh (phần trong ngoặc của `--text1/--text2` ở `thumb-offer`, hoặc `--vi1/--vi2`).
   - Máy tự đặt: `status.py vidiq` chèn điểm ngay khi ghi (chấm lại thì thay số), `status.py thumb-offer` chèn nghĩa (thiếu nghĩa thì chặn) trước khi trình, `deliver.py` đặt tên trên kho từ điểm đã ghi và nghĩa trong `qa/thumb_choice.json`. Phần nào chưa có thì không chèn.
   - **Thumbnail chưa có điểm vidIQ không vào kho**: `deliver.py` giao video và gói chữ, giữ thumbnail ở máy (sổ kho ghi "THUMBNAIL CHƯA VÀO KHO: chưa có điểm vidIQ"); `deliver.py thumb` và `deliver.py published` bị chặn tới khi có điểm.

### 3.6 Thumbnail ghép layer AI (v5.7, Sếp duyệt 2026-12-08; áp từ E006)
Quy trình ở skill `tao-thumbnail` mục 3A; máy `core/scripts/thumb_layers.py`, ngưỡng ở `core/config.yaml` khối `thumb_layers`.
1. **Ảnh ghép từ nhiều layer**: nền, chủ thể, không khí / ánh sáng, hình mờ. Layer AI render qua 9router (`cx/gpt-image-2.6-sunburst`, vai tạo ảnh AI của phân vai v5; Opus viết ý đồ + prompt, người chạy máy gọi, GPT soi). Thứ tự lớp cố định: nền → không khí phía dưới → gradient tối trái → hình mờ → chủ thể → không khí phía trên → chữ. **Phần chữ giữ nguyên luật hiện tại**: ≤ 6 từ và phép thử 1 giây (mục 3.1 điểm 0, 3), mã kỹ thuật kèm chữ giải thích (3b), tên file kèm điểm vidIQ + nghĩa tiếng Việt (mục 3.5 điểm 6), đúng 2 phương án (3.5), không logo (3.3).
2. **Bố cục**: bên trái tối để đặt chữ; phía sau khối chữ có **một hình mờ** (nhoè mạnh, độ đậm thấp, không tranh với chữ) nhưng chữ vẫn đủ tương phản; lớp tối chuyển gradient mượt sang phải, **không chia cứng 2 nửa** (giữ luật v5.1 mục 3.1 điểm 3).
3. **Lên plan từ video viral trước khi tạo layer**: mẫu lấy qua vidIQ, cùng ngách, tiếng Đức, video dài, từ 100.000 view (ít nhất 3 mẫu); phân tích bố cục và màu từng mẫu, rút nguyên lý, ghi mỗi phương án mượn gì từ mẫu nào (`goi-dang/thumb-plan.yaml`). Không chép phong cách kênh khác (mục 3.1 điểm 4, hiến pháp Điều 3 mục 8).
4. **QC tối đa 2 lượt mỗi phương án** (mỗi lượt = sửa + chấm vidIQ). Hết 2 lượt chưa đạt ngưỡng thì đổi hướng phương án (phương án mới tính lại từ lượt 1) hoặc báo MrBeast; lượt thứ 3 cho cùng một phương án chỉ khi MrBeast duyệt.
5. **Điều kiện** (trượt một điều là loại, dù điểm vidIQ cao):
   1. **Chủ thể ưu tiên ảnh thật NASA tách nền** (hoặc ảnh thật có giấy phép khác theo mục 3.2). Chủ thể AI chỉ khi không có ảnh thật đủ tốt, phải có ảnh/bản vẽ tham chiếu trong prompt và **GPT soi đúng chi tiết** ĐẠT (đúng tàu, đúng phiên bản), ghi đã tìm ảnh thật ở đâu.
   2. **Không tạo mặt người thật bằng AI**: người thật chỉ bằng ảnh thật; layer AI chỉ được có dáng người xa, bóng lưng, kính mũ phản chiếu (mục 3.3).
   3. **Không vẽ cảnh chưa từng xảy ra**: mọi layer cộng lại phải là một cảnh có thật (đúng vật, đúng lúc, đúng nơi theo `facts.md`); góc nhìn minh họa của sự kiện có thật thì được, ghép hai vật chưa từng ở cạnh nhau thì không. Layer AI dựng sự kiện ghi `facts`; cả ảnh ghi một dòng `scene_note` lý do.
   4. **Máy kiểm tương phản vùng chữ**: tỉ lệ tương phản giữa màu chữ và điểm sáng nhất (p95) của nền dưới chữ ≥ 4,5; nền dưới chữ đủ tối và đủ êm (hình mờ không tranh chữ); không bước nhảy độ sáng (không chia 2 nửa); góc dưới phải trống.
   5. **Plan từ vidIQ** như điểm 3.
   6. **Áp từ E006**. E001-E005 giữ nguyên thumbnail đã giao, **trừ tập CTR thấp** làm lại thumbnail sau đăng (mục 2.4): khi đó MrBeast cho áp luật này (`thumb_layers.py optin <mã> --reason "…"`).
6. **Nguồn gốc từng layer**: mỗi layer khai `origin` (real, real_cutout, nasa3d, ai, code), nguồn + giấy phép (ảnh thật) hoặc prompt + model (AI); máy ghi báo cáo `<ảnh>-layers.json`. Layer AI vẫn theo mục 3.2 (không chữ AI trên thumbnail, ghi việc dùng AI ở mô tả video, bật nhãn nội dung tổng hợp khi ảnh trông như thật một sự kiện có thật).
7. Mục 3.1 điểm 2 (thứ tự nền) đọc theo luật này: **nền** là layer 9router (luật sa bàn 2026-12-07), **chủ thể** theo điểm 5.1; khung hình tư liệu đã dùng trong video vẫn được làm chủ thể hoặc hình mờ.
8. **Ngưỡng vidIQ** (thay luật v4.9 "mọi phương án ≥ 80" từ E006): **phương án 1 ≥ 80**; **phương án 2 ≥ 70** khi khác hướng rõ (khác chủ thể, bố cục hoặc cảm xúc theo mục 3.5 điểm 1; khai ở `thumb-offer --khac2`); phương án 2 không khác hướng rõ thì vẫn cần ≥ 80. E001-E005 (trừ tập đã optin) giữ ngưỡng 80 cho mỗi bản.

### 3.7 Thumbnail theo dữ liệu thắng/thua (v5.8, Sếp duyệt 2026-12-08; áp từ E007)
Căn cứ `research/thumb-title-rules-2026-12-08/report.md` (62 video thắng ≥ 100.000 view, 42 đối chứng < 10.000 view). Độ tin từng luật ghi trong báo cáo; phần lớn là thấp, nên đây là mặc định, không phải chân lý. Áp từ E007 (tập đầu chưa làm thumbnail; `core/config.yaml pack_v58.thumb_from`); E006 trở về trước giữ thumbnail đã ĐẠT, tập cũ làm lại thì theo mục 2.4 điểm 8. Mọi luật mục 3.1-3.6 giữ nguyên (2 phương án, PA1 vidIQ ≥ 80, PA2 ≥ 70 khi khác hướng rõ, ghép layer, không logo, tên file kèm điểm).
1. **Số từ** (R1): khuyên **2-4 từ** chữ chính; trần 6 giữ (mục 3.1 điểm 3). Dùng 5-6 từ chỉ khi phần thêm là bằng chứng hoặc chữ giải thích bắt buộc (điểm 3b). Máy: `check_title.py --thumb` và `thumb_layers.py` cảnh báo 5-6 từ, chặn > 6.
2. **Không tông sốc hoặc chết chóc** (R2a, tín hiệu bền nhất: mã mù W3 18% so với L 55%): không phô xác, lửa thiêu, đầu lâu, nổ cận cảnh, mặt hoảng sợ, chữ chết chóc ("TOT" – chết, "TOD" – cái chết, "TÖDLICH" – chết người, "LEICHEN" – thi thể, "VERBRANNT" – cháy rụi). Không đưa "GRUSELIG" (rùng rợn) vào danh sách cấm (video Pluto thắng dùng cho cảnh lạ). Đề có người chết vẫn kể tôn trọng (hiến pháp Điều 3 mục 5). Máy: `check_title.py --thumb` và `thumb_layers.py` **cảnh báo** từ trong `pack_v58.thumb_tone_warn`; GPT 6.2 sol hỏi "ảnh có phô chết chóc, lửa, nổ không?" (LOẠI khi có).
3. **Ưu tiên điều lạ có thật** (R2b): mời nhìn một điều lạ có thật (cảnh hiếm, vật bất thường, câu hỏi cụ thể, ví dụ "WARUM UNSCHARF?" – sao lại mờ?). `goi-dang/thumb-plan.yaml` ghi ô **`cam_xuc: {PA1: …, PA2: …}`** mỗi phương án một giá trị `ky_thu` (kỳ thú, điều lạ có thật, ưu tiên) | `to_mo` (tò mò) | `cang_thang` (căng thẳng không phô chết chóc); `soc`, `chet_choc` bị chặn.
4. **Một chủ thể** (R3): một chủ thể chính; tránh ghép nhiều ô hay chia đôi; muốn so trước/sau thì dùng ô nhỏ trong ảnh. Máy: spec ghép layer có hơn 1 layer `subject` thì chặn, trừ khi khai `subject_group` (các layer là một cụm chủ thể). GPT hỏi "mắt dừng ở đúng một chủ thể không?"
5. **Mặt người** (R4): chỉ khi người đó **là chính câu chuyện**, **ảnh thật**, và **nét mặt khớp lời hứa** tiêu đề (lỗi E003: mặt không khớp lời hứa). Layer `people: face` phải có `face_note`; mặt người AI vẫn cấm (mục 3.3, 3.6 điểm 5.2). GPT soi.
6. **Con số** (R5): không mặc định đặt số; **tối đa 1 con số**, chỉ khi chính con số là điều lạ (khai `number_note` trong spec). Máy: > 1 con số thì `thumb_layers.py` chặn, `check_title.py` cảnh báo.
7. **Kiểm đa thiết bị** (R11, mở rộng mục 3.1 điểm 7): `thumb_layers.py render` ghi thêm `<ảnh>-devices.jpg`: ô 168×94 đặt giữa **5 thumbnail đối thủ tiếng Đức** cùng đề (khai `doi_thu: [{id, file}]` trong `thumb-plan.yaml`, ảnh tải về `research/thumb-mau/` hoặc `goi-dang/`), ô 360 px trên nền tối và nền sáng, ô 1280 px (TV). Thiếu 5 đối thủ thì chặn. Người làm và GPT trả lời 2 câu: nhận ra chủ thể không, đọc được chữ không.
8. **vidIQ** (R10): điểm vidIQ giữ làm sàn kỹ thuật như mục 3.6 điểm 8 (chưa có bằng chứng nó dự báo video thắng); không đổi ngưỡng.

### 3.8 Chuẩn bố cục E008 (v6.0, Sếp chốt 2026-12-11; áp từ E009, dùng ngay để làm lại thumbnail E009)
Căn cứ: 4 thumbnail triệu view Sếp gửi (kênh kể chuyện bản đồ) và 2 thumbnail E008 Sếp chốt (`E008_roman-teleskop/goi-dang/thumb/PA1-warum-spione…`, `PA2-spiegel-roman…`). Học bố cục và cách dẫn mắt, không chép hình, chữ hay bản đồ của họ. Quy trình ở skill `tao-thumbnail` mục 3C; máy `thumb_layers.py` (`core/config.yaml thumb_e008`).
1. **Hai vùng bất đối xứng, đọc ra trong 1 giây**:
   - **Bên phải (khoảng 35-40% chiều ngang)**: 1 chủ thể chính cỡ lớn, **ảnh thật NASA/ESA tách nền** sắc nét, ánh sáng nổi hẳn khỏi nền, **tràn sát mép trên và dưới**. Không mặt người AI, không vẽ cảnh chưa xảy ra. Giấy phép theo mục 3.3 (ESA chỉ CC BY-SA 3.0 IGO). Dự phòng chủ thể AI khi không có ảnh thật vẫn theo đủ điều kiện mục 3.6 điểm 5.1.
   - **Bên trái-trên (khoảng 60% chiều ngang)**: đồ họa cho thấy sự chuyển đổi, hướng đi hoặc quy mô bằng hình khối tương phản mạnh, **mũi tên trắng dày** (cong hoặc thẳng), kèm mốc năm hoặc nhãn cực ngắn đọc được ở 168 px.
   - Cặp **(đồ họa + mũi tên bên trái-trên) và (chủ thể thật bên phải)** là một đường dẫn mắt có chủ đích: **không** tính là "2 điểm nhìn" (R3) hay "mũi tên chỉ vào khoảng trống" (mục 3.3) khi mũi tên đi tới vùng đích của sự chuyển đổi (bầu trời, nền sao, khung so sánh).
2. **Hook text ở góc DƯỚI-TRÁI** (không bao giờ đặt chữ ở góc dưới phải, nơi nhãn thời lượng che):
   - **2 dòng**, câu hỏi tò mò cực ngắn (hoặc mệnh đề ngắn gợi tò mò rất mạnh), **IN HOA**, chữ dày không chân (Barlow Condensed ExtraBold), **viền đen và đổ bóng chắc** trên lớp tối mềm.
   - **Dòng 1 nhỏ hơn, màu trắng `#FFFFFF`**. **Dòng 2 to hơn, màu vàng rực `#FFD400` / `#FFC800`** (được phối vàng + trắng).
   - **Chữ vàng/cam được phép** trên thumbnail (gỡ lệnh cấm ở mục 3.1 điểm 4 và `bo-ao.md`); đây không bị coi là chép bảng màu của đối thủ. Nhãn đồ họa và khối hình được dùng màu tương phản mạnh. Chữ, nhãn và đồ họa **trong video** giữ nguyên màu bộ áo.
   - Lớp tối: không bắt buộc đạt mức 60% khi nền dưới chữ đã tối; máy đo tương phản (≥ 4,5), độ êm và độ tối vùng chữ. Chiều cao chữ ≥ 100 px ở dòng 1, dòng 2 to hơn.
3. **Điểm cũ được thay**:
   - **Góc dưới phải**: không đặt chữ hay chi tiết quan trọng; thân chủ thể lớn chạm góc đó thì **hợp lệ**.
   - **Hình mờ** (mục 3.6 điểm 1-2): không bắt buộc (tối đa 1). Gradient và lớp tối chỉ cần đủ cho chữ.
   - **Chủ thể 45-55% khung** (mục 3.1 điểm 6): thay bằng mức ở điểm 1.
   - **Từ khóa chủ đề trong chữ** (mục 3.1 điểm 0, 3): phép thử 1 giây xét **cả ảnh + đồ họa + chữ**; chữ không bắt buộc chứa từ khóa khi chủ thể và đồ họa đã cho biết chuyện gì. Cộng hưởng tiêu đề, không lặp nguyên văn cụm dài của tiêu đề (`check_title.py --e008`: lỗi khi lặp ≥ 3 từ liền).
   - **Xoay vòng biến thể A/B/C** (mục 3.4): bỏ từ E009. `thumb-offer` vẫn ghi `--bien1/--bien2` để theo dõi.
   - Luật chữ đáy 40 px, chủ thể cách đáy 180 px (`card-rules.md` mục 8) là luật **khung video**, không áp cho thumbnail.
4. **Giữ nguyên** (v5.8 và trước đó): hook khuyên 2-4 từ, trần 6 từ; không tông sốc/chết chóc; ưu tiên điều lạ có thật; không mã kỹ thuật trơ; một chủ thể; mặt người theo R4; không logo; không chữ nguồn, không nhãn AI; đúng vật, đúng thời đại, đúng giấy phép; kiểm đa thiết bị; plan từ video mẫu vidIQ; QC tối đa 2 lượt mỗi phương án.
   - **Con số** (kể cả mốc năm, số trên đồ họa) phải đúng sự thật, có trong `facts.md` và **xuất hiện trong 60 giây đầu video**; không đạt thì dùng nhãn sự vật hay tên sứ mệnh (E008 PA2 đổi `100×` thành `ROMAN`). Chữ hook tối đa 1 con số (R5).
5. **Vẫn đúng 2 phương án khác hướng rõ, cả 2 theo chuẩn này** (PA1 khuyên, PA2 đối chiếu): khác ít nhất một trong đồ họa chuyển đổi, chủ thể, câu hỏi/cảm xúc. **Từ E011+ (v6.1, Sếp chốt 2026-12-13)**: **PA1 (bản khuyên) bắt buộc dùng đúng Hook text Sếp đã chốt ở Bước 2** (không tự ý đổi chữ khác nếu chưa báo Sếp); nếu Sếp chốt cả hook text cho PA2 thì bám đúng, còn nếu Sếp chỉ chốt 1 hook text cho tập thì PA2 tạo hướng bổ trợ khác rõ đúng chuẩn E008 — vẫn giữ nguyên luật **giao kho đủ cả 2 phương án không chờ Sếp duyệt lại ảnh thumbnail** (Sếp tự chọn khi đăng). Dùng chung bố cục, nền hay chủ thể là được. Ngưỡng vidIQ và tên file giữ nguyên (mục 3.5 điểm 6, 3.6 điểm 8): tên mang nghĩa tiếng Việt và `vidiq<điểm>`; hết credit thì làm theo v5.3 (cờ "chưa chấm vidIQ", chấm bù trước khi đăng).

## 4. Từ khóa tiếng Đức hay dùng
| Từ | Nghĩa | Ghi chú |
|---|---|---|
| die Raumfahrt | ngành du hành vũ trụ | Từ chung, ít người tìm |
| der Weltraum / das Weltall / das All | vũ trụ | "ins All" = lên vũ trụ |
| die Mondlandung | cuộc đổ bộ Mặt Trăng | |
| die Mondfähre | tàu đổ bộ Mặt Trăng | Không viết "Mondmodul" |
| die Raumsonde | tàu thăm dò | |
| die Raumstation | trạm vũ trụ | |
| der Kosmonaut / der Astronaut | phi hành gia Liên Xô / Mỹ, châu Âu | |
| das Unglück | tai nạn, thảm họa | Trung tính, tôn trọng |
| die Katastrophe / das Desaster | thảm họa | Mạnh, hợp video tổng hợp; từ E008 kèm chi tiết cụ thể, máy cảnh báo (mục 2.1 điểm 14) |
| die Tragödie | bi kịch | Hợp đề có người chết |
| beinahe / fast gescheitert | suýt thất bại | Kiểu chuyện thắng nhiều nhất |
| die Rettung / gerettet durch | sự giải cứu / được cứu nhờ | |
| der/die/das letzte … | … cuối cùng | Chia theo giống danh từ |
| der Funkspruch / das Signal | bức điện vô tuyến / tín hiệu | |
| verschollen / überlebt | mất tích / sống sót | |
| der Wettlauf ins All | cuộc đua vào vũ trụ | |
| der Kalte Krieg | Chiến tranh Lạnh | 12,6k lượt tìm/tháng |
| DDR, DLR, ESA, Spacelab, „erster Deutscher im All“ | góc DACH | Neo cho K7 |
| Originalaufnahmen | tư liệu gốc | Lời hứa chính của kênh. Tránh "echte Aufnahmen" (chữ ký của Tiefe & Ferne) |
| was wirklich geschah | điều thật sự đã xảy ra | Dùng hạn chế |
| das Geheimnis / das Rätsel | bí mật / bí ẩn | Chỉ dùng khi video có lời giải |

## 5. Danh sách kiểm trước khi đăng
0. **Góc kể** (30 tập đầu): đề đạt ít nhất 1 trong 3 điều kiện ở mục 0:
   - Tên neo đủ lớn.
   - Móc DACH gắn với một biến cố cụ thể.
   - Thiên thể quen thuộc (Mặt Trăng, các hành tinh, Pluto) cộng tư liệu hiếm hoặc câu móc mạnh.

   Không chép công thức câu chữ của kênh khác. Không lặp đề hay khuôn của chính mình (mục 2.5).
1. **Độ dài**: tiêu đề 45-70 ký tự (75 nếu có hậu tố tư liệu gốc). Tên riêng hoặc danh xưng neo (mục 2.1 điểm 2) nằm trong 40 ký tự đầu. Với K9 hoặc dạng "[móc] | [Tên]": phần trước dấu "|" dài tối đa 38 ký tự.
2. **Từ ngữ**:
   - Không có từ cấm. Không in hoa cả từ, trừ viết tắt. Mạo từ đúng giống.
   - Khuôn có "Warum" hoặc "wirklich" phải trả lời được bằng một câu lấy từ `facts.md`.
3. **Lời hứa**: mỗi lời hứa và con số ở tiêu đề và thumbnail đều khớp `facts.md` và được trả trong video. Con số xuất hiện trong 60 giây đầu.
4. **Xoay vòng** (tính trong cùng kênh): khuôn tiêu đề khác 2 tập trước. Biến thể thumbnail khác tập ngay trước.
5. **Hình**:
   - Thumbnail dùng ảnh thật có giấy phép đã ghi vào bảng nguồn.
   - Ảnh CC đã ghi công trong mô tả video: tác giả, nguồn, tên đầy đủ giấy phép kèm phiên bản (không link, sổ tay C.1 mục 11), ghi chú "bearbeitet".
   - Không có ảnh phim truyện.
   - Nền theo thứ tự mục 3.1 điểm 2; nền 9router, minh họa hay AI không trông như ảnh chụp thật của một sự kiện cụ thể đến mức đánh lừa.
   - Nếu dùng AI (kể cả ảnh `vidiq_refine_thumbnail`): đã ghi lý do, không có chữ AI trên thumbnail, đã ghi trong mô tả video, đã bật nhãn nội dung tổng hợp khi chính sách yêu cầu.
   - Không có mặt người thật do AI vẽ hoặc sửa; nhân vật minh họa không giống người thật cụ thể (mục 3.3).
   - Không có nhãn "Symbolbild" hay nhãn minh họa. Nếu ảnh nền khác vật hoặc khác năm với sự kiện: chữ trên thumbnail không khẳng định đó là chính sự kiện.
6. **Kỹ thuật**:
   - Thumbnail đạt **phép thử 1 giây** (mục 3.1 điểm 0), qua thử 168×94 px và trắng đen. Chữ tối đa 6 từ, có từ khóa chủ đề, không có ô nhãn thời điểm. Góc dưới phải để trống.
   - Điểm `vidiq_score_thumbnail` đạt ngưỡng mục 3.6 điểm 8 (từ E006: phương án 1 ≥ 80, phương án 2 ≥ 70 khi khác hướng rõ; E001-E005 theo luật v4.9: mỗi bản ≥ 80). Hết credit vidIQ: báo MrBeast nạp thêm, không tự bỏ qua (2026-12-05).
   - **Thiếu credit vidIQ** (v4.9, MrBeast chốt 2026-12-06; v5.3: **video** vào kho, **thumbnail chưa vào kho tới khi có điểm**, mục 3.5 điểm 6): tập được xong và vào kho với cờ **"chưa chấm vidIQ"** (`status.py vidiq <mã> --pending --reason "…"`; ghi trong phiếu thumbnail, `log.md`, `qa/signoff.json` và cột Ghi chú của `docs/kho.md`). **Bắt buộc chấm bù trước khi đăng** (skill `dang-tai`); dưới ngưỡng (mục 3.6 điểm 8) thì làm lại thumbnail trước khi đăng. Lượt chấm thật dưới ngưỡng làm cờ mất hiệu lực.
7. **Đề nhạy cảm**: đề có người chết hoặc dính Quốc xã đã qua mục 2.1 (7), (8) và mục 3.3. Câu trích (K9 hoặc trên thumbnail) đã qua điều kiện của K9.
7b. **Luật v5.8** (mục 3.7, từ E007; tiêu đề từ E008): chữ 2-4 từ (≤ 6), không tông sốc/chết chóc, `cam_xuc` trong plan, một chủ thể, mặt người chỉ khi là chuyện, ≤ 1 con số; đã xem tờ `-devices.jpg` (168 px giữa 5 đối thủ, 360 px tối/sáng, 1280 px); tiêu đề không dựa nhãn thảm họa (mục 2.1 điểm 14).
8. **Hai phương án thumbnail** (v5.4, mục 3.5): đã trình đúng 2 phương án (cả 2 qua đủ bước đối chiếu nguyên tắc kênh và cổng, có điểm vidIQ trong tên); kho có cả 2 (hoặc bản Sếp đã chọn nếu Sếp chọn trước khi giao); Sếp chọn 1 bản lúc đăng. Test & Compare chỉ khi Sếp chọn "cả 2".
