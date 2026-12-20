# Gói phiên Opus: ke-hoach-chuong ch02,ch03 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **47,448 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch02+ch03 + mốc giọng | 1,640 |  |
| Ý đồ hình ch02+ch03 | 259 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch02+ch03 (chỉ mục) | 3,969 |  |
| Lỗi lint mang nghĩa ch02+ch03 | 0 | chưa có |
| Cảnh hiện có ch02+ch03 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch02+ch03 | 38,860 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch02+ch03 + mốc giọng
### ch02 Der Festpreis
[ch02_1] {ch02_1.s1 @0.0s ~6.4s `ch02_1`} Die NASA sucht damals Raumschiffe, die Astronauten zur ISS bringen, und vergibt dafür gleich zwei Aufträge. {ch02_1.s2 @6.7s ~5.3s `ch02_1:Boeing`} Boeing erhält 4,2 Milliarden Dollar, der jüngere Konkurrent SpaceX 2,6 Milliarden. {ch02_1.s3 @12.0s ~10.5s `ch02_1:Beide`} Beide Verträge haben einen festen Preis. Wird es teurer, zahlt die Firma die Differenz selbst, wie ein Handwerker, der einen Pauschalpreis zugesagt hat.
[ch02_2] {ch02_2.s1 @0.0s ~7.0s `ch02_2`} Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr um elf Stunden falsch. {ch02_2.s2 @7.2s ~4.2s `ch02_2:Die#2`} Die Kapsel verbrennt Treibstoff zur falschen Zeit und verfehlt die Station. {ch02_2.s3 @11.8s ~4.9s `ch02_2:Ein`} Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf.
[ch02_3] {ch02_3.s1 @0.0s ~7.0s `ch02_3`} Suni Williams tauft diese Kapsel noch im selben Monat. Sie nennt sie Calypso, nach dem Forschungsschiff von Jacques-Yves Cousteau. {ch02_3.s2 @7.0s ~3.6s `ch02_3:Dieselbe`} Dieselbe Kapsel soll Jahre später mit Menschen fliegen.
[ch02_4] {ch02_4.s1 @0.0s ~5.8s `ch02_4`} Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Antrieb fest. {ch02_4.s2 @6.1s ~5.6s `ch02_4:Feuchtigkeit`} Feuchtigkeit hat mit dem Oxidator Salpetersäure gebildet, und die Säure hat die Ventile angegriffen. {ch02_4.s3 @11.9s ~5.9s `ch02_4:Die#3`} Die Station erreicht die Kapsel erst im Jahr darauf, mit Störungen an Triebwerken und an der Kühlung.
[ch02_5] {ch02_5.s1 @0.0s ~5.6s `ch02_5`} Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen weniger Last aushalten als berechnet. {ch02_5.s2 @6.1s ~4.4s `ch02_5:Zudem`} Zudem kann ein Klebeband um die Kabelbündel unter bestimmten Bedingungen brennen. {ch02_5.s3 @11.0s ~3.2s `ch02_5:Der#2`} Der erste Crewflug wird auf unbestimmte Zeit verschoben.
[ch02_6] {ch02_6.s1 @0.0s ~4.8s `ch02_6`} Bei SpaceX fliegen da schon seit 2020 Astronauten im regulären Dienst. {ch02_6.s2 @5.1s ~7.0s `ch02_6:Boeing`} Boeing dagegen bucht bis Anfang 2025 mehr als zwei Milliarden Dollar Verlust auf Starliner. {ch02_6.s3 @12.5s ~3.6s `ch02_6:Jede`} Jede weitere Verzögerung geht auf Boeings eigene Rechnung.
[ch02_7] {ch02_7.s1 @0.0s ~5.7s `ch02_7`} Kein einziger Mensch ist bis zum Sommer 2024 mit einem Starliner ins All geflogen.

### ch03 Ein akzeptiertes Leck
[ch03_1] {ch03_1.s1 @0.0s ~4.3s `ch03_1`} Butch Wilmore ist 61 Jahre alt, Suni Williams 58. {ch03_1.s2 @5.0s ~5.9s `ch03_1:Beide`} Beide sind ehemalige Testpiloten der US Navy, und für beide ist es der dritte Flug ins All. {ch03_1.s3 @11.3s ~3.5s `ch03_1:Wilmore#2`} Wilmore führt als Kommandant, Williams fliegt als Pilotin.
[ch03_2] {ch03_2.s1 @0.0s ~8.1s `ch03_2`} Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Menschen an Bord seit Gordon Cooper, 61 Jahre zuvor. {ch03_2.s2 @8.5s ~4.0s `ch03_2:Zwei`} Zwei Anläufe brechen trotzdem ab, bevor sie überhaupt abhebt.
[ch03_3] {ch03_3.s1 @0.0s ~8.2s `ch03_3`} Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.
[ch03_4] {ch03_4.s1 @0.0s ~6.2s `ch03_4`} Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk. {ch03_4.s2 @6.2s ~9.1s `ch03_4:Helium#2`} Helium drückt dort den Treibstoff zu den Düsen. NASA und Boeing entscheiden, das Modul nicht zu zerlegen und mit dem Leck zu fliegen. {ch03_4.s3 @15.3s ~5.7s `ch03_4:Nach#2`} Nach ihrer Rechnung bliebe Starliner sogar dann sicher, wenn das Leck hundertmal schlimmer würde. {ch03_4.s4 @21.0s ~3.7s `ch03_4:Die#2`} Die Dichtung bleibt, wo sie ist, und mit ihr das Leck.
[ch03_5] {ch03_5.s1 @0.0s ~5.4s `ch03_5`} Einen Tag vor dem Anflug hebt die Atlas V in Cape Canaveral ab, beim dritten Versuch.
[O-TON o02]
[ch03_6] {ch03_6.s1 @0.0s ~5.2s `ch03_6`} In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf, jetzt sind es drei. {ch03_6.s2 @5.2s ~5.0s `ch03_6:Während`} Während der Schlafphase bleiben die Heliumventile geschlossen, damit der Druck hält.
[ch03_7] {ch03_7.s1 @0.0s ~4.7s `ch03_7`} Nach dem Andocken finden die Teams ein viertes Leck, eine Woche darauf ein fünftes. {ch03_7.s2 @4.9s ~8.2s `ch03_7:An#2`} An der Station hängt nun ein Raumschiff, das an mehreren Stellen Druckgas verliert und dessen Triebwerke im Anflug ausgefallen sind. {ch03_7.s3 @13.8s ~6.9s `ch03_7:Calypso`} Calypso hat angedockt, und an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann.

## Ý đồ hình ch02+ch03
## ch02
- Ý đồ: kể lùi về lịch sử theo đúng niên đại. Năm 2019 dùng F10, F11. Đoạn 2021-2022 dùng F12, F13, đứng thay có khai báo. Đoạn 2023 dùng F07. Năm 2014 và các chuyến SpaceX từ 2020 là đứng thay, lời không khẳng định hình là chính sự kiện. Không để thiết bị đời sau lọt vào cảnh đời trước.
- Nhịp: dựng nhanh hơn, 3-4 s mỗi cảnh, theo kiểu danh sách lỗi chồng lỗi. Sau [RẼ] chậm lại. Kết bằng F05 drone, để giữ 1-2 s im.

## ch03
- Ý đồ: con người trước (thẻ nhân vật Wilmore và Williams), rồi tên lửa và các lần hủy trên bệ, rồi rò heli. Hình phóng I04/F03 đặt sát o02. Đoạn kết cắt về Starliner ở Harmony, nhấn „vier Kästen“.
- Nhịp: các lần hủy cắt gọn 3 s. Đoạn ra quyết định bay khi còn rò để hình đứng lâu, 6-8 s.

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

## Tờ ứng viên ch02+ch03 (chỉ mục)
# Tờ ứng viên E012 ch02

9 trang cho 12 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 13,360 token ảnh. Khung: cache 1, file 64.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch02_2.s1 · `ch02_2` · lời 7.0 s (đúng)
> Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr um elf Stunden falsch.
- A `F10@180.0*` F10 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F10@185.0*` F10 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F10@190.0*` F10 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch02_2.s2 · `ch02_2:Die#2` · lời 4.2 s (đúng)
> Die Kapsel verbrennt Treibstoff zur falschen Zeit und verfehlt die Station.
- A `F10@195.0*` F10 195.0-200.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F10@200.0*` F10 200.0-205.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F10@760.0*` F10 760.0-765.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch02_2.s3 · `ch02_2:Ein` · lời 4.9 s (đúng)
> Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf.
- A `F10@765.0*` F10 765.0-770.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F10@770.0*` F10 770.0-775.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F10@775.0*` F10 775.0-780.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch02_3.s1 · `ch02_3` · lời 7.0 s (đúng)
> Suni Williams tauft diese Kapsel noch im selben Monat. Sie nennt sie Calypso, nach dem Forschungsschiff von Jacques-Yves Cousteau.
- A `I20` I20 ảnh · Suni Williams Starliner (NHQ201912220012)

## page_04.jpg · ch02_3.s2 · `ch02_3:Dieselbe` · lời 3.6 s (đúng)
> Dieselbe Kapsel soll Jahre später mit Menschen fliegen.
- A `I20` I20 ảnh · Suni Williams Starliner (NHQ201912220012)

## page_05.jpg · ch02_4.s1 · `ch02_4` · lời 5.8 s (đứng thay)
> Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Antrieb fest.
- A `F12@90.0*` F12 90.0-95.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F12@95.0*` F12 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F12@100.0*` F12 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch02_4.s2 · `ch02_4:Feuchtigkeit` · lời 5.6 s (đứng thay)
> Feuchtigkeit hat mit dem Oxidator Salpetersäure gebildet, und die Säure hat die Ventile angegriffen.
- A `F12@100.0*` F12 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F12@105.0*` F12 105.0-110.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F13@240.0*` F13 240.0-245.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch02_4.s3 · `ch02_4:Die#3` · lời 5.9 s (đứng thay)
> Die Station erreicht die Kapsel erst im Jahr darauf, mit Störungen an Triebwerken und an der Kühlung.
- A `F13@245.0*` F13 245.0-250.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F13@250.0*` F13 250.0-255.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F13@255.0*` F13 255.0-260.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch02_5.s1 · `ch02_5` · lời 5.6 s (đúng)
> Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen weniger Last aushalten als berechnet.
- A `I21` I21 ảnh · Starliner parachute drop test (KSC-20200919-PH-BOE01_0005)

## page_08.jpg · ch02_5.s2 · `ch02_5:Zudem` · lời 4.4 s (đúng)
> Zudem kann ein Klebeband um die Kabelbündel unter bestimmten Bedingungen brennen.
- A `I21` I21 ảnh · Starliner parachute drop test (KSC-20200919-PH-BOE01_0005)

## page_08.jpg · ch02_5.s3 · `ch02_5:Der#2` · lời 3.2 s (đúng)
> Der erste Crewflug wird auf unbestimmte Zeit verschoben.
- A `I21` I21 ảnh · Starliner parachute drop test (KSC-20200919-PH-BOE01_0005)

## page_09.jpg · ch02_7.s1 · `ch02_7` · lời 5.7 s (đúng)
> Kein einziger Mensch ist bis zum Sommer 2024 mit einem Starliner ins All geflogen.
- A `F05@30.0*` F05 30.0-36.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@36.0*` F05 36.0-42.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@42.0*` F05 42.0-48.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch02_1: c: sơ đồ 2 hợp đồng Commercial Crew NASA (Starliner vs Dragon, PNG 3D) (mốc ch02_1.s1, ch02_1.s2, ch02_1.s3)
- ch02_6: c: mô hình 3D Crew Dragon so sánh tiến độ bay với Starliner (PNG 3D) (mốc ch02_6.s1, ch02_6.s2, ch02_6.s3)


# Tờ ứng viên E012 ch03

15 trang cho 16 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 25,500 token ảnh. Khung: cache 10, file 123.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch03_1.s1 · `ch03_1` · lời 4.3 s (đúng)
> Butch Wilmore ist 61 Jahre alt, Suni Williams 58.
- A `F06@30.0*` F06 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@35.0*` F06 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F06@40.0*` F06 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch03_1.s2 · `ch03_1:Beide` · lời 5.9 s (đúng)
> Beide sind ehemalige Testpiloten der US Navy, und für beide ist es der dritte Flug ins All.
- A `F06@45.0*` F06 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@50.0*` F06 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F07@120.0*` F07 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch03_1.s3 · `ch03_1:Wilmore#2` · lời 3.5 s (đúng)
> Wilmore führt als Kommandant, Williams fliegt als Pilotin.
- A `F07@125.0*` F07 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F07@130.0*` F07 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F07@135.0*` F07 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch03_2.s1 · `ch03_2` · lời 8.1 s (đúng)
> Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Menschen an Bord seit Gordon Cooper, 61 Jahre zuvor.
- A `F02@0.0*` F02 0.0-5.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F02@5.0*` F02 5.0-10.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F02@10.0*` F02 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch03_2.s2 · `ch03_2:Zwei` · lời 4.0 s (đúng)
> Zwei Anläufe brechen trotzdem ab, bevor sie überhaupt abhebt.
- A `F03@180.0*` F03 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@185.0*` F03 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F03@190.0*` F03 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch03_3.s1 · `ch03_3` · lời 8.2 s (đứng thay)
> Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.
- A `F05@120.0*` F05 120.0-126.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@126.0*` F05 126.0-132.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@132.0*` F05 132.0-138.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch03_4.s1 · `ch03_4` · lời 6.2 s (đúng)
> Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk.
- A `F05@10.0*` F05 10.0-15.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@15.0*` F05 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@20.0*` F05 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch03_4.s2 · `ch03_4:Helium#2` · lời 9.1 s (đúng)
> Helium drückt dort den Treibstoff zu den Düsen. NASA und Boeing entscheiden, das Modul nicht zu zerlegen und mit dem Leck zu fliegen.
- A `F03@30.0*` F03 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@15.0*` F05 15.0-20.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@25.0*` F05 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch03_4.s3 · `ch03_4:Nach#2` · lời 5.7 s (đúng)
> Nach ihrer Rechnung bliebe Starliner sogar dann sicher, wenn das Leck hundertmal schlimmer würde.
- A `F03@35.0*` F03 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@40.0*` F03 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@25.0*` F05 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_10.jpg · ch03_4.s4 · `ch03_4:Die#2` · lời 3.7 s (đúng)
> Die Dichtung bleibt, wo sie ist, und mit ihr das Leck.
- A `F03@40.0*` F03 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@45.0*` F03 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F03@50.0*` F03 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_11.jpg · ch03_5.s1 · `ch03_5` · lời 5.4 s (đúng)
> Einen Tag vor dem Anflug hebt die Atlas V in Cape Canaveral ab, beim dritten Versuch.
- A `F03@600.0*` F03 600.0-606.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F03@606.0*` F03 606.0-612.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I04` I04 ảnh · NASA Boeing CFT Liftoff Atlas V (June 5 2024)

## page_12.jpg · ch03_6.s1 · `ch03_6` · lời 5.2 s (đúng)
> In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf, jetzt sind es drei.
- A `F01@20.0*` F01 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@25.0*` F01 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@30.0*` F01 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_13.jpg · ch03_6.s2 · `ch03_6:Während` · lời 5.0 s (đúng)
> Während der Schlafphase bleiben die Heliumventile geschlossen, damit der Druck hält.
- A `F01@40.0*` F01 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@120.0*` F29 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@125.0*` F29 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_14.jpg · ch03_7.s1 · `ch03_7` · lời 4.7 s (đúng)
> Nach dem Andocken finden die Teams ein viertes Leck, eine Woche darauf ein fünftes.
- A `F01@500.0*` F01 500.0-505.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@505.0*` F01 505.0-510.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@510.0*` F01 510.0-515.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_14.jpg · ch03_7.s2 · `ch03_7:An#2` · lời 8.2 s (đúng)
> An der Station hängt nun ein Raumschiff, das an mehreren Stellen Druckgas verliert und dessen Triebwerke im Anflug ausgefallen sind.
- A `F01@500.0*` F01 500.0-505.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@505.0*` F01 505.0-510.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@510.0*` F01 510.0-515.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_15.jpg · ch03_7.s3 · `ch03_7:Calypso` · lời 6.9 s (đúng)
> Calypso hat angedockt, und an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann.
- A `F01@505.0*` F01 505.0-510.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@510.0*` F01 510.0-515.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@515.0*` F01 515.0-520.0 s · (chưa có danh mục cảnh) · chưa có danh mục


## Trang tờ ứng viên ch02+ch03 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_04.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_08.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch02/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_12.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_13.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_14.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch03/page_15.jpg` (~1,700 token)
