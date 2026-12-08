# Gói phiên Opus: ke-hoach-chuong ch02 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **19,554 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch02 + mốc giọng | 737 |  |
| Ý đồ hình ch02 | 529 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch02 (chỉ mục) | 2,489 |  |
| Lỗi lint mang nghĩa ch02 | 0 | chưa có |
| Cảnh hiện có ch02 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch02 | 13,530 |  |

## Kịch bản ch02 + mốc giọng
### ch02 Zwei Wochen im Käfer
[ch02_1] {ch02_1.s1 @0.0s ~5.4s `ch02_1`} Samstag, 4. Dezember 1965, am Nachmittag. Rampe 19. {ch02_1.s2 @5.9s ~5.2s `ch02_1:Frank`} Frank Borman, 37, Kommandant. Jim Lovell, 37, Pilot. {ch02_1.s3 @11.5s ~5.7s `ch02_1:Vor`} Vor ihnen liegen fast vierzehn Tage in einer Kapsel. So klingt der Start in der Startkontrolle.
[O-TON o01]
[PAUSE 0.8s]
[ch02_2] {ch02_2.s1 @0.0s ~5.8s `ch02_2`} Liftoff. Diesmal stimmt das Wort. Acht Tage später wird es am Cape niemand aussprechen.
[ch02_3] {ch02_3.s1 @0.0s ~5.3s `ch02_3`} Wie eng es in Gemini 7 ist, beschreibt Borman später mit einem sehr deutschen Vergleich. {ch02_3.s2 @5.7s ~8.3s `ch02_3:Die`} Die Kapsel sei kleiner gewesen als die Vordersitze eines VW Käfers. Zwei erwachsene Männer. Zwei Wochen. Auf so engem Raum.
[ch02_4] {ch02_4.s1 @0.0s ~5.1s `ch02_4`} Sie tragen neue, leichte Druckanzüge mit einer Haube statt eines Helms. {ch02_4.s2 @5.3s ~5.0s `ch02_4:Nach`} Nach rund 45 Stunden darf Lovell seinen als Erster ausziehen. {ch02_4.s3 @10.6s ~3.3s `ch02_4:Nach#2`} Nach langem Streit am Boden später auch Borman.
[ch02_5] {ch02_5.s1 @0.0s ~7.3s `ch02_5`} Unten beginnt derweil das zweite Rennen. Schon am 5. Dezember steht auf Rampe 19 die nächste Titan II. {ch02_5.s2 @7.6s ~2.7s `ch02_5:Darauf`} Darauf kommt die Kapsel von Gemini 6A.
[ch02_6] {ch02_6.s1 @0.0s ~9.4s `ch02_6`} Den Zeitplan für die Rampe hat Guenter Wendt schon vorher bekommen. Neun Tage, eng getaktet, vom Start der einen Kapsel bis zum Start der anderen. {ch02_6.s2 @9.7s ~7.1s `ch02_6:Seine`} Seine erste Reaktion, so überliefert es die offizielle NASA-Geschichte des Gemini-Programms: „Oh Mann, ihr seid verrückt!“
[ch02_7] {ch02_7.s1 @0.0s ~5.7s `ch02_7`} Doch die Teams sind schneller als geplant. Am 9. Dezember wird der Start um einen Tag vorgezogen. {ch02_7.s2 @6.0s ~7.4s `ch02_7:Neuer`} Neuer Termin: Sonntag, der 12. Dezember. Am Morgen dieses Sonntags schließt Wendt die Luken über Schirra und Stafford. {ch02_7.s3 @13.6s ~2.5s `ch02_7:Noch`} Noch am selben Vormittag wird er sie wieder öffnen.

## Ý đồ hình ch02
## ch02
- „Zwei Wochen im Käfer“ 3:37-5:17. Thanh dòng thời gian nhảy tới 4.12.
- Mở: F01 8:52-8:56 + F01 9:07-9:20 tổ Gemini 7 ra bệ (bỏ đoạn 8:56.8-9:07.6 có thẻ chữ GEMINI VII của phim gốc). Thẻ mốc „4. Dezember 1965 · Rampe 19“ (F11); thẻ nhân vật „Frank Borman · Kommandant, 37“ và „Jim Lovell · Pilot, 37“ (F66) trên I09, cách nhau ≥ 3 s.
- O-TON o01 (đếm ngược): F01 9:20-9:31 giàn, rồi F02 37:24-37:33 tên lửa đánh lửa; „Liftoff“ đúng lúc F01 9:31-9:41 tên lửa rời bệ. Không đè phụ đề tiếng gốc bằng thẻ.
- Câu VW Käfer: I12 tổ Gemini 7 trong khoang (cho thấy độ chật), I19; không dựng hình xe Käfer, không dùng xe Käfer ở F01 11:05 cho câu này.
- Bộ đồ G5C có mũ trùm: F01 8:52 (thấy cổ đồ), I09 (lời không gọi quần áo bay trong ảnh là G5C); chú thích hình nếu cần: „Leichtanzug mit Haube“ (≤ 1 dòng).
- „Unten beginnt das zweite Rennen“: F01 11:02-11:12 đoàn xe chở tầng Titan II (cắt trước khung đề ngày 15/12; không dùng khói lần phóng 15/12). Thẻ tàu Titan II nếu chưa đặt ở hook.
- Wendt và lịch 9 ngày: I16 đẩy chậm, thanh thời gian nhấn „9 Tage“; lời trích F12 trên I16 (bỏ cảnh đội bệ đợt 15/12).
- Kết chương: I07 rồi I22 (hai ảnh NASA sáng 12/12/1965; I22 Wendt đón Schirra ngay trước khi vào khoang, câu „schließt Wendt die Luken“); thanh thời gian chạy tới 12.12; thẻ mốc „12. Dezember 1965“ không đặt lại nếu đã đặt ở hook (mỗi mốc 1 lần).
- Nhịp vừa, cảnh 3-6 s; câu „Noch am selben Vormittag wird er sie wieder öffnen“ giữ trên khung cửa khoang đóng, ngắt.

## Sổ tay đạo diễn (craft-playbook H)
## H. Sổ tay đạo diễn (phụ lục, luồng v5 từ E006)
Tầng sổ tay: không thêm luật, không nới hay siết luật nào. Mỗi dòng trỏ tới luật/mục đã có; gặp chỗ lệch thì luật thắng. Opus 5.5 (High) viết 2026-12-07 từ phiếu chấm chương lượt 1 của E002-E005; Neon Medium đối chiếu luật kênh (ĐẠT 95); MrBeast duyệt 2026-12-07. Cập nhật mỗi 5 tập. `pack.py` đưa mục này vào phiên viết kịch bản và kế hoạch cảnh (`research/model-roles-v5.md` 4.3).

### H.1 Đọc gì trước khi chọn
- Một phiên một chương: kịch bản chương kèm mốc giọng, ý đồ hình của chương (`y_do.md`), tờ ứng viên (`qa/candidates/<chương>/`), dòng lint mang nghĩa. Không mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu nguyên file (`research/model-roles-v5.md` 4.3, 4.5).
- Luật để chọn: `docs/visual-policy.md` (ba loại hình, sàn, mức lỗi), AGENTS.md luật cứng 1, 3, 4, 14, sổ tay B.1, B.4, B.5, `card-rules.md` mục 6.

### H.2 Cách đọc một trang tờ ứng viên
- Một trang = một mốc lời; A, B, C là cảnh danh mục trong đoạn nguồn bảng phủ đã gán; 3 khung là đầu, giữa, cuối cảnh. Xem đủ 3 khung: cảnh đổi giữa chừng, thẻ chữ phim gốc, chữ tiếng Anh, khung tối thường nằm ở khung 1 hoặc 3.
- Chữ nhỏ trên bảng điều khiển, phù hiệu, tên tàu: phóng khung (`candidates.py --zoom <mốc>/<A|B|C>/<1-3>`) trước khi chọn (sổ lỗi 81; E005 ch03 "CM RCS").
- Không ứng viên nào đúng điều câu khẳng định: không chọn "gần đúng". Xin thêm (`--more`, kể cả `--src/--range` ngoài bảng phủ) hoặc chuyển câu sang minh họa (luật cứng 1, câu kể nơi/người/sự việc cụ thể; B.4).
- Ghi lựa chọn một lần cho cả chương: mã cảnh, điểm vào/ra nếu cần, lý do một dòng. Người chạy máy ghép `edl.json` và chạy lint; lỗi mang nghĩa quay về Opus (`research/model-roles-v5.md` 4.4).

### H.3 Hỏi trước mỗi cảnh (trỏ luật, không thêm luật)
1. Hình có đúng người/vật/nơi lời đang nói không? (luật cứng 1, 3; visual-policy "Mức lỗi")
2. Đúng năm và đúng trạng thái sự kiện (trước/sau hạ cánh, trước/sau sửa) không? (luật cứng 3)
3. Từ then chốt trong lời rơi vào cảnh nào? Cú cắt có đúng từ đó không? (B.2: mốc cắt neo vào chữ trong lời, `at` theo `timeline.py`)
4. Có chữ phim gốc, đồ thị tiếng Anh, chữ bị cắt mép không? (B.1; visual-policy "Ba loại hình" (Sai) và "Dấu hiệu khuôn mẫu")
5. Chương có đang dựa quá nhiều vào một nguồn hay một góc máy không? (B.1 dùng lại; cảnh báo nguồn tập trung `coverage.py`)
6. Nếu là đứng thay: lời đoạn đó có khẳng định hoặc chỉ thẳng vào hình như chính sự kiện không? Hình không mang nhãn. (luật cứng 3; card-rules mục 6 điểm 2; `stand_in`)

### H.4 Cặp đúng / sai (từ phiếu chương lượt 1, E002-E005)
1. **Người được nói tới.** Sai (E005 ch01): lời giới thiệu vai Guidance Officer, hình là cận cảnh Gene Kranz. Đúng: hình đúng người đó (nhãn tên/vai ở lần đầu khi đạt card-rules mục 3 điểm 4); không có thì hình bối cảnh cùng sứ mệnh, cùng giai đoạn, không gắn nhãn tên người không có trong khung, hoặc minh họa khi câu khẳng định người cụ thể. Xem luật cứng 1; visual-policy "Ba loại hình"; card-rules mục 3 điểm 4, mục 6 điểm 2 và 4.
2. **Nhân vật chính lúc được giới thiệu.** Sai (E003 ch05): 27 giây giới thiệu Claude Nicollier mà không lần nào thấy ông. Đúng: hình người đó trong đoạn giới thiệu. Xem B.1 (bài học E001, sổ lỗi 39: hình chuyển động của nhân vật chính).
3. **Trạng thái sự kiện.** Sai (E005 ch06): sau "Contact light", hình vẫn là phim 16 mm tàu đang bay trên miệng hố. Đúng: hình sau hạ cánh (bề mặt đứng yên qua cửa sổ, phòng điều khiển). Xem luật cứng 3.
4. **Đúng từ then chốt.** Sai (E002 ch03): quả cầu lửa hiện 5-6 giây trước câu đếm giờ nổ. Đúng: cắt vào vụ nổ ở đúng từ trong lời (`at` đặt vào từ đó). Xem B.2.
5. **Đọc chữ trên khung.** Sai (E005 ch03): bảng có `CM RCS`, `SM RCS` (khoang chỉ huy) cho đoạn kể mô-đun Mặt Trăng. Đúng: phóng khung đọc nhãn trước khi chọn; sai tàu thì đổi hoặc minh họa. Xem luật cứng 3; sổ lỗi 81.
6. **Đúng thời đại.** Sai (E002 ch07, E004, E005 ch02): mô phỏng rác quỹ đạo hiện đại cho Hiệp ước 1967; ảnh Truly năm 1981 cho đêm 25/12/1973; ảnh LRO hiện đại cho phút trước hạ cánh. Đúng: hình đúng năm; không có thì minh họa, không lấy hình năm khác cho câu có ngày. Xem luật cứng 3.
7. **Rác tư liệu.** Sai (E002 ch03): thẻ tiêu đề phim gốc `STAR FISH / MAUNA LOA` lọt vào câu cao trào. Đúng: điểm vào sau thẻ chữ; xem khung 1 của ứng viên. Xem B.1; visual-policy "Ba loại hình" (Sai).
8. **Đúng bên.** Sai (E002 ch06): đồ thị tiếng Anh của quân đội Mỹ cho vụ thử Liên Xô trên Kazakhstan. Đúng: phía không có tư liệu thì minh họa cách a (bản đồ động, sơ đồ dẫn dòng facts, B.4) hoặc sa bàn dựng bằng asset PNG nền trong (B.5). Xem luật cứng 1; B.4; B.5; visual-policy "Mức lỗi".
9. **Không để khung trống.** Sai (E005 ch10): 5 giây nền lưới chỉ có logo, đúng lúc kể Nixon trao huân chương. Đúng: đoạn kể sự việc cụ thể có tư liệu đúng, không có thì minh họa có nội dung rõ (không để nền lưới trống kéo dài). Xem luật cứng 1; B.4; khung trống do kế hoạch là lỗi nội dung (`research/model-roles-v5.md` 4.4, sổ lỗi 83).
10. **Không bám một góc máy.** Sai (E005 ch05): một góc cửa sổ 16 mm chiếm khoảng 60% chương, kể cả khi lời đã chuyển sang Aldrin đọc số và phòng điều khiển. Đúng: theo nghĩa lời mà xen cửa sổ, buồng lái, phòng điều khiển. Xem B.1; cảnh báo nguồn tập trung.
11. **Minh họa đúng dữ kiện.** Sai (E003 ch01): sơ đồ quang học vẽ tia mép gương hội tụ sai phía so với "zu flach geschliffen". Đúng: dựng minh họa theo dòng facts đã dẫn và tự kiểm hướng, tỉ lệ trước khi gửi soi. Xem B.4; `coverage.md` dẫn dòng F.
12. **Chú thích nói đúng cái trong hình.** Sai (E003 ch04): chú thích `Spiegelarme von COSTAR` trên cảnh không có tay gương. Đúng: chú thích chỉ mô tả cái thấy được trong khung. Xem card-rules mục 6 điểm 7.
13. **Cảnh chen quá ngắn, lạc nghĩa.** Sai (E002 ch01): cảnh 1 giây phòng thí nghiệm động vật chen giữa câu về thiết bị đo. Đúng: không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền (trừ đoạn dựng nhanh khai `montage_ok`), mỗi cảnh ngắn vẫn khớp lời. Xem B.1 nhịp cảnh; config `pace`.

### H.5 Khi viết kịch bản (cùng gốc lỗi)
- Câu khẳng định nơi/người cụ thể mà bảng phủ chỉ có đứng thay: viết lại câu hoặc lên minh họa ngay ở bảng phủ, đừng để tới chọn cảnh (luật cứng 1; `coverage.py`).
- Đoạn có tiếng gốc: kiểm ở `oton.yaml` rằng câu trích nghe được rõ; mốc vào/ra lệch là việc máy (`research/model-roles-v5.md` 4.4), câu trích không nghe được là việc nội dung (E005 ch07 `o05`, `o07`).

## Tờ ứng viên ch02 (chỉ mục)
# Tờ ứng viên E006 ch02

9 trang cho 16 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 13,530 token ảnh. Khung: cache 13, file 42.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch02_1.s1 · `ch02_1` · lời 5.4 s (đúng)
> Samstag, 4. Dezember 1965, am Nachmittag. Rampe 19.
- A `F01@528.3` F01 532.0-532.5 s · Đuôi trực thăng phía trên nhóm người tụ quanh thảm đỏ · nơi Boong tàu
- B `F01@532.5` F01 532.5-536.0 s · Hai người mặc bộ đồ trắng có vòng cổ cứng, xung quanh có người cầm máy quay · nơi Ngoài trời, giữa đám đông
- C `F01@542.2` F01 547.0-547.6 s · Xe trắng có logo tròn bị cắt mép, người đội mũ trắng bước ra cửa · nơi Bãi xe ngoài trời · năm 1965

## page_02.jpg · ch02_1.s2 · `ch02_1:Frank` · lời 5.2 s (đúng)
> Frank Borman, 37, Kommandant. Jim Lovell, 37, Pilot.
- A `F01@532.5` F01 532.5-536.0 s · Hai người mặc bộ đồ trắng có vòng cổ cứng, xung quanh có người cầm máy quay · nơi Ngoài trời, giữa đám đông
- B `F01@547.6` F01 547.6-553.0 s · Người mặc bộ đồ trắng đeo dây đai bước khỏi xe và đi qua nhóm người đội mũ cứng · nơi Bãi xe cạnh giàn thép cam
- C `F01@553.0` F01 553.0-560.0 s · Người mặc bộ đồ trắng đi lên lối có lan can cam, một người giơ máy quay · nơi Chân giàn thép cam ngoài trời

## page_03.jpg · ch02_1.s3 · `ch02_1:Vor` · lời 5.7 s (đúng)
> Vor ihnen liegen fast vierzehn Tage in einer Kapsel. So klingt der Start in der Startkontrolle.
- A `F01@547.6` F01 547.6-553.0 s · Người mặc bộ đồ trắng đeo dây đai bước khỏi xe và đi qua nhóm người đội mũ cứng · nơi Bãi xe cạnh giàn thép cam
- B `F01@553.0` F01 553.0-560.0 s · Người mặc bộ đồ trắng đi lên lối có lan can cam, một người giơ máy quay · nơi Chân giàn thép cam ngoài trời
- C `I09` I09 ảnh · Gemini 7 prime crew Frank Borman and Jim Lovell portrait

## page_04.jpg · ch02_2.s1 · `ch02_2` · lời 5.8 s (đúng)
> Liftoff. Diesmal stimmt das Wort. Acht Tage später wird es am Cape niemand aussprechen.
- A `F01@567.7` F01 571.0-571.3 s · Người mặc vest đưa tay ra hiệu rồi quay sang người mặc quân phục. · nơi Bãi cỏ ngoài trời, cạnh một nhóm người.
- B `F01@571.3` F01 571.3-576.3 s · Tên lửa đứng cạnh tháp, khói bắt đầu cuộn lên ở chân bệ. · nơi Bệ phóng. · hỏng: Vệt xước dọc bên phải.
- C `F01@576.3` F01 576.3-581.0 s · Tên lửa vọt lên khỏi khung, khói dày che dần tháp. · nơi Bệ phóng. · hỏng: Vệt xước dọc và vài đốm đen.

## page_05.jpg · ch02_3.s1 · `ch02_3` · lời 5.3 s (đúng)
> Wie eng es in Gemini 7 ist, beschreibt Borman später mit einem sehr deutschen Vergleich.
- A `I12` I12 ảnh · Technicians assist Gemini 7 prime crew in systems checks
- B `I19` I19 ảnh · Gemini 7 prime and backup crew (Borman, Lovell, White, Collins)

## page_05.jpg · ch02_3.s2 · `ch02_3:Die` · lời 8.3 s (đúng)
> Die Kapsel sei kleiner gewesen als die Vordersitze eines VW Käfers. Zwei erwachsene Männer. Zwei Wochen. Auf so engem Raum.
- A `I12` I12 ảnh · Technicians assist Gemini 7 prime crew in systems checks
- B `I19` I19 ảnh · Gemini 7 prime and backup crew (Borman, Lovell, White, Collins)

## page_06.jpg · ch02_4.s1 · `ch02_4` · lời 5.1 s (đúng)
> Sie tragen neue, leichte Druckanzüge mit einer Haube statt eines Helms.
- A `F01@528.3` F01 532.0-532.5 s · Đuôi trực thăng phía trên nhóm người tụ quanh thảm đỏ · nơi Boong tàu
- B `F01@532.5` F01 532.5-536.0 s · Hai người mặc bộ đồ trắng có vòng cổ cứng, xung quanh có người cầm máy quay · nơi Ngoài trời, giữa đám đông
- C `I09` I09 ảnh · Gemini 7 prime crew Frank Borman and Jim Lovell portrait

## page_06.jpg · ch02_4.s2 · `ch02_4:Nach` · lời 5.0 s (đúng)
> Nach rund 45 Stunden darf Lovell seinen als Erster ausziehen.
- A `F01@528.3` F01 532.0-532.5 s · Đuôi trực thăng phía trên nhóm người tụ quanh thảm đỏ · nơi Boong tàu
- B `F01@532.5` F01 532.5-536.0 s · Hai người mặc bộ đồ trắng có vòng cổ cứng, xung quanh có người cầm máy quay · nơi Ngoài trời, giữa đám đông
- C `I09` I09 ảnh · Gemini 7 prime crew Frank Borman and Jim Lovell portrait

## page_06.jpg · ch02_4.s3 · `ch02_4:Nach#2` · lời 3.3 s (đúng)
> Nach langem Streit am Boden später auch Borman.
- A `F01@528.3` F01 532.0-532.5 s · Đuôi trực thăng phía trên nhóm người tụ quanh thảm đỏ · nơi Boong tàu
- B `F01@532.5` F01 532.5-536.0 s · Hai người mặc bộ đồ trắng có vòng cổ cứng, xung quanh có người cầm máy quay · nơi Ngoài trời, giữa đám đông
- C `I09` I09 ảnh · Gemini 7 prime crew Frank Borman and Jim Lovell portrait

## page_07.jpg · ch02_5.s1 · `ch02_5` · lời 7.0 s (đúng)
> Unten beginnt derweil das zweite Rennen. Schon am 5. Dezember steht auf Rampe 19 die nächste Titan II.
- A `F02@2112.9` F02 2120.0-2120.4 s · Nhiều kỹ thuật viên chụm quanh cửa khoang có ô kính, tay giữ dọc mép cửa. · nơi Sát thân khoang tàu
- B `F02@2120.4` F02 2120.4-2122.9 s · Phần chóp tên lửa và các dây nối giữa giàn thép đỏ. · nơi Bệ phóng ngoài trời
- C `F02@2122.9` F02 2122.9-2127.0 s · Toàn cảnh tên lửa dựng cạnh giàn đỏ, với bãi cỏ ở tiền cảnh. · nơi Bệ phóng ngoài trời

## page_07.jpg · ch02_5.s2 · `ch02_5:Darauf` · lời 2.7 s (đúng)
> Darauf kommt die Kapsel von Gemini 6A.
- A `F02@2112.9` F02 2120.0-2120.4 s · Nhiều kỹ thuật viên chụm quanh cửa khoang có ô kính, tay giữ dọc mép cửa. · nơi Sát thân khoang tàu
- B `F02@2120.4` F02 2120.4-2122.9 s · Phần chóp tên lửa và các dây nối giữa giàn thép đỏ. · nơi Bệ phóng ngoài trời
- C `F02@2122.9` F02 2122.9-2127.0 s · Toàn cảnh tên lửa dựng cạnh giàn đỏ, với bãi cỏ ở tiền cảnh. · nơi Bệ phóng ngoài trời

## page_08.jpg · ch02_6.s1 · `ch02_6` · lời 9.4 s (đúng)
> Den Zeitplan für die Rampe hat Guenter Wendt schon vorher bekommen. Neun Tage, eng getaktet, vom Start der einen Kapsel bis zum Start der anderen.
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)

## page_08.jpg · ch02_6.s2 · `ch02_6:Seine` · lời 7.1 s (đúng)
> Seine erste Reaktion, so überliefert es die offizielle NASA-Geschichte des Gemini-Programms: „Oh Mann, ihr seid verrückt!“
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)

## page_09.jpg · ch02_7.s1 · `ch02_7` · lời 5.7 s (đúng)
> Doch die Teams sind schneller als geplant. Am 9. Dezember wird der Start um einen Tag vorgezogen.
- A `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- B `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)

## page_09.jpg · ch02_7.s2 · `ch02_7:Neuer` · lời 7.4 s (đúng)
> Neuer Termin: Sonntag, der 12. Dezember. Am Morgen dieses Sonntags schließt Wendt die Luken über Schirra und Stafford.
- A `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- B `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)

## page_09.jpg · ch02_7.s3 · `ch02_7:Noch` · lời 2.5 s (đúng)
> Noch am selben Vormittag wird er sie wieder öffnen.
- A `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- B `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)


## Trang tờ ứng viên ch02 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_05.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_08.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch02/page_09.jpg` (~1,300 token)
