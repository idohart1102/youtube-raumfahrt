# Gói phiên Opus: ke-hoach-chuong ch00,ch01 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **39,471 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch00+ch01 + mốc giọng | 1,154 |  |
| Ý đồ hình ch00+ch01 | 251 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch00+ch01 (chỉ mục) | 3,046 |  |
| Lỗi lint mang nghĩa ch00+ch01 | 0 | chưa có |
| Cảnh hiện có ch00+ch01 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch00+ch01 | 32,300 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch00+ch01 + mốc giọng
### ch00 
[ch00_1] {ch00_1.s1 @0.0s ~6.5s `ch00_1`} Rund zweihundert Meter vor der Internationalen Raumstation hängt ein Raumschiff im All und kommt nicht mehr weiter. {ch00_1.s2 @6.9s ~9.3s `ch00_1:Es`} Es ist Boeings Starliner, der an diesem 6. Juni 2024 im Auftrag der NASA zum ersten Mal Menschen zur ISS bringt. {ch00_1.s3 @16.6s ~5.8s `ch00_1:Kommandant`} Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt.
[ch00_2] {ch00_2.s1 @0.0s ~5.2s `ch00_2`} Am Servicemodul schaltet die Bordsoftware ein Steuertriebwerk nach dem anderen ab, weil der Schub einbricht. {ch00_2.s2 @5.2s ~6.0s `ch00_2:Fünf`} Fünf von achtundzwanzig sind inzwischen weg, und mit jedem Ausfall schrumpft der Spielraum für den Piloten. {ch00_2.s3 @11.2s ~6.3s `ch00_2:Gehorcht`} Gehorcht die Kapsel nicht mehr, verlangen die Flugregeln den Rückzug von der Station, ohne anzudocken.
[ch00_3] {ch00_3.s1 @0.0s ~9.1s `ch00_3`} Geplant waren rund acht Tage an der Station. Tatsächlich kehren Wilmore und seine Pilotin erst nach 286 Tagen zurück – und nicht mit Boeing.
[ch00_4] {ch00_4.s1 @0.0s ~6.9s `ch00_4`} Wie es so weit kommen konnte, steht heute in den Akten – abonnier diesen Kanal, dann gehen wir sie zusammen durch.

### ch01 Der Haltepunkt
[ch01_1] {ch01_1.s1 @0.0s ~5.1s `ch01_1`} In Houston suchen die Flugleiter nach einem Ausweg, während Wilmore die Kapsel ruhig hält. {ch01_1.s2 @5.4s ~5.8s `ch01_1:Sie`} Sie schicken kurze Testimpulse an die abgeschalteten Triebwerke, um sie wieder zum Zünden zu bringen. {ch01_1.s3 @11.7s ~4.7s `ch01_1:Vier`} Vier der fünf springen wieder an, das letzte bleibt bis zum Ende des Fluges aus.
[ch01_2] {ch01_2.s1 @0.0s ~4.9s `ch01_2`} Mit mehr als einer Stunde Verspätung dockt Starliner schließlich an der Station an. {ch01_2.s2 @5.2s ~3.4s `ch01_2:Über`} Über Funk klingt Wilmore danach fast beiläufig.
[O-TON o01]
[ch01_3] {ch01_3.s1 @0.0s ~6.5s `ch01_3`} An Bord ist auch Pilotin Suni Williams. Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen. {ch01_3.s2 @7.1s ~4.7s `ch01_3:Daraus`} Daraus werden mehr als neun Monate, und heim fliegen sie in einer Kapsel von SpaceX.
[ch01_4] {ch01_4.s1 @0.0s ~6.7s `ch01_4`} Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest. {ch01_4.s2 @7.4s ~7.2s `ch01_4:Wilmore`} Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte. {ch01_4.s3 @15.1s ~4.1s `ch01_4:Damit`} Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.
[ch01_5] {ch01_5.s1 @0.0s ~5.4s `ch01_5`} Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All zurückgelassen. {ch01_5.s2 @5.6s ~6.0s `ch01_5:Aus`} Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch, über das man rund um den Globus rätselt.
[ch01_6] {ch01_6.s1 @0.0s ~5.1s `ch01_6`} Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Ziel die Triebwerke? {ch01_6.s2 @5.5s ~9.7s `ch01_6:Weshalb`} Weshalb holt die NASA ihre Crew danach nicht mit Boeing zurück? Die Spur führt zu vier Kästen am Servicemodul und zu einem Vertrag, der zehn Jahre älter ist.

## Ý đồ hình ch00+ch01
## ch00
- Ý đồ: thả người xem vào giữa cảnh tiếp cận, cách ISS khoảng 200 m. Hình mở hạng 1 là F28 (hook h1), cảnh sạch, chuyển cảnh đầu ở 5,0-6,5 s, thẻ hook Cấp 1 không quá 7,0 s.
- Nhịp: ch00_1 và ch00_2 cắt 3-5 s xen F28, F29, I01. ch00_3 là cú lật lời hứa: chân dung tổ bay rồi cắt sang Dragon trên biển, đừng giải thích. ch00_4 đẩy chậm trang bìa D01 cho Nhịp 1 CTA.

## ch01
- Ý đồ: sa bàn 3D đầu tiên (ch01_1, 10-12 s, trước 2:00) cho thấy điểm dừng và 5 RCS tắt dần. Sau đó quay lại hình thật của lúc ghép nối và o01. Báo cáo D01 xuất hiện lần đầu (cài trước #1). Đoạn kết đặt I15 cận 4 hộp làm vật treo câu hỏi.
- Nhịp: vừa phải, 4-6 s mỗi cảnh. Ba câu hỏi của Haltepunkt để hình chậm, ít cắt.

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

## Tờ ứng viên ch00+ch01 (chỉ mục)
# Tờ ứng viên E012 ch00

8 trang cho 8 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 13,600 token ảnh. Khung: cache 7, file 57.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch00_1.s1 · `ch00_1` · lời 6.5 s (đúng)
> Rund zweihundert Meter vor der Internationalen Raumstation hängt ein Raumschiff im All und kommt nicht mehr weiter.
- A `F28@20.0*` F28 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@25.0*` F28 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I01` I01 ảnh · Boeing Starliner Approaches ISS (June 6 2024)

## page_02.jpg · ch00_1.s2 · `ch00_1:Es` · lời 9.3 s (đúng)
> Es ist Boeings Starliner, der an diesem 6. Juni 2024 im Auftrag der NASA zum ersten Mal Menschen zur ISS bringt.
- A `F28@30.0*` F28 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@35.0*` F28 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@40.0*` F28 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch00_1.s3 · `ch00_1:Kommandant` · lời 5.8 s (đúng)
> Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt.
- A `F01@70.0*` F01 70.0-75.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@75.0*` F01 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@80.0*` F01 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch00_2.s1 · `ch00_2` · lời 5.2 s (đúng)
> Am Servicemodul schaltet die Bordsoftware ein Steuertriebwerk nach dem anderen ab, weil der Schub einbricht.
- A `F29@30.0*` F29 30.0-35.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@35.0*` F29 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@40.0*` F29 40.0-45.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch00_2.s2 · `ch00_2:Fünf` · lời 6.0 s (đúng)
> Fünf von achtundzwanzig sind inzwischen weg, und mit jedem Ausfall schrumpft der Spielraum für den Piloten.
- A `F29@35.0*` F29 35.0-40.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@45.0*` F29 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@50.0*` F29 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch00_2.s3 · `ch00_2:Gehorcht` · lời 6.3 s (đúng)
> Gehorcht die Kapsel nicht mehr, verlangen die Flugregeln den Rückzug von der Station, ohne anzudocken.
- A `F29@45.0*` F29 45.0-50.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@50.0*` F29 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I01` I01 ảnh · Boeing Starliner Approaches ISS (June 6 2024)

## page_07.jpg · ch00_3.s1 · `ch00_3` · lời 9.1 s (đúng)
> Geplant waren rund acht Tage an der Station. Tatsächlich kehren Wilmore und seine Pilotin erst nach 286 Tagen zurück – und nicht mit Boeing.
- A `F30@20.0*` F30 20.0-25.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F30@25.0*` F30 25.0-30.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `I08` I08 ảnh · CFT Crew Portrait Suni Williams and Butch Wilmore

## page_08.jpg · ch00_4.s1 · `ch00_4` · lời 6.9 s (đúng)
> Wie es so weit kommen konnte, steht heute in den Akten – abonnier diesen Kanal, dann gehen wir sie zusammen durch.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F01@120.0*` F01 120.0-125.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@125.0*` F01 125.0-130.0 s · (chưa có danh mục cảnh) · chưa có danh mục


# Tờ ứng viên E012 ch01

11 trang cho 11 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 18,700 token ảnh. Khung: cache 12, file 83.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch01_2.s1 · `ch01_2` · lời 4.9 s (đúng)
> Mit mehr als einer Stunde Verspätung dockt Starliner schließlich an der Station an.
- A `F28@50.0*` F28 50.0-55.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@55.0*` F28 55.0-60.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@60.0*` F28 60.0-65.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch01_2.s2 · `ch01_2:Über` · lời 3.4 s (đúng)
> Über Funk klingt Wilmore danach fast beiläufig.
- A `F01@180.0*` F01 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@185.0*` F01 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@70.0*` F28 70.0-75.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch01_3.s1 · `ch01_3` · lời 6.5 s (đúng)
> An Bord ist auch Pilotin Suni Williams. Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen.
- A `F01@310.0*` F01 310.0-315.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@315.0*` F01 315.0-320.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@320.0*` F01 320.0-325.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch01_3.s2 · `ch01_3:Daraus` · lời 4.7 s (đúng)
> Daraus werden mehr als neun Monate, und heim fliegen sie in einer Kapsel von SpaceX.
- A `F01@320.0*` F01 320.0-325.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@325.0*` F01 325.0-330.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@330.0*` F01 330.0-335.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch01_4.s1 · `ch01_4` · lời 6.7 s (đúng)
> Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F29@70.0*` F29 70.0-75.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@75.0*` F29 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch01_4.s2 · `ch01_4:Wilmore` · lời 7.2 s (đúng)
> Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F29@70.0*` F29 70.0-75.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@80.0*` F29 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch01_4.s3 · `ch01_4:Damit` · lời 4.1 s (đúng)
> Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.
- A `F29@75.0*` F29 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@80.0*` F29 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@85.0*` F29 85.0-90.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch01_5.s1 · `ch01_5` · lời 5.4 s (đúng)
> Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All zurückgelassen.
- A `F27@130.0*` F27 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F27@135.0*` F27 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F27@140.0*` F27 140.0-145.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch01_5.s2 · `ch01_5:Aus` · lời 6.0 s (đúng)
> Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch, über das man rund um den Globus rätselt.
- A `F27@140.0*` F27 140.0-145.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F27@145.0*` F27 145.0-150.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F27@150.0*` F27 150.0-155.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_10.jpg · ch01_6.s1 · `ch01_6` · lời 5.1 s (đúng)
> Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Ziel die Triebwerke?
- A `F28@90.0*` F28 90.0-95.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@95.0*` F28 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@100.0*` F28 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_11.jpg · ch01_6.s2 · `ch01_6:Weshalb` · lời 9.7 s (đúng)
> Weshalb holt die NASA ihre Crew danach nicht mit Boeing zurück? Die Spur führt zu vier Kästen am Servicemodul und zu einem Vertrag, der zehn Jahre älter ist.
- A `F28@95.0*` F28 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@100.0*` F28 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@105.0*` F28 105.0-110.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch01_1: c: sa bàn 3D Starliner điểm chờ 200 m trước ISS (PNG nền trong) (mốc ch01_1.s1, ch01_1.s2, ch01_1.s3)


## Trang tờ ứng viên ch00+ch01 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch00/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch01/page_11.jpg` (~1,700 token)
