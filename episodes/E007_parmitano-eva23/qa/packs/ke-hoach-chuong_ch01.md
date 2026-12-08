# Gói phiên Opus: ke-hoach-chuong ch01 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **12,822 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch01 + mốc giọng | 531 |  |
| Ý đồ hình ch01 | 413 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch01 (chỉ mục) | 1,509 |  |
| Lỗi lint mang nghĩa ch01 | 0 | chưa có |
| Cảnh hiện có ch01 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch01 | 8,100 |  |

## Kịch bản ch01 + mốc giọng
### ch01 Wasser hat kein Unten
[ch01_1] {ch01_1.s1 @0.0s ~10.1s `ch01_1`} Auf der Erde wäre so ein Leck lästig, aber harmlos. Das Wasser würde nach unten laufen, in den Kragen, in den Anzug. Ein nasser Hals, mehr nicht. {ch01_1.s2 @10.4s ~3.0s `ch01_1:In#3`} In der Schwerelosigkeit gibt es dieses Unten nicht.
[ch01_2] {ch01_2.s1 @0.0s ~5.8s `ch01_2`} Dort hält sich Wasser an allem fest, was es berührt. Die Kraft dahinter heißt Oberflächenspannung. {ch01_2.s2 @6.0s ~4.6s `ch01_2:Es#2`} Es ist dieselbe Kraft, die einen Regentropfen an einer Fensterscheibe hängen lässt. {ch01_2.s3 @10.9s ~9.0s `ch01_2:Im`} Im Helm legt sich das Wasser als Film auf die Haut. Es kriecht vom Nacken über die Ohren nach vorn, über die Augen, bis vor Nase und Mund. {ch01_2.s4 @20.2s ~4.4s `ch01_2:Die#7`} Die Stoffhaube unter dem Helm saugt sich voll, dann nimmt sie nichts mehr auf.
[ch01_3] {ch01_3.s1 @0.0s ~4.8s `ch01_3`} Und wegwischen? Unmöglich. Zwischen Gesicht und Hand liegt ein Visier.
[ch01_4] {ch01_4.s1 @0.0s ~7.3s `ch01_4`} Dieser Tag stellt also zwei Fragen. Wie kann ein Mensch an der Raumstation in anderthalb Litern Wasser beinahe ertrinken? {ch01_4.s2 @7.6s ~5.0s `ch01_4:Und`} Und warum hatte sein Anzug genau diesen Fehler eine Woche vorher schon angekündigt? {ch01_4.s3 @12.8s ~5.4s `ch01_4:Die#3`} Die Antworten stehen in einem Untersuchungsbericht der NASA, 222 Seiten lang. {ch01_4.s4 @18.6s ~3.9s `ch01_4:Sie`} Sie beginnen bei einem Mann, der vor allem eines wollte: fliegen.

## Ý đồ hình ch01
## ch01 · Wasser hat kein Unten
- Mở bằng D02 (mũ EMU có nước) và F04 bộ đồ trong khoang: nhịp chậm 5-7 s mỗi cảnh, lời giả định "Auf der Erde".
- SA BÀN S1 bắt buộc trước 2:00 (ước 1:07-1:35), đoạn ch01_2: mặt cắt mũ EMU chiều sâu, màng nước theo sức căng bề mặt bò từ gáy qua tai lên mắt, mũi; mũ vải thấm đầy (F27, F08).
- S1 dựng cách a: PNG nền trong (mô hình mũ, đầu người dạng sa bàn, không mặt người AI), nền tối 9router, Remotion lo camera xoay 15-20°, lớp nước dâng theo câu.
- So sánh giọt mưa trên kính: 2-3 s chèn trong S1 (cùng bảng màu), không cảnh stock.
- Khối S1 12-15 s, phần còn lại của ch01_2 xen D02 / F01 thật để khối minh họa liền ≤ 30 s.
- "Und wegwischen? Unmöglich.": cắt gắt sang I05 (kính mũ) rồi F01 găng tay; nhịp ngắt 2 s, im lặng nửa giây.
- Màu: xanh lạnh tăng dần, đỏ không xuất hiện.
- ch01_4: D01 (bìa MIB, máy trượt chậm từ dưới lên, thẻ tàu không cần), F02 họp báo, kết bằng I13 Parmitano ở Cupola cho "fliegen".
- Thẻ: không thẻ thông tin (đã có S1 và chữ sa bàn); thanh dòng thời gian bắt đầu chạy từ chương này.
- Chữ trên sa bàn tối đa 2 nhãn ngắn („Oberflächenspannung“, „Stoffhaube“), tính vào trần 4 lớp / phút.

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

## Tờ ứng viên ch01 (chỉ mục)
# Tờ ứng viên E007 ch01

5 trang cho 7 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 8,100 token ảnh. Khung: cache 34.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch01_1.s1 · `ch01_1` · lời 10.1 s (đúng)
> Auf der Erde wäre so ein Leck lästig, aber harmlos. Das Wasser würde nach unten laufen, in den Kragen, in den Anzug. Ein nasser Hals, mehr nicht.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `F04@14.2` F04 21.0-21.4 s · Khoang thiết bị trạm vũ trụ và phi hành gia đi bộ ngoài không gian · nơi Trạm vũ trụ quốc tế (ISS) · hỏng: mối nối chuyển cảnh, ám màu tím hồng nặng và có vệt nhiễu ngang
- C `F04@21.4` F04 21.4-28.0 s · Thiết bị và bộ đồ du hành vũ trụ bên trong khoang tàu · nơi Trong khoang tàu vũ trụ

## page_01.jpg · ch01_1.s2 · `ch01_1:In#3` · lời 3.0 s (đúng)
> In der Schwerelosigkeit gibt es dieses Unten nicht.
- A `D02` D02 ảnh · NASA MIB 2014 Figure 1-1: EMU With Water in Helmet (Post-EVA 23 Screening Test)
- B `F04@14.2` F04 21.0-21.4 s · Khoang thiết bị trạm vũ trụ và phi hành gia đi bộ ngoài không gian · nơi Trạm vũ trụ quốc tế (ISS) · hỏng: mối nối chuyển cảnh, ám màu tím hồng nặng và có vệt nhiễu ngang
- C `F04@21.4` F04 21.4-28.0 s · Thiết bị và bộ đồ du hành vũ trụ bên trong khoang tàu · nơi Trong khoang tàu vũ trụ

## page_02.jpg · ch01_3.s1 · `ch01_3` · lời 4.8 s (đúng)
> Und wegwischen? Unmöglich. Zwischen Gesicht und Hand liegt ein Visier.
- A `F01@270.7` F01 271.0-277.0 s · bàn tay phi hành gia thao tác dọc bề mặt thân tàu vũ trụ · nơi ngoài không gian · hỏng: nhiễu sọc ngang nhẹ ở khung giữa
- B `I05` I05 ảnh · ISS036-E-016625: EVA-22 Parmitano July 9 2013

## page_03.jpg · ch01_4.s1 · `ch01_4` · lời 7.3 s (đúng)
> Dieser Tag stellt also zwei Fragen. Wie kann ein Mensch an der Raumstation in anderthalb Litern Wasser beinahe ertrinken?
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `F02@19.9` F02 20.0-26.6 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo
- C `F02@26.6` F02 26.6-33.2 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo

## page_03.jpg · ch01_4.s2 · `ch01_4:Und` · lời 5.0 s (đúng)
> Und warum hatte sein Anzug genau diesen Fehler eine Woche vorher schon angekündigt?
- A `D01` D01 ảnh · NASA MIB 2014 Report Cover: ISS EVA Suit Water Intrusion
- B `F02@19.9` F02 20.0-26.6 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo
- C `F02@26.6` F02 26.6-33.2 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo

## page_04.jpg · ch01_4.s3 · `ch01_4:Die#3` · lời 5.4 s (đúng)
> Die Antworten stehen in einem Untersuchungsbericht der NASA, 222 Seiten lang.
- A `F02@19.9` F02 20.0-26.6 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo
- B `F02@26.6` F02 26.6-33.2 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo
- C `F02@33.2` F02 33.2-40.0 s · cận cảnh người đàn ông mặc vest cà vạt sọc đang phát biểu tại bàn họp báo, thẻ tên hiện ở khung cuối · nơi phòng họp báo

## page_05.jpg · ch01_4.s4 · `ch01_4:Sie` · lời 3.9 s (đúng)
> Sie beginnen bei einem Mann, der vor allem eines wollte: fliegen.
- A `F02@26.6` F02 26.6-33.2 s · toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu · nơi phòng họp báo
- B `F02@33.2` F02 33.2-40.0 s · cận cảnh người đàn ông mặc vest cà vạt sọc đang phát biểu tại bàn họp báo, thẻ tên hiện ở khung cuối · nơi phòng họp báo
- C `I13` I13 ảnh · ISS036-E-005771: Luca Parmitano in ISS Cupola

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch01_2: a: sa bàn chiều sâu mặt cắt mũ EMU, màng nước bám da theo sức căng bề mặt, bò từ gáy qua tai lên mắt và mũi, mũ vải thấm đầy; giọt mưa bám kính để so sánh (mốc ch01_2.s1, ch01_2.s2, ch01_2.s3, ch01_2.s4)


## Trang tờ ứng viên ch01 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch01/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch01/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch01/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch01/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch01/page_05.jpg` (~1,700 token)
