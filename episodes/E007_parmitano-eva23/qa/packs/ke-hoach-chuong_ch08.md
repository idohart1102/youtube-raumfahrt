# Gói phiên Opus: ke-hoach-chuong ch08 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **12,981 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch08 + mốc giọng | 731 |  |
| Ý đồ hình ch08 | 401 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch08 (chỉ mục) | 1,880 |  |
| Lỗi lint mang nghĩa ch08 | 0 | chưa có |
| Cảnh hiện có ch08 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch08 | 7,700 |  |

## Kịch bản ch08 + mốc giọng
### ch08 Acht verstopfte Löcher
[ch08_1] {ch08_1.s1 @0.0s ~8.1s `ch08_1`} Das verdächtige Bauteil geht zurück zur Erde, ins Labor. Es sitzt im Rucksack des Anzugs und heißt Fan-Pump-Separator, kurz FPS. {ch08_1.s2 @8.4s ~4.9s `ch08_1:Eine`} Eine einzige Welle dreht sich darin rund 19.000 Mal pro Minute.
[ch08_2] {ch08_2.s1 @0.0s ~7.8s `ch08_2`} Sie bläst Atemluft durch den Anzug. Sie pumpt das Kühlwasser. Und sie dreht eine Trommel, die Feuchtigkeit aus der Atemluft schleudert. {ch08_2.s2 @8.1s ~8.4s `ch08_2:Man`} Man kann sich diese Trommel wie eine Salatschleuder vorstellen. Das Wasser wird nach außen gedrückt und läuft durch kleine Löcher zurück in den Wasserkreislauf.
[ch08_3] {ch08_3.s1 @0.0s ~6.6s `ch08_3`} Acht solcher Löcher hat die Trommel. Jedes misst 0,7 Millimeter, so dünn wie die Mine eines Druckbleistifts. {ch08_3.s2 @6.6s ~7.7s `ch08_3:Im`} Im Labor finden die Ingenieure alle acht vollständig verstopft, mit einer Mischung aus Siliziumdioxid und Silikaten. {ch08_3.s3 @14.2s ~4.8s `ch08_3:Das`} Das Wasser findet keinen Weg mehr zurück. Es läuft über, in den Luftstrom. {ch08_3.s4 @19.0s ~5.0s `ch08_3:Und#2`} Und der Luftstrom bläst es durch einen Kanal hinter dem Nacken direkt in den Helm. {ch08_3.s5 @24.1s ~4.1s `ch08_3:Genau`} Genau dort hat Parmitano es zuerst gespürt: am Hinterkopf.
[ch08_4] {ch08_4.s1 @0.0s ~8.2s `ch08_4`} Bleibt die Frage, woher das Silikat kommt. Die Spur führt zu einem Ionentauscher-Filter mit dem Kürzel ALCLR. {ch08_4.s2 @8.5s ~4.0s `ch08_4:Er`} Er reinigt das Wasser, mit dem die Anzüge in der Schleuse versorgt werden. {ch08_4.s3 @12.9s ~9.5s `ch08_4:Bei`} Bei seiner Vorbereitung am Boden war etwas schiefgelaufen. Silizium löste sich ins Wasser, wanderte in den Anzug und setzte sich in der Trommel ab.
[PAUSE 1.2s]
[ch08_5] {ch08_5.s1 @0.0s ~4.7s `ch08_5`} Der Fehler kam nicht aus dem All. Er kam aus einem Filter, vorbereitet auf der Erde. {ch08_5.s2 @4.9s ~5.9s `ch08_5:Und`} Und er hatte sich eine Woche vorher schon gemeldet. Was hat die NASA daraus gemacht? Und reicht das?

## Ý đồ hình ch08
## ch08 · Acht verstopfte Löcher
- Màu: phòng thí nghiệm, trắng lạnh, sắc nét; nhịp giải thích đều 5-6 s.
- ch08_1: D03 phóng vào PLSS, D04 trang kiểm FPS; thẻ tàu „Fan/Pump/Separator · 19.000 U/min“ (F38).
- SA BÀN S3 ở ch08_2-ch08_3 (minh họa a): mặt cắt bộ tách nước FPS, một trục 19.000 U/min, quạt khí, bơm nước, trống tách quay như máy vắt rau; nước văng ra mép trống và chảy qua lỗ về mạch nước (F38, F39).
- S3 phần 2 (≤ 8 s, đầu ch08_3): phóng vào 8 lỗ 0,7 mm, lần lượt bị bít bởi cặn silicat, nước tràn sang luồng khí, đi qua ống sau gáy vào mũ (F40); thẻ „8 Löcher“ (F39).
- S3 dựng PNG nền trong theo bản vẽ tham chiếu D03, D04 (9router chỉ nền / chi tiết, soi "đúng chi tiết"); Remotion lo quay trục, dòng nước.
- Khối S3 12-15 s, xen D04 thật (ảnh trống bị bít) ở giữa để khối liền ≤ 30 s.
- ch08_3 cuối: D02 mũ có nước cho câu "am Hinterkopf" (nối lại cảnh mở).
- ch08_4: I10 (lọc mạch nước bộ đồ trong chốt gió), D03, I08; câu "Vorbereitung am Boden" chèn minh họa a 4-6 s đường silicat ALCLR → bộ đồ → trống (F41).
- ch08_5: câu lật trên F01 5:09 và I09, D01: nhịp chậm, [PAUSE 1.2s] giữ khung, nhạc ngưng.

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

## Tờ ứng viên ch08 (chỉ mục)
# Tờ ứng viên E007 ch08

5 trang cho 12 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 7,700 token ảnh. Khung: cache 19.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch08_1.s1 · `ch08_1` · lời 8.1 s (đúng)
> Das verdächtige Bauteil geht zurück zur Erde, ins Labor. Es sitzt im Rucksack des Anzugs und heißt Fan-Pump-Separator, kurz FPS.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `D04` D04 ảnh · NASA MIB 2014 Page 62: EMU 3011 Fan Pump Separator Inspection

## page_01.jpg · ch08_1.s2 · `ch08_1:Eine` · lời 4.9 s (đúng)
> Eine einzige Welle dreht sich darin rund 19.000 Mal pro Minute.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `D04` D04 ảnh · NASA MIB 2014 Page 62: EMU 3011 Fan Pump Separator Inspection

## page_02.jpg · ch08_3.s1 · `ch08_3` · lời 6.6 s (đúng)
> Acht solcher Löcher hat die Trommel. Jedes misst 0,7 Millimeter, so dünn wie die Mine eines Druckbleistifts.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram

## page_02.jpg · ch08_3.s2 · `ch08_3:Im` · lời 7.7 s (đúng)
> Im Labor finden die Ingenieure alle acht vollständig verstopft, mit einer Mischung aus Siliziumdioxid und Silikaten.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram

## page_02.jpg · ch08_3.s3 · `ch08_3:Das` · lời 4.8 s (đúng)
> Das Wasser findet keinen Weg mehr zurück. Es läuft über, in den Luftstrom.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram

## page_02.jpg · ch08_3.s4 · `ch08_3:Und#2` · lời 5.0 s (đúng)
> Und der Luftstrom bläst es durch einen Kanal hinter dem Nacken direkt in den Helm.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram

## page_02.jpg · ch08_3.s5 · `ch08_3:Genau` · lời 4.1 s (đúng)
> Genau dort hat Parmitano es zuerst gespürt: am Hinterkopf.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram

## page_03.jpg · ch08_4.s1 · `ch08_4` · lời 8.2 s (đúng)
> Bleibt die Frage, woher das Silikat kommt. Die Spur führt zu einem Ionentauscher-Filter mit dem Kürzel ALCLR.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `I08` I08 ảnh · ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011
- C `I10` I10 ảnh · ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub

## page_03.jpg · ch08_4.s2 · `ch08_4:Er` · lời 4.0 s (đúng)
> Er reinigt das Wasser, mit dem die Anzüge in der Schleuse versorgt werden.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `I08` I08 ảnh · ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011
- C `I10` I10 ảnh · ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub

## page_03.jpg · ch08_4.s3 · `ch08_4:Bei` · lời 9.5 s (đúng)
> Bei seiner Vorbereitung am Boden war etwas schiefgelaufen. Silizium löste sich ins Wasser, wanderte in den Anzug und setzte sich in der Trommel ab.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `I08` I08 ảnh · ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011
- C `I10` I10 ảnh · ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub

## page_04.jpg · ch08_5.s1 · `ch08_5` · lời 4.7 s (đúng)
> Der Fehler kam nicht aus dem All. Er kam aus einem Filter, vorbereitet auf der Erde.
- A `F01@308.1` F01 309.0-312.8 s · bề mặt thân tàu vũ trụ với kết cấu kim loại và thiết bị · nơi ngoài không gian, thân tàu vũ trụ · hỏng: nhiễu tín hiệu và lệch màu xanh vàng ở khung đầu
- B `F01@312.8` F01 312.8-317.0 s · bề mặt thân tàu vũ trụ với kết cấu kim loại và thiết bị · nơi ngoài không gian, thân tàu vũ trụ
- C `I09` I09 ảnh · ISS036-E-038556: Quest Airlock EMU 3011 Inspection

## page_05.jpg · ch08_5.s2 · `ch08_5:Und` · lời 5.9 s (đúng)
> Und er hatte sich eine Woche vorher schon gemeldet. Was hat die NASA daraus gemacht? Und reicht das?
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `F01@312.8` F01 312.8-317.0 s · bề mặt thân tàu vũ trụ với kết cấu kim loại và thiết bị · nơi ngoài không gian, thân tàu vũ trụ
- C `I09` I09 ảnh · ISS036-E-038556: Quest Airlock EMU 3011 Inspection

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch08_2: a: sa bàn chiều sâu mặt cắt FPS: một trục 19.000 U/min, quạt khí, bơm nước, trống tách quay như máy vắt rau, nước văng ra mép trống rồi chảy qua lỗ về mạch nước (mốc ch08_2.s1, ch08_2.s2)


## Trang tờ ứng viên ch08 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch08/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch08/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch08/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch08/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch08/page_05.jpg` (~1,700 token)
