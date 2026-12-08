# Gói phiên Opus: ke-hoach-chuong ch07 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **16,507 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch07 + mốc giọng | 636 |  |
| Ý đồ hình ch07 | 348 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch07 (chỉ mục) | 2,154 |  |
| Lỗi lint mang nghĩa ch07 | 0 | chưa có |
| Cảnh hiện có ch07 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch07 | 11,100 |  |

## Kịch bản ch07 + mốc giọng
### ch07 Eine Woche vorher
[ch07_1] {ch07_1.s1 @0.0s ~5.9s `ch07_1`} War das wirklich das erste Mal? Die Antwort liegt sieben Tage zurück, beim 9. Juli. {ch07_1.s2 @6.2s ~6.4s `ch07_1:Nach`} Nach dem ersten Ausstieg, als die Schleuse wieder unter Druck steht, findet die Crew Wasser im Helm von Parmitano. {ch07_1.s3 @13.0s ~4.5s `ch07_1:Einen`} Einen halben bis einen ganzen Liter. Seine Stoffhaube ist durchnässt. {ch07_1.s4 @17.9s ~10.5s `ch07_1:Damals`} Damals lautet die Erklärung: der Trinkbeutel. Parmitano hatte sich in der Schleuse vorgebeugt, Kinn oder Oberkörper hätten auf das Beißventil gedrückt. Ein banales Leck.
[ch07_2] {ch07_2.s1 @0.0s ~6.2s `ch07_2`} Erinnert ihr euch an seinen ersten Funkspruch? „Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“ Am 16. {ch07_2.s2 @6.4s ~4.5s `ch07_2:Juli`} Juli hat er genau diese alte Erklärung im Kopf, deshalb saugt er den Beutel leer. {ch07_2.s3 @11.1s ~4.1s `ch07_2:Und`} Und der leere Beutel zeigt: Die Erklärung vom 9. Juli war falsch. {ch07_2.s4 @15.4s ~2.6s `ch07_2:Die#3`} Die Kommission nennt es eine Fehldiagnose.
[ch07_3] {ch07_3.s1 @0.0s ~8.1s `ch07_3`} Nach dem 9. Juli gibt es keine offizielle Untersuchung der Anomalie. Niemand analysiert das Wasser. Der Trinkbeutel wird ersetzt. {ch07_3.s2 @8.4s ~4.8s `ch07_3:Und`} Und derselbe Anzug, Nummer 3011, geht sieben Tage später wieder nach draußen.
[PAUSE 1.2s]
[ch07_4] {ch07_4.s1 @0.0s ~14.6s `ch07_4`} Im Untersuchungsbericht steht später ein nüchterner Satz. Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende des ersten Ausstiegs, EVA-22, richtig untersucht worden wäre. Die Warnung war also da. {ch07_4.s2 @14.6s ~6.3s `ch07_4:Sie`} Sie lag eine Woche lang in einem Anzug, der als repariert galt. Was steckte wirklich in diesem Anzug?

## Ý đồ hình ch07
## ch07 · Eine Woche vorher
- Màu: lùi về ánh sáng ban ngày EVA-22 (F03, I05, I07), hơi bạc màu như hồ sơ cũ.
- Mở: thẻ mốc không lặp „9. Juli 2013 · EVA-22“ (đã có ở ch02), chỉ thẻ „0,5 bis 1 Liter“ (F11).
- ch07_1: F03 EVA-22, F06 Parmitano kể lần đầu, D03 máy lia vào van cắn túi uống cho câu cúi người trong chốt gió (F14).
- ch07_2: trả cài #1: nhắc o01 bằng chữ trích ngắn trên I02 (không phát lại tiếng gốc); D01 dòng chữ "misdiagnosed" được nhấn bằng khung sáng (trang gốc, không thêm chữ).
- ch07_3: I08, I10, I01 nhịp 4 s; thẻ „7 Tage“ (F15).
- [PAUSE 1.2s] trên D01, im lặng.
- ch07_4: câu MIB (F15) đọc giọng Konrad, máy trượt dọc trang D01 / D04 thật (có chuyển động camera để tính tư liệu thật).
- Dấu X đỏ duy nhất của tập (nếu dùng) đặt ở đây trên chữ "Trinkbeutel" của giải thích cũ; nếu không cần thì bỏ.
- Không minh họa; toàn tư liệu thật.
- Kết chương trên câu "Was steckte wirklich in diesem Anzug?": cận I08 phần ba lô PLSS, dẫn thẳng vào D03 ở ch08.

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

## Tờ ứng viên ch07 (chỉ mục)
# Tờ ứng viên E007 ch07

7 trang cho 12 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 11,100 token ảnh. Khung: cache 37.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch07_1.s1 · `ch07_1` · lời 5.9 s (đúng)
> War das wirklich das erste Mal? Die Antwort liegt sieben Tage zurück, beim 9. Juli.
- A `F03@66.3` F03 67.0-74.0 s · Phi hành gia đeo găng tay thao tác trên thiết bị ngoài không gian · nơi Ngoài không gian
- B `F06@120.0` F06 120.0-128.0 s · Phi hành gia mặc áo polo đen cầm micro rồi hạ tay trước bụng khi nói chuyện trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `F06@128.0` F06 128.0-135.0 s · Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị

## page_01.jpg · ch07_1.s2 · `ch07_1:Nach` · lời 6.4 s (đúng)
> Nach dem ersten Ausstieg, als die Schleuse wieder unter Druck steht, findet die Crew Wasser im Helm von Parmitano.
- A `F03@66.3` F03 67.0-74.0 s · Phi hành gia đeo găng tay thao tác trên thiết bị ngoài không gian · nơi Ngoài không gian
- B `F06@120.0` F06 120.0-128.0 s · Phi hành gia mặc áo polo đen cầm micro rồi hạ tay trước bụng khi nói chuyện trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `F06@128.0` F06 128.0-135.0 s · Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị

## page_02.jpg · ch07_1.s3 · `ch07_1:Einen` · lời 4.5 s (đúng)
> Einen halben bis einen ganzen Liter. Seine Stoffhaube ist durchnässt.
- A `F06@120.0` F06 120.0-128.0 s · Phi hành gia mặc áo polo đen cầm micro rồi hạ tay trước bụng khi nói chuyện trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- B `F06@128.0` F06 128.0-135.0 s · Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I05` I05 ảnh · ISS036-E-016625: EVA-22 Parmitano July 9 2013

## page_03.jpg · ch07_1.s4 · `ch07_1:Damals` · lời 10.5 s (đúng)
> Damals lautet die Erklärung: der Trinkbeutel. Parmitano hatte sich in der Schleuse vorgebeugt, Kinn oder Oberkörper hätten auf das Beißventil gedrückt. Ein banales Leck.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `F06@128.0` F06 128.0-135.0 s · Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I05` I05 ảnh · ISS036-E-016625: EVA-22 Parmitano July 9 2013

## page_04.jpg · ch07_2.s1 · `ch07_2` · lời 6.2 s (đúng)
> Erinnert ihr euch an seinen ersten Funkspruch? „Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“ Am 16.
- A `F06@160.0` F06 160.0-168.0 s · Phi hành gia mặc áo polo đen cầm micro, tay trái cử chỉ khi nói chuyện trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- B `F06@168.0` F06 168.0-175.0 s · Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013

## page_04.jpg · ch07_2.s2 · `ch07_2:Juli` · lời 4.5 s (đúng)
> Juli hat er genau diese alte Erklärung im Kopf, deshalb saugt er den Beutel leer.
- A `F06@160.0` F06 160.0-168.0 s · Phi hành gia mặc áo polo đen cầm micro, tay trái cử chỉ khi nói chuyện trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- B `F06@168.0` F06 168.0-175.0 s · Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013

## page_05.jpg · ch07_2.s3 · `ch07_2:Und` · lời 4.1 s (đúng)
> Und der leere Beutel zeigt: Die Erklärung vom 9. Juli war falsch.
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `F06@168.0` F06 168.0-175.0 s · Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013

## page_05.jpg · ch07_2.s4 · `ch07_2:Die#3` · lời 2.6 s (đúng)
> Die Kommission nennt es eine Fehldiagnose.
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `F06@168.0` F06 168.0-175.0 s · Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý · nơi Trong khoang trạm vũ trụ nhiều thiết bị
- C `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013

## page_06.jpg · ch07_3.s1 · `ch07_3` · lời 8.1 s (đúng)
> Nach dem 9. Juli gibt es keine offizielle Untersuchung der Anomalie. Niemand analysiert das Wasser. Der Trinkbeutel wird ersetzt.
- A `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- B `I10` I10 ảnh · ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub

## page_06.jpg · ch07_3.s2 · `ch07_3:Und` · lời 4.8 s (đúng)
> Und derselbe Anzug, Nummer 3011, geht sieben Tage später wieder nach draußen.
- A `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- B `I10` I10 ảnh · ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub

## page_07.jpg · ch07_4.s1 · `ch07_4` · lời 14.6 s (đúng)
> Im Untersuchungsbericht steht später ein nüchterner Satz. Der Vorfall hätte verhindert werden können, wenn das Wasser am Ende des ersten Ausstiegs, EVA-22, richtig untersucht worden wäre. Die Warnung war also da.
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `D04` D04 ảnh · NASA MIB 2014 Page 62: EMU 3011 Fan Pump Separator Inspection

## page_07.jpg · ch07_4.s2 · `ch07_4:Sie` · lời 6.3 s (đúng)
> Sie lag eine Woche lang in einem Anzug, der als repariert galt. Was steckte wirklich in diesem Anzug?
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `D04` D04 ảnh · NASA MIB 2014 Page 62: EMU 3011 Fan Pump Separator Inspection


## Trang tờ ứng viên ch07 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_06.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch07/page_07.jpg` (~1,300 token)
