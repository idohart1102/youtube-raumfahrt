# Gói phiên Opus: ke-hoach-chuong ch06 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **17,097 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch06 + mốc giọng | 756 |  |
| Ý đồ hình ch06 | 379 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch06 (chỉ mục) | 2,593 |  |
| Lỗi lint mang nghĩa ch06 | 0 | chưa có |
| Cảnh hiện có ch06 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch06 | 11,100 |  |

## Kịch bản ch06 + mốc giọng
### ch06 Sechs Minuten
[ch06_1] {ch06_1.s1 @0.0s ~7.2s `ch06_1`} Um 13:26 Uhr ist Cassidy da. Er schließt die Außenluke und verriegelt sie. In der Schleuse herrscht noch Vakuum. {ch06_1.s2 @7.2s ~4.7s `ch06_1:Den`} Den Helm abnehmen kann man erst, wenn die Kammer wieder voller Luft ist. {ch06_1.s3 @11.9s ~3.8s `ch06_1:Vorher`} Vorher wäre es kein Rettungsmanöver, sondern das Ende.
[ch06_2] {ch06_2.s1 @0.0s ~9.1s `ch06_2`} Um 13:29 Uhr beginnt der Druckausgleich. Mit diesem Moment endet der Außenbordeinsatz offiziell, nach einer Stunde und 32 Minuten. {ch06_2.s2 @9.1s ~7.7s `ch06_2:Es`} Es ist das normale Verfahren, nicht die Notfallvariante. Am Boden weiß niemand genau, wie hoch das Wasser steht. {ch06_2.s3 @16.8s ~3.6s `ch06_2:Der#3`} Der Sprechfunk zu Parmitano ist praktisch tot.
[ch06_3] {ch06_3.s1 @0.0s ~6.7s `ch06_3`} In der engen Kammer kann Parmitano weder sprechen noch hören. Er bleibt ruhig. Er atmet flach, durch den Mund. {ch06_3.s2 @7.1s ~4.7s `ch06_3:Dann`} Dann tut er das Einzige, was ihm bleibt: Er drückt den Handschuh von Chris Cassidy. {ch06_3.s3 @12.1s ~5.4s `ch06_3:Es`} Es ist derselbe Mann, an dessen Seite er eine Woche zuvor zum ersten Mal ausgestiegen ist. {ch06_3.s4 @17.8s ~4.3s `ch06_3:Wenn`} Wenn Cassidy sich per Handzeichen vergewissert, hebt Parmitano den Daumen.
[ch06_4] {ch06_4.s1 @0.0s ~8.5s `ch06_4`} Cassidy schaut durch das Visier und meldet nach Houston: „Er sieht elend aus, aber es geht ihm gut.“ Um 13:35 Uhr öffnet sich die innere Luke. {ch06_4.s2 @8.5s ~6.6s `ch06_4:Pawel`} Pawel Winogradow, Fjodor Jurtschichin und Karen Nyberg ziehen ihm die Handschuhe aus und lösen den Helm. {ch06_4.s3 @15.1s ~6.3s `ch06_4:Um#2`} Um 13:38 Uhr ist der Helm ab. Eine Kugel aus Wasser schwebt heraus, und sie fangen sie mit Handtüchern ein. {ch06_4.s4 @21.4s ~3.6s `ch06_4:Seit`} Seit seinem ersten Funkspruch sind 57 Minuten vergangen.
[ch06_5] {ch06_5.s1 @0.0s ~4.5s `ch06_5`} Ein Astronaut, gerettet. Ein Anzug mit einem seltsamen Defekt. {ch06_5.s2 @4.7s ~5.0s `ch06_5:Es`} Es sieht aus wie ein unglücklicher Einzelfall. Dann blättern die Ermittler eine Woche zurück.

## Ý đồ hình ch06
## ch06 · Sechs Minuten
- Màu: ánh đèn chốt gió ấm vàng nhạt, chật; khung chặt, ít chuyển động máy.
- ch06_1: thẻ mốc „13:26 UTC“ (F31) trên F01 2:26; I12 bên trong Quest.
- ch06_2: thẻ „1 Stunde 32 Minuten“ (F32) dạng thẻ mốc; F01 phòng điều khiển + F02 cho câu "Am Boden weiß niemand genau".
- ch06_3: cận tay (F01 2:48), F12, I15; câu bóp găng Cassidy (F33) là trả cài #2: cắt đúng nhịp, giữ cảnh 5-6 s.
- ch06_4: câu Cassidy „He looks miserable, but he's OK“ (F35) đọc giọng Konrad, đặt TRƯỚC cảnh tháo mũ; sau đó F01 tổ ISS (Nyberg, Winogradow, Jurtschichin) với bộ đồ, I17, I16.
- Thẻ mốc „13:38 UTC“ (F34) lúc tháo mũ; khối nước tròn chỉ ở lời, hình D02 là mũ có nước (đúng vật, không gán ngày).
- ch06_5: thẻ „57 Minuten“ (F34) trên I09; nhịp chậm, thở ra.
- Không thẻ nhân vật cho Winogradow / Nyberg (tránh vượt trần chữ); chân dung I17, I16 tự nói.
- Kết chương: zoom chậm I09 (EMU 3011) với câu "blättern die Ermittler eine Woche zurück".
- Luật cứng 5 không vướng (không ai chết), nhưng giữ giọng hình trầm, không phóng đại khối nước bằng hiệu ứng.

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

## Tờ ứng viên ch06 (chỉ mục)
# Tờ ứng viên E007 ch06

7 trang cho 16 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 11,100 token ảnh. Khung: cache 30, thiếu 15.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch06_1.s1 · `ch06_1` · lời 7.2 s (đúng)
> Um 13:26 Uhr ist Cassidy da. Er schließt die Außenluke und verriegelt sie. In der Schleuse herrscht noch Vakuum.
- A `F01@139.8` F01 146.0-147.0 s · phi hành gia mặc đồ bảo hộ thao tác với dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- B `F01@147.0` F01 147.0-153.0 s · phi hành gia mặc đồ bảo hộ và hệ thống dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## page_01.jpg · ch06_1.s2 · `ch06_1:Den` · lời 4.7 s (đúng)
> Den Helm abnehmen kann man erst, wenn die Kammer wieder voller Luft ist.
- A `F01@139.8` F01 146.0-147.0 s · phi hành gia mặc đồ bảo hộ thao tác với dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- B `F01@147.0` F01 147.0-153.0 s · phi hành gia mặc đồ bảo hộ và hệ thống dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## page_01.jpg · ch06_1.s3 · `ch06_1:Vorher` · lời 3.8 s (đúng)
> Vorher wäre es kein Rettungsmanöver, sondern das Ende.
- A `F01@139.8` F01 146.0-147.0 s · phi hành gia mặc đồ bảo hộ thao tác với dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- B `F01@147.0` F01 147.0-153.0 s · phi hành gia mặc đồ bảo hộ và hệ thống dây cáp, thiết bị · nơi trong khoang tàu vũ trụ
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## page_02.jpg · ch06_2.s1 · `ch06_2` · lời 9.1 s (đúng)
> Um 13:29 Uhr beginnt der Druckausgleich. Mit diesem Moment endet der Außenbordeinsatz offiziell, nach einer Stunde und 32 Minuten.
- A `F01@339.0` F01 341.0-346.2 s · nhân viên ngồi trước màn hình điều khiển, người áo trắng đứng trao đổi cạnh bàn · nơi phòng điều khiển sứ mệnh
- B `F01@346.2` F01 346.2-348.0 s · dãy bàn điều khiển đông nhân viên, người áo trắng bước đi ra khỏi khung bên phải · nơi phòng điều khiển sứ mệnh

## page_02.jpg · ch06_2.s2 · `ch06_2:Es` · lời 7.7 s (đúng)
> Es ist das normale Verfahren, nicht die Notfallvariante. Am Boden weiß niemand genau, wie hoch das Wasser steht.
- A `F01@339.0` F01 341.0-346.2 s · nhân viên ngồi trước màn hình điều khiển, người áo trắng đứng trao đổi cạnh bàn · nơi phòng điều khiển sứ mệnh
- B `F01@346.2` F01 346.2-348.0 s · dãy bàn điều khiển đông nhân viên, người áo trắng bước đi ra khỏi khung bên phải · nơi phòng điều khiển sứ mệnh

## page_02.jpg · ch06_2.s3 · `ch06_2:Der#3` · lời 3.6 s (đúng)
> Der Sprechfunk zu Parmitano ist praktisch tot.
- A `F01@339.0` F01 341.0-346.2 s · nhân viên ngồi trước màn hình điều khiển, người áo trắng đứng trao đổi cạnh bàn · nơi phòng điều khiển sứ mệnh
- B `F01@346.2` F01 346.2-348.0 s · dãy bàn điều khiển đông nhân viên, người áo trắng bước đi ra khỏi khung bên phải · nơi phòng điều khiển sứ mệnh

## page_03.jpg · ch06_3.s1 · `ch06_3` · lời 6.7 s (đúng)
> In der engen Kammer kann Parmitano weder sprechen noch hören. Er bleibt ruhig. Er atmet flach, durch den Mund.
- A `F12@173.7` F12 180.0-181.6 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- B `F12@181.6` F12 181.6-189.5 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- C `F12@189.5` F12 189.5-192.0 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn

## page_03.jpg · ch06_3.s2 · `ch06_3:Dann` · lời 4.7 s (đúng)
> Dann tut er das Einzige, was ihm bleibt: Er drückt den Handschuh von Chris Cassidy.
- A `F12@173.7` F12 180.0-181.6 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- B `F12@181.6` F12 181.6-189.5 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- C `F12@189.5` F12 189.5-192.0 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn

## page_04.jpg · ch06_3.s3 · `ch06_3:Es` · lời 5.4 s (đúng)
> Es ist derselbe Mann, an dessen Seite er eine Woche zuvor zum ersten Mal ausgestiegen ist.
- A `F12@181.6` F12 181.6-189.5 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- B `F12@189.5` F12 189.5-192.0 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## page_04.jpg · ch06_3.s4 · `ch06_3:Wenn` · lời 4.3 s (đúng)
> Wenn Cassidy sich per Handzeichen vergewissert, hebt Parmitano den Daumen.
- A `F12@181.6` F12 181.6-189.5 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- B `F12@189.5` F12 189.5-192.0 s · không có (khung đen hoàn toàn) · hỏng: khung đen hoàn toàn
- C `I15` I15 ảnh · JSC2013-E-013362: Chris Cassidy Official Portrait

## page_05.jpg · ch06_4.s1 · `ch06_4` · lời 8.5 s (đúng)
> Cassidy schaut durch das Visier und meldet nach Houston: „Er sieht elend aus, aber es geht ihm gut.“ Um 13:35 Uhr öffnet sich die innere Luke.
- A `F01@429.0` F01 429.0-436.0 s · nhóm phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `F01@436.7` F01 437.0-444.0 s · nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- C `I17` I17 ảnh · JSC2013-E-013363: Pavel Vinogradov Official Portrait

## page_05.jpg · ch06_4.s2 · `ch06_4:Pawel` · lời 6.6 s (đúng)
> Pawel Winogradow, Fjodor Jurtschichin und Karen Nyberg ziehen ihm die Handschuhe aus und lösen den Helm.
- A `F01@429.0` F01 429.0-436.0 s · nhóm phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `F01@436.7` F01 437.0-444.0 s · nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- C `I17` I17 ảnh · JSC2013-E-013363: Pavel Vinogradov Official Portrait

## page_06.jpg · ch06_4.s3 · `ch06_4:Um#2` · lời 6.3 s (đúng)
> Um 13:38 Uhr ist der Helm ab. Eine Kugel aus Wasser schwebt heraus, und sie fangen sie mit Handtüchern ein.
- A `F01@436.7` F01 437.0-444.0 s · nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `I16` I16 ảnh · JSC2012-E-238484: Karen Nyberg Official Portrait
- C `I17` I17 ảnh · JSC2013-E-013363: Pavel Vinogradov Official Portrait

## page_06.jpg · ch06_4.s4 · `ch06_4:Seit` · lời 3.6 s (đúng)
> Seit seinem ersten Funkspruch sind 57 Minuten vergangen.
- A `F01@436.7` F01 437.0-444.0 s · nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `I16` I16 ảnh · JSC2012-E-238484: Karen Nyberg Official Portrait
- C `I17` I17 ảnh · JSC2013-E-013363: Pavel Vinogradov Official Portrait

## page_07.jpg · ch06_5.s1 · `ch06_5` · lời 4.5 s (đúng)
> Ein Astronaut, gerettet. Ein Anzug mit einem seltsamen Defekt.
- A `F01@452.2` F01 452.2-459.9 s · nhóm phi hành gia nâng và chỉnh bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `I09` I09 ảnh · ISS036-E-038556: Quest Airlock EMU 3011 Inspection

## page_07.jpg · ch06_5.s2 · `ch06_5:Es` · lời 5.0 s (đúng)
> Es sieht aus wie ein unglücklicher Einzelfall. Dann blättern die Ermittler eine Woche zurück.
- A `F01@452.2` F01 452.2-459.9 s · nhóm phi hành gia nâng và chỉnh bộ đồ vũ trụ trắng · nơi khoang trạm vũ trụ
- B `I09` I09 ảnh · ISS036-E-038556: Quest Airlock EMU 3011 Inspection


## Trang tờ ứng viên ch06 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch06/page_07.jpg` (~1,300 token)
