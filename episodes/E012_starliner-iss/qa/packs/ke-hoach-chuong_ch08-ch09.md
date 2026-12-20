# Gói phiên Opus: ke-hoach-chuong ch08,ch09 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **44,252 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch08+ch09 + mốc giọng | 1,789 |  |
| Ý đồ hình ch08+ch09 | 225 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch08+ch09 (chỉ mục) | 3,888 |  |
| Lỗi lint mang nghĩa ch08+ch09 | 0 | chưa có |
| Cảnh hiện có ch08+ch09 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch08+ch09 | 35,630 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch08+ch09 + mốc giọng
### ch08 Neun Monate
[ch08_1] {ch08_1.s1 @0.0s ~6.6s `ch08_1`} Kurz vor dem Start von Crew-9 übernimmt Suni Williams das Kommando über die ISS, zum zweiten Mal in ihrer Laufbahn. {ch08_1.s2 @6.6s ~5.7s `ch08_1:Oleg`} Oleg Kononenko übergibt ihr die Station, und sie behält das Kommando bis in den März.
[ch08_2] {ch08_2.s1 @0.0s ~5.7s `ch08_2`} Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen. {ch08_2.s2 @5.9s ~7.5s `ch08_2:Zusammen`} Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.
[ch08_3] {ch08_3.s1 @0.0s ~5.5s `ch08_3`} Im Winter steigen Williams und Wilmore gemeinsam aus, für fast fünfeinhalb Stunden im offenen All. {ch08_3.s2 @6.0s ~6.0s `ch08_3:Danach`} Danach hat Williams insgesamt 62 Stunden bei Außeneinsätzen verbracht, mehr als jede andere Frau. {ch08_3.s3 @12.3s ~2.4s `ch08_3:Den`} Den bisherigen Rekord hielt Peggy Whitson.
[ch08_4] {ch08_4.s1 @0.0s ~7.8s `ch08_4`} Auch im europäischen Labor Columbus arbeiten die beiden, betreut rund um die Uhr vom DLR-Kontrollzentrum in Oberpfaffenhofen bei München. {ch08_4.s2 @7.8s ~4.8s `ch08_4:Europas`} Europas Astronauten erreichen die Station über Plätze der amerikanischen Seite. {ch08_4.s3 @12.6s ~4.9s `ch08_4:Solange`} Solange Boeing keine Menschen fliegt, laufen alle diese Plätze über Crew Dragon. {ch08_4.s4 @17.5s ~6.2s `ch08_4:Für`} Für Alexander Gerst, Matthias Maurer oder den Schweizer Marco Sieber zählt damit jeder Platz.
[ch08_5] {ch08_5.s1 @0.0s ~6.0s `ch08_5`} Knapp fünf Wochen vor der Landung spricht Wilmore mit dem US-Sender CNN über die Schlagzeilen von den Gestrandeten. {ch08_5.s2 @6.0s ~7.4s `ch08_5:Im`} Im Interview widerspricht er klar: Sie fühlten sich nicht im Stich gelassen, säßen nicht fest und seien nicht gestrandet. {ch08_5.s3 @13.3s ~5.4s `ch08_5:Man`} Man solle die Geschichte anders erzählen, mit den Worten vorbereitet und entschlossen. {ch08_5.s4 @18.7s ~5.0s `ch08_5:Die#3`} Die Schlagzeilen vom Sommer passen längst nicht mehr zu dem, was an Bord passiert.
[ch08_6] {ch08_6.s1 @0.0s ~9.8s `ch08_6`} Mitte März trifft mit Crew-10 die Ablösung ein. Zwei Tage später legt Freedom mit Hague, Gorbunow, Wilmore und Williams ab. {ch08_6.s2 @9.8s ~5.6s `ch08_6:Vor`} Vor der Küste von Tallahassee im Golf von Mexiko wassert die Kapsel am 18. {ch08_6.s3 @15.3s ~5.0s `ch08_6:März#2`} März 2025, und Delfine ziehen ihre Kreise um sie.
[O-TON o08]

### ch09 Die Verantwortung
[ch09_1] {ch09_1.s1 @0.8s ~6.1s `ch09_1`} 286 Tage liegen hinter Wilmore und Williams, dazu 4.576 Erdumrundungen.
[ch09_2] {ch09_2.s1 @0.0s ~10.0s `ch09_2`} Sie haben rund 195 Millionen Kilometer zurückgelegt, und doch ist das kein amerikanischer Rekord, denn Frank Rubio blieb länger oben.
[ch09_3] {ch09_3.s1 @0.0s ~5.4s `ch09_3`} Knapp zwei Wochen nach der Landung tritt Wilmore im Johnson Space Center in Houston vor die Presse. {ch09_3.s2 @5.4s ~3.9s `ch09_3:Als`} Als es um die Verantwortung geht, beginnt er nicht bei Boeing.
[O-TON o09]
[ch09_4] {ch09_4.s1 @0.4s ~7.0s `ch09_4`} Er hätte Fragen stellen können, sagt er, und die Antworten darauf hätten das Blatt wenden können. Dann zieht er den Kreis weiter.
[O-TON o10]
[PAUSE 1.2s]
[ch09_5] {ch09_5.s1 @0.0s ~7.2s `ch09_5`} Hättest du als Kommandant die unbequemen Fragen gestellt, die Wilmore im Nachhinein vermisst – oder den Fachleuten am Boden vertraut?
[ch09_6] {ch09_6.s1 @0.0s ~9.4s `ch09_6`} Mit dem Bericht vom 19. Februar 2026 stuft NASA-Chef Jared Isaacman den Flug als Type-A Mishap ein, die höchste Stufe der NASA-Unfallklassifizierung. {ch09_6.s2 @9.4s ~5.1s `ch09_6:Die#2`} Die Einstufung gilt einem Flug, von dem alle Beteiligten wohlbehalten zurückkamen. {ch09_6.s3 @14.5s ~8.2s `ch09_6:Als#2`} Als technische Ursachen nennt der Bericht verformte Teflondichtungen und Oxidator, der in heißen Leitungen verdampfte.
[ch09_7] {ch09_7.s1 @0.0s ~8.4s `ch09_7`} Darin steht auch, was vor der Station geschah, denn Starliner hatte vorübergehend die Steuerung in allen sechs Freiheitsgraden verloren. {ch09_7.s2 @8.8s ~4.1s `ch09_7:Damals`} Damals hieß es nur, einige Triebwerke seien abgeschaltet worden. {ch09_7.s3 @13.3s ~4.0s `ch09_7:Erst`} Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.
[ch09_8] {ch09_8.s1 @0.0s ~8.1s `ch09_8`} Dann richtet Isaacman den Blick auf die eigene Behörde. Der NASA sei es wichtig gewesen, zwei Anbieter für Flüge ins All zu haben. {ch09_8.s2 @8.4s ~8.7s `ch09_8:Die#2`} Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste, vor allem während und direkt nach der Mission.
[ch09_9] {ch09_9.s1 @0.0s ~7.1s `ch09_9`} Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abgenommen und zwei Astronauten damit ins All geschickt. {ch09_9.s2 @7.5s ~4.6s `ch09_9:Wilmore`} Wilmore zeigt auf sich selbst, Isaacman auf seine Behörde, und beide nennen Boeing. {ch09_9.s3 @12.0s ~3.7s `ch09_9:Wir`} „Wir korrigieren diese Fehler“, schreibt Isaacman zum Schluss.

## Ý đồ hình ch08+ch09
## ch08
- Ý đồ: 9 tháng không bị bỏ rơi: chỉ huy trạm, nghiên cứu, EVA kỷ lục (F19, I06), Columbus cho góc DACH. Đoạn CNN chỉ có hình tổ bay trên ISS. Kết bằng Crew-10 tới, rồi đáp biển có cá heo, dẫn vào o08.
- Nhịp: phần nghiên cứu dựng kiểu montage 3-4 s. Đoạn đáp biển để hình rộng, chậm.

## ch09
- Ý đồ: số liệu chuyến bay trên hình trục vớt. Họp báo của Wilmore (F24) cho o09, o10. Nhịp 2 đặt trên cận mặt Wilmore. Các trang D01 (Type-A, 6 bậc tự do) cắt xen về F28 để trả cài trước #1. Kết bằng tổ bay đi ra bệ rồi cất cánh, nhấn lời Isaacman.
- Nhịp: chương chậm nhất tập, 6-9 s mỗi cảnh. Sau [PAUSE 1.2s] không cắt cảnh.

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

## Tờ ứng viên ch08+ch09 (chỉ mục)
# Tờ ứng viên E012 ch08

9 trang cho 10 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 14,900 token ảnh. Khung: cache 7, file 65.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch08_1.s1 · `ch08_1` · lời 6.6 s (đúng)
> Kurz vor dem Start von Crew-9 übernimmt Suni Williams das Kommando über die ISS, zum zweiten Mal in ihrer Laufbahn.
- A `P02` P02 ảnh · Suni Williams aboard ISS (Nov 2024)
- B `P10` P10 ảnh · Oleg Kononenko (jsc2023e052791)

## page_01.jpg · ch08_1.s2 · `ch08_1:Oleg` · lời 5.7 s (đúng)
> Oleg Kononenko übergibt ihr die Station, und sie behält das Kommando bis in den März.
- A `P02` P02 ảnh · Suni Williams aboard ISS (Nov 2024)
- B `P10` P10 ảnh · Oleg Kononenko (jsc2023e052791)

## page_02.jpg · ch08_2.s1 · `ch08_2` · lời 5.7 s (đúng)
> Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen.
- A `F18@10.0*` F18 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F18@15.0*` F18 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F18@20.0*` F18 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch08_2.s2 · `ch08_2:Zusammen` · lời 7.5 s (đúng)
> Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.
- A `F17@180.0*` F17 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F17@185.0*` F17 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F18@30.0*` F18 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch08_3.s1 · `ch08_3` · lời 5.5 s (đúng)
> Im Winter steigen Williams und Wilmore gemeinsam aus, für fast fünfeinhalb Stunden im offenen All.
- A `F19@20.0*` F19 20.0-26.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F19@26.0*` F19 26.0-32.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F19@32.0*` F19 32.0-38.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch08_3.s2 · `ch08_3:Danach` · lời 6.0 s (đúng)
> Danach hat Williams insgesamt 62 Stunden bei Außeneinsätzen verbracht, mehr als jede andere Frau.
- A `F19@26.0*` F19 26.0-32.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F19@38.0*` F19 38.0-44.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F19@44.0*` F19 44.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch08_3.s3 · `ch08_3:Den` · lời 2.4 s (đúng)
> Den bisherigen Rekord hielt Peggy Whitson.
- A `F19@38.0*` F19 38.0-44.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F19@44.0*` F19 44.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I06` I06 ảnh · Suni Williams Expedition 72 Spacewalk (Jan 2025)

## page_07.jpg · ch08_6.s1 · `ch08_6` · lời 9.8 s (đúng)
> Mitte März trifft mit Crew-10 die Ablösung ein. Zwei Tage später legt Freedom mit Hague, Gorbunow, Wilmore und Williams ab.
- A `F22@300.0*` F22 300.0-305.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F22@305.0*` F22 305.0-310.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F22@310.0*` F22 310.0-315.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch08_6.s2 · `ch08_6:Vor` · lời 5.6 s (đúng)
> Vor der Küste von Tallahassee im Golf von Mexiko wassert die Kapsel am 18.
- A `F22@315.0*` F22 315.0-320.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F22@320.0*` F22 320.0-325.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F30@60.0*` F30 60.0-66.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch08_6.s3 · `ch08_6:März#2` · lời 5.0 s (đúng)
> März 2025, und Delfine ziehen ihre Kreise um sie.
- A `F30@66.0*` F30 66.0-72.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F30@72.0*` F30 72.0-78.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F30@78.0*` F30 78.0-84.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch08_4: c: mô hình 3D phòng thí nghiệm Columbus trên ISS (PNG 3D) (mốc ch08_4.s1, ch08_4.s2, ch08_4.s3, ch08_4.s4)
- ch08_5: c: thẻ trích dẫn 3D phòng điều khiển / phỏng vấn gỡ huyền thoại (PNG 3D) (mốc ch08_5.s1, ch08_5.s2, ch08_5.s3, ch08_5.s4)


# Tờ ứng viên E012 ch09

13 trang cho 17 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 20,730 token ảnh. Khung: cache 7, file 91.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch09_1.s1 · `ch09_1` · lời 6.1 s (đúng)
> 286 Tage liegen hinter Wilmore und Williams, dazu 4.576 Erdumrundungen.
- A `F23@240.0*` F23 240.0-245.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F23@245.0*` F23 245.0-250.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I19` I19 ảnh · SpaceX Crew-9 Splashdown (March 18 2025)

## page_02.jpg · ch09_2.s1 · `ch09_2` · lời 10.0 s (đúng)
> Sie haben rund 195 Millionen Kilometer zurückgelegt, und doch ist das kein amerikanischer Rekord, denn Frank Rubio blieb länger oben.
- A `F30@120.0*` F30 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F30@125.0*` F30 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F30@130.0*` F30 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch09_3.s1 · `ch09_3` · lời 5.4 s (đúng)
> Knapp zwei Wochen nach der Landung tritt Wilmore im Johnson Space Center in Houston vor die Presse.
- A `F24@10.0*` F24 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@15.0*` F24 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@20.0*` F24 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch09_3.s2 · `ch09_3:Als` · lời 3.9 s (đúng)
> Als es um die Verantwortung geht, beginnt er nicht bei Boeing.
- A `F24@20.0*` F24 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@25.0*` F24 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@30.0*` F24 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch09_4.s1 · `ch09_4` · lời 7.0 s (đúng)
> Er hätte Fragen stellen können, sagt er, und die Antworten darauf hätten das Blatt wenden können. Dann zieht er den Kreis weiter.
- A `F24@150.0*` F24 150.0-155.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@155.0*` F24 155.0-160.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@160.0*` F24 160.0-165.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch09_5.s1 · `ch09_5` · lời 7.2 s (đúng)
> Hättest du als Kommandant die unbequemen Fragen gestellt, die Wilmore im Nachhinein vermisst – oder den Fachleuten am Boden vertraut?
- A `F24@270.0*` F24 270.0-275.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@275.0*` F24 275.0-280.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@280.0*` F24 280.0-285.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch09_6.s1 · `ch09_6` · lời 9.9 s (đúng)
> Mit dem Bericht vom 19. Februar 2026 stuft NASA-Chef Jared Isaacman den Flug als Type-A Mishap ein, die höchste Stufe der NASA-Unfallklassifizierung.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_07.jpg · ch09_6.s2 · `ch09_6:Die#2` · lời 4.9 s (đúng)
> Die Einstufung gilt einem Flug, von dem alle Beteiligten wohlbehalten zurückkamen.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_07.jpg · ch09_6.s3 · `ch09_6:Als#2` · lời 8.4 s (đúng)
> Als technische Ursachen nennt der Bericht verformte Teflondichtungen und Oxidator, der in heißen Leitungen verdampfte.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_08.jpg · ch09_7.s1 · `ch09_7` · lời 8.4 s (đúng)
> Darin steht auch, was vor der Station geschah, denn Starliner hatte vorübergehend die Steuerung in allen sechs Freiheitsgraden verloren.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F28@0.0*` F28 0.0-5.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@5.0*` F28 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch09_7.s2 · `ch09_7:Damals` · lời 4.1 s (đúng)
> Damals hieß es nur, einige Triebwerke seien abgeschaltet worden.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F28@0.0*` F28 0.0-5.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@5.0*` F28 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch09_7.s3 · `ch09_7:Erst` · lời 4.0 s (đúng)
> Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.
- A `F28@0.0*` F28 0.0-5.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@5.0*` F28 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@10.0*` F28 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_10.jpg · ch09_8.s1 · `ch09_8` · lời 8.1 s (đúng)
> Dann richtet Isaacman den Blick auf die eigene Behörde. Der NASA sei es wichtig gewesen, zwei Anbieter für Flüge ins All zu haben.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `P06` P06 ảnh · NASA Administrator Jared Isaacman (2026)

## page_10.jpg · ch09_8.s2 · `ch09_8:Die#2` · lời 8.8 s (đúng)
> Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste, vor allem während und direkt nach der Mission.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `P06` P06 ảnh · NASA Administrator Jared Isaacman (2026)

## page_11.jpg · ch09_9.s1 · `ch09_9` · lời 8.1 s (đúng)
> Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abgenommen und zwei Astronauten damit ins All geschickt.
- A `F06@65.0*` F06 65.0-70.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@70.0*` F06 70.0-75.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F06@75.0*` F06 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_12.jpg · ch09_9.s2 · `ch09_9:Wilmore` · lời 5.2 s (đúng)
> Wilmore zeigt auf sich selbst, Isaacman auf seine Behörde, und beide nennen Boeing.
- A `F03@1200.0*` F03 1200.0-1205.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@1205.0*` F03 1205.0-1210.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F06@80.0*` F06 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_13.jpg · ch09_9.s3 · `ch09_9:Wir` · lời 3.4 s (đúng)
> „Wir korrigieren diese Fehler“, schreibt Isaacman zum Schluss.
- A `F03@1210.0*` F03 1210.0-1215.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@1215.0*` F03 1215.0-1220.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F03@1220.0*` F03 1220.0-1225.0 s · (chưa có danh mục cảnh) · chưa có danh mục


## Trang tờ ứng viên ch08+ch09 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch08/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_07.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_10.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_12.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch09/page_13.jpg` (~1,700 token)
