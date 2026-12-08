# Gói phiên Opus: ke-hoach-chuong ch04 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **17,206 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch04 + mốc giọng | 662 |  |
| Ý đồ hình ch04 | 369 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch04 (chỉ mục) | 2,406 |  |
| Lỗi lint mang nghĩa ch04 | 0 | chưa có |
| Cảnh hiện có ch04 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch04 | 11,500 |  |

## Kịch bản ch04 + mốc giọng
### ch04 Terminate
[ch04_1] {ch04_1.s1 @0.0s ~6.0s `ch04_1`} Die Entscheidung trifft Flugdirektor David Korth. Am Mikrofon sitzt der Astronaut Shane Kimbrough. {ch04_1.s2 @6.3s ~3.1s `ch04_1:Er`} Er ist Capcom, die Stimme der Bodenkontrolle.
[O-TON o06]
[ch04_2] {ch04_2.s1 @0.0s ~7.1s `ch04_2`} Im Funk klingt das nach Abbruch. Im Regelwerk der NASA ist es ein bestimmtes Wort: Terminate, nicht Abort. {ch04_2.s2 @7.5s ~4.4s `ch04_2:Abort#2`} Abort heißt: alles liegen lassen, beide sofort zurück in die Schleuse. {ch04_2.s3 @12.4s ~5.1s `ch04_2:Terminate#2`} Terminate heißt: geordnet beenden. Wie Feueralarm und früher Feierabend. {ch04_2.s4 @17.8s ~4.9s `ch04_2:Beim`} Beim einen rennt man sofort raus, beim anderen räumt man vorher noch das Werkzeug weg.
[ch04_3] {ch04_3.s1 @0.0s ~4.4s `ch04_3`} Warum geht Parmitano ausgerechnet jetzt allein zurück? Genau deshalb. {ch04_3.s2 @4.7s ~7.6s `ch04_3:Er`} Er soll vorausgehen, auf direktem Weg zur Schleuse. Cassidy bleibt am Gitterträger Z1, räumt auf und kommt nach.
[ch04_4] {ch04_4.s1 @0.0s ~6.6s `ch04_4`} Um 13:06 Uhr macht sich Parmitano auf den Weg. Er hangelt sich an den Haltegriffen entlang, Hand über Hand. {ch04_4.s2 @6.6s ~5.7s `ch04_4:Eine`} Eine Sicherungsleine verbindet ihn mit der Station. Um 13:08 Uhr wird der Funk brüchig. {ch04_4.s3 @12.3s ~4.4s `ch04_4:Das`} Das Wasser hat die Kopfhörer und das Mikrofon in seiner Stoffhaube erreicht. {ch04_4.s4 @16.7s ~4.0s `ch04_4:Die#2`} Die Stimmen aus Houston kommen nur noch in Fetzen.
[ch04_5] {ch04_5.s1 @0.0s ~8.7s `ch04_5`} Dazu kommt etwas, das sich nicht verschieben lässt. Die ISS rast mit rund 28.000 Kilometern pro Stunde um die Erde. {ch04_5.s2 @8.7s ~5.4s `ch04_5:Eine`} Eine Runde dauert etwa 90 Minuten, und ein großer Teil davon liegt im Erdschatten. {ch04_5.s3 @14.1s ~2.8s `ch04_5:Um#2`} Um 13:09 Uhr geht die Sonne unter.

## Ý đồ hình ch04
## ch04 · Terminate
- Mở: F01 phòng điều khiển 16.07; thẻ nhân vật „Shane Kimbrough · CAPCOM, Houston“ (F06); o06 trên F01 6:03-6:14 kèm phụ đề.
- Terminate / Abort (F24): chữ thẻ duy nhất „Terminate“ dạng thẻ tàu nhỏ (không bảng so sánh to); so sánh báo cháy / tan ca chỉ ở lời.
- Màu đỏ cảnh báo được phép một lần ở chữ „Terminate“, không X đỏ.
- ch04_3: F01 thân trạm + I06 Cassidy (giàn Z1), nhịp 4 s.
- ch04_4: tay vịn, dây an toàn (F01 4:38, I02, I03); thẻ mốc „13:08 UTC“ (F25) lúc liên lạc gãy; âm thanh radio vỡ vụn nhẹ dưới lời (hiệu ứng, không phải tiếng gốc thật).
- ch04_5: F01 đầu băng ánh đỏ tối, thẻ mốc „13:09 UTC“ (F26) đúng chữ "Sonne geht unter".
- Nhịp tăng: cảnh 3-4 s, nhưng cấm cảnh dưới 1 s, không quá 3 cảnh dưới 2 s liền nhau.
- Chuyển sang ch05: hạ sáng về gần đen trong 1 s, thẻ chương hiện trên nền tối.
- Không minh họa trong chương; không quá 3 lớp chữ / phút vì đã có phụ đề o06.
- Phụ đề o06 ghi „brechen … ab“: lời ngay sau giải thích chữ thật là Terminate; thẻ „Terminate“ hiện sau khi phụ đề tắt.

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

## Tờ ứng viên ch04 (chỉ mục)
# Tờ ứng viên E007 ch04

7 trang cho 15 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 11,500 token ảnh. Khung: cache 36.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch04_1.s1 · `ch04_1` · lời 6.0 s (đúng)
> Die Entscheidung trifft Flugdirektor David Korth. Am Mikrofon sitzt der Astronaut Shane Kimbrough.
- A `F01@346.2` F01 348.0-353.3 s · dãy bàn điều khiển đông nhân viên, người áo trắng bước đi ra khỏi khung bên phải · nơi phòng điều khiển sứ mệnh
- B `F01@353.3` F01 353.3-355.0 s · máy quay lia sang trái dọc theo dãy bàn điều khiển có nhiều nhân viên ngồi làm việc · nơi phòng điều khiển sứ mệnh

## page_01.jpg · ch04_1.s2 · `ch04_1:Er` · lời 3.1 s (đúng)
> Er ist Capcom, die Stimme der Bodenkontrolle.
- A `F01@346.2` F01 348.0-353.3 s · dãy bàn điều khiển đông nhân viên, người áo trắng bước đi ra khỏi khung bên phải · nơi phòng điều khiển sứ mệnh
- B `F01@353.3` F01 353.3-355.0 s · máy quay lia sang trái dọc theo dãy bàn điều khiển có nhiều nhân viên ngồi làm việc · nơi phòng điều khiển sứ mệnh

## page_02.jpg · ch04_2.s1 · `ch04_2` · lời 7.1 s (đúng)
> Im Funk klingt das nach Abbruch. Im Regelwerk der NASA ist es ein bestimmtes Wort: Terminate, nicht Abort.
- A `F01@353.3` F01 355.0-360.5 s · máy quay lia sang trái dọc theo dãy bàn điều khiển có nhiều nhân viên ngồi làm việc · nơi phòng điều khiển sứ mệnh
- B `F01@360.5` F01 360.5-363.0 s · nhân viên làm việc bên dãy bàn điều khiển, một người áo trắng tiến vào trao đổi ở tiền cảnh · nơi phòng điều khiển
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_02.jpg · ch04_2.s2 · `ch04_2:Abort#2` · lời 4.4 s (đúng)
> Abort heißt: alles liegen lassen, beide sofort zurück in die Schleuse.
- A `F01@353.3` F01 355.0-360.5 s · máy quay lia sang trái dọc theo dãy bàn điều khiển có nhiều nhân viên ngồi làm việc · nơi phòng điều khiển sứ mệnh
- B `F01@360.5` F01 360.5-363.0 s · nhân viên làm việc bên dãy bàn điều khiển, một người áo trắng tiến vào trao đổi ở tiền cảnh · nơi phòng điều khiển
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_03.jpg · ch04_2.s3 · `ch04_2:Terminate#2` · lời 5.1 s (đúng)
> Terminate heißt: geordnet beenden. Wie Feueralarm und früher Feierabend.
- A `F01@360.5` F01 360.5-363.0 s · nhân viên làm việc bên dãy bàn điều khiển, một người áo trắng tiến vào trao đổi ở tiền cảnh · nơi phòng điều khiển
- B `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_04.jpg · ch04_2.s4 · `ch04_2:Beim` · lời 4.9 s (đúng)
> Beim einen rennt man sofort raus, beim anderen räumt man vorher noch das Werkzeug weg.
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_05.jpg · ch04_3.s1 · `ch04_3` · lời 4.4 s (đúng)
> Warum geht Parmitano ausgerechnet jetzt allein zurück? Genau deshalb.
- A `F01@103.8` F01 104.0-110.0 s · thân mô-đun tàu vũ trụ với dây cáp, thiết bị cơ khí và đồ bảo hộ phi hành gia · nơi ngoài trạm vũ trụ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I06` I06 ảnh · ISS036-E-016781: EVA-22 Cassidy July 9 2013

## page_05.jpg · ch04_3.s2 · `ch04_3:Er` · lời 7.6 s (đúng)
> Er soll vorausgehen, auf direktem Weg zur Schleuse. Cassidy bleibt am Gitterträger Z1, räumt auf und kommt nach.
- A `F01@103.8` F01 104.0-110.0 s · thân mô-đun tàu vũ trụ với dây cáp, thiết bị cơ khí và đồ bảo hộ phi hành gia · nơi ngoài trạm vũ trụ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I06` I06 ảnh · ISS036-E-016781: EVA-22 Cassidy July 9 2013

## page_06.jpg · ch04_4.s1 · `ch04_4` · lời 6.6 s (đúng)
> Um 13:06 Uhr macht sich Parmitano auf den Weg. Er hangelt sich an den Haltegriffen entlang, Hand über Hand.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@277.7` F01 278.0-284.0 s · phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ · nơi ngoài không gian
- C `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013

## page_06.jpg · ch04_4.s2 · `ch04_4:Eine` · lời 5.7 s (đúng)
> Eine Sicherungsleine verbindet ihn mit der Station. Um 13:08 Uhr wird der Funk brüchig.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@277.7` F01 278.0-284.0 s · phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ · nơi ngoài không gian
- C `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013

## page_06.jpg · ch04_4.s3 · `ch04_4:Das` · lời 4.4 s (đúng)
> Das Wasser hat die Kopfhörer und das Mikrofon in seiner Stoffhaube erreicht.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@277.7` F01 278.0-284.0 s · phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ · nơi ngoài không gian
- C `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013

## page_06.jpg · ch04_4.s4 · `ch04_4:Die#2` · lời 4.0 s (đúng)
> Die Stimmen aus Houston kommen nur noch in Fetzen.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F01@277.7` F01 278.0-284.0 s · phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ · nơi ngoài không gian
- C `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013

## page_07.jpg · ch04_5.s1 · `ch04_5` · lời 8.7 s (đúng)
> Dazu kommt etwas, das sich nicht verschieben lässt. Die ISS rast mit rund 28.000 Kilometern pro Stunde um die Erde.
- A `F01@0.0` F01 0.0-7.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_07.jpg · ch04_5.s2 · `ch04_5:Eine` · lời 5.4 s (đúng)
> Eine Runde dauert etwa 90 Minuten, und ein großer Teil davon liegt im Erdschatten.
- A `F01@0.0` F01 0.0-7.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_07.jpg · ch04_5.s3 · `ch04_5:Um#2` · lời 2.8 s (đúng)
> Um 13:09 Uhr geht die Sonne unter.
- A `F01@0.0` F01 0.0-7.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013


## Trang tờ ứng viên ch04 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch04/page_07.jpg` (~1,700 token)
