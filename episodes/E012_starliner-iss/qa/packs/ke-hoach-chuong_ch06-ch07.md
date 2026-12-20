# Gói phiên Opus: ke-hoach-chuong ch06,ch07 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **45,755 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch06+ch07 + mốc giọng | 1,658 |  |
| Ý đồ hình ch06+ch07 | 221 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch06+ch07 (chỉ mục) | 3,756 |  |
| Lỗi lint mang nghĩa ch06+ch07 | 0 | chưa có |
| Cảnh hiện có ch06+ch07 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch06+ch07 | 37,400 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch06+ch07 + mốc giọng
### ch06 Einstimmig
[ch06_1] {ch06_1.s1 @0.0s ~7.7s `ch06_1`} In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen. {ch06_1.s2 @8.1s ~4.1s `ch06_1:Die#2`} Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt. {ch06_1.s3 @12.5s ~10.5s `ch06_1:Wilmore`} Wilmore und Williams bleiben an der ISS. NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.
[O-TON o03]
[ch06_2] {ch06_2.s1 @0.0s ~4.7s `ch06_2`} Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung. {ch06_2.s2 @5.1s ~5.0s `ch06_2:Auf`} Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing. {ch06_2.s3 @10.5s ~7.1s `ch06_2:Für#2`} Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord. {ch06_2.s4 @18.1s ~6.1s `ch06_2:Bewiesen`} Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.
[ch06_3] {ch06_3.s1 @0.0s ~8.8s `ch06_3`} Für den Notfall hat die Station längst einen Plan. Müsste sie geräumt werden, stiegen Wilmore und Williams in die angedockte Crew Dragon Endeavour von Crew-8. {ch06_3.s2 @8.8s ~5.8s `ch06_3:Für#2`} Für sie gibt es dort nur provisorische Plätze am Kabinenboden, unter den regulären Sitzen. {ch06_3.s3 @14.6s ~6.9s `ch06_3:Ihre`} Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX, weder für Sauerstoff noch für Kühlung.
[ch06_4] {ch06_4.s1 @0.0s ~6.8s `ch06_4`} Eine leere Dragon als Rettungsboot hinaufzuschicken, hält die NASA nicht für nötig, weil an Bord kein Notfall herrscht. {ch06_4.s2 @7.2s ~6.8s `ch06_4:Stattdessen`} Stattdessen werden Wilmore und Williams Teil der Stammbesatzung und fliegen mit der nächsten regulären Mission heim, Crew-9.
[ch06_5] {ch06_5.s1 @0.0s ~5.5s `ch06_5`} Steve Stich, der das Commercial-Crew-Programm der NASA leitet, fasst die Abwägung in einem Satz zusammen.
[O-TON o04]

### ch07 Calypso fliegt allein
[ch07_1] {ch07_1.s1 @0.0s ~5.3s `ch07_1`} Wilmore hört eine Woche nach der Entscheidung ein seltsames Geräusch aus einem Lautsprecher in Starliner. {ch07_1.s2 @5.5s ~3.8s `ch07_1:Er`} Er hält das Mikrofon näher heran, damit Houston mithören kann.
[O-TON o05]
[ch07_2] {ch07_2.s1 @0.0s ~12.2s `ch07_2`} Die Aufnahme geht um die Welt, und im Netz blühen die Spekulationen. Die NASA gibt zwei Tage später Entwarnung: Es war nur eine harmlose Rückkopplung in der Sprechverbindung zwischen Station und Starliner. {ch07_2.s2 @12.9s ~5.3s `ch07_2:Für`} Für Wilmore und Williams ändert die Aufregung nichts, ihr Heimweg steht längst fest.
[ch07_3] {ch07_3.s1 @0.0s ~4.3s `ch07_3`} Calypso legt wenige Tage danach ohne Besatzung von der Station ab. {ch07_3.s2 @4.9s ~6.7s `ch07_3:Eine`} Eine Folge kurzer Zündstöße bringt sie rasch auf Abstand, damit sich die Steuertriebwerke nicht wieder aufheizen. {ch07_3.s3 @12.2s ~2.7s `ch07_3:Suni`} Suni Williams sieht ihr von der Station aus nach.
[O-TON o06]
[ch07_4] {ch07_4.s1 @0.0s ~10.9s `ch07_4`} Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwartet. Dann zündet eines der zwölf Steuertriebwerke der Kapsel gar nicht, ein Fehler, den bis dahin niemand kannte. {ch07_4.s2 @10.9s ~8.1s `ch07_4:Für`} Für kurze Zeit verliert die Navigation auch das GPS-Signal. Es ist ein neuer, dritter Fehler, diesmal an der Kapsel selbst. {ch07_4.s3 @19.1s ~5.4s `ch07_4:Mit`} Mit genau diesen Düsen hätte Calypso beim Wiedereintritt auch eine Crew stabil halten müssen.
[ch07_5] {ch07_5.s1 @0.0s ~4.7s `ch07_5`} Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme. {ch07_5.s2 @5.0s ~4.7s `ch07_5:Airbags`} Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands. {ch07_5.s3 @10.0s ~5.0s `ch07_5:Die`} Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.
[ch07_6] {ch07_6.s1 @0.0s ~5.3s `ch07_6`} Aus dem All meldet sich Williams eine Woche später in einer Pressekonferenz selbst zu Wort.
[O-TON o07]
[ch07_7] {ch07_7.s1 @0.0s ~5.2s `ch07_7`} Für den Rückflug muss die NASA nun zwei Plätze auf der nächsten regulären Mission freimachen. {ch07_7.s2 @5.9s ~5.6s `ch07_7:Zena`} Zena Cardman und Stephanie Wilson, beide bereits für Crew-9 eingeteilt, bleiben am Boden. {ch07_7.s3 @11.5s ~7.5s `ch07_7:Die#2`} Die Dragon Freedom startet Ende September mit nur zwei Astronauten, Nick Hague und dem Kosmonauten Alexander Gorbunow.
[ch07_8] {ch07_8.s1 @0.0s ~10.1s `ch07_8`} Freedom dockt am Tag danach an der Station an. In der Kabine warten zwei leere Sitze und zwei SpaceX-Anzüge, maßgeschneidert für Wilmore und Williams.

## Ý đồ hình ch06+ch07
## ch06
- Ý đồ: phòng họp ngày 24/08/2024 (F14b, F14), thẻ mốc ngày. Bục họp báo không có Boeing. Phương án Endeavour là đứng thay, dùng bộ đồ xanh Boeing để cài trước #4. Kết bằng mặt Stich rồi o04.
- Nhịp: nhịp họp báo chậm, 5-7 s. o03 và o04 để nguyên, không cắt chèn.

## ch07
- Ý đồ: tiếng lạ (o05) đặt trên ảnh I03 tĩnh. Calypso tách khỏi trạm và lùi xa (F15). Tái nhập và hạ cánh ban đêm (F16, I05). Williams nói từ ISS (o07). Phần Crew-9 hai người dùng F21, I17.
- Nhịp: đoạn tách trạm để dài, 8-10 s, nghe tiếng động cơ. Lỗi thứ ba cắt nhanh. Khi hạ cánh xong giữ 2 s rồi mới vào câu „ist zurück, nur ohne sie“.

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
8. **Đúng bên.** Sai (E002 ch06): đồ thị tiếng Anh của quân đội Mỹ cho vụ thử Liên Xô trên Kazakhstan. Đúng: phía không có tư liệu thì dựng sa bàn/minh họa bằng asset PNG nền trong (ưu tiên #1 PNG 3D Technical Studio Model 9router → #2 ảnh thật NASA/ESA xóa nền, B.4/B.5; cấm vẽ bằng SVG từ E011+). Xem luật cứng 1, 19; B.4; B.5; visual-policy "Mức lỗi".
9. **Không để khung trống.** Sai (E005 ch10): 5 giây nền lưới chỉ có logo, đúng lúc kể Nixon trao huân chương. Đúng: đoạn kể sự việc cụ thể có tư liệu đúng, không có thì minh họa có nội dung rõ (không để nền lưới trống kéo dài). Xem luật cứng 1; B.4; khung trống do kế hoạch là lỗi nội dung (`research/model-roles-v5.md` 4.4, sổ lỗi 83).
10. **Không bám một góc máy.** Sai (E005 ch05): một góc cửa sổ 16 mm chiếm khoảng 60% chương, kể cả khi lời đã chuyển sang Aldrin đọc số và phòng điều khiển. Đúng: theo nghĩa lời mà xen cửa sổ, buồng lái, phòng điều khiển. Xem B.1; cảnh báo nguồn tập trung.
11. **Minh họa đúng dữ kiện.** Sai (E003 ch01): sơ đồ quang học vẽ tia mép gương hội tụ sai phía so với "zu flach geschliffen". Đúng: dựng minh họa theo dòng facts đã dẫn và tự kiểm hướng, tỉ lệ trước khi gửi soi. Xem B.4; `coverage.md` dẫn dòng F.
12. **Chú thích nói đúng cái trong hình.** Sai (E003 ch04): chú thích `Spiegelarme von COSTAR` trên cảnh không có tay gương. Đúng: chú thích chỉ mô tả cái thấy được trong khung. Xem card-rules mục 6 điểm 7.
13. **Cảnh chen quá ngắn, lạc nghĩa.** Sai (E002 ch01): cảnh 1 giây phòng thí nghiệm động vật chen giữa câu về thiết bị đo. Đúng: không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền (trừ đoạn dựng nhanh khai `montage_ok`), mỗi cảnh ngắn vẫn khớp lời. Xem B.1 nhịp cảnh; config `pace`.

### H.5 Khi viết kịch bản (cùng gốc lỗi)
- Câu khẳng định nơi/người cụ thể mà bảng phủ chỉ có đứng thay: viết lại câu hoặc lên minh họa ngay ở bảng phủ, đừng để tới chọn cảnh (luật cứng 1; `coverage.py`).
- Đoạn có tiếng gốc: kiểm ở `oton.yaml` rằng câu trích nghe được rõ; mốc vào/ra lệch là việc máy (`research/model-roles-v5.md` 4.4), câu trích không nghe được là việc nội dung (E005 ch07 `o05`, `o07`).

## Tờ ứng viên ch06+ch07 (chỉ mục)
# Tờ ứng viên E012 ch06

9 trang cho 10 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 15,300 token ảnh. Khung: cache 9, file 72.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch06_1.s1 · `ch06_1` · lời 7.7 s (đúng)
> In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen.
- A `F14b@30.0*` F14b 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14b@35.0*` F14b 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14b@40.0*` F14b 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch06_1.s2 · `ch06_1:Die#2` · lời 4.1 s (đúng)
> Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt.
- A `F14b@45.0*` F14b 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14b@50.0*` F14b 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14b@130.0*` F14b 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch06_1.s3 · `ch06_1:Wilmore` · lời 10.5 s (đúng)
> Wilmore und Williams bleiben an der ISS. NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.
- A `F14b@135.0*` F14b 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14b@140.0*` F14b 140.0-145.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14b@145.0*` F14b 145.0-150.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch06_2.s1 · `ch06_2` · lời 4.7 s (đúng)
> Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung.
- A `F14@120.0*` F14 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@125.0*` F14 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@130.0*` F14 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch06_2.s2 · `ch06_2:Auf` · lời 5.0 s (đúng)
> Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing.
- A `F14@120.0*` F14 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@125.0*` F14 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@130.0*` F14 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch06_2.s3 · `ch06_2:Für#2` · lời 7.1 s (đúng)
> Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord.
- A `F14@125.0*` F14 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@130.0*` F14 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@135.0*` F14 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch06_2.s4 · `ch06_2:Bewiesen` · lời 6.1 s (đúng)
> Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.
- A `F14@130.0*` F14 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@135.0*` F14 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@140.0*` F14 140.0-145.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch06_4.s1 · `ch06_4` · lời 6.8 s (đúng)
> Eine leere Dragon als Rettungsboot hinaufzuschicken, hält die NASA nicht für nötig, weil an Bord kein Notfall herrscht.
- A `F20@40.0*` F20 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F20@45.0*` F20 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F20@50.0*` F20 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch06_4.s2 · `ch06_4:Stattdessen` · lời 6.8 s (đúng)
> Stattdessen werden Wilmore und Williams Teil der Stammbesatzung und fliegen mit der nächsten regulären Mission heim, Crew-9.
- A `F20@50.0*` F20 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F20@55.0*` F20 55.0-60.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F20@60.0*` F20 60.0-65.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch06_5.s1 · `ch06_5` · lời 5.5 s (đúng)
> Steve Stich, der das Commercial-Crew-Programm der NASA leitet, fasst die Abwägung in einem Satz zusammen.
- A `F14@480.0*` F14 480.0-485.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@485.0*` F14 485.0-490.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@490.0*` F14 490.0-495.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch06_3: c: sơ đồ 3D phương án thoát hiểm ISS (Starliner → Crew Dragon, PNG 3D) (mốc ch06_3.s1, ch06_3.s2, ch06_3.s3)


# Tờ ứng viên E012 ch07

13 trang cho 13 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 22,100 token ảnh. Khung: cache 33, file 80.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch07_3.s1 · `ch07_3` · lời 4.3 s (đúng)
> Calypso legt wenige Tage danach ohne Besatzung von der Station ab.
- A `F15@1200.0*` F15 1200.0-1206.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@1206.0*` F15 1206.0-1212.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F15@1212.0*` F15 1212.0-1218.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch07_3.s2 · `ch07_3:Eine` · lời 6.7 s (đúng)
> Eine Folge kurzer Zündstöße bringt sie rasch auf Abstand, damit sich die Steuertriebwerke nicht wieder aufheizen.
- A `F15@1206.0*` F15 1206.0-1212.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@1218.0*` F15 1218.0-1224.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F15@1224.0*` F15 1224.0-1230.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch07_3.s3 · `ch07_3:Suni` · lời 2.7 s (đúng)
> Suni Williams sieht ihr von der Station aus nach.
- A `F15@1218.0*` F15 1218.0-1224.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@1224.0*` F15 1224.0-1230.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I16` I16 ảnh · Starliner CFT Undocking from ISS (Sept 6 2024)

## page_04.jpg · ch07_4.s1 · `ch07_4` · lời 10.4 s (đúng)
> Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwartet. Dann zündet eines der zwölf Steuertriebwerke der Kapsel gar nicht, ein Fehler, den bis dahin niemand kannte.
- A `F15@2100.0*` F15 2100.0-2105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@2105.0*` F15 2105.0-2110.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F15@2110.0*` F15 2110.0-2115.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch07_4.s2 · `ch07_4:Für` · lời 8.7 s (đúng)
> Für kurze Zeit verliert die Navigation auch das GPS-Signal. Es ist ein neuer, dritter Fehler, diesmal an der Kapsel selbst.
- A `F15@2100.0*` F15 2100.0-2105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@2105.0*` F15 2105.0-2110.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F15@2115.0*` F15 2115.0-2120.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch07_4.s3 · `ch07_4:Mit` · lời 6.0 s (đúng)
> Mit genau diesen Düsen hätte Calypso beim Wiedereintritt auch eine Crew stabil halten müssen.
- A `F15@2110.0*` F15 2110.0-2115.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F15@2115.0*` F15 2115.0-2120.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F15@2120.0*` F15 2120.0-2125.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch07_5.s1 · `ch07_5` · lời 4.7 s (đúng)
> Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme.
- A `F16@330.0*` F16 330.0-336.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@336.0*` F16 336.0-342.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@342.0*` F16 342.0-348.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch07_5.s2 · `ch07_5:Airbags` · lời 4.7 s (đúng)
> Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands.
- A `F16@336.0*` F16 336.0-342.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@348.0*` F16 348.0-354.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@354.0*` F16 354.0-360.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch07_5.s3 · `ch07_5:Die` · lời 5.0 s (đúng)
> Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.
- A `F16@348.0*` F16 348.0-354.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@354.0*` F16 354.0-360.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I05` I05 ảnh · Starliner CFT Recovery at White Sands (Sept 2024)

## page_10.jpg · ch07_6.s1 · `ch07_6` · lời 5.5 s (đúng)
> Aus dem All meldet sich Williams eine Woche später in einer Pressekonferenz selbst zu Wort.
- A `F27@180.0*` F27 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F27@185.0*` F27 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F27@190.0*` F27 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_11.jpg · ch07_7.s1 · `ch07_7` · lời 5.2 s (đúng)
> Für den Rückflug muss die NASA nun zwei Plätze auf der nächsten regulären Mission freimachen.
- A `F21@180.0*` F21 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F21@185.0*` F21 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F21@190.0*` F21 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_12.jpg · ch07_7.s2 · `ch07_7:Zena` · lời 5.6 s (đúng)
> Zena Cardman und Stephanie Wilson, beide bereits für Crew-9 eingeteilt, bleiben am Boden.
- A `F21@180.0*` F21 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F21@185.0*` F21 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F21@195.0*` F21 195.0-200.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_13.jpg · ch07_7.s3 · `ch07_7:Die#2` · lời 7.5 s (đúng)
> Die Dragon Freedom startet Ende September mit nur zwei Astronauten, Nick Hague und dem Kosmonauten Alexander Gorbunow.
- A `F21@190.0*` F21 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F21@195.0*` F21 195.0-200.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F21@200.0*` F21 200.0-205.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch07_1: c: sơ đồ 3D khoang Starliner phát tiếng hồi tiếp loa (PNG 3D) (mốc ch07_1.s1, ch07_1.s2)
- ch07_2: c: sơ đồ 3D vòng hồi tiếp âm thanh Starliner–ISS (PNG 3D) (mốc ch07_2.s1, ch07_2.s2)
- ch07_8: c: sơ đồ 3D tàu Crew Dragon Freedom ghép nối ISS với 2 ghế trống (PNG 3D) (mốc ch07_8.s1)


## Trang tờ ứng viên ch06+ch07 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch06/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_12.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch07/page_13.jpg` (~1,700 token)
