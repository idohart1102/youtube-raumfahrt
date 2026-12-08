# Gói phiên Opus: ke-hoach-chuong ch06 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **24,869 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch06 + mốc giọng | 1,014 |  |
| Ý đồ hình ch06 | 479 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch06 (chỉ mục) | 2,477 |  |
| Lỗi lint mang nghĩa ch06 | 0 | chưa có |
| Cảnh hiện có ch06 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch06 | 18,630 |  |

## Kịch bản ch06 + mốc giọng
### ch06 Ein Objekt auf Polarbahn
[ch06_1] {ch06_1.s1 @0.0s ~6.6s `ch06_1`} Donnerstag, 16. Dezember. Kurz vor Weihnachten. Aus Gemini 6 kommt eine seltsame Meldung. {ch06_1.s2 @6.9s ~11.2s `ch06_1:Wir`} „Wir haben ein Objekt, sieht aus wie ein Satellit, von Nord nach Süd, wahrscheinlich auf einer polaren Bahn.“ „Sieht aus, als würde er bald wieder eintreten.“ „Lasst mich mal versuchen, das Ding einzufangen.“
[ch06_2] {ch06_2.s1 @0.0s ~7.8s `ch06_2`} Dann, statt einer Positionsmeldung: Musik. „Jingle Bells.“ Schirra spielt auf einer winzigen Mundharmonika. {ch06_2.s2 @8.6s ~2.3s `ch06_2:Stafford`} Stafford schüttelt dazu kleine Glöckchen.
[ch06_3] {ch06_3.s1 @0.0s ~5.1s `ch06_3`} Die Glöckchen hatte ihm eine Mitarbeiterin am Cape bei einer Übung aus Spaß an die Schuhe gebunden. {ch06_3.s2 @5.4s ~7.7s `ch06_3:Die#3`} Die Mundharmonika hat Schirra wenige Tage vor dem Flug geschenkt bekommen. Ein Modell namens „Little Lady“. Von der Firma Hohner. {ch06_3.s3 @13.7s ~4.1s `ch06_3:Gegründet`} Gegründet 1857 in Trossingen, im heutigen Baden-Württemberg.
[ch06_4] {ch06_4.s1 @0.0s ~15.8s `ch06_4`} „Wally hatte die Idee“, erzählt Stafford Jahrzehnte später. „Wir haben zwei-, dreimal geübt, aber den Leuten am Boden haben wir natürlich nichts gesagt.“ Das Smithsonian-Museum zählt Mundharmonika und Glöckchen zu den ersten Musikinstrumenten, die im All gespielt wurden.
[ch06_5] {ch06_5.s1 @0.0s ~8.1s `ch06_5`} Noch am selben Vormittag ist Gemini 6A zurück. Um zehn Uhr achtundzwanzig landet die Kapsel im westlichen Atlantik. {ch06_5.s2 @8.3s ~10.6s `ch06_5:Nach`} Nach gut 25 Stunden und 16 Erdumrundungen. Die Crew bleibt in der Kapsel, als ein Kran sie an Bord des Flugzeugträgers USS Wasp hebt. {ch06_5.s3 @19.4s ~5.8s `ch06_5:Zum`} Zum ersten Mal wird die Bergung eines bemannten Raumschiffs live per Satellit übertragen.
[ch06_6] {ch06_6.s1 @0.0s ~6.6s `ch06_6`} Für Gemini 7 bleiben noch knapp zwei Tage. Zwei Steuerdüsen spucken nur noch unverbrannten Treibstoff. {ch06_6.s2 @6.9s ~6.7s `ch06_6:Die`} Die Brennstoffzellen schwächeln, zwei Abschnitte werden abgeschaltet. Die übrigen vier reichen bis zur Landung.
[ch06_7] {ch06_7.s1 @0.0s ~5.9s `ch06_7`} Borman liest Mark Twain, „Roughing It“. Lovell liest „Drums along the Mohawk“. {ch06_7.s2 @5.9s ~5.5s `ch06_7:Unterwegs`} Unterwegs haben die beiden aus Houston eine Durchsage gehört, auf die sie stolz sein können.
[O-TON o03]
[ch06_8] {ch06_8.s1 @0.0s ~4.8s `ch06_8`} Am 18. Dezember um neun Uhr fünf landet auch Gemini 7 im Atlantik. {ch06_8.s2 @5.0s ~7.5s `ch06_8:Nach`} Nach 206 Erdumrundungen. Nach 330 Stunden und 35 Minuten in dieser engen Kapsel. {ch06_8.s3 @12.8s ~5.8s `ch06_8:Kein`} Kein Mensch bleibt länger im All, bis 1970 die sowjetische Sojus 9 fliegt. {ch06_8.s4 @18.8s ~3.4s `ch06_8:In#2`} In den USA hält der Rekord bis zu den Skylab-Flügen 1973.

## Ý đồ hình ch06
## ch06
- „Ein Objekt auf Polbahn“ 15:20-17:43: giọng nhẹ, ấm, nhịp vừa.
- Thẻ mốc „16. Dezember 1965“ ở câu đầu; nền I27 (S65-64040, Gemini 6A trên quỹ đạo nhìn từ Gemini 7), đẩy chậm; không chấm sáng nào để gán cho „vật thể“ (lời đùa F53), không cảnh Polaris.
- „Jingle Bells“: ch06_2 + ch06_3 là một khối minh họa ≈ 28,6 s (dưới trần 30 s): asset kèn Hohner „Little Lady“ và chuông nhỏ trôi trong khoang (9router có ảnh hiện vật Smithsonian tham chiếu, soi „đúng chi tiết“), rồi bản đồ Đức chấm Trossingen (Baden-Württemberg), „1857“ (F55, F56). Thẻ thiết bị „Hohner Little Lady · 8 Töne“ (F55) chỉ một lần.
- ch06_4: I18 + I05 cho lời Stafford.
- ch06_5: F01 14:14-14:58 Gemini 6A được cẩu lên USS Wasp, tổ bay ra khoang, bắt tay sĩ quan; I11 biển „Spirit of 76 / Schirra Stafford“. Thẻ mốc „10:28 Uhr · Westatlantik“ (F57), thẻ tàu „USS Wasp“ (F58).
- ch06_6: F02 37:10-37:24 + I04, Gemini 7 bay tiếp; thanh thời gian 16.12 → 18.12.
- ch06_7: I20, I12 (tổ Gemini 7 trong khoang; lời không gán ảnh cho lúc đọc sách); O-TON o03: F02 37:52-37:58 + F01 9:45-9:50, không thẻ khi phụ đề hiện.
- ch06_8: F01 15:12-15:44 tổ Gemini 7 râu ria lên USS Wasp, F02 37:58-38:19 khoang trong phao; thẻ mốc „18. Dezember 1965“ và thẻ tàu „Gemini 7 · 330 Stunden“ (F60), cách nhau ≥ 3 s.
- Nhịp: cảnh 4-6 s; đoạn kỷ lục giữ hình bắt tay, không thêm chữ.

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
# Tờ ứng viên E006 ch06

12 trang cho 14 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 18,630 token ảnh. Khung: cache 4, file 78.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch06_1.s1 · `ch06_1` · lời 6.6 s (đúng)
> Donnerstag, 16. Dezember. Kurz vor Weihnachten. Aus Gemini 6 kommt eine seltsame Meldung.
- A `I30` I30 ảnh · Earth and sky seen from Gemini 6A on 16 Dec 1965

## page_01.jpg · ch06_1.s2 · `ch06_1:Wir` · lời 11.2 s (đúng)
> „Wir haben ein Objekt, sieht aus wie ein Satellit, von Nord nach Süd, wahrscheinlich auf einer polaren Bahn.“ „Sieht aus, als würde er bald wieder eintreten.“ „Lasst mich mal versuchen, das Ding einzufangen.“
- A `I30` I30 ảnh · Earth and sky seen from Gemini 6A on 16 Dec 1965

## page_02.jpg · ch06_4.s1 · `ch06_4` · lời 15.8 s (đúng)
> „Wally hatte die Idee“, erzählt Stafford Jahrzehnte später. „Wir haben zwei-, dreimal geübt, aber den Leuten am Boden haben wir natürlich nichts gesagt.“ Das Smithsonian-Museum zählt Mundharmonika und Glöckchen zu den ersten Musikinstrumenten, die im All gespielt wurden.
- A `I05` I05 ảnh · Thomas Stafford inside Gemini 6A spacecraft preflight
- B `I18` I18 ảnh · Astronaut Thomas P. Stafford portrait

## page_03.jpg · ch06_5.s1 · `ch06_5` · lời 8.1 s (đúng)
> Noch am selben Vormittag ist Gemini 6A zurück. Um zehn Uhr achtundzwanzig landet die Kapsel im westlichen Atlantik.
- A `F01@854.2` F01 854.2-861.5 s · Người áo trắng cúi xuống cửa khoang tàu vũ trụ · nơi Boong tàu cạnh mặt biển · hỏng: Khung đầu gần đen, cắt sang cảnh boong tàu
- B `F01@861.5` F01 861.5-868.7 s · Người đội mũ trắng trong cửa khoang, người áo trắng cúi sát mép cửa · nơi Cửa khoang tàu vũ trụ trên boong
- C `F01@868.7` F01 868.7-871.1 s · Cận mặt người tóc sẫm nhô lên bên mép cửa khoang · nơi Cửa khoang tàu vũ trụ · hỏng: Tay và vai che một phần mặt ở hai khung đầu

## page_04.jpg · ch06_5.s2 · `ch06_5:Nach` · lời 10.6 s (đúng)
> Nach gut 25 Stunden und 16 Erdumrundungen. Die Crew bleibt in der Kapsel, als ein Kran sie an Bord des Flugzeugträgers USS Wasp hebt.
- A `F01@871.1` F01 871.1-873.1 s · Người đầu trọc mặc bộ đồ trắng cúi nhìn vào khoang mở · nơi Cửa khoang tàu vũ trụ trên boong
- B `F01@873.1` F01 873.1-878.7 s · Người mặc bộ đồ trắng vịn mép cửa và bước ra khỏi khoang · nơi Boong tàu cạnh mặt biển
- C `F01@878.7` F01 878.7-883.7 s · Khoang mở, móc cẩu và nhóm người mặc áo phao cam · nơi Boong tàu cạnh mặt biển, góc nhìn từ trên cao

## page_05.jpg · ch06_5.s3 · `ch06_5:Zum` · lời 5.8 s (đúng)
> Zum ersten Mal wird die Bergung eines bemannten Raumschiffs live per Satellit übertragen.
- A `F01@883.7` F01 883.7-891.3 s · Nhóm người rời khu vực khoang tàu vũ trụ và đi qua boong · nơi Boong tàu nhìn từ trên cao
- B `F01@891.3` F01 891.3-898.0 s · Hai người mặc bộ đồ trắng gặp một người đội mũ kêpi trắng · nơi Boong tàu, cạnh vách và cửa
- C `I11` I11 ảnh · Gemini 6 recovery USS Wasp Spirit of 76 sign (16 Dec 1965)

## page_06.jpg · ch06_6.s1 · `ch06_6` · lời 6.6 s (đúng)
> Für Gemini 7 bleiben noch knapp zwei Tage. Zwei Steuerdüsen spucken nur noch unverbrannten Treibstoff.
- A `F02@2223.6` F02 2230.0-2230.4 s · Thân tàu có nhiều gân, ô bầu dục và một đoạn vỏ sáng màu · nơi Không gian
- B `F02@2230.4` F02 2230.4-2237.3 s · Khoang tàu hình nón nằm chéo khung, cạnh cụm kim loại sáng · nơi Không gian
- C `F02@2237.3` F02 2237.3-2244.0 s · Khoang tàu và đoạn thân sáng màu có hai lỗ tròn · nơi Không gian

## page_07.jpg · ch06_6.s2 · `ch06_6:Die` · lời 6.7 s (đúng)
> Die Brennstoffzellen schwächeln, zwei Abschnitte werden abgeschaltet. Die übrigen vier reichen bis zur Landung.
- A `F02@2230.4` F02 2230.4-2237.3 s · Khoang tàu hình nón nằm chéo khung, cạnh cụm kim loại sáng · nơi Không gian
- B `F02@2237.3` F02 2237.3-2244.0 s · Khoang tàu và đoạn thân sáng màu có hai lỗ tròn · nơi Không gian
- C `I04` I04 ảnh · Gemini 7 in orbit photographed from Gemini 6A

## page_08.jpg · ch06_7.s1 · `ch06_7` · lời 5.9 s (đúng)
> Borman liest Mark Twain, „Roughing It“. Lovell liest „Drums along the Mohawk“.
- A `I08` I08 ảnh · Mission Control Center Houston during Gemini 7 (Chris Kraft)
- B `I20` I20 ảnh · Astronaut Frank Borman portrait

## page_08.jpg · ch06_7.s2 · `ch06_7:Unterwegs` · lời 5.5 s (đúng)
> Unterwegs haben die beiden aus Houston eine Durchsage gehört, auf die sie stolz sein können.
- A `I08` I08 ảnh · Mission Control Center Houston during Gemini 7 (Chris Kraft)
- B `I20` I20 ảnh · Astronaut Frank Borman portrait

## page_09.jpg · ch06_8.s1 · `ch06_8` · lời 4.8 s (đúng)
> Am 18. Dezember um neun Uhr fünf landet auch Gemini 7 im Atlantik.
- A `F01@908.6` F01 912.0-912.6 s · Vỏ khoang kim loại có lỗ tròn và khung ống ở miệng khoang · hỏng: Khung cuối tối gần đen
- B `F01@912.6` F01 912.6-916.7 s · Người mặc bộ đồ phi hành gia cúi bước qua cửa trực thăng · nơi Cửa bên trực thăng
- C `F01@916.7` F01 916.7-923.8 s · Hai người mặc đồ phi hành gia được nhóm người đón khi xuống trực thăng · nơi Cạnh cửa trực thăng

## page_10.jpg · ch06_8.s2 · `ch06_8:Nach` · lời 7.5 s (đúng)
> Nach 206 Erdumrundungen. Nach 330 Stunden und 35 Minuten in dieser engen Kapsel.
- A `F01@923.8` F01 923.8-930.9 s · Hai người mặc đồ phi hành gia bước cạnh nhau, có người đi kèm · nơi Boong tàu cạnh trực thăng
- B `F01@930.9` F01 930.9-935.2 s · Trực thăng số 56 và đoàn người đi qua đám đông · nơi Boong tàu, phía sau là biển
- C `F01@936.7` F01 936.7-940.1 s · Đoàn người băng qua vạch trắng, thủy thủ đứng dọc mép boong · nơi Boong tàu, phía sau là biển

## page_11.jpg · ch06_8.s3 · `ch06_8:Kein` · lời 5.8 s (đúng)
> Kein Mensch bleibt länger im All, bis 1970 die sowjetische Sojus 9 fliegt.
- A `F01@940.1` F01 940.1-940.6 s · Hai người mặc đồ phi hành gia đi qua trước hàng thủy thủ áo trắng · nơi Boong tàu · NGẮN
- B `F01@940.6` F01 940.6-940.7 s · Đoàn người giữa boong, phía sau là hàng thủy thủ áo trắng · nơi Boong tàu · NGẮN
- C `F01@940.7` F01 940.7-943.9 s · Hai người mặc đồ phi hành gia tiến đến nhóm sĩ quan và người cầm máy ảnh · nơi Boong tàu

## page_12.jpg · ch06_8.s4 · `ch06_8:In#2` · lời 3.4 s (đúng)
> In den USA hält der Rekord bis zu den Skylab-Flügen 1973.
- A `F02@2278.1` F02 2278.1-2282.4 s · Khoang tàu sẫm màu trong vòng phao cam, cạnh vệt xanh trên mặt nước · nơi Trên biển
- B `F02@2286.6` F02 2286.6-2293.0 s · Người mặc bộ đồ phi hành bước xuống từ cửa trực thăng, có người đỡ · nơi Bên cửa trực thăng
- C `F02@2293.0` F02 2293.0-2299.0 s · Hai người mặc đồ phi hành đi cạnh nhau giữa nhóm người đón · nơi Cạnh trực thăng

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch06_2: c: kèn harmonica Hohner „Little Lady“ và chuông nhỏ trôi trong khoang (mốc ch06_2.s1, ch06_2.s2)
- ch06_3: a: bản đồ Trossingen (Baden-Württemberg), Hohner 1857, cùng asset kèn ch06_2 (mốc ch06_3.s1, ch06_3.s2, ch06_3.s3)


## Trang tờ ứng viên ch06 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_01.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_08.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch06/page_12.jpg` (~1,700 token)
