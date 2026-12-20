# Gói phiên Opus: ke-hoach-chuong ch04,ch05 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **32,831 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch04+ch05 + mốc giọng | 1,549 |  |
| Ý đồ hình ch04+ch05 | 290 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch04+ch05 (chỉ mục) | 3,012 |  |
| Lỗi lint mang nghĩa ch04+ch05 | 0 | chưa có |
| Cảnh hiện có ch04+ch05 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch04+ch05 | 25,260 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch04+ch05 + mốc giọng
### ch04 Beweise, die verglühen
[ch04_1] {ch04_1.s1 @0.0s ~5.6s `ch04_1`} Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen. {ch04_1.s2 @6.0s ~10.5s `ch04_1:Bei#2`} Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen. {ch04_1.s3 @16.5s ~6.0s `ch04_1:Was`} Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen. {ch04_1.s4 @23.0s ~6.0s `ch04_1:Calypso`} Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
[ch04_2] {ch04_2.s1 @0.0s ~4.6s `ch04_2`} Das Servicemodul trägt achtundzwanzig kleine Steuertriebwerke für feine Korrekturen. {ch04_2.s2 @4.6s ~5.1s `ch04_2:Zwölf`} Zwölf weitere sitzen an der Kapsel selbst und arbeiten erst beim Wiedereintritt.
[ch04_3] {ch04_3.s1 @0.0s ~5.9s `ch04_3`} Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines. {ch04_3.s2 @5.9s ~5.0s `ch04_3:Die`} Die meisten Düsen stecken gebündelt in Kästen, die außen am Modul hervorstehen. {ch04_3.s3 @10.9s ~3.1s `ch04_3:Die#3`} Die Ingenieure nennen sie Doghouses, Hundehütten.
[ch04_4] {ch04_4.s1 @0.0s ~6.9s `ch04_4`} Auf dem NASA-Testgelände White Sands in New Mexico spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand. {ch04_4.s2 @6.9s ~8.5s `ch04_4:Sie`} Sie feuern es mit derselben Impulsfolge, die Starliner beim Anflug auf die Station durchlaufen hat, Hunderte Zündimpulse hintereinander. {ch04_4.s3 @15.5s ~4.8s `ch04_4:Wilmore`} Wilmore und Williams warten derweil an Bord der Station auf das Ergebnis.
[ch04_5] {ch04_5.s1 @0.0s ~6.7s `ch04_5`} In der Wüste passiert dasselbe wie im Orbit. Der Schub des Testtriebwerks bricht ein, so wie vor der Station. {ch04_5.s2 @7.1s ~5.6s `ch04_5:Der#4`} Der Ausfall lässt sich am Boden wiederholen, nur die Ursache steckt noch irgendwo in der Hundehütte.

### ch05 Die Thermoskanne
[ch05_1] {ch05_1.s1 @0.0s ~5.4s `ch05_1`} Die Ingenieure finden sie in einem Ventil, das den Oxidator in jedes Triebwerk lässt. {ch05_1.s2 @5.9s ~8.5s `ch05_1:Darin`} Darin sitzt eine kleine Dichtung aus Teflon. Feuern die Düsen dicht hintereinander, staut sich die Hitze, und die Dichtung wird weich. {ch05_1.s3 @14.6s ~5.1s `ch05_1:Sie#2`} Sie quillt auf, wird aus ihrer Form gedrückt und verengt den Weg für den Treibstoff. {ch05_1.s4 @20.4s ~5.3s `ch05_1:Zugleich`} Zugleich verdampft ein Teil des Oxidators in der Leitung, und Gasblasen stören den Fluss.
[ch05_2] {ch05_2.s1 @0.0s ~4.7s `ch05_2`} Die Hundehütten sind isoliert, damit die Leitungen in der Kälte des Alls warm bleiben. {ch05_2.s2 @5.0s ~6.7s `ch05_2:Beim`} Beim Dauerfeuer hält dieselbe Isolierung die Wärme fest, wie eine Thermoskanne, die nichts mehr herauslässt. {ch05_2.s3 @11.8s ~4.8s `ch05_2:Die#6`} Die großen Triebwerke direkt daneben heizen den Kasten zusätzlich auf.
[ch05_3] {ch05_3.s1 @0.0s ~9.8s `ch05_3`} Vor dem Flug hatte man die Düsen einzeln getestet. Eine komplette Hundehütte mit allen Hitzezyklen eines echten Anflugs hat vor dem Start niemand im Ganzen geprüft. {ch05_3.s2 @10.4s ~2.1s `ch05_3:Halten`} Halten die Triebwerke den Heimweg aus?
[ch05_4] {ch05_4.s1 @0.0s ~5.3s `ch05_4`} Sieben Wochen nach dem Andocken zünden die Teams die Triebwerke direkt an der Station. {ch05_4.s2 @5.7s ~5.7s `ch05_4:Bis`} Bis auf eines laufen alle Steuertriebwerke, und ihr Schub liegt fast im Normalbereich. {ch05_4.s3 @11.7s ~4.4s `ch05_4:Boeing`} Boeing hält das für ausreichend, um die Crew mit Calypso heimzubringen.
[ch05_5] {ch05_5.s1 @0.0s ~5.7s `ch05_5`} Die Ingenieure der NASA widersprechen, weil sich das Verhalten der Teflondichtungen nicht vorhersagen lässt. {ch05_5.s2 @6.0s ~7.0s `ch05_5:Unklar`} Unklar bleibt, wie die Ventile beim Bremsmanöver vor dem Wiedereintritt reagieren und beim Abtrennen des Servicemoduls. {ch05_5.s3 @13.3s ~4.9s `ch05_5:Bei#3`} Bei diesen Manövern gibt es keine Station mehr, an der man warten und neu zünden könnte. {ch05_5.s4 @18.6s ~4.9s `ch05_5:Mit`} Mit Wilmore und Williams an Bord gäbe es in diesem Moment keinen zweiten Versuch.
[ch05_6] {ch05_6.s1 @0.0s ~6.2s `ch05_6`} Am Harmony-Modul hängt Calypso, startklar nach Ansicht von Boeing, für die NASA ein ungelöstes Rätsel.

## Ý đồ hình ch04+ch05
## ch04
- Ý đồ: bằng chứng cháy mất, nên mở bằng cảnh mô-đun dịch vụ bị bỏ lại khi tái nhập (F16). Sa bàn 3D thứ hai (ch04_2) đếm 28 + 12 + 20 động cơ. I14 cho thấy doghouse thật. Lần thử ở White Sands dùng F08 (đứng thay 2019); đồ thị lực đẩy D01 là bằng chứng chính.
- Nhịp: sa bàn 12-14 s liền, không quá 30 s. Phần White Sands dựng tăng dần, rồi dừng ở câu „nur die Ursache…“.

## ch05
- Ý đồ: chương giải mã. Hai sa bàn 3D: van Teflon phồng và bọt khí (ch05_1), cả doghouse dồn nhiệt (ch05_3). Ẩn dụ bình giữ nhiệt nằm trên hình thật F01. Lần đốt thử ở trạm và cuộc tranh luận NASA-Boeing dùng F17 và F14. Kết bằng ảnh tĩnh I07, Calypso nằm ở Harmony.
- Nhịp: hai sa bàn cách nhau ít nhất 1 đoạn hình thật để không thành khối minh họa trên 30 s. Câu hỏi „Halten die Triebwerke den Heimweg aus?“ để 1 s lặng.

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

## Tờ ứng viên ch04+ch05 (chỉ mục)
# Tờ ứng viên E012 ch04

8 trang cho 9 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 13,600 token ảnh. Khung: cache 20, file 50.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch04_1.s1 · `ch04_1` · lời 5.6 s (đúng)
> Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen.
- A `F16@240.0*` F16 240.0-246.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@246.0*` F16 246.0-252.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@252.0*` F16 252.0-258.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_01.jpg · ch04_1.s2 · `ch04_1:Bei#2` · lời 10.5 s (đúng)
> Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen.
- A `F16@240.0*` F16 240.0-246.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@246.0*` F16 246.0-252.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@252.0*` F16 252.0-258.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch04_1.s3 · `ch04_1:Was` · lời 6.0 s (đúng)
> Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen.
- A `F16@246.0*` F16 246.0-252.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@252.0*` F16 252.0-258.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@258.0*` F16 258.0-264.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch04_1.s4 · `ch04_1:Calypso` · lời 6.0 s (đúng)
> Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
- A `F16@252.0*` F16 252.0-258.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F16@258.0*` F16 258.0-264.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F16@264.0*` F16 264.0-270.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch04_3.s1 · `ch04_3` · lời 5.9 s (đúng)
> Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines.
- A `F09@20.0*` F09 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@25.0*` F09 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F09@30.0*` F09 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch04_3.s2 · `ch04_3:Die` · lời 5.0 s (đúng)
> Die meisten Düsen stecken gebündelt in Kästen, die außen am Modul hervorstehen.
- A `F09@25.0*` F09 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@35.0*` F09 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F09@40.0*` F09 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch04_3.s3 · `ch04_3:Die#3` · lời 3.1 s (đúng)
> Die Ingenieure nennen sie Doghouses, Hundehütten.
- A `F09@35.0*` F09 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@40.0*` F09 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I26` I26 ảnh · Starliner service module (KSC-20220312-PH-BOE01_0002)

## page_07.jpg · ch04_5.s1 · `ch04_5` · lời 6.7 s (đứng thay)
> In der Wüste passiert dasselbe wie im Orbit. Der Schub des Testtriebwerks bricht ein, so wie vor der Station.
- A `F08@90.0*` F08 90.0-95.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F08@95.0*` F08 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F08@100.0*` F08 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch04_5.s2 · `ch04_5:Der#4` · lời 5.6 s (đứng thay)
> Der Ausfall lässt sich am Boden wiederholen, nur die Ursache steckt noch irgendwo in der Hundehütte.
- A `F08@95.0*` F08 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F08@100.0*` F08 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F08@105.0*` F08 105.0-110.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch04_2: c: mô hình 3D mô-đun dịch vụ 28 RCS & 12 RCS khoang lái (PNG 3D) (mốc ch04_2.s1, ch04_2.s2)
- ch04_4: c: mô hình 3D bệ thử động cơ RCS White Sands 2024 (PNG 3D) (mốc ch04_4.s1, ch04_4.s2, ch04_4.s3)


# Tờ ứng viên E012 ch05

8 trang cho 11 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 11,660 token ảnh. Khung: cache 14, file 40.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch05_2.s1 · `ch05_2` · lời 4.7 s (đúng)
> Die Hundehütten sind isoliert, damit die Leitungen in der Kälte des Alls warm bleiben.
- A `F09@0.0*` F09 0.0-5.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@5.0*` F09 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F09@10.0*` F09 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch05_2.s2 · `ch05_2:Beim` · lời 6.7 s (đúng)
> Beim Dauerfeuer hält dieselbe Isolierung die Wärme fest, wie eine Thermoskanne, die nichts mehr herauslässt.
- A `F09@5.0*` F09 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@15.0*` F09 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F09@20.0*` F09 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch05_2.s3 · `ch05_2:Die#6` · lời 4.8 s (đúng)
> Die großen Triebwerke direkt daneben heizen den Kasten zusätzlich auf.
- A `F09@15.0*` F09 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F09@20.0*` F09 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I26` I26 ảnh · Starliner service module (KSC-20220312-PH-BOE01_0002)

## page_04.jpg · ch05_4.s1 · `ch05_4` · lời 5.3 s (đúng)
> Sieben Wochen nach dem Andocken zünden die Teams die Triebwerke direkt an der Station.
- A `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## page_04.jpg · ch05_4.s2 · `ch05_4:Bis` · lời 5.7 s (đúng)
> Bis auf eines laufen alle Steuertriebwerke, und ihr Schub liegt fast im Normalbereich.
- A `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## page_04.jpg · ch05_4.s3 · `ch05_4:Boeing` · lời 4.4 s (đúng)
> Boeing hält das für ausreichend, um die Crew mit Calypso heimzubringen.
- A `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## page_05.jpg · ch05_5.s1 · `ch05_5` · lời 5.7 s (đúng)
> Die Ingenieure der NASA widersprechen, weil sich das Verhalten der Teflondichtungen nicht vorhersagen lässt.
- A `F14@360.0*` F14 360.0-366.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@366.0*` F14 366.0-372.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@372.0*` F14 372.0-378.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch05_5.s2 · `ch05_5:Unklar` · lời 7.0 s (đúng)
> Unklar bleibt, wie die Ventile beim Bremsmanöver vor dem Wiedereintritt reagieren und beim Abtrennen des Servicemoduls.
- A `F14@360.0*` F14 360.0-366.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@366.0*` F14 366.0-372.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@372.0*` F14 372.0-378.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch05_5.s3 · `ch05_5:Bei#3` · lời 4.9 s (đúng)
> Bei diesen Manövern gibt es keine Station mehr, an der man warten und neu zünden könnte.
- A `F14@366.0*` F14 366.0-372.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@372.0*` F14 372.0-378.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@378.0*` F14 378.0-384.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch05_5.s4 · `ch05_5:Mit` · lời 4.9 s (đúng)
> Mit Wilmore und Williams an Bord gäbe es in diesem Moment keinen zweiten Versuch.
- A `F14@372.0*` F14 372.0-378.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F14@378.0*` F14 378.0-384.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F14@384.0*` F14 384.0-390.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch05_6.s1 · `ch05_6` · lời 6.2 s (đúng)
> Am Harmony-Modul hängt Calypso, startklar nach Ansicht von Boeing, für die NASA ein ungelöstes Rätsel.
- A `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch05_1: c: mặt cắt 3D van oxy hóa & gioăng Teflon phồng (PNG 3D) (mốc ch05_1.s1, ch05_1.s2, ch05_1.s3, ch05_1.s4)
- ch05_3: c: mô hình 3D doghouse 1 vòi vs cả cụm hộp giữ nhiệt (PNG 3D) (mốc ch05_3.s1, ch05_3.s2)


## Trang tờ ứng viên ch04+ch05 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch04/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_04.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch05/page_08.jpg` (~730 token)
