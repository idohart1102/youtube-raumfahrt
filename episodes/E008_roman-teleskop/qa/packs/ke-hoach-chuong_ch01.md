# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch01 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **22,843 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch01 + mốc giọng | 1,116 |  |
| Ý đồ hình ch01 | 614 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch01 (chỉ mục) | 3,114 |  |
| Lỗi lint mang nghĩa ch01 | 0 | chưa có |
| Cảnh hiện có ch01 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch01 | 15,730 |  |

## Kịch bản ch01 + mốc giọng
### ch01 Zwei Spiegel im Reinraum
[ch01_1] {ch01_1.s1 @0.0s ~4.9s `ch01_1`} Januar 2011. Die NRO meldet sich bei der NASA. {ch01_1.s2 @5.2s ~4.6s `ch01_1:Sie`} Sie habe Teleskop-Hardware, die sie nicht mehr braucht. Die NASA könne sie haben.
[ch01_2] {ch01_2.s1 @0.0s ~7.2s `ch01_2`} Wieso hat ein Geheimdienst überhaupt übrige Teleskope? Weil Spionagesatelliten im Kern Teleskope sind. {ch01_2.s2 @7.4s ~7.9s `ch01_2:Nur`} Nur zeigen sie nicht ins All, sondern auf die Erde. Und wer solche Satelliten baut, hat manchmal mehr Teile, als am Ende fliegen.
[ch01_3] {ch01_3.s1 @0.0s ~6.9s `ch01_3`} Die Hardware steht in Rochester im Bundesstaat New York. Bei der Firma ITT Exelis, in einem Reinraum. {ch01_3.s2 @7.1s ~8.1s `ch01_3:Eine#2`} Eine Sprecherin der Firma bestätigt später nur knapp, dass man die Hardware in einem der eigenen Gebäude in Rochester lagert. Mehr sagt auch sie nicht.
[ch01_4] {ch01_4.s1 @0.0s ~8.0s `ch01_4`} Eine Sprecherin der NRO nennt immerhin das Alter. Gebaut wurde die Hardware Ende der Neunzigerjahre und Anfang der Zweitausender. {ch01_4.s2 @8.0s ~2.3s `ch01_4:Seitdem`} Seitdem wartet sie.
[ch01_5] {ch01_5.s1 @0.0s ~4.2s `ch01_5`} Im Reinraum stehen also nicht ein, sondern zwei Teleskopkörper.
[PAUSE 1.0s]
[ch01_6] {ch01_6.s1 @0.0s ~2.2s `ch01_6`} Daneben die Teile für ein drittes.
[ch01_7] {ch01_7.s1 @0.0s ~8.3s `ch01_7`} Was genau steht da also im Reinraum? Die Planetary Society zählt es später nüchtern auf. Teleskopkörper. Spiegel. {ch01_7.s2 @8.3s ~6.9s `ch01_7:Und`} Und ein Radiator, der Wärme abführt. Die kleineren Fangspiegel lassen sich sogar bewegen und nachjustieren.
[ch01_8] {ch01_8.s1 @0.0s ~4.0s `ch01_8`} Was fehlt, ist alles, womit ein Teleskop tatsächlich ein Bild macht. {ch01_8.s2 @4.4s ~5.5s `ch01_8:Keine`} Keine Sternsensoren, um sich am Himmel auszurichten. Keine Filter. Keine Detektoren. {ch01_8.s3 @10.1s ~2.8s `ch01_8:Die`} Die Elektronik und die Bildsensoren hat man ausgebaut.
[ch01_9] {ch01_9.s1 @0.0s ~7.2s `ch01_9`} Man kann es sich wie ein teures Kameraobjektiv vorstellen. Erstklassige Optik. Aber ohne Kamera dahinter. {ch01_9.s2 @7.6s ~2.2s `ch01_9:Damit`} Damit macht man kein einziges Foto.
[ch01_10] {ch01_10.s1 @0.0s ~6.6s `ch01_10`} Wie wertvoll die Teile trotzdem sind, sieht man erst Jahre später. Jackie Townsend ist Projektleiterin von Roman. {ch01_10.s2 @6.9s ~5.0s `ch01_10:Im`} Im Juli 2026, kurz vor dem Start, blickt sie auf diese Hardware zurück.
[O-TON o03]
[ch01_11] {ch01_11.s1 @0.0s ~5.1s `ch01_11`} Für Ingenieure ist das viel wert. Diese Arbeit muss die NASA nicht noch einmal machen.
[ch01_12] {ch01_12.s1 @0.0s ~4.9s `ch01_12`} Woher solche Spiegel kommen, sagt die NRO nicht. Bekannt ist nur eines. {ch01_12.s2 @5.1s ~5.8s `ch01_12:Die#2`} Die großen Spionagesatelliten der Serie KH-11 tragen ebenfalls Spiegel von 2,4 Metern. {ch01_12.s3 @10.9s ~8.5s `ch01_12:Genau`} Genau so groß ist auch der Spiegel von Hubble. Ob die Teile in Rochester zu diesen Satelliten gehören, ist offiziell nie bestätigt worden.
[ch01_13] {ch01_13.s1 @0.0s ~5.3s `ch01_13`} Klar ist dagegen, dass die NRO ihr Angebot nicht ohne Bedingung macht.

## Ý đồ hình ch01
## ch01
- Thanh chương: left „Jan. 2011“, right „Ende 90er · gebaut“ → nếu máy đòi mốc tăng dần thì dùng left „Jan. 2011“ / right „Aug. 2011“ (F01, F02).
- **Sa bàn có chiều sâu trước 2:00 (ch01_1, 8-10 s)**: kho Rochester, camera dolly chậm qua tấm phủ tới một thân kính; nền phòng sạch 9router, thân kính = ảnh thật cắt nền (`check_cutout.py`), lớp phủ đồng bộ màu + hạt; chủ thể cách đáy ≥ 180 px. Thẻ mốc Cấp 2 „Januar 2011 · NRO → NASA“ (F01).
- ch01_2: ảnh KH-9 F80 + bản vẽ F82, pan dọc thân vệ tinh theo câu "Teleskope … auf die Erde". Không chú thích "KH-9" (tránh người xem nhầm sang KH-11).
- ch01_3 (18 s, minh họa a): bản đồ tối giản bang New York, chấm Rochester, đẩy vào khối nhà ITT Exelis (khối hình học, không logo thật) rồi hòa vào sa bàn kho. Nhãn chỉ bằng `callouts` „ROCHESTER“ / „ITT EXELIS“ (F07).
- ch01_4: đĩa gương xoay F24 2:51.7, chậm. Không thẻ (tuổi phần cứng chỉ ở lời).
- ch01_5 „Es sind zwei.“: sa bàn kho, camera lùi lộ thân kính thứ hai, 4 s, im lặng [PAUSE] trên khung này. `brackets` ôm từng thân kính lần lượt, không chữ.
- ch01_6: gương thật F24 2:36.6 (đứng thay: không gọi là gương thứ ba).
- ch01_7-8: liệt kê vật bằng cắt theo nhịp từ (Teleskopkörper / Spiegel / Radiator / Fangspiegel), mỗi cảnh 1,5-2,5 s; tối đa 3 cảnh dưới 2 s liền, nếu hơn thì khai `montage_ok`. `callouts` „FANGSPIEGEL · BEWEGLICH“ trên vòng đỡ gương phụ F25 1:36.7 (F05). ch01_8: khoang trống F24 1:55.5 với `brackets`.
- ch01_10-11: Townsend F12a; thẻ nhân vật „Jackie Townsend · Projektleiterin Roman“ (F70) trước o03.
- ch01_12: câu KH-11 trên gương Roman F24 1:12 với `callouts` „2,4 m“; câu Hubble trên F73; tuyệt đối không ảnh KH-9 ở đây.
- ch01_13: F17 0:49.1 từ trên cao, cắt vào tên chương 2.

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
# Tờ ứng viên E008 ch01

11 trang cho 19 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 15,730 token ảnh. Khung: cache 6, file 66.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch01_2.s1 · `ch01_2` · lời 7.2 s (đúng)
> Wieso hat ein Geheimdienst überhaupt übrige Teleskope? Weil Spionagesatelliten im Kern Teleskope sind.
- A `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)
- B `F82` F82 ảnh · HEXAGON satellite vehicle drawing (NRO)

## page_01.jpg · ch01_2.s2 · `ch01_2:Nur` · lời 7.9 s (đúng)
> Nur zeigen sie nicht ins All, sondern auf die Erde. Und wer solche Satelliten baut, hat manchmal mehr Teile, als am Ende fliegen.
- A `F80` F80 ảnh · KH-9 HEXAGON reconnaissance satellite (NRO declassified)
- B `F82` F82 ảnh · HEXAGON satellite vehicle drawing (NRO)

## page_02.jpg · ch01_4.s1 · `ch01_4` · lời 8.0 s (đúng)
> Eine Sprecherin der NRO nennt immerhin das Alter. Gebaut wurde die Hardware Ende der Neunzigerjahre und Anfang der Zweitausender.
- A `F24@38.8` F24 38.8-40.8 s · Khối thiết bị bọc màng trên bệ gỗ, người đội mũ bảo hộ giơ tay áp vào màng · nơi Trong xưởng
- B `F24@40.8` F24 40.8-43.1 s · Xe nâng vàng chở kiện lớn bọc màng, một người cúi sát bệ · nơi Sân ngoài tòa nhà, cạnh dãy ô tô

## page_02.jpg · ch01_4.s2 · `ch01_4:Seitdem` · lời 2.3 s (đúng)
> Seitdem wartet sie.
- A `F24@38.8` F24 38.8-40.8 s · Khối thiết bị bọc màng trên bệ gỗ, người đội mũ bảo hộ giơ tay áp vào màng · nơi Trong xưởng
- B `F24@40.8` F24 40.8-43.1 s · Xe nâng vàng chở kiện lớn bọc màng, một người cúi sát bệ · nơi Sân ngoài tòa nhà, cạnh dãy ô tô

## page_03.jpg · ch01_6.s1 · `ch01_6` · lời 2.2 s (đứng thay)
> Daneben die Teile für ein drittes.
- A `F23@40.1` F23 40.1-44.5 s · Gương chính và cụm quang học được nâng về phía khung đỡ · nơi Phòng sạch, góc cao sát tường xanh nhạt

## page_04.jpg · ch01_7.s1 · `ch01_7` · lời 8.3 s (đúng)
> Was genau steht da also im Reinraum? Die Planetary Society zählt es später nüchtern auf. Teleskopkörper. Spiegel.
- A `F24@184.3` F24 184.3-185.7 s · Cụm quang học khung tròn đen treo bằng cáp, nhìn chính diện · nơi Phòng sạch NASA Goddard · NGẮN
- B `F25@87.0` F25 88.5-91.2 s · Cụm kính thiên văn quang học dựng đứng; máy quay hướng dần lên trên · nơi Khoang lắp ráp cao
- C `F25@96.7` F25 96.7-99.5 s · Các vòng kim loại đồng tâm và thanh giằng bên trong thiết bị · nơi Bên trong một cụm thiết bị

## page_04.jpg · ch01_7.s2 · `ch01_7:Und` · lời 6.9 s (đúng)
> Und ein Radiator, der Wärme abführt. Die kleineren Fangspiegel lassen sich sogar bewegen und nachjustieren.
- A `F24@184.3` F24 184.3-185.7 s · Cụm quang học khung tròn đen treo bằng cáp, nhìn chính diện · nơi Phòng sạch NASA Goddard · NGẮN
- B `F25@87.0` F25 88.5-91.2 s · Cụm kính thiên văn quang học dựng đứng; máy quay hướng dần lên trên · nơi Khoang lắp ráp cao
- C `F25@96.7` F25 96.7-99.5 s · Các vòng kim loại đồng tâm và thanh giằng bên trong thiết bị · nơi Bên trong một cụm thiết bị

## page_05.jpg · ch01_8.s1 · `ch01_8` · lời 4.0 s (đúng)
> Was fehlt, ist alles, womit ein Teleskop tatsächlich ein Bild macht.
- A `F24@101.0` F24 101.0-108.3 s · Cụm thiết bị phủ màng bạc treo dưới miệng buồng tròn · nơi Bên trong buồng công nghiệp, nhìn lên trần nhà xưởng
- B `F24@115.5` F24 115.5-117.9 s · Cụm hình đa giác bọc lá bạc trong khung dầm đen · nơi Bên trong giàn lắp ráp

## page_05.jpg · ch01_8.s2 · `ch01_8:Keine` · lời 5.5 s (đúng)
> Keine Sternsensoren, um sich am Himmel auszurichten. Keine Filter. Keine Detektoren.
- A `F24@101.0` F24 101.0-108.3 s · Cụm thiết bị phủ màng bạc treo dưới miệng buồng tròn · nơi Bên trong buồng công nghiệp, nhìn lên trần nhà xưởng
- B `F24@115.5` F24 115.5-117.9 s · Cụm hình đa giác bọc lá bạc trong khung dầm đen · nơi Bên trong giàn lắp ráp

## page_05.jpg · ch01_8.s3 · `ch01_8:Die` · lời 2.8 s (đúng)
> Die Elektronik und die Bildsensoren hat man ausgebaut.
- A `F24@101.0` F24 101.0-108.3 s · Cụm thiết bị phủ màng bạc treo dưới miệng buồng tròn · nơi Bên trong buồng công nghiệp, nhìn lên trần nhà xưởng
- B `F24@115.5` F24 115.5-117.9 s · Cụm hình đa giác bọc lá bạc trong khung dầm đen · nơi Bên trong giàn lắp ráp

## page_06.jpg · ch01_9.s1 · `ch01_9` · lời 7.2 s (đúng)
> Man kann es sich wie ein teures Kameraobjektiv vorstellen. Erstklassige Optik. Aber ohne Kamera dahinter.
- A `F25@95.1` F25 95.1-95.7 s · Cụm kính thiên văn nhìn từ dưới, có người mặc đồ phòng sạch ở chân giàn · nơi Khoang lắp ráp cao · NGẮN
- B `F25@95.7` F25 95.7-95.7 s · Gương tròn viền đen, với ống trụ ở giữa và các thanh đỡ phía trước · nơi Khoang lắp ráp kính thiên văn · NGẮN
- C `F25@96.2` F25 96.2-96.7 s · Mặt dưới cụm tròn của kính thiên văn, với các thanh giằng chéo · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_07.jpg · ch01_9.s2 · `ch01_9:Damit` · lời 2.2 s (đúng)
> Damit macht man kein einziges Foto.
- A `F24@45.8` F24 45.8-47.3 s · Tấm kết cấu kim loại có lỗ tròn lớn, nhìn từ dưới lên · nơi Gian lắp ráp trần cao có dầm xanh · NGẮN
- B `F25@95.7` F25 95.7-95.7 s · Gương tròn viền đen, với ống trụ ở giữa và các thanh đỡ phía trước · nơi Khoang lắp ráp kính thiên văn · NGẮN
- C `F25@96.2` F25 96.2-96.7 s · Mặt dưới cụm tròn của kính thiên văn, với các thanh giằng chéo · nơi Khoang lắp ráp kính thiên văn · NGẮN

## page_08.jpg · ch01_10.s1 · `ch01_10` · lời 6.6 s (đúng)
> Wie wertvoll die Teile trotzdem sind, sieht man erst Jahre später. Jackie Townsend ist Projektleiterin von Roman.
- A `F12@1812.5*` F12 1812.5-1815.4 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F12@1835.0*` F12 1835.0-1838.5 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F12@1838.5*` F12 1838.5-1842.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch01_10.s2 · `ch01_10:Im` · lời 5.0 s (đúng)
> Im Juli 2026, kurz vor dem Start, blickt sie auf diese Hardware zurück.
- A `F12@1812.5*` F12 1812.5-1815.4 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F12@1835.0*` F12 1835.0-1838.5 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F12@1838.5*` F12 1838.5-1842.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch01_11.s1 · `ch01_11` · lời 5.1 s (đúng)
> Für Ingenieure ist das viel wert. Diese Arbeit muss die NASA nicht noch einmal machen.
- A `F12@1828.0*` F12 1828.0-1831.5 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F12@1831.5*` F12 1831.5-1835.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_10.jpg · ch01_12.s1 · `ch01_12` · lời 4.9 s (đúng)
> Woher solche Spiegel kommen, sagt die NRO nicht. Bekannt ist nur eines.
- A `F24@69.9` F24 72.0-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F73` F73 ảnh · Hubble Space Telescope (HST) above OV-103's PLB during STS-31 deployment (1990-04-25; s31-04-027)

## page_10.jpg · ch01_12.s2 · `ch01_12:Die#2` · lời 5.8 s (đúng)
> Die großen Spionagesatelliten der Serie KH-11 tragen ebenfalls Spiegel von 2,4 Metern.
- A `F24@69.9` F24 72.0-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F73` F73 ảnh · Hubble Space Telescope (HST) above OV-103's PLB during STS-31 deployment (1990-04-25; s31-04-027)

## page_10.jpg · ch01_12.s3 · `ch01_12:Genau` · lời 8.5 s (đúng)
> Genau so groß ist auch der Spiegel von Hubble. Ob die Teile in Rochester zu diesen Satelliten gehören, ist offiziell nie bestätigt worden.
- A `F24@69.9` F24 72.0-75.5 s · Mặt phản chiếu tròn có ống đen ở tâm và các thanh đỡ bao quanh · nơi Gian thiết bị công nghiệp
- B `F73` F73 ảnh · Hubble Space Telescope (HST) above OV-103's PLB during STS-31 deployment (1990-04-25; s31-04-027)

## page_11.jpg · ch01_13.s1 · `ch01_13` · lời 5.3 s (đúng)
> Klar ist dagegen, dass die NRO ihr Angebot nicht ohne Bedingung macht.
- A `F17@49.1` F17 49.1-50.5 s · Cụm kính thiên văn có ống đen, cạnh các sàn nâng đỏ · nơi Phòng sạch, nhìn từ trên cao · NGẮN
- B `F17@50.5` F17 50.5-51.3 s · Kỹ thuật viên đeo găng xanh thao tác trước ô thiết bị phát sáng · nơi Phòng sạch · NGẮN
- C `F17@52.1` F17 52.1-53.0 s · Kỹ thuật viên mặc đồ trắng, khoanh tay trước giá đỡ lớn · nơi Phòng sạch · NGẮN

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch01_1: b: sa bàn chiều sâu: kho tối, hai thân kính 2,4 m (ảnh thật F25/F24 cắt nền) dưới tấm phủ, camera dolly vào; nền phòng sạch 9router (mốc ch01_1.s1, ch01_1.s2)
- ch01_3: a: sa bàn bản đồ bang New York → Rochester, đẩy vào nhà xưởng ITT Exelis rồi phòng sạch (nối sa bàn ch01_1) (mốc ch01_3.s1, ch01_3.s2)
- ch01_5: b: sa bàn ch01_1 quay lại, camera lùi lộ thân kính thứ hai (chiều sâu) (mốc ch01_5.s1)


## Trang tờ ứng viên ch01 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_03.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_05.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_09.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_10.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch01/page_11.jpg` (~1,700 token)
