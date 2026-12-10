# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch09 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **10,912 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch09 + mốc giọng | 878 |  |
| Ý đồ hình ch09 | 445 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch09 (chỉ mục) | 1,390 |  |
| Lỗi lint mang nghĩa ch09 | 0 | chưa có |
| Cảnh hiện có ch09 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch09 | 5,930 |  |

## Kịch bản ch09 + mốc giọng
### ch09 Der zweite Spiegel
[ch09_1] {ch09_1.s1 @0.0s ~6.1s `ch09_1`} Erinnern wir uns an Rochester. Es waren zwei. Einer arbeitet jetzt als Roman am Punkt L2.
[ch09_2] {ch09_2.s1 @0.0s ~5.2s `ch09_2`} Für den zweiten gab es früh eine Idee. Die NASA schlägt vor, ihn zum Mars zu schicken. {ch09_2.s2 @5.5s ~7.7s `ch09_2:Von`} Von dort aus könnte er die Oberfläche etwa viermal schärfer fotografieren als die Kamera HiRISE der Sonde Mars Reconnaissance Orbiter. {ch09_2.s3 @13.2s ~6.4s `ch09_2:Ein#2`} Ein Spionagespiegel, der einen anderen Planeten beobachtet. Die Idee hat etwas für sich. {ch09_2.s4 @19.5s ~4.2s `ch09_2:Nach`} Nach unten schauen kann so ein Spiegel ja. Nur eben nicht auf die Erde.
[ch09_3] {ch09_3.s1 @0.0s ~6.9s `ch09_3`} Bei einer Pressekonferenz im Juli 2026 kommt die Frage nach dem zweiten Spiegel noch einmal auf. {ch09_3.s2 @7.3s ~2.5s `ch09_3:Shawn`} Shawn Domagal-Goldman antwortet knapp.
[O-TON o04]
[ch09_4] {ch09_4.s1 @0.0s ~7.7s `ch09_4`} Keine Pläne also. Zumindest keine bekannten. Laut Scientific American hat die NASA später auf die übrige Hardware verzichtet. {ch09_4.s2 @8.0s ~7.7s `ch09_4:Also#2`} Also auf das zweite Teleskop und die Teile für ein drittes. Eines der übrigen Teleskope hatte einen kleinen Fehler im Spiegel. {ch09_4.s3 @15.9s ~3.8s `ch09_4:Wo`} Wo das zweite Teleskop heute ist, ist öffentlich nicht bekannt.
[ch09_5] {ch09_5.s1 @0.0s ~5.5s `ch09_5`} Vielleicht steht es noch in einem Reinraum. Vielleicht nicht. Die NRO sagt dazu nichts.
[ch09_6] {ch09_6.s1 @0.0s ~8.7s `ch09_6`} Zwei Spiegel, ein Lager, ein Geheimdienst. Von einem der beiden kennen wir jetzt die ganze Geschichte. Vom anderen nur den Anfang. {ch09_6.s2 @9.0s ~6.2s `ch09_6:Und`} Und dieser Anfang ist derselbe: gebaut für einen Auftrag, der nie öffentlich wurde, dann aussortiert.
[ch09_7] {ch09_7.s1 @0.0s ~8.9s `ch09_7`} Deshalb die Frage an euch. Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars schicken, ein zweites Roman bauen oder im Lager lassen?
[PAUSE 1.5s]
[ch09_8] {ch09_8.s1 @0.0s ~5.5s `ch09_8`} Der erste Spiegel hat seine Antwort gefunden. Er stammt von einer Behörde, die nach unten schaut. {ch09_8.s2 @5.8s ~3.5s `ch09_8:Jetzt`} Jetzt schaut er in jede Richtung. Nur nicht nach Hause.
[ch09_9] {ch09_9.s1 @0.0s ~5.9s `ch09_9`} Dass ein Spiegel von 2,4 Metern ein ganzes Teleskop beinahe scheitern lassen kann, zeigt Hubble. {ch09_9.s2 @5.9s ~3.0s `ch09_9:Wie`} Wie knapp das war, seht ihr in diesem Video.

## Ý đồ hình ch09
## ch09
- Thanh chương: left „2011“, right „heute“ (F01, F17c).
- ch09_1 (minh họa b, 7 s): sa bàn kho Rochester, một thân kính nhấc lên khỏi khung (đi về L2), một thân kính ở lại. `brackets` ôm thân kính còn lại.
- ch09_2 (minh họa a, 28 s): sa bàn chiều sâu thân kính quay quanh Sao Hỏa; hai khung so sánh độ nét „HiRISE“ / „× 4“ bằng `callouts` (F14). Chèn cảnh thật gương F24 1:09.9 (≤ 3 s) ở câu „Ein Spionagespiegel …“ để ch09_1 + ch09_2 không thành khối minh họa > 30 s. Bề mặt Sao Hỏa là nền 9router, ghi rõ trong `images.yaml`; không giả ảnh HiRISE.
- ch09_3: F12b; không lặp thẻ Domagal-Goldman (đã có ở ch07), phụ đề o04 tự ghi người nói.
- ch09_4: F12b 0:10.2 + bản vẽ NRO F82; KHÔNG chiếu gương Roman ở câu "Fehler im Spiegel".
- ch09_5 (minh họa b, 7 s): sa bàn kho, chỗ trống thân kính thứ hai, đèn tắt dần; [im lặng] cho „Die NRO sagt dazu nichts.“
- ch09_6-7: F23 1:14.6, F108, F107, F104; câu hỏi bình luận đặt trên ảnh F107, không thẻ chữ chép câu hỏi.
- ch09_8 (trả cú cài #2): ảnh Roman F108 nhìn ra vũ trụ, rồi ảnh vệ tinh KH-9 F80 nhìn xuống — "Nur nicht nach Hause" đặt trên F108 (hướng lên), [PAUSE 1.5s] trước đó.
- ch09_9: Hubble 1990 F70, F73: cầu nối E003; 8-10 s cuối không chữ, không lời chào, không màn kết đồ họa.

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

## Tờ ứng viên ch09 (chỉ mục)
# Tờ ứng viên E008 ch09

5 trang cho 9 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 5,930 token ảnh. Khung: file 15.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch09_3.s1 · `ch09_3` · lời 6.9 s (đúng)
> Bei einer Pressekonferenz im Juli 2026 kommt die Frage nach dem zweiten Spiegel noch einmal auf.
- A `F12@1380.5*` F12 1380.5-1386.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_01.jpg · ch09_3.s2 · `ch09_3:Shawn` · lời 2.5 s (đúng)
> Shawn Domagal-Goldman antwortet knapp.
- A `F12@1380.5*` F12 1380.5-1386.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch09_6.s1 · `ch09_6` · lời 8.7 s (đúng)
> Zwei Spiegel, ein Lager, ein Geheimdienst. Von einem der beiden kennen wir jetzt die ganze Geschichte. Vom anderen nur den Anfang.
- A `F23@74.6` F23 74.6-81.9 s · Cụm quang học được hạ xuống thân tàu giữa các giàn thao tác · nơi Phòng sạch lắp ráp
- B `F24@109.1` F24 109.1-112.3 s · Kiện thiết bị bọc bạc được đẩy về phía cửa buồng · nơi Sàn nhà xưởng trước cửa buồng hình vòm

## page_02.jpg · ch09_6.s2 · `ch09_6:Und` · lời 6.2 s (đúng)
> Und dieser Anfang ist derselbe: gebaut für einen Auftrag, der nie öffentlich wurde, dann aussortiert.
- A `F23@74.6` F23 74.6-81.9 s · Cụm quang học được hạ xuống thân tàu giữa các giàn thao tác · nơi Phòng sạch lắp ráp
- B `F24@109.1` F24 109.1-112.3 s · Kiện thiết bị bọc bạc được đẩy về phía cửa buồng · nơi Sàn nhà xưởng trước cửa buồng hình vòm

## page_03.jpg · ch09_7.s1 · `ch09_7` · lời 8.9 s (đúng)
> Deshalb die Frage an euch. Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars schicken, ein zweites Roman bauen oder im Lager lassen?
- A `F104` F104 ảnh · Roman First Image: Orion Nebula (2026-12-07)
- B `F107` F107 ảnh · Roman First Image: Large Magellanic Cloud (2026-12-07)

## page_04.jpg · ch09_8.s1 · `ch09_8` · lời 5.5 s (đúng)
> Der erste Spiegel hat seine Antwort gefunden. Er stammt von einer Behörde, die nach unten schaut.
- A `F109` F109 ảnh · Roman first seven images composite (2026-12-07)
- B `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)

## page_04.jpg · ch09_8.s2 · `ch09_8:Jetzt` · lời 3.5 s (đúng)
> Jetzt schaut er in jede Richtung. Nur nicht nach Hause.
- A `F109` F109 ảnh · Roman first seven images composite (2026-12-07)
- B `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)

## page_05.jpg · ch09_9.s1 · `ch09_9` · lời 5.9 s (đúng)
> Dass ein Spiegel von 2,4 Metern ein ganzes Teleskop beinahe scheitern lassen kann, zeigt Hubble.
- A `F70` F70 ảnh · History of Hubble Space Telescope (HST) (1990-04-25; 9012885)
- B `F73` F73 ảnh · Hubble Space Telescope (HST) above OV-103's PLB during STS-31 deployment (1990-04-25; s31-04-027)

## page_05.jpg · ch09_9.s2 · `ch09_9:Wie` · lời 3.0 s (đúng)
> Wie knapp das war, seht ihr in diesem Video.
- A `F70` F70 ảnh · History of Hubble Space Telescope (HST) (1990-04-25; 9012885)
- B `F73` F73 ảnh · Hubble Space Telescope (HST) above OV-103's PLB during STS-31 deployment (1990-04-25; s31-04-027)

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch09_1: b: sa bàn kho ch01_1 quay lại, một thân kính bay lên khỏi khung, còn lại một (mốc ch09_1.s1)
- ch09_2: a: sa bàn chiều sâu thân kính quay quanh Sao Hỏa, so sánh độ nét x4 với HiRISE bằng hai khung (mốc ch09_2.s1, ch09_2.s2, ch09_2.s3, ch09_2.s4)
- ch09_4: b: sa bàn kho tối của ch01_1 (ảnh thật thân kính tách nền), camera lướt qua chỗ thân kính thứ hai dưới tấm phủ; chú thích kỹ thuật "Teleskop 2 · Verbleib unbekannt", dấu nhỏ "kleiner Spiegelfehler" ghi rõ là theo Scientific American, không vẽ vết lỗi (mốc ch09_4.s1, ch09_4.s2, ch09_4.s3)
- ch09_5: b: sa bàn kho tối, chỗ trống của thân kính thứ hai, đèn tắt (mốc ch09_5.s1)


## Trang tờ ứng viên ch09 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch09/page_01.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch09/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch09/page_03.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch09/page_04.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch09/page_05.jpg` (~1,300 token)
