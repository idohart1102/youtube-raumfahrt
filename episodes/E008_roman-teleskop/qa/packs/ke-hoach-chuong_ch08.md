# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch08 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **19,658 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch08 + mốc giọng | 701 |  |
| Ý đồ hình ch08 | 432 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch08 (chỉ mục) | 2,066 |  |
| Lỗi lint mang nghĩa ch08 | 0 | chưa có |
| Cảnh hiện có ch08 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch08 | 14,190 |  |

## Kịch bản ch08 + mốc giọng
### ch08 Sieben Bilder
[ch08_1] {ch08_1.s1 @0.0s ~6.4s `ch08_1`} San Francisco, Jahrestagung der American Geophysical Union. 99 Tage nach dem Start. {ch08_1.s2 @6.7s ~2.5s `ch08_1:Die`} Die NASA zeigt sieben Bilder von Roman.
[ch08_2] {ch08_2.s1 @0.0s ~5.1s `ch08_2`} Eines davon zeigt den Carina-Nebel. Für dieses Mosaik braucht Roman neun Stunden. {ch08_2.s2 @5.1s ~7.3s `ch08_2:Frühere`} Frühere Teleskope hätten für eine so große Fläche in ähnlicher Schärfe mehr als einen Monat gebraucht.
[ch08_3] {ch08_3.s1 @0.0s ~10.8s `ch08_3`} Ein anderes Bild zeigt die Große Magellansche Wolke. Rund 28 Stunden Belichtung. Alle acht Filter. 2,5 Terabyte Daten. Für ein einziges Motiv.
[ch08_4] {ch08_4.s1 @0.0s ~9.9s `ch08_4`} Dazu der Orionnebel, der Galaxienhaufen Abell 3128 und Fornax A, ein Paar aus zwei Galaxien.
[ch08_5] {ch08_5.s1 @0.0s ~6.9s `ch08_5`} Und dann das Bild von Beta Carinae. Der Stern ist ausgeblendet. Genau das sollte der erste Test des Koronagraphen zeigen.
[ch08_6] {ch08_6.s1 @0.0s ~5.1s `ch08_6`} Dann kommt das größte Bild des Tages. Bei der Präsentation wird es angekündigt.
[O-TON o07]
[ch08_7] {ch08_7.s1 @0.0s ~5.5s `ch08_7`} Das ist das Bild vom Anfang. Rund 300 Millionen Sterne aus dem Zentrum der Milchstraße. {ch08_7.s2 @6.0s ~3.8s `ch08_7:Aufgenommen`} Aufgenommen mit einem Spiegel, der jahrelang in einem Lager stand.
[ch08_8] {ch08_8.s1 @0.0s ~4.7s `ch08_8`} NASA-Chef Jared Isaacman sagt, das Team habe etwas Außergewöhnliches gebaut. {ch08_8.s2 @4.7s ~6.8s `ch08_8:Diese`} Diese Bilder seien der erste Beweis dafür, was es kann. Nicky Fox leitet die Wissenschaftsabteilung der NASA. {ch08_8.s3 @11.5s ~8.3s `ch08_8:Für`} Für sie erinnern die Bilder daran, dass die größten Reisen der Menschheit mit einem einfachen Wunsch beginnen: das Universum zu verstehen.
[PAUSE 1.0s]
[ch08_9] {ch08_9.s1 @0.0s ~6.2s `ch08_9`} Eine Frage beantwortet an diesem Tag allerdings niemand auf der Bühne. Wo ist eigentlich der zweite Spiegel?

## Ý đồ hình ch08
## ch08
- Thanh chương: left „07.12.2026“, right „AGU · San Francisco“ (F55).
- ch08_1: toàn cảnh hội trường F01 37:39.5, ảnh ghép 7 ảnh F109; thẻ Cấp 2 „99 Tage nach dem Start“ (F65). Không lặp thẻ AGU của hook.
- ch08_2-5: mỗi ảnh đầu tiên 5-7 s, Ken Burns chậm và hướng khác nhau: Carina F110 + F01 10:18 (bay vào), LMC F107, Orion F104, Abell 3128 F101 + vệt phổ F01 30:14, Fornax A F102, Beta Carinae F01 20:20 (đốm tối giữa, cảnh không nhãn STEP).
- Thẻ Cấp 2 chỉ mang số mới: „Carina-Nebel · 9 Stunden“ (F58), „Große Magellansche Wolke · 28 h · 2,5 TB“ (F59), „Abell 3128 · 800 Mio. Lichtjahre“ (F61). Trần 4 lớp chữ/phút: không thêm thẻ Orion, Fornax.
- ch08_6 + o07: F01 36:01 rồi o07 trên F01c (ảnh ghép lùi ra); không thẻ trong o07 (phụ đề đang chạy).
- ch08_7: dùng lại hình mở (F103, F01 35:13) đúng 1 lần ở cao trào; Ken Burns ngược chiều cảnh mở.
- ch08_8: Isaacman F01 3:05 khi nhắc ông; Nicky Fox F01 12:05 (cảnh không có thanh tên lớn); thẻ nhân vật „Nicky Fox · Leiterin NASA-Wissenschaft“ (F64). Ảnh F109 chen giữa hai lời trích.
- ch08_9: sân khấu AGU F01 37:27, [PAUSE 1.0s], cắt vào tên chương 9.
- Cân nguồn: F01 52% chương: ưu tiên ảnh tĩnh F101-F110 thay đoạn bay trong F01 khi có thể.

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
# Tờ ứng viên E008 ch08

11 trang cho 14 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 14,190 token ảnh. Khung: cache 9, file 46.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch08_1.s1 · `ch08_1` · lời 6.4 s (đúng)
> San Francisco, Jahrestagung der American Geophysical Union. 99 Tage nach dem Start.
- A `F01@2259.5` F01 2259.5-2266.6 s · Toàn cảnh hội trường tối, khán giả hiện thành bóng; hai màn hình bên chiếu diễn giả. · nơi Hội trường hội nghị
- B `F109` F109 ảnh · Roman first seven images composite (2026-12-07)

## page_01.jpg · ch08_1.s2 · `ch08_1:Die` · lời 2.5 s (đúng)
> Die NASA zeigt sieben Bilder von Roman.
- A `F01@2259.5` F01 2259.5-2266.6 s · Toàn cảnh hội trường tối, khán giả hiện thành bóng; hai màn hình bên chiếu diễn giả. · nơi Hội trường hội nghị
- B `F109` F109 ảnh · Roman first seven images composite (2026-12-07)

## page_02.jpg · ch08_2.s1 · `ch08_2` · lời 5.1 s (đúng)
> Eines davon zeigt den Carina-Nebel. Für dieses Mosaik braucht Roman neun Stunden.
- A `F01@618.3` F01 618.3-626.3 s · Tinh vân đỏ cam với vùng sáng vàng và nhiều điểm sao trắng · nơi Không gian
- B `F110` F110 ảnh · Roman First Image: Carina Nebula (2026-12-07)

## page_02.jpg · ch08_2.s2 · `ch08_2:Frühere` · lời 7.3 s (đúng)
> Frühere Teleskope hätten für eine so große Fläche in ähnlicher Schärfe mehr als einen Monat gebraucht.
- A `F01@618.3` F01 618.3-626.3 s · Tinh vân đỏ cam với vùng sáng vàng và nhiều điểm sao trắng · nơi Không gian
- B `F110` F110 ảnh · Roman First Image: Carina Nebula (2026-12-07)

## page_03.jpg · ch08_3.s1 · `ch08_3` · lời 10.8 s (đúng)
> Ein anderes Bild zeigt die Große Magellansche Wolke. Rund 28 Stunden Belichtung. Alle acht Filter. 2,5 Terabyte Daten. Für ein einziges Motiv.
- A `F107` F107 ảnh · Roman First Image: Large Magellanic Cloud (2026-12-07)

## page_04.jpg · ch08_4.s1 · `ch08_4` · lời 9.9 s (đúng)
> Dazu der Orionnebel, der Galaxienhaufen Abell 3128 und Fornax A, ein Paar aus zwei Galaxien.
- A `F01@1814.6` F01 1814.6-1822.5 s · Cụm thiên hà sáng chuyển sang các vệt sáng dọc xanh, vàng và đỏ · nơi Không gian sâu, sau đó là nền đồ họa tối
- B `F101` F101 ảnh · Roman First Image: Abell 3128 galaxy cluster (2026-12-07)
- C `F104` F104 ảnh · Roman First Image: Orion Nebula (2026-12-07)

## page_05.jpg · ch08_5.s1 · `ch08_5` · lời 6.9 s (đúng)
> Und dann das Bild von Beta Carinae. Der Stern ist ausgeblendet. Genau das sollte der erste Test des Koronagraphen zeigen.
- A `F01@1220.2` F01 1220.2-1226.8 s · Đốm sáng xanh tròn tối dần khi nền hạt lắng xuống
- B `F01@1226.8` F01 1226.8-1233.3 s · Đốm tròn xanh mờ trên nền xanh đậm

## page_06.jpg · ch08_6.s1 · `ch08_6` · lời 5.1 s (đúng)
> Dann kommt das größte Bild des Tages. Bei der Präsentation wird es angekündigt.
- A `F01@2161.2` F01 2161.2-2169.1 s · Mây bụi vũ trụ, rồi ba màn chiếu cùng hiện ảnh đó · nơi Không gian, rồi hội trường · hỏng: Cắt sang toàn cảnh hội trường ở cuối

## page_07.jpg · ch08_7.s1 · `ch08_7` · lời 5.5 s (đúng)
> Das ist das Bild vom Anfang. Rund 300 Millionen Sterne aus dem Zentrum der Milchstraße.
- A `F01@2113.3` F01 2113.3-2121.3 s · Trường sao nhiều màu với dải bụi tối và một đám sáng tím · nơi Không gian
- B `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_07.jpg · ch08_7.s2 · `ch08_7:Aufgenommen` · lời 3.8 s (đúng)
> Aufgenommen mit einem Spiegel, der jahrelang in einem Lager stand.
- A `F01@2113.3` F01 2113.3-2121.3 s · Trường sao nhiều màu với dải bụi tối và một đám sáng tím · nơi Không gian
- B `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_08.jpg · ch08_8.s1 · `ch08_8` · lời 4.7 s (đúng)
> NASA-Chef Jared Isaacman sagt, das Team habe etwas Außergewöhnliches gebaut.
- A `F01@181.4` F01 185.0-186.3 s · Diễn giả giơ hai tay rồi hạ xuống; màn hình sau lưng chiếu nhiều logo NASA. · nơi Sân khấu hội nghị, góc rộng nhìn chếch, có bục bên phải
- B `F01@186.3` F01 186.3-191.3 s · Diễn giả hạ tay xuống hai bên người, cạnh bục có chữ đỏ. · nơi Sân khấu hội nghị, góc rộng nhìn chếch
- C `F01@191.3` F01 191.3-192.0 s · Cận cảnh diễn giả đeo micro cài áo, dang hai tay rồi hạ xuống trước logo NASA. · nơi Sân khấu hội nghị

## page_09.jpg · ch08_8.s2 · `ch08_8:Diese` · lời 6.8 s (đúng)
> Diese Bilder seien der erste Beweis dafür, was es kann. Nicky Fox leitet die Wissenschaftsabteilung der NASA.
- A `F01@181.4` F01 185.0-186.3 s · Diễn giả giơ hai tay rồi hạ xuống; màn hình sau lưng chiếu nhiều logo NASA. · nơi Sân khấu hội nghị, góc rộng nhìn chếch, có bục bên phải
- B `F01@191.3` F01 191.3-192.0 s · Cận cảnh diễn giả đeo micro cài áo, dang hai tay rồi hạ xuống trước logo NASA. · nơi Sân khấu hội nghị
- C `F01@725.3` F01 725.3-732.0 s · Diễn giả xòe hai bàn tay rồi hạ xuống trước hai logo NASA · nơi Sân khấu hội trường

## page_10.jpg · ch08_8.s3 · `ch08_8:Für` · lời 8.3 s (đúng)
> Für sie erinnern die Bilder daran, dass die größten Reisen der Menschheit mit einem einfachen Wunsch beginnen: das Universum zu verstehen.
- A `F01@191.3` F01 191.3-192.0 s · Cận cảnh diễn giả đeo micro cài áo, dang hai tay rồi hạ xuống trước logo NASA. · nơi Sân khấu hội nghị
- B `F01@725.3` F01 725.3-732.0 s · Diễn giả xòe hai bàn tay rồi hạ xuống trước hai logo NASA · nơi Sân khấu hội trường
- C `F109` F109 ảnh · Roman first seven images composite (2026-12-07)

## page_11.jpg · ch08_9.s1 · `ch08_9` · lời 6.2 s (đúng)
> Eine Frage beantwortet an diesem Tag allerdings niemand auf der Bühne. Wo ist eigentlich der zweite Spiegel?
- A `F01@2247.1` F01 2247.1-2253.3 s · Cảnh trung chính diện, diễn giả đưa một tay lên trước ngực khi nói. · nơi Sân khấu hội nghị


## Trang tờ ứng viên ch08 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_03.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_05.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_06.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_07.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch08/page_11.jpg` (~730 token)
