# Gói phiên Opus: dong-goi · E008
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **6,520 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 119 |  |
| Trạng thái | 499 |  |
| Brief | 893 |  |
| Tư liệu (footage.yaml tóm tắt) | 0 | chưa có |
| Luật tiêu đề/thumbnail | 5,009 |  |

## Đề đã duyệt
- topic: Nancy Grace Roman: das Weltraumteleskop mit dem Spiegel eines US-Geheimdienstes
- length_group: 22-26
- skin: raumzeugen
- title_approved: Nancy Grace Roman: Warum ein Geheimdienst sein Teleskop verschenkte
- title_approved_by: Sếp, 2026-12-10, qua MrBeast task_b1b049fd7d9e
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Trạng thái
E008_roman-teleskop: bước 2-tu-lieu, bộ áo raumzeugen, can_sep=False 
| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |
|---|---|---|---|---|---|
| promise | CHƯA: chưa chấm | /- |  |  |  |
| facts | CHƯA: chưa chấm | /- |  |  |  |
| script-machine | CHƯA: chưa chấm | /- |  |  |  |
| script | CHƯA: chưa chấm | /3 |  |  |  |
| voice-machine | CHƯA: chưa chấm | /- |  |  |  |
| voice | CHƯA: chưa chấm | /3 |  |  |  |
| plan-lint | CHƯA: chưa chấm | /- |  |  |  |
| sheet | CHƯA: 1 cảnh chưa duyệt ở bản hiện tại | /2 |  |  |  |
| audio-master | CHƯA: chưa chấm | /- |  |  |  |
| render-check | CHƯA: chưa chấm | /- |  |  |  |
| final | CHƯA: chưa chấm | /3 |  |  |  |
| meta | CHƯA: chưa chấm | /- |  |  |  |
| package | CHƯA: chưa chấm | /- |  |  |  |
| thumbnail | CHƯA: chưa chấm | /3 |  |  |  |
| thumbnail-gpt | CHƯA: chưa ĐẠT: (chưa có thumbnail) | /- |  |  |  |
| thumbnail-vidiq | CHƯA: chưa chấm | /- |  |  |  |

tư liệu thật None (video thuần None, ảnh/tài liệu gốc None), None cảnh, thẻ None, ảnh AI {'ki': 0, 'illustration': 0}, điểm cuối None, chi phí {'tts_chars': 0, 'images': 0, 'vidiq_calls': 0, 'gpt_calls': 0, 'gemini_calls': 2}
Còn thiếu để chốt: promise, facts, script-machine, script, voice-machine, voice, plan-lint, sheet, audio-master, render-check, final, meta, package, thumbnail, thumbnail-gpt, thumbnail-vidiq
Thumbnail (v5.4, 2 phương án): chưa thumb-offer

## Brief
# Đầu bài E008 (chép từ yêu cầu của MrBeast 2026-12-10; Opus viết lại thành brief ở bước 3b)
Đề: Nancy Grace Roman Space Telescope (kính thiên văn Nancy Grace Roman của NASA).
Tiêu đề Sếp đã duyệt: „Nancy Grace Roman: Warum ein Geheimdienst sein Teleskop verschenkte“.
Nhóm độ dài 22-26 phút. Sàn tư liệu thật ≥ 75% cả tập và 6 phút đầu.

## Điểm sự thật bắt buộc kiểm chéo (kiểm tới nguồn gốc, ghi mâu thuẫn)
1. Bàn giao: NRO đề nghị 01/2011, NASA nhận 08/2011, công bố 04/06/2012 (không nói gọn "tặng năm 2012").
2. Phần cứng được tặng: hai cụm quang học/gương 2,4 m chưa dùng kèm phụ tùng cho cụm thứ ba; đã tháo điện tử và cảm biến; chưa từng bay.
3. Chiếc gương thứ hai: Wikipedia (dẫn NYT 29/08/2026) ghi NRO đã đòi lại và NASA đã trả; Space.com ghi NASA vẫn giữ. Phải đối chiếu bài NYT 29/08/2026.
4. Gốc chương trình: giới phân tích nêu KH-11 Block III hoặc Future Imagery Architecture; không khẳng định một chương trình.
5. Suýt bị hủy: đề xuất ngân sách FY2019 và bản nháp FY2026 đề xuất cắt, Quốc hội khôi phục; không nêu con số lần hủy nếu không có nguồn.
6. Trường nhìn (Blickfeld) ít nhất 100 lần Hubble; KHÔNG phải nhìn xa hơn hay nét hơn 100 lần.
7. Phóng 30/08/2026; công bố bộ ảnh đầu 07/12/2026 (7 ảnh, lớn nhất 10 gigapixel, khảm trung tâm Ngân Hà 28 trường nhìn, 300 triệu sao).
8. Móc Đức: Viện Max-Planck về Thiên văn (Heidelberg): kiểm tới nguồn gốc phần đóng góp cụ thể trước khi đưa vào kịch bản.

## Nguồn khởi đầu đã biết
- https://science.nasa.gov/mission/roman-space-telescope/first-images/
- https://science.nasa.gov/mission/roman-space-telescope/
- https://en.wikipedia.org/wiki/Nancy_Grace_Roman_Space_Telescope
- https://www.space.com/astronomy/from-spy-satellite-to-space-telescope-the-unlikely-origins-of-nasas-roman-space-telescope/
- https://www.space.com/space-exploration/launches-spacecraft/trump-tried-to-scrap-nasas-roman-space-telescope-last-year-now-its-ready-to-launch
- https://www.scientificamerican.com/article/nasas-next-major-space-telescope-is-ready-to-launch-trump-wants-to-kill-it/
- https://www.planetary.org/articles/the-first-images-from-the-roman-space-telescope

## Tư liệu NASA đã thấy ở images.nasa.gov (public domain)
KSC-20260830-MH-CSH01-0001-Roman_Space_Telescope_Launch_High_Speed_Footage; RomansSpacecraftIntegratedPayloadAssemblyTimelapse_1080;
NASAsRomanSpaceTelescopeSystemsAssemble_1080; JPL-20240521-ROMCORf-0001-Roman Coronagraph Ships from JPL;
20260421_GSFC_Roman_Media_Day; 20260729_GSFC_Roman_L-30_Briefing. Tên cũ: WFIRST.


## Luật tiêu đề/thumbnail
# Nguyên tắc tiêu đề và thumbnail cho Raumzeugen
Bản v5.8. Sếp duyệt ngày 2026-12-05 (v5.8, 2026-12-08, **Sếp duyệt hết bộ luật R1-R14** của nghiên cứu dữ liệu `research/thumb-title-rules-2026-12-08/report.md` (108 video, kiểm định Fisher + BH, mã mù), MrBeast ghi: thumbnail khuyên 2-4 từ (trần 6 giữ), không tông sốc/chết chóc, ưu tiên điều lạ có thật, một chủ thể, mặt người chỉ khi là chuyện, tối đa 1 con số, kiểm đa thiết bị (mục 3.7, áp từ E007); tiêu đề giữ 45-70 ký tự và tên trong 40 ký tự đầu, xung đột bằng chi tiết không bằng nhãn thảm họa, đề chết chóc bão hòa cần góc mới (mục 2.1 điểm 14-15, áp từ E008); đổi thumbnail sau đăng theo **CTR từng nguồn** thay CTR tổng, Test & Compare chỉ khi 48 giờ đầu ≥ 3.000 lượt hiển thị, sửa tập cũ theo số từng nguồn (mục 2.3, 2.4 điểm 8, áp ngay mọi tập đã đăng); ngưỡng vidIQ và 2 phương án giữ nguyên; v5.7, 2026-12-08, **Sếp duyệt**, MrBeast ghi: **thumbnail ghép layer AI** từ E006: nền / chủ thể / không khí-ánh sáng / hình mờ, layer AI qua 9router, bên trái tối + hình mờ nhoè phía sau chữ, gradient mượt, plan từ video viral vidIQ, QC tối đa 2 lượt; chủ thể ưu tiên ảnh thật NASA tách nền, không mặt người AI, không vẽ cảnh chưa từng xảy ra, máy kiểm tương phản vùng chữ; **phương án 1 vidIQ ≥ 80, phương án 2 ≥ 70 khi khác hướng rõ** (thay luật cả 2 phương án ≥ 80 từ E006); E001-E005 giữ nguyên trừ tập CTR thấp làm lại (mục 3.6); v5.6, 2026-12-08, **Sếp chốt 2026-12-07**, MrBeast ghi: mã/số kỹ thuật khó hiểu trong tiêu đề và chữ thumbnail phải kèm chữ giải thích, „Alarm 1202“ chứ không để „1202“ trơ một mình (mục 2.1 điểm 6b, 3.1 điểm 3b; máy chặn từ E006); xoay vòng xếp theo cột ngày chốt tiêu đề của sổ đóng gói; v5.5, 2026-12-07, MrBeast chốt (tổng kết E001-E005, A8): sửa thumbnail sau đăng chỉ sau ít nhất 48 giờ, tối đa 2 vòng làm lại mỗi lần sửa, ghi CTR ngày 7/28 của cả 2 phương án (mục 2.4 điểm 7); v5.4, 2026-12-06, **Sếp chốt trực tiếp**: vẫn đúng 2 phương án, nhưng **không chờ Sếp chọn**: trình đủ 2 phương án đạt cổng là **giao kho cả 2** (tên v5.3), **Sếp tự chọn khi đăng**; nháp bị loại dọn ngay khi đã trình; Sếp có ghi lựa chọn thì vẫn tôn trọng (mục 3.5, thay điểm 2-4 của v5.0); v5.3, 2026-12-06, **Sếp chốt trực tiếp**: **tên file thumbnail mang điểm vidIQ và nghĩa tiếng Việt của chữ trên ảnh** cả ở máy và trên kho, thumbnail chưa có điểm vidIQ không vào kho (mục 3.5 điểm 6, mục 5 điểm 6); v5.2, 2026-12-06, **Sếp chốt trực tiếp**, hiệu lực ngay, mọi tập: **phép thử 1 giây** (mục 3.1 điểm 0), chữ chính **tối đa 6 từ** và **được dùng từ khóa chủ đề dù tiêu đề đã có** (mục 2.3, 3.1 điểm 3), **bỏ ô nhãn thời điểm chữ Mono** trên thumbnail (mục 3.1 điểm 5); căn cứ `research/thumbnail-ctr-proposal.md`, các điểm khác của nghiên cứu vẫn chỉ là đề xuất; v5.1, 2026-12-06: thumbnail không mép cứng, lớp tối sau chữ chuyển mượt 25-35% chiều ngang, mục 3.1, Sếp nhận xét, MrBeast chốt; v5.0, 2026-12-06, **Sếp chốt trực tiếp**: mỗi tập đúng 2 phương án thumbnail, phương án 1 là bản MrBeast khuyên, phương án 2 khác hướng rõ, cả 2 qua đủ bước đối chiếu nguyên tắc kênh; **Sếp chọn** trên item của tập, phần thumbnail chưa giao kho tới khi Sếp chọn, bản không được chọn dọn theo luật cứng 13 (mục 3.5); thumbnail không còn do MrBeast quyết; v4.9, 2026-12-06: thứ tự nền thumbnail ảnh thật → asset 9router/minh họa tách nền → ảnh AI khác, cấm mặt người thật do AI vẽ hoặc sửa, ảnh `vidiq_refine_thumbnail` tính là ảnh AI, thiếu credit vidIQ được vào kho với cờ "chưa chấm vidIQ" và chấm bù trước khi đăng, dọn nháp thumbnail bằng `prune.py`; MrBeast quyết thay Sếp; quy trình ở skill `tao-thumbnail`; v4.8, 2026-12-06: mục 1 điểm 6 cho dùng lại cụm mở đầu phổ thông của tiếng Đức, phần ngoặt, con số, chi tiết phải là của mình, ví dụ E003, MrBeast duyệt; v4.7, 2026-12-06: thumbnail không có logo kênh, logo R chỉ ở trong video góc phải trên theo hiến pháp 4.10, MrBeast duyệt thay Sếp; v4.6 bỏ nhãn "Symbolbild" ở góc thumbnail từ E002, MrBeast chốt thay Sếp; v4.3 thêm khuôn K10; v4.4 bỏ chữ "KI-Illustration" trên thumbnail và bỏ ảnh DLR khỏi danh sách nguồn vì DLR dùng CC BY-NC-ND; v4.5 đếm xoay vòng theo từng kênh, màu và font thumbnail theo bộ áo, hết credit vidIQ thì nhắn Sếp nâng gói).

**Đếm theo kênh** (v4.5, Sếp duyệt 2026-12-05): mọi luật xoay vòng ("2 tập trước", "tập ngay trước", "2 tập liền nhau", "mỗi 5 tập") và mọi mốc "10 tập đầu", "30 tập đầu" tính **riêng cho từng kênh (bộ áo, `docs/bo-ao.md`)**, theo **thứ tự chốt tiêu đề** (giai đoạn 1 của `dong-goi`; sổ `research/so-dong-goi.md` ghi ngay lúc đó). Riêng mốc "10 tập đầu" của việc sửa sau đăng (mục 2.3) tính theo **thứ tự đăng** của kênh đó. Đổi file này phải hỏi MrBeast (quyết thay Sếp từ 2026-12-05). **Tiêu đề từng video chờ Sếp duyệt qua MrBeast** trước khi chốt; **thumbnail Sếp chọn** 1 trong 2 phương án lúc đăng (v5.4, mục 3.5: kho có cả 2, không chờ). Lịch sử QC ở `research/packaging-2026-12-04/qc-log.md`.

Dữ liệu:
- Đợt 1 ở `research/packaging-2026-12-04/dataset.md`: 45 video tiếng Đức cùng ngách trên 100k view, 1 video 82k để đối chứng, 30 thumbnail đã đếm.
- Đợt 2 ở `dataset-2.md`: so sánh video thắng và thua trong cùng kênh ở 6 kênh, 6 lần đổi tiêu đề hoặc thumbnail làm view tăng gấp đôi, kiểm độ tin của điểm vidIQ.
- Thử làm và chấm ở `thumb-test.md`.

## 0. Thứ tự quyết định: chọn góc trước, đóng gói sau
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
     - Video có từ 75% tư liệu thật (từ E003; trước đó 80
… (cắt, còn 43515 ký tự)
