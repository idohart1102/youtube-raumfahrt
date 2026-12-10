# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch07 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **17,024 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch07 + mốc giọng | 1,080 |  |
| Ý đồ hình ch07 | 524 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch07 (chỉ mục) | 2,761 |  |
| Lỗi lint mang nghĩa ch07 | 0 | chưa có |
| Cảnh hiện có ch07 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch07 | 10,390 |  |

## Kịch bản ch07 + mốc giọng
### ch07 Ein Loch ins Sternenlicht
[ch07_1] {ch07_1.s1 @0.0s ~7.2s `ch07_1`} Roman hat ein zweites Instrument an Bord. Den Koronagraphen, kurz CGI. Er ist ein Technik-Test. {ch07_1.s2 @7.4s ~5.5s `ch07_1:Er#2`} Er soll das Licht eines Sterns so stark abdecken, dass Planeten daneben sichtbar werden.
[ch07_2] {ch07_2.s1 @0.0s ~4.1s `ch07_2`} Man kennt das im Kleinen. Wer gegen die Sonne schaut, hält die Hand davor. {ch07_2.s2 @4.4s ~7.6s `ch07_2:Erst`} Erst dann sieht man das Flugzeug direkt daneben. Beim CGI ist die Hand eine winzige Maske im Inneren des Teleskops. {ch07_2.s3 @12.3s ~3.6s `ch07_2:Und`} Und der Unterschied in der Helligkeit ist unvorstellbar groß.
[ch07_3] {ch07_3.s1 @0.0s ~7.6s `ch07_3`} Shawn Domagal-Goldman arbeitet in der Astrophysik der NASA. In San Francisco beschreibt er, wie genau diese Hand sein muss.
[O-TON o06]
[ch07_4] {ch07_4.s1 @0.0s ~5.6s `ch07_4`} Damit das klappt, darf sich im Inneren fast nichts bewegen. Und hier kommt Heidelberg ins Spiel.
[ch07_5] {ch07_5.s1 @0.0s ~6.2s `ch07_5`} Das Max-Planck-Institut für Astronomie in Heidelberg ist direkter Partner von NASA und JPL beim CGI. {ch07_5.s2 @6.2s ~8.8s `ch07_5:Den`} Den Spiegel hat Heidelberg nicht gebaut. Wohl aber kleine Mechanismen, die im Koronagraphen Masken, Spiegel und Filter halten und ausrichten. {ch07_5.s3 @15.0s ~3.5s `ch07_5:Sie`} Sie heißen Precision Alignment Mechanisms, kurz PAM.
[ch07_6] {ch07_6.s1 @0.0s ~5.6s `ch07_6`} Das Institut entwirft und baut sechs Flugmodelle. Dazu sechs weitere Modelle für Tests am Boden. {ch07_6.s2 @6.0s ~6.3s `ch07_6:Eines`} Eines davon muss beweisen, dass die Mechanik auch nach langer Zeit noch funktioniert. Oliver Krause leitet das Projekt. {ch07_6.s3 @12.7s ~3.7s `ch07_6:Unterstützt`} Unterstützt wird der Bau von der Firma von Hoerner und Sulger aus Schwetzingen.
[ch07_7] {ch07_7.s1 @0.0s ~8.1s `ch07_7`} Die Anforderung ist extrem. Während einer Beobachtung von acht Stunden dürfen die Teile um höchstens 40 Millibogensekunden kippen. {ch07_7.s2 @8.2s ~5.9s `ch07_7:Das`} Das ist etwa der Winkel, unter dem ein Zentimeter aus rund 50 Kilometern Entfernung erscheint.
[ch07_8] {ch07_8.s1 @0.0s ~8.5s `ch07_8`} Für Oliver Krause ist das CGI das anspruchsvollste optische Beobachtungsinstrument, das je für die Forschung im All eingesetzt wurde.
[ch07_9] {ch07_9.s1 @0.0s ~7.1s `ch07_9`} Auch Europa fliegt mit. Die ESA liefert Sternsensoren, Batterien und den Detektor des Koronagraphen. {ch07_9.s2 @7.3s ~9.4s `ch07_9:Er`} Er ist empfindlich genug, um einzelne Lichtteilchen zu zählen. Und eine Antenne der ESA in New Norcia, Australien, hilft beim Empfang der Daten.
[ch07_10] {ch07_10.s1 @0.0s ~4.4s `ch07_10`} Für den ersten Test wählt das Team einen hellen Stern: Beta Carinae. {ch07_10.s2 @4.7s ~7.1s `ch07_10:Seine`} Seine Helligkeit beschleunigt das Ausblenden. Und um ihn ist kein Planet bekannt, der den allerersten Versuch durcheinanderbringen könnte.
[ch07_11] {ch07_11.s1 @0.0s ~4.1s `ch07_11`} Ob es funktioniert hat, zeigt die NASA am 7. Dezember.

## Ý đồ hình ch07
## ch07
- Thanh chương: left „CGI“, right „07.12.2026“ → nếu máy đòi mốc thời gian: left „30.08.2026“, right „07.12.2026“ (F48, F55).
- ch07_1: CGI F27 3:01.4 (đẹp 9), ảnh F61; thẻ tàu „Koronagraph CGI · Technik-Test“ (F25).
- ch07_2 (minh họa a, 21 s): bàn tay che mặt trời, máy bay nhỏ hiện cạnh đó; chuyển (match cut) sang đường quang CGI với mặt nạ nhỏ chặn ánh sao. Đồ họa phẳng, đồng bộ màu bộ áo; không chữ trừ 1 `callouts` „MASKE“.
- ch07_3: Domagal-Goldman F01b; thẻ nhân vật „Shawn Domagal-Goldman · NASA-Astrophysik“ trước o06 (F70).
- ch07_4-5: ảnh MPIA Heidelberg F84 (CC BY-SA, ghi "bearbeitet" nếu cắt) + bàn quang học F62; `callouts` „PAM“ sub „PRECISION ALIGNMENT“ neo vào cơ cấu trên F62 (khai `keepout`).
- ch07_6: F84 khung khác + CGI F27 3:16.8 / 2:19.7; `brackets` khung 4 góc đánh dấu cơ cấu PAM; thẻ Cấp 2 „Max-Planck-Institut für Astronomie · Heidelberg“ hoặc „Oliver Krause · Projektleiter PAM“ (F29), chọn một, không chiếu mặt người nào.
- ch07_7: cận phần cứng F27 3:09.1; thẻ Cấp 2 „≤ 40 Millibogensekunden · 8 Stunden“ (F28). So sánh 1 cm / 50 km chỉ ở lời (F28a).
- ch07_8: F27 4:01.6, 5:17.1; không thẻ (Krause đã có thẻ hoặc chỉ ở lời).
- ch07_9 (minh họa a, 18 s): sơ đồ Roman, `callouts` lần lượt „STERNSENSOREN“, „BATTERIEN“, „DETEKTOR CGI“ (≤ 2 cùng lúc, `until`), rồi bản đồ Úc chấm New Norcia (F33).
- ch07_10-11: CGI F27 3:24.4, rồi sân khấu AGU F01 37:22 cầu sang chương 8.
- Cân nguồn: F27 đang 48% chương; xen F61, F62, F84.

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
# Tờ ứng viên E008 ch07

9 trang cho 17 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 10,390 token ảnh. Khung: cache 1, file 41.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch07_1.s1 · `ch07_1` · lời 7.2 s (đúng)
> Roman hat ein zweites Instrument an Bord. Den Koronagraphen, kurz CGI. Er ist ein Technik-Test.
- A `F27@181.4` F27 181.4-189.1 s · Cận cảnh hộp đen giữa các thanh giằng bạc, cạnh bó dây và chi tiết ánh vàng. · nơi Bên trên cụm thiết bị trong phòng sạch
- B `F62` F62 ảnh · Engineers Assemble Electronics Layer on Roman Coronagraph Instrument (2022-12-21; PIA25435)

## page_01.jpg · ch07_1.s2 · `ch07_1:Er#2` · lời 5.5 s (đúng)
> Er soll das Licht eines Sterns so stark abdecken, dass Planeten daneben sichtbar werden.
- A `F27@181.4` F27 181.4-189.1 s · Cận cảnh hộp đen giữa các thanh giằng bạc, cạnh bó dây và chi tiết ánh vàng. · nơi Bên trên cụm thiết bị trong phòng sạch
- B `F62` F62 ảnh · Engineers Assemble Electronics Layer on Roman Coronagraph Instrument (2022-12-21; PIA25435)

## page_02.jpg · ch07_2.s1 · `ch07_2` · lời 4.1 s (đúng)
> Man kennt das im Kleinen. Wer gegen die Sonne schaut, hält die Hand davor.
- A `F27@125.7` F27 132.0-132.8 s · Cụm thiết bị với khung giằng bạc; người mặc đồ trắng cúi bên mép phải. · nơi Phòng sạch, góc nhìn từ trên cao
- B `F27@132.8` F27 132.8-139.7 s · Khung giằng và các cụm bọc vàng; một tay đeo găng đưa ra từ bên phải. · nơi Phòng sạch, góc nhìn từ trên cao
- C `F27@140.0` F27 140.0-147.1 s · Cụm thiết bị nằm giữa hai thanh đỡ; người mặc đồ trắng rời khung hình bên phải. · nơi Phòng sạch, góc nhìn từ trên cao

## page_02.jpg · ch07_2.s2 · `ch07_2:Erst` · lời 7.6 s (đúng)
> Erst dann sieht man das Flugzeug direkt daneben. Beim CGI ist die Hand eine winzige Maske im Inneren des Teleskops.
- A `F27@125.7` F27 132.0-132.8 s · Cụm thiết bị với khung giằng bạc; người mặc đồ trắng cúi bên mép phải. · nơi Phòng sạch, góc nhìn từ trên cao
- B `F27@132.8` F27 132.8-139.7 s · Khung giằng và các cụm bọc vàng; một tay đeo găng đưa ra từ bên phải. · nơi Phòng sạch, góc nhìn từ trên cao
- C `F27@140.0` F27 140.0-147.1 s · Cụm thiết bị nằm giữa hai thanh đỡ; người mặc đồ trắng rời khung hình bên phải. · nơi Phòng sạch, góc nhìn từ trên cao

## page_02.jpg · ch07_2.s3 · `ch07_2:Und` · lời 3.6 s (đúng)
> Und der Unterschied in der Helligkeit ist unvorstellbar groß.
- A `F27@125.7` F27 132.0-132.8 s · Cụm thiết bị với khung giằng bạc; người mặc đồ trắng cúi bên mép phải. · nơi Phòng sạch, góc nhìn từ trên cao
- B `F27@132.8` F27 132.8-139.7 s · Khung giằng và các cụm bọc vàng; một tay đeo găng đưa ra từ bên phải. · nơi Phòng sạch, góc nhìn từ trên cao
- C `F27@140.0` F27 140.0-147.1 s · Cụm thiết bị nằm giữa hai thanh đỡ; người mặc đồ trắng rời khung hình bên phải. · nơi Phòng sạch, góc nhìn từ trên cao

## page_03.jpg · ch07_3.s1 · `ch07_3` · lời 7.6 s (đúng)
> Shawn Domagal-Goldman arbeitet in der Astrophysik der NASA. In San Francisco beschreibt er, wie genau diese Hand sein muss.
- A `F01@1052.6` F01 1052.6-1060.4 s · Trung cảnh diễn giả đeo kính, chắp tay trước phông thiên hà · nơi Sân khấu hội trường

## page_04.jpg · ch07_4.s1 · `ch07_4` · lời 5.6 s (đúng)
> Damit das klappt, darf sich im Inneren fast nichts bewegen. Und hier kommt Heidelberg ins Spiel.
- A `F27@147.1` F27 147.1-154.3 s · Toàn bộ cụm thiết bị với các thanh giằng tam giác, dây dẫn và chi tiết bọc vàng. · nơi Phòng sạch, góc nhìn từ trên cao
- B `F84` F84 ảnh · Max-Planck-Institut fuer Astronomie Heidelberg, aerial

## page_05.jpg · ch07_5.s1 · `ch07_5` · lời 6.0 s (đúng)
> Das Max-Planck-Institut für Astronomie in Heidelberg ist direkter Partner von NASA und JPL beim CGI.
- A `F27@154.3` F27 154.3-161.1 s · Cận cảnh thanh giằng bạc, hai tấm chữ nhật màu xám và các cụm bọc vàng phía sau. · nơi Bên trên cụm thiết bị trong phòng sạch
- B `F27@161.1` F27 161.1-167.8 s · Khung giằng và hai tấm xám; tay đeo găng vươn xuống gần cụm bọc vàng. · nơi Phòng sạch, góc nhìn từ trên cao

## page_05.jpg · ch07_5.s2 · `ch07_5:Den` · lời 9.6 s (đúng)
> Den Spiegel hat Heidelberg nicht gebaut. Wohl aber kleine Mechanismen, die im Koronagraphen Masken, Spiegel und Filter halten und ausrichten.
- A `F27@154.3` F27 154.3-161.1 s · Cận cảnh thanh giằng bạc, hai tấm chữ nhật màu xám và các cụm bọc vàng phía sau. · nơi Bên trên cụm thiết bị trong phòng sạch
- B `F27@161.1` F27 161.1-167.8 s · Khung giằng và hai tấm xám; tay đeo găng vươn xuống gần cụm bọc vàng. · nơi Phòng sạch, góc nhìn từ trên cao

## page_05.jpg · ch07_5.s3 · `ch07_5:Sie` · lời 4.0 s (đúng)
> Sie heißen Precision Alignment Mechanisms, kurz PAM.
- A `F27@154.3` F27 154.3-161.1 s · Cận cảnh thanh giằng bạc, hai tấm chữ nhật màu xám và các cụm bọc vàng phía sau. · nơi Bên trên cụm thiết bị trong phòng sạch
- B `F27@161.1` F27 161.1-167.8 s · Khung giằng và hai tấm xám; tay đeo găng vươn xuống gần cụm bọc vàng. · nơi Phòng sạch, góc nhìn từ trên cao

## page_06.jpg · ch07_6.s1 · `ch07_6` · lời 5.6 s (đúng)
> Das Institut entwirft und baut sechs Flugmodelle. Dazu sechs weitere Modelle für Tests am Boden.
- A `F84` F84 ảnh · Max-Planck-Institut fuer Astronomie Heidelberg, aerial

## page_06.jpg · ch07_6.s2 · `ch07_6:Eines` · lời 6.3 s (đúng)
> Eines davon muss beweisen, dass die Mechanik auch nach langer Zeit noch funktioniert. Oliver Krause leitet das Projekt.
- A `F84` F84 ảnh · Max-Planck-Institut fuer Astronomie Heidelberg, aerial

## page_06.jpg · ch07_6.s3 · `ch07_6:Unterstützt` · lời 3.7 s (đúng)
> Unterstützt wird der Bau von der Firma von Hoerner und Sulger aus Schwetzingen.
- A `F84` F84 ảnh · Max-Planck-Institut fuer Astronomie Heidelberg, aerial

## page_07.jpg · ch07_7.s1 · `ch07_7` · lời 8.1 s (đúng)
> Die Anforderung ist extrem. Während einer Beobachtung von acht Stunden dürfen die Teile um höchstens 40 Millibogensekunden kippen.
- A `F27@189.1` F27 189.1-196.7 s · Khung giàn kim loại với hai tấm phản sáng và các cụm bọc lá vàng
- B `F27@204.4` F27 204.4-211.7 s · Khung giàn tam giác với hai tấm phản sáng, dần lộ thêm hai thanh đỡ bên hông · nơi Phòng lắp ráp

## page_07.jpg · ch07_7.s2 · `ch07_7:Das` · lời 5.9 s (đúng)
> Das ist etwa der Winkel, unter dem ein Zentimeter aus rund 50 Kilometern Entfernung erscheint.
- A `F27@189.1` F27 189.1-196.7 s · Khung giàn kim loại với hai tấm phản sáng và các cụm bọc lá vàng
- B `F27@204.4` F27 204.4-211.7 s · Khung giàn tam giác với hai tấm phản sáng, dần lộ thêm hai thanh đỡ bên hông · nơi Phòng lắp ráp

## page_08.jpg · ch07_8.s1 · `ch07_8` · lời 8.5 s (đúng)
> Für Oliver Krause ist das CGI das anspruchsvollste optische Beobachtungsinstrument, das je für die Forschung im All eingesetzt wurde.
- A `F27@241.6` F27 241.6-248.8 s · Cụm thiết bị phủ màng bạc được nâng lên trong khi hai người giữ dây dẫn hướng · nơi Phòng sạch
- B `F27@317.1` F27 317.1-325.0 s · Khối thiết bị treo và nhóm nhân viên đứng quanh bệ phủ bạc · nơi Phòng sạch trước buồng tròn mở

## page_09.jpg · ch07_11.s1 · `ch07_11` · lời 4.1 s (đúng)
> Ob es funktioniert hat, zeigt die NASA am 7. Dezember.
- A `F01@2242.1` F01 2242.1-2247.1 s · Diễn giả nâng cả hai tay rồi hạ xuống trước màn hình NASA và các trụ AGU. · nơi Sân khấu hội nghị

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch07_9: a: sơ đồ Roman đánh dấu phần ESA (cảm biến sao, pin, máy dò CGI) bằng chú thích kỹ thuật neo 45°, rồi chấm New Norcia trên bản đồ Úc (mốc ch07_9.s1, ch07_9.s2)
- ch07_10: a: bản đồ sao chòm Carina dựng rõ là đồ họa, khung 4 góc khóa vào Beta Carinae (sao sáng), chữ "kein bekannter Planet" dạng chú thích kỹ thuật (mốc ch07_10.s1, ch07_10.s2)


## Trang tờ ứng viên ch07 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_03.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_04.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_05.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_06.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_07.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_08.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch07/page_09.jpg` (~730 token)
