# Gói phiên Opus: ke-hoach-chuong ch05 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **19,397 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch05 + mốc giọng | 881 |  |
| Ý đồ hình ch05 | 437 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch05 (chỉ mục) | 2,610 |  |
| Lỗi lint mang nghĩa ch05 | 0 | chưa có |
| Cảnh hiện có ch05 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch05 | 13,200 |  |

## Kịch bản ch05 + mốc giọng
### ch05 Blindflug
[ch05_1] {ch05_1.s1 @0.0s ~8.4s `ch05_1`} Im Erdschatten wird es draußen schlagartig dunkel. Auf dem Rückweg dreht sich Parmitano in eine Lage, in der er kopfüber an der Station hängt. {ch05_1.s2 @9.0s ~4.1s `ch05_1:Wenige`} Wenige Wochen später beschreibt er diesen Moment in seinem Blog bei der ESA.
[ch05_2] {ch05_2.s1 @0.0s ~8.9s `ch05_2`} „Als ich mich kopfüber drehe, passieren zwei Dinge. Die Sonne geht unter, und meine Sicht, durch das Wasser schon eingeschränkt, verschwindet völlig. {ch05_2.s2 @9.3s ~5.3s `ch05_2:Schlimmer`} Schlimmer noch: Das Wasser bedeckt meine Nase.“ Er schüttelt den Kopf, um es wegzubewegen. {ch05_2.s3 @14.9s ~2.0s `ch05_2:Es#2`} Es wird nur schlimmer, schreibt er.
[ch05_3] {ch05_3.s1 @0.0s ~5.2s `ch05_3`} Die Augen sind nutzlos. Die Ohren fast taub. Der Funk ist kaum noch da. {ch05_3.s2 @5.5s ~4.1s `ch05_3:Dann`} Dann schreibt er: „Inzwischen ist der obere Teil des Helms voller Wasser. {ch05_3.s3 @9.9s ~6.0s `ch05_3:Ich`} Ich kann nicht einmal sicher sein, dass ich beim nächsten Atemzug Luft in meine Lunge ziehe und nicht Flüssigkeit.“
[PAUSE 1.2s]
[ch05_4] {ch05_4.s1 @0.0s ~6.5s `ch05_4`} Wie findet ein Mann zurück, der nichts sieht und kaum noch etwas hört? Parmitano geht seine Möglichkeiten durch. {ch05_4.s2 @7.1s ~8.6s `ch05_4:Neben`} Neben seinem linken Ohr sitzt ein Sicherheitsventil. Würde er es öffnen, könnte er mit einem kontrollierten Druckverlust Wasser aus dem Anzug lassen. {ch05_4.s3 @16.0s ~3.4s `ch05_4:Er#3`} Er hebt sich diese Idee für den allerletzten Moment auf.
[ch05_5] {ch05_5.s1 @0.0s ~9.9s `ch05_5`} Stattdessen hält er sich an das, was er fühlen kann. Seine Sicherungsleine ist an der Schleuse Quest verankert, rund 26 Meter lang, und rollt sich von selbst auf. {ch05_5.s2 @10.1s ~7.7s `ch05_5:Der#2`} Der leichte Zug der Leine zeigt ihm die Richtung. Ein Faden durch die Dunkelheit, wie im Labyrinth. Den Rest erledigen seine Hände. {ch05_5.s3 @18.2s ~5.0s `ch05_5:Sie`} Sie kennen die Haltegriffe aus den Stunden unter Wasser, in Köln und später in Houston.
[ch05_6] {ch05_6.s1 @0.0s ~4.5s `ch05_6`} Stück für Stück tastet er sich vorwärts. Er erreicht die Luftschleuse Quest. {ch05_6.s2 @4.8s ~6.1s `ch05_6:Er#4`} Er zieht sich hinein und wartet auf Chris Cassidy. Er ist in der Schleuse, in Sicherheit, so scheint es. {ch05_6.s3 @11.1s ~5.6s `ch05_6:Doch`} Doch der Helm muss noch eine ganze Weile auf seinem Kopf bleiben. Warum ist es in der Schleuse nicht vorbei?

## Ý đồ hình ch05
## ch05 · Blindflug
- Màu: gần đen, tương phản thấp, chỉ giữ chi tiết trắng của bộ đồ; hạt rõ hơn; nhạc thấp, nhịp tim chậm.
- ch05_1-ch05_3: lời trích blog (F28) đọc giọng Konrad trên ảnh EVA-23 hạ sáng (I03, I04, F01) và F12 (Parmitano kể lại 25.07.2013); không thẻ trong lúc trích.
- D02 xuất hiện ở câu "oberer Teil des Helms voller Wasser", máy đẩy rất chậm.
- [PAUSE 1.2s]: giữ khung tối, không cắt.
- ch05_4: D03 phóng vào vị trí van an toàn cạnh tai trái (F29, chỉ phần đầu), I14.
- SA BÀN S2 trong ch05_5 (10-12 s, minh họa a): lộ trình về khoang Quest trong bóng tối; mô hình ISS dạng sa bàn tối, dây an toàn tự cuộn neo ở Quest kéo thành đường sáng mảnh, tay vịn đánh số như bể NBF ở ch02 (trả cài thị giác); nhãn duy nhất „Quest“.
- S2: nền tối 9router (Trái Đất đêm phía dưới), PNG nền trong cho mô-đun, Remotion lo dây kéo và camera bám; không vẽ người AI, chỉ chấm sáng vị trí.
- Sau S2: F01 tay găng + F10 bể NBL Houston (câu "später in Houston") + I11 Parmitano trong Quest.
- ch05_6: F01 camera trong chốt gió, I08 / I09; ánh sáng trong khoang làm dịu màu một nhịp ("in Sicherheit, so scheint es"), rồi tối lại ở câu treo.
- Thẻ: không thẻ thông tin trong ch05 (giữ cảm giác mù); chỉ thanh dòng thời gian.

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

## Tờ ứng viên ch05 (chỉ mục)
# Tờ ứng viên E007 ch05

8 trang cho 14 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 13,200 token ảnh. Khung: cache 42, thiếu 15.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch05_1.s1 · `ch05_1` · lời 8.4 s (đúng)
> Im Erdschatten wird es draußen schlagartig dunkel. Auf dem Rückweg dreht sich Parmitano in eine Lage, in der er kopfüber an der Station hängt.
- A `F01@14.2` F01 14.2-21.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `F12@118.4` F12 120.0-126.3 s · khung đen · hỏng: khung đen
- C `F12@126.3` F12 126.3-132.0 s · khung đen · hỏng: khung đen

## page_01.jpg · ch05_1.s2 · `ch05_1:Wenige` · lời 4.1 s (đúng)
> Wenige Wochen später beschreibt er diesen Moment in seinem Blog bei der ESA.
- A `F01@14.2` F01 14.2-21.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `F12@118.4` F12 120.0-126.3 s · khung đen · hỏng: khung đen
- C `F12@126.3` F12 126.3-132.0 s · khung đen · hỏng: khung đen

## page_02.jpg · ch05_3.s1 · `ch05_3` · lời 5.2 s (đúng)
> Die Augen sind nutzlos. Die Ohren fast taub. Der Funk ist kaum noch da.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `F01@301.7` F01 302.0-308.0 s · găng tay và cánh tay phi hành gia mặc đồ trắng thao tác bên ngoài thân tàu vũ trụ · nơi ngoài không gian, thân tàu vũ trụ
- C `F12@150.0` F12 150.0-157.9 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn

## page_02.jpg · ch05_3.s2 · `ch05_3:Dann` · lời 4.1 s (đúng)
> Dann schreibt er: „Inzwischen ist der obere Teil des Helms voller Wasser.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `F01@301.7` F01 302.0-308.0 s · găng tay và cánh tay phi hành gia mặc đồ trắng thao tác bên ngoài thân tàu vũ trụ · nơi ngoài không gian, thân tàu vũ trụ
- C `F12@150.0` F12 150.0-157.9 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn

## page_03.jpg · ch05_3.s3 · `ch05_3:Ich` · lời 6.0 s (đúng)
> Ich kann nicht einmal sicher sein, dass ich beim nächsten Atemzug Luft in meine Lunge ziehe und nicht Flüssigkeit.“
- A `F01@301.7` F01 302.0-308.0 s · găng tay và cánh tay phi hành gia mặc đồ trắng thao tác bên ngoài thân tàu vũ trụ · nơi ngoài không gian, thân tàu vũ trụ
- B `F12@150.0` F12 150.0-157.9 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- C `F12@157.9` F12 157.9-162.0 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn

## page_04.jpg · ch05_4.s1 · `ch05_4` · lời 6.5 s (đúng)
> Wie findet ein Mann zurück, der nichts sieht und kaum noch etwas hört? Parmitano geht seine Möglichkeiten durch.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@80.0` F01 80.0-85.0 s · phi hành gia mặc đồ bảo hộ trắng bám trên cấu trúc kim loại tàu vũ trụ · nơi ngoài trạm vũ trụ
- C `I14` I14 ảnh · JSC2013-E-007948: Luca Parmitano Official Portrait in EMU

## page_04.jpg · ch05_4.s2 · `ch05_4:Neben` · lời 8.6 s (đúng)
> Neben seinem linken Ohr sitzt ein Sicherheitsventil. Würde er es öffnen, könnte er mit einem kontrollierten Druckverlust Wasser aus dem Anzug lassen.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@80.0` F01 80.0-85.0 s · phi hành gia mặc đồ bảo hộ trắng bám trên cấu trúc kim loại tàu vũ trụ · nơi ngoài trạm vũ trụ
- C `I14` I14 ảnh · JSC2013-E-007948: Luca Parmitano Official Portrait in EMU

## page_04.jpg · ch05_4.s3 · `ch05_4:Er#3` · lời 3.4 s (đúng)
> Er hebt sich diese Idee für den allerletzten Moment auf.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@80.0` F01 80.0-85.0 s · phi hành gia mặc đồ bảo hộ trắng bám trên cấu trúc kim loại tàu vũ trụ · nơi ngoài trạm vũ trụ
- C `I14` I14 ảnh · JSC2013-E-007948: Luca Parmitano Official Portrait in EMU

## page_05.jpg · ch05_5.s1 · `ch05_5` · lời 9.9 s (đúng)
> Stattdessen hält er sich an das, was er fühlen kann. Seine Sicherungsleine ist an der Schleuse Quest verankert, rund 26 Meter lang, und rollt sich von selbst auf.
- A `F01@253.6` F01 254.0-258.4 s · cận cảnh bàn tay đeo găng phi hành gia thao tác thiết bị trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ
- B `F01@258.4` F01 258.4-262.0 s · cận cảnh bàn tay đeo găng phi hành gia thao tác dây cáp trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ

## page_05.jpg · ch05_5.s2 · `ch05_5:Der#2` · lời 7.7 s (đúng)
> Der leichte Zug der Leine zeigt ihm die Richtung. Ein Faden durch die Dunkelheit, wie im Labyrinth. Den Rest erledigen seine Hände.
- A `F01@253.6` F01 254.0-258.4 s · cận cảnh bàn tay đeo găng phi hành gia thao tác thiết bị trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ
- B `F01@258.4` F01 258.4-262.0 s · cận cảnh bàn tay đeo găng phi hành gia thao tác dây cáp trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ

## page_05.jpg · ch05_5.s3 · `ch05_5:Sie` · lời 5.0 s (đúng)
> Sie kennen die Haltegriffe aus den Stunden unter Wasser, in Köln und später in Houston.
- A `F01@253.6` F01 254.0-258.4 s · cận cảnh bàn tay đeo găng phi hành gia thao tác thiết bị trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ
- B `F01@258.4` F01 258.4-262.0 s · cận cảnh bàn tay đeo găng phi hành gia thao tác dây cáp trên vỏ kim loại · nơi bên ngoài mô-đun vũ trụ

## page_06.jpg · ch05_6.s1 · `ch05_6` · lời 4.5 s (đúng)
> Stück für Stück tastet er sich vorwärts. Er erreicht die Luftschleuse Quest.
- A `F01@132.7` F01 139.0-139.8 s · phi hành gia mặc đồ bảo hộ thao tác với thiết bị, dây cáp · nơi trong khoang tàu vũ trụ
- B `F01@139.8` F01 139.8-146.0 s · phi hành gia mặc đồ bảo hộ thao tác với dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- C `F01@147.0` F01 153.0-154.2 s · phi hành gia mặc đồ bảo hộ và hệ thống dây cáp, thiết bị · nơi trong khoang tàu vũ trụ

## page_07.jpg · ch05_6.s2 · `ch05_6:Er#4` · lời 6.1 s (đúng)
> Er zieht sich hinein und wartet auf Chris Cassidy. Er ist in der Schleuse, in Sicherheit, so scheint es.
- A `F01@139.8` F01 139.8-146.0 s · phi hành gia mặc đồ bảo hộ thao tác với dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- B `F01@154.2` F01 154.2-161.0 s · phi hành gia mặc đồ bảo hộ bên cạnh dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- C `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013

## page_08.jpg · ch05_6.s3 · `ch05_6:Doch` · lời 5.6 s (đúng)
> Doch der Helm muss noch eine ganze Weile auf seinem Kopf bleiben. Warum ist es in der Schleuse nicht vorbei?
- A `F01@154.2` F01 154.2-161.0 s · phi hành gia mặc đồ bảo hộ bên cạnh dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch05_2: a: sa bàn S2 phần 1, chiều sâu: ISS trôi vào bóng Trái Đất (đường ranh ngày/đêm quét qua thân trạm), dáng bộ đồ EMU lộn ngược bám tay vịn chỉ còn viền sáng rồi tắt hẳn; cận mặt cắt mũ (mô hình mũ S1 đổi góc tối) nước dâng che mũi (mốc ch05_2.s1, ch05_2.s2, ch05_2.s3)


## Trang tờ ứng viên ch05 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_05.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch05/page_08.jpg` (~1,700 token)
