# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch00 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **14,794 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch00 + mốc giọng | 632 |  |
| Ý đồ hình ch00 | 495 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch00 (chỉ mục) | 2,568 |  |
| Lỗi lint mang nghĩa ch00 | 0 | chưa có |
| Cảnh hiện có ch00 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch00 | 8,830 |  |

## Kịch bản ch00 + mốc giọng
### ch00 
[ch00_1] {ch00_1.s1 @0.0s ~4.0s `ch00_1`} Montag, 7. Dezember 2026, San Francisco. {ch00_1.s2 @4.3s ~5.1s `ch00_1:Auf`} Auf einer großen Leinwand erscheint das Zentrum der Milchstraße. Ein einziges Bild. {ch00_1.s3 @9.6s ~4.5s `ch00_1:Mehr`} Mehr als zehn Milliarden Pixel. Rund 300 Millionen Sterne. {ch00_1.s4 @14.4s ~2.6s `ch00_1:Es`} Es ist eines der ersten Bilder des Nancy-Grace-Roman-Weltraumteleskops.
[ch00_2] {ch00_2.s1 @0.0s ~4.4s `ch00_2`} Der Spiegel, der dieses Licht gesammelt hat, war nie für Sterne gedacht. {ch00_2.s2 @4.7s ~5.5s `ch00_2:Er`} Er stammt aus dem Besitz des National Reconnaissance Office, kurz NRO. {ch00_2.s3 @10.7s ~4.7s `ch00_2:Das`} Das ist der Geheimdienst, der die Spionagesatelliten der USA betreibt.
[PAUSE 1.0s]
[ch00_3] {ch00_3.s1 @0.0s ~9.4s `ch00_3`} Hergegeben hat die NRO aber kein fertiges Teleskop. Sondern zwei Teleskopkörper mit je einem Hauptspiegel von 2,4 Metern. {ch00_3.s2 @9.4s ~5.0s `ch00_3:Dazu`} Dazu einen dritten Hauptspiegel und Teile für ein drittes Gerät. {ch00_3.s3 @14.3s ~7.2s `ch00_3:Eingelagert`} Eingelagert in einem Reinraum, ohne Aufgabe. Es fehlen Detektoren, Elektronik und Sternsensoren. {ch00_3.s4 @21.5s ~6.3s `ch00_3:Den`} Den Rest muss die NASA selbst bauen. Ein Teil davon kommt am Ende sogar aus Heidelberg. {ch00_3.s5 @27.8s ~3.5s `ch00_3:Doch`} Doch warum verschenkt ein Geheimdienst so etwas überhaupt?
[ch00_4] {ch00_4.s1 @0.0s ~5.9s `ch00_4`} Auf der Bühne in San Francisco erzählt NASA-Chef Jared Isaacman, wie alles angefangen hat.
[O-TON o01]
[ch00_5] {ch00_5.s1 @0.0s ~4.1s `ch00_5`} Eine Chance, sagt er. Und was verlangt die NRO dafür? {ch00_5.s2 @4.4s ~6.2s `ch00_5:Um`} Um das zu verstehen, müssen wir fünfzehn Jahre zurück. Zu einem Angebot, mit dem alles beginnt.

## Ý đồ hình ch00
## ch00
- Nhịp: mở chậm, 4-6 cảnh trong 75 s; cảnh đầu dài 5,0-6,5 s rồi cắt.
- Cảnh mở (sạch, không chữ): hạng 1 `hook_rank.json`; Opus đề xuất h1 = F01 35:01.4 bay qua ảnh ghép tâm Ngân Hà. Nếu GPT xếp khác thì sửa ch00_1 trong `coverage.md` theo hạng 1.
- Cảnh 2 (sau lần chuyển cảnh đầu): toàn cảnh 3 màn chiếu AGU (F01 36:01.2) → thẻ hook **Cấp 1** bật lúc chuyển cảnh + 0,3 s, chậm nhất 7,0 s: kicker „07.12.2026 · SAN FRANCISCO“, head „300 MILLIONEN STERNE“, sub „Ein Bild · zehn Milliarden Pixel“ (F55-F57). Vị trí dưới trái; nếu đè màn chiếu thì trên trái.
- „Der Spiegel …“: cắt cứng sang mặt gương thật F24 1:09.9 (tương phản ánh sao → kim loại lạnh). Câu "Spionagesatelliten der USA" trên ảnh KH-9 F80 pan chậm, không chú thích tên vệ tinh.
- [PAUSE 1.0s]: giữ hình gương, không chữ.
- ch00_3 (cốt lõi lời hứa 60 s đầu): F25 1:31.2 gương + F24 3:05.7 khung quang học + F23 1:07.2 cẩu thân kính. `callouts` neo 45°: „HAUPTSPIEGEL“ sub „2,4 m“ neo vào mép gương; ở câu „ohne Detektoren“ thêm `brackets` khung 4 góc ôm khoang khí cụ trống. ≤ 2 chú thích cùng lúc, khai `keepout` theo thân kính.
- ch00_4-5: Isaacman F01a; thẻ nhân vật Cấp 2 „Jared Isaacman · NASA-Chef“ chỉ trước/sau o01, không cùng lúc phụ đề tiếng gốc có tên người nói.
- Câu cuối „In einen Reinraum in Rochester“: không minh họa ở đây, để tên chương nối thẳng vào sa bàn ch01_1.
- Không thanh chương ở ch00.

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

## Tờ ứng viên ch00 (chỉ mục)
# Tờ ứng viên E008 ch00

6 trang cho 15 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 8,830 token ảnh. Khung: cache 5, file 36.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch00_1.s1 · `ch00_1` · lời 4.0 s (đúng)
> Montag, 7. Dezember 2026, San Francisco.
- A `F01@2101.4` F01 2101.4-2107.3 s · Mảng sao vàng rực trên nền đỏ cam, xen vài sao trắng sáng · nơi Không gian
- B `F01@2161.2` F01 2161.2-2169.1 s · Mây bụi vũ trụ, rồi ba màn chiếu cùng hiện ảnh đó · nơi Không gian, rồi hội trường · hỏng: Cắt sang toàn cảnh hội trường ở cuối
- C `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_01.jpg · ch00_1.s2 · `ch00_1:Auf` · lời 5.1 s (đúng)
> Auf einer großen Leinwand erscheint das Zentrum der Milchstraße. Ein einziges Bild.
- A `F01@2101.4` F01 2101.4-2107.3 s · Mảng sao vàng rực trên nền đỏ cam, xen vài sao trắng sáng · nơi Không gian
- B `F01@2161.2` F01 2161.2-2169.1 s · Mây bụi vũ trụ, rồi ba màn chiếu cùng hiện ảnh đó · nơi Không gian, rồi hội trường · hỏng: Cắt sang toàn cảnh hội trường ở cuối
- C `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_01.jpg · ch00_1.s3 · `ch00_1:Mehr` · lời 4.5 s (đúng)
> Mehr als zehn Milliarden Pixel. Rund 300 Millionen Sterne.
- A `F01@2101.4` F01 2101.4-2107.3 s · Mảng sao vàng rực trên nền đỏ cam, xen vài sao trắng sáng · nơi Không gian
- B `F01@2161.2` F01 2161.2-2169.1 s · Mây bụi vũ trụ, rồi ba màn chiếu cùng hiện ảnh đó · nơi Không gian, rồi hội trường · hỏng: Cắt sang toàn cảnh hội trường ở cuối
- C `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_01.jpg · ch00_1.s4 · `ch00_1:Es` · lời 2.6 s (đúng)
> Es ist eines der ersten Bilder des Nancy-Grace-Roman-Weltraumteleskops.
- A `F01@2101.4` F01 2101.4-2107.3 s · Mảng sao vàng rực trên nền đỏ cam, xen vài sao trắng sáng · nơi Không gian
- B `F01@2161.2` F01 2161.2-2169.1 s · Mây bụi vũ trụ, rồi ba màn chiếu cùng hiện ảnh đó · nơi Không gian, rồi hội trường · hỏng: Cắt sang toàn cảnh hội trường ở cuối
- C `F103` F103 ảnh · Roman First Image: Milky Way Galactic Center mosaic (2026-12-07)

## page_02.jpg · ch00_2.s1 · `ch00_2` · lời 4.4 s (đúng)
> Der Spiegel, der dieses Licht gesammelt hat, war nie für Sterne gedacht.
- A `F24@69.9` F24 69.9-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)

## page_02.jpg · ch00_2.s2 · `ch00_2:Er` · lời 5.5 s (đúng)
> Er stammt aus dem Besitz des National Reconnaissance Office, kurz NRO.
- A `F24@69.9` F24 69.9-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)

## page_02.jpg · ch00_2.s3 · `ch00_2:Das` · lời 4.7 s (đúng)
> Das ist der Geheimdienst, der die Spionagesatelliten der USA betreibt.
- A `F24@69.9` F24 69.9-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)

## page_03.jpg · ch00_3.s1 · `ch00_3` · lời 9.4 s (đúng)
> Hergegeben hat die NRO aber kein fertiges Teleskop. Sondern zwei Teleskopkörper mit je einem Hauptspiegel von 2,4 Metern.
- A `F24@185.7` F24 185.7-188.5 s · Khung quang học hình chóp đen trên đế bọc bạc · nơi Phòng sạch, nhìn từ trên cao
- B `F25@91.2` F25 91.2-93.2 s · Gương tròn của kính thiên văn, với các thanh đỡ vắt qua mặt gương · nơi Khoang lắp ráp kính thiên văn
- C `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_03.jpg · ch00_3.s2 · `ch00_3:Dazu` · lời 5.0 s (đúng)
> Dazu einen dritten Hauptspiegel und Teile für ein drittes Gerät.
- A `F24@185.7` F24 185.7-188.5 s · Khung quang học hình chóp đen trên đế bọc bạc · nơi Phòng sạch, nhìn từ trên cao
- B `F25@91.2` F25 91.2-93.2 s · Gương tròn của kính thiên văn, với các thanh đỡ vắt qua mặt gương · nơi Khoang lắp ráp kính thiên văn
- C `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_03.jpg · ch00_3.s3 · `ch00_3:Eingelagert` · lời 7.2 s (đúng)
> Eingelagert in einem Reinraum, ohne Aufgabe. Es fehlen Detektoren, Elektronik und Sternsensoren.
- A `F24@185.7` F24 185.7-188.5 s · Khung quang học hình chóp đen trên đế bọc bạc · nơi Phòng sạch, nhìn từ trên cao
- B `F25@91.2` F25 91.2-93.2 s · Gương tròn của kính thiên văn, với các thanh đỡ vắt qua mặt gương · nơi Khoang lắp ráp kính thiên văn
- C `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_04.jpg · ch00_3.s4 · `ch00_3:Den` · lời 6.3 s (đúng)
> Den Rest muss die NASA selbst bauen. Ein Teil davon kommt am Ende sogar aus Heidelberg.
- A `F23@67.2` F23 67.2-74.6 s · Cụm kính bọc bạc được cẩu tới phía trên thân tàu · nơi Phòng sạch lớn, trước vách ô lưới
- B `F24@185.7` F24 185.7-188.5 s · Khung quang học hình chóp đen trên đế bọc bạc · nơi Phòng sạch, nhìn từ trên cao
- C `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_04.jpg · ch00_3.s5 · `ch00_3:Doch` · lời 3.5 s (đúng)
> Doch warum verschenkt ein Geheimdienst so etwas überhaupt?
- A `F23@67.2` F23 67.2-74.6 s · Cụm kính bọc bạc được cẩu tới phía trên thân tàu · nơi Phòng sạch lớn, trước vách ô lưới
- B `F24@185.7` F24 185.7-188.5 s · Khung quang học hình chóp đen trên đế bọc bạc · nơi Phòng sạch, nhìn từ trên cao
- C `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_05.jpg · ch00_4.s1 · `ch00_4` · lời 5.9 s (đúng)
> Auf der Bühne in San Francisco erzählt NASA-Chef Jared Isaacman, wie alles angefangen hat.
- A `F01@100.0` F01 100.5-106.5 s · Diễn giả mặc vest đen trước nền sao và một cung màu vàng · nơi Sân khấu hội nghị

## page_06.jpg · ch00_5.s1 · `ch00_5` · lời 4.1 s (đúng)
> Eine Chance, sagt er. Und was verlangt die NRO dafür?
- A `F24@143.3` F24 143.3-146.2 s · Xe nâng vàng chở kiện trắng lớn qua sân, nhìn từ trên cao · nơi Sân bốc dỡ cạnh nhà xưởng
- B `F25@44.6` F25 44.6-47.2 s · Cụm thiết bị bọc màng và đai đỏ treo trên cao, nhìn từ dưới · nơi Xưởng có cầu trục vàng
- C `F25@47.2` F25 47.2-49.2 s · Khối thiết bị lớn bọc màng trong và siết đai đỏ đang treo · nơi Xưởng trần cao

## page_06.jpg · ch00_5.s2 · `ch00_5:Um` · lời 6.2 s (đúng)
> Um das zu verstehen, müssen wir fünfzehn Jahre zurück. Zu einem Angebot, mit dem alles beginnt.
- A `F24@143.3` F24 143.3-146.2 s · Xe nâng vàng chở kiện trắng lớn qua sân, nhìn từ trên cao · nơi Sân bốc dỡ cạnh nhà xưởng
- B `F25@44.6` F25 44.6-47.2 s · Cụm thiết bị bọc màng và đai đỏ treo trên cao, nhìn từ dưới · nơi Xưởng có cầu trục vàng
- C `F25@47.2` F25 47.2-49.2 s · Khối thiết bị lớn bọc màng trong và siết đai đỏ đang treo · nơi Xưởng trần cao


## Trang tờ ứng viên ch00 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_05.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch00/page_06.jpg` (~1,700 token)
