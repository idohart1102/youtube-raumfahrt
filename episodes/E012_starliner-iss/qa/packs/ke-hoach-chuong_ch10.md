# Gói phiên Opus: ke-hoach-chuong ch10 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **33,593 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| Kịch bản ch10 + mốc giọng | 960 |  |
| Ý đồ hình ch10 | 115 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Tờ ứng viên ch10 (chỉ mục) | 2,598 |  |
| Lỗi lint mang nghĩa ch10 | 0 | chưa có |
| Cảnh hiện có ch10 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch10 | 27,200 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Kịch bản ch10 + mốc giọng
### ch10 Nach heutigem Stand
[ch10_1] {ch10_1.s1 @0.0s ~8.7s `ch10_1`} Für Boeing schlägt sich der Flug im Vertrag nieder. Im Herbst nach der Wasserung kürzt die NASA die fest zugesagten Starliner-Flüge von sechs auf vier. {ch10_1.s2 @8.7s ~4.1s `ch10_1:Die#3`} Die beiden gestrichenen Flüge bleiben nur noch als Option im Vertrag. {ch10_1.s3 @12.8s ~4.7s `ch10_1:Der#3`} Der nächste Starliner soll nur noch Fracht bringen, ohne Menschen an Bord.
[ch10_2] {ch10_2.s1 @0.0s ~6.1s `ch10_2`} Boeing verbessert den Hitzeschutz in den Hundehütten und ändert Material und Aufbau der Ventildichtungen. {ch10_2.s2 @6.4s ~6.4s `ch10_2:Nach`} Nach heutigem Stand startet Starliner-1 frühestens Anfang 2027, ohne Besatzung. {ch10_2.s3 @12.8s ~4.1s `ch10_2:Erst`} Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten.
[ch10_3] {ch10_3.s1 @0.0s ~6.6s `ch10_3`} Menschen könnte die Kapsel frühestens 2028 wieder fliegen, so sieht es der Plan vor. {ch10_3.s2 @7.0s ~7.4s `ch10_3:Um`} Um 2030 soll die ISS außer Dienst gehen, und das Zeitfenster für Starliner an der Station wird schmal.
[ch10_4] {ch10_4.s1 @0.0s ~5.6s `ch10_4`} Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Orion-Kapsel der NASA. {ch10_4.s2 @5.6s ~6.8s `ch10_4:Airbus`} Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen. {ch10_4.s3 @12.4s ~4.5s `ch10_4:Beim`} Beim Flug Artemis I arbeitete das Modul nach Plan. {ch10_4.s4 @17.0s ~8.8s `ch10_4:Vergleichen`} Vergleichen lassen sich beide kaum, weil Bauweise und Hitzebelastung verschieden sind, und doch hat die NASA dieses Bauteil Europa anvertraut.
[ch10_5] {ch10_5.s1 @0.0s ~4.2s `ch10_5`} Für Butch Wilmore und Suni Williams war es der letzte Flug ihrer Laufbahn. {ch10_5.s2 @4.7s ~4.6s `ch10_5:Wilmore#2`} Wilmore verlässt die NASA fünf Monate nach der Rückkehr, nach 25 Jahren.
[ch10_6] {ch10_6.s1 @0.0s ~7.9s `ch10_6`} Williams geht zum Jahresende 2025 in den Ruhestand, nach 27 Jahren und insgesamt 608 Tagen im All. {ch10_6.s2 @8.3s ~5.5s `ch10_6:Sie`} Sie hat Calypso getauft, er hat sie geflogen, nach Hause gebracht hat sie keiner von beiden.
[ch10_7] {ch10_7.s1 @0.0s ~4.2s `ch10_7`} Die Protokolle jener Minuten vor der Station stehen heute im Bericht der NASA. {ch10_7.s2 @4.8s ~6.3s `ch10_7:Rund`} Rund zweihundert Meter vor dem Ziel hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte.
[ch10_8] {ch10_8.s1 @0.0s ~6.7s `ch10_8`} Schreib in die Kommentare, ob du diese Fragen gestellt hättest – und lass ein Like da. Wir waren nicht dabei. {ch10_8.s2 @6.7s ~4.5s `ch10_8:Aber`} Aber die Protokolle waren es — und genau die holen wir hier auf dem Kanal wieder ans Licht.

## Ý đồ hình ch10
## ch10
- Ý đồ: hậu quả với hợp đồng và Starliner-1 (đứng thay F05, F09, có khai báo). Orion ESM ở Bremen chỉ đặt cạnh để đối chiếu, không so sánh. Tổ bay giải nghệ. Khép vòng về cảnh tiếp cận (D01 rồi F28, F29) cho Nhịp 3, không lời chào.
- Nhịp: vừa phải, 4-6 s. 15 s cuối là một cảnh Starliner trước ISS, hình đứng lâu.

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

## Tờ ứng viên ch10 (chỉ mục)
# Tờ ứng viên E012 ch10

16 trang cho 17 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 27,200 token ảnh. Khung: cache 26, file 116.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch10_1.s1 · `ch10_1` · lời 8.7 s (đúng)
> Für Boeing schlägt sich der Flug im Vertrag nieder. Im Herbst nach der Wasserung kürzt die NASA die fest zugesagten Starliner-Flüge von sechs auf vier.
- A `F05@180.0*` F05 180.0-186.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@186.0*` F05 186.0-192.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@192.0*` F05 192.0-198.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_02.jpg · ch10_1.s2 · `ch10_1:Die#3` · lời 4.1 s (đúng)
> Die beiden gestrichenen Flüge bleiben nur noch als Option im Vertrag.
- A `F05@180.0*` F05 180.0-186.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@186.0*` F05 186.0-192.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@198.0*` F05 198.0-204.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_03.jpg · ch10_1.s3 · `ch10_1:Der#3` · lời 4.7 s (đúng)
> Der nächste Starliner soll nur noch Fracht bringen, ohne Menschen an Bord.
- A `F05@192.0*` F05 192.0-198.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F05@198.0*` F05 198.0-204.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F05@204.0*` F05 204.0-210.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_04.jpg · ch10_3.s1 · `ch10_3` · lời 6.6 s (đúng)
> Menschen könnte die Kapsel frühestens 2028 wieder fliegen, so sieht es der Plan vor.
- A `F01@720.0*` F01 720.0-726.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@726.0*` F01 726.0-732.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@732.0*` F01 732.0-738.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_05.jpg · ch10_3.s2 · `ch10_3:Um` · lời 7.4 s (đúng)
> Um 2030 soll die ISS außer Dienst gehen, und das Zeitfenster für Starliner an der Station wird schmal.
- A `F01@732.0*` F01 732.0-738.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F01@738.0*` F01 738.0-744.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F01@744.0*` F01 744.0-750.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch10_4.s1 · `ch10_4` · lời 5.6 s (đúng)
> Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Orion-Kapsel der NASA.
- A `F26@180.0*` F26 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F26@185.0*` F26 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F26@190.0*` F26 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_06.jpg · ch10_4.s2 · `ch10_4:Airbus` · lời 6.8 s (đúng)
> Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen.
- A `F26@180.0*` F26 180.0-185.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F26@185.0*` F26 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F26@190.0*` F26 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_07.jpg · ch10_4.s3 · `ch10_4:Beim` · lời 4.5 s (đúng)
> Beim Flug Artemis I arbeitete das Modul nach Plan.
- A `F26@185.0*` F26 185.0-190.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F26@190.0*` F26 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F26@195.0*` F26 195.0-200.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_08.jpg · ch10_4.s4 · `ch10_4:Vergleichen` · lời 8.8 s (đúng)
> Vergleichen lassen sich beide kaum, weil Bauweise und Hitzebelastung verschieden sind, und doch hat die NASA dieses Bauteil Europa anvertraut.
- A `F26@190.0*` F26 190.0-195.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F26@195.0*` F26 195.0-200.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F26@200.0*` F26 200.0-205.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_09.jpg · ch10_5.s1 · `ch10_5` · lời 4.2 s (đúng)
> Für Butch Wilmore und Suni Williams war es der letzte Flug ihrer Laufbahn.
- A `F24@300.0*` F24 300.0-306.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@306.0*` F24 306.0-312.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@312.0*` F24 312.0-318.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_10.jpg · ch10_5.s2 · `ch10_5:Wilmore#2` · lời 4.6 s (đúng)
> Wilmore verlässt die NASA fünf Monate nach der Rückkehr, nach 25 Jahren.
- A `F24@312.0*` F24 312.0-318.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F24@318.0*` F24 318.0-324.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F24@324.0*` F24 324.0-330.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_11.jpg · ch10_6.s1 · `ch10_6` · lời 7.9 s (đúng)
> Williams geht zum Jahresende 2025 in den Ruhestand, nach 27 Jahren und insgesamt 608 Tagen im All.
- A `F19@90.0*` F19 90.0-95.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F19@95.0*` F19 95.0-100.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F19@100.0*` F19 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_12.jpg · ch10_6.s2 · `ch10_6:Sie` · lời 5.5 s (đúng)
> Sie hat Calypso getauft, er hat sie geflogen, nach Hause gebracht hat sie keiner von beiden.
- A `F19@100.0*` F19 100.0-105.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F19@105.0*` F19 105.0-110.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F19@110.0*` F19 110.0-115.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_13.jpg · ch10_7.s1 · `ch10_7` · lời 4.2 s (đúng)
> Die Protokolle jener Minuten vor der Station stehen heute im Bericht der NASA.
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F28@75.0*` F28 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@80.0*` F28 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_14.jpg · ch10_7.s2 · `ch10_7:Rund` · lời 6.3 s (đúng)
> Rund zweihundert Meter vor dem Ziel hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte.
- A `F28@75.0*` F28 75.0-80.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F28@80.0*` F28 80.0-85.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F28@85.0*` F28 85.0-90.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_15.jpg · ch10_8.s1 · `ch10_8` · lời 6.7 s (đúng)
> Schreib in die Kommentare, ob du diese Fragen gestellt hättest – und lass ein Like da. Wir waren nicht dabei.
- A `F29@150.0*` F29 150.0-155.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@155.0*` F29 155.0-160.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@160.0*` F29 160.0-165.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_16.jpg · ch10_8.s2 · `ch10_8:Aber` · lời 4.5 s (đúng)
> Aber die Protokolle waren es — und genau die holen wir hier auf dem Kanal wieder ans Licht.
- A `F29@160.0*` F29 160.0-165.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F29@165.0*` F29 165.0-170.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F29@170.0*` F29 170.0-175.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch10_2: c: mô hình 3D doghouse cải tiến lớp cách nhiệt Starliner-1 (PNG 3D) (mốc ch10_2.s1, ch10_2.s2, ch10_2.s3)


## Trang tờ ứng viên ch10 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_06.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_08.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_12.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_13.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_14.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_15.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/ch10/page_16.jpg` (~1,700 token)
