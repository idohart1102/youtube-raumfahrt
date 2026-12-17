# Gói phiên Opus: viet-kich-ban · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **45,237 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 176 |  |
| Lời hứa | 6,244 |  |
| Brief | 10,875 |  |
| facts.md | 12,530 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,291 |  |
| Sổ tay A (kịch bản) | 10,638 |  |
| Tư liệu tóm tắt | 0 | chưa có |
| Tiếng gốc | 2,483 |  |

## Đề đã duyệt
- topic: Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden
- angle: Gỡ huyền thoại bị bỏ rơi trên vũ trụ; bài toán kỹ thuật động cơ đẩy RCS quá nhiệt & rò heli, căng thẳng quản trị rủi ro NASA-Boeing, đưa Starliner hạ cánh không người lái 09/2024, chuyển Butch Wilmore & Suni Williams sang Crew-9 (SpaceX) trở về 03/2025, kết nối mạch thời sự Starliner-1 chuẩn bị bay lại đầu năm 2027
- length_group: 22-26
- skin: raumzeugen
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Lời hứa
# promise.md: E012 Boeing Starliner & die ISS

> **TẠM KHÓA CHỜ SẾP DUYỆT CHÍNH THỨC CÙNG KỊCH BẢN FINAL**
> Theo cách làm riêng của tập này (brief mục 9): Opus soạn 3 phương án ở `dong-goi` gđ 1 + `dat-tieu-de`. **Phương án #1 tạm khóa** để viết kịch bản. Sếp duyệt bộ đôi Tiêu đề + Hook cùng lúc với kịch bản final. Sếp chọn #2 hoặc #3 thì soát lại các chỗ trả lời hứa (mục 8).
> Người soạn: Opus 5.5 Medium (vai `dong-goi`), 2026-12-16. Luật: `title-thumbnail-rules.md` 2.1 / 2.3, Space Studio Thumbnail Standard v2.1 (`core/rules/title-thumbnail-rules.md`), `studio-profile.yaml thumb_brand` (DE).

## 0. Khóa tạm (bản viết kịch bản bám theo)
| Ô | Nội dung |
|---|---|
| Tiêu đề DE | **Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte** |
| Nghĩa VI | Starliner: Vì sao NASA không đưa tổ bay về bằng tàu của Boeing |
| Số ký tự / neo | 63 ký tự; neo „Starliner“ ở ký tự 1 (≤ 40) |
| Khuôn tiêu đề | **K5** `[Tên]: Warum [sự việc nghịch lý]`. Không trùng E011 (K4) và E010 (ngoài bảng); K5 dùng lần cuối ở E008, đã cách 2 tập khác khuôn |
| Khuôn thumbnail PA1 | **T4 Con số** (khác T1 của E011) |
| Con số lớn (stat) | **200 M** (200 mét) |
| Hook dòng 1 (trắng `#FFFFFF`) | **STARLINER** (9 ký tự). Từ khóa neo chủ đề, được phép trùng tiêu đề |
| Hook dòng 2 (vàng `#FFD400`) | **STEUERUNG WEG?** (14 ký tự). Nghĩa: mất điều khiển? |
| Nghĩa VI cả hook | [200 m] Starliner: mất điều khiển? |
| Khuôn thumbnail PA2 | **T2 Bằng chứng**: „DIESE BOX / WAR SCHULD?“ (cái hộp này là thủ phạm?) |
| Vùng chữ | `bl` (cấm `br`) |
| Phụ kiện | PA1: 0. PA2: 1 khung 4 góc `focus-bracket` `#FFD400`. 0 mũi tên ở cả hai |
| `portrait_approved` | không cần (PA1 T4, PA2 T2 không có mặt người) |
| vidIQ tiêu đề / thumbnail | Đã chấm Nhánh A (`vidiq_score_title`, còn 982 credit): **#1 = 83**, #2 = 82, #3 = 81; thumbnail chấm ở gđ 2 |

## 1. Góc kể
- **Câu hỏi lớn (khuôn K3 Câu hỏi lớn, brief mục 1)**: Wilmore và Williams có bị bỏ rơi trên vũ trụ không? Nếu không, chuyện thật là gì?
- **Góc**: gỡ huyền thoại „gestrandet / im Stich gelassen“ (mắc kẹt / bị bỏ rơi), gồm ba lớp:
  - Kỹ thuật: gioăng Teflon và nghịch lý doghouse „bình giữ nhiệt“ (F20, F20a, F20b).
  - Bằng chứng tự cháy, thử lại ở White Sands (F18, F19).
  - Quản trị rủi ro NASA–Boeing: ngày 24/08, quyết định đồng thuận (F24).
  - Kết thúc bằng lời nhận trách nhiệm thật của Butch Wilmore ngày 31/03/2025 („I'll start with me … We all own this“, Q07), báo cáo PIT Type-A 19/02/2026 (F38, Q08) và thời sự Starliner-1 (F37, F40).
- **Khác biệt so với thị trường tiếng Đức**: chỉ có bản tin 6-9 phút từ 2024 (WELT 70K, Niklas Kolorz 79K, tagesschau 52K), đều theo góc „Gefangen im Weltall“ (bị giam trên vũ trụ). Chưa có phim tài liệu dài kể trọn từ 06/2024 tới báo cáo 02/2026.
- **Điều lạ nhất nhìn thấy được** (câu hỏi chọn khuôn, v2.1 mục 2.2): một con tàu mới tinh, có người trên tàu, khựng lại **200 m** trước ISS vì động cơ tắt lần lượt. Câu này chọn khuôn T4 (con số 200 M) cho PA1. Chi tiết nhìn thấy được thứ hai: các „doghouse“ trên Module Dịch vụ. Chi tiết này chọn khuôn T2 cho PA2.

## 2. Bảng video mẫu vidIQ (Nhánh A)
- Kiểm 2026-12-16. **Credit lúc kiểm: 1.012.** Đã dùng 15 (2 lượt `vidiq_outliers` + 1 lượt `vidiq_youtube_search`), còn 997.
- Tham số: `LANG=de`, `REGION=DE`, `MIN_VIEWS=100.000`, `TOPIC_KW="Boeing Starliner ISS Doku"`.

| # | Tiêu đề mẫu (DE) | Nghĩa VI | Kênh | Views | Breakout | Dài |
|---|---|---|---|---:|---:|---:|
| 1 | Was die Apollo-Astronauten wirklich auf dem Mond sahen – und warum Deutschland mitflog | Phi hành gia Apollo thật sự thấy gì trên Mặt Trăng – và vì sao Đức cùng bay | Kosmos Archiv | 105,3K | 343x | 40:37 |
| 2 | Keine Tragflächen. Kein Rumpf: Der Focke Rochen – Deutschlands fliegende Scheibe | Không cánh. Không thân: Focke Rochen – đĩa bay của Đức | Hinter den Wolken | 259,7K | 16x | 09:42 |
| 3 | Starship: Warum die NASA ihre Astronauten nicht damit starten lässt \| DELTA | Starship: Vì sao NASA không cho phi hành gia phóng bằng nó | SENKRECHTSTARTER | 158,9K | 1,6x | 19:17 |
| 4 | Aus für Crew Dragon, Starship startklar & Chinas Geheim-Raumgleiter \| SPACE NEWS | Chấm hết cho Crew Dragon, Starship sẵn sàng & tàu lượn bí mật của Trung Quốc | SENKRECHTSTARTER | 209,8K | 2,1x | 24:51 |
| 5 | Kampf gegen SpaceX: Die Frau, die Europas Raumfahrt retten will \| SWR Doku | Cuộc chiến với SpaceX: Người phụ nữ muốn cứu ngành vũ trụ châu Âu | SWR Doku | 269,5K | 1,6x | 1:21:06 |
| 6 | Du landest auf dem Mars: Sieben Minuten an Bord von Perseverance – echte Aufnahmen | Bạn đáp xuống Sao Hỏa: Bảy phút trên Perseverance – cảnh quay thật | Tiefe & Ferne | 133,9K | 2,1x | 17:30 |
| 7 | Das wichtigste Teleskop der Welt lief genau zwei Wochen | Kính thiên văn quan trọng nhất thế giới chạy đúng hai tuần | Mars Chroniken | 150K | 2,8x | — |
| 8 | „NANCY GRACE ROMAN“ TELESKOP: Unnütze Mission? Ex-Astronaut Ulrich Walter verrät den wahren Grund | Kính Roman: sứ mệnh vô ích? Cựu phi hành gia tiết lộ lý do thật | WELT Space | 141,9K | 21x | 08:04 |

Ghi chú:
- Mẫu #6 chỉ để nhận diện khuôn cấm của Tiefe & Ferne („– echte Aufnahmen“).
- Mẫu #8 chỉ tham khảo, có từ cấm „verrät“.
- Đối thủ cùng đề (< 100K, chỉ để thấy khoảng trống thị trường):
  - „ISS: Gefangen im Weltall! Panne bei Starliner sorgt für Chaos“ (WELT, 70K)
  - „Warum zwei NASA-Astronauten auf der ISS festsitzen“ (Kolorz, 79K)
  - „Starliner-Raumkapsel zurück auf der Erde – ohne Astronaut:innen“ (tagesschau, 52K)

## 3. Khung rút ra (học cơ chế, không chép chữ)
1. **`[Tàu]: Warum die NASA … nicht …`** (mẫu #3, 158,9K): tên tàu đứng đầu, rồi một câu hỏi về **quyết định của NASA** mang dấu phủ định. Đúng khuôn K5. E012 thay toàn bộ vế sau bằng sự kiện Starliner thật (F24: NASA quyết định không chở tổ bay về bằng Starliner). Không chép „ihre Astronauten nicht damit starten lässt“.
2. **Gỡ huyền thoại bằng chữ „wirklich“** (mẫu #1, 343x): lời hứa „điều thật sự xảy ra“ kéo người xem đã biết chuyện qua tin tức. Đúng khuôn K6.
3. **Chi tiết cụ thể thay nhãn** (mẫu #2, #7): „Keine Tragflächen“, „zwei Wochen“. Xung đột nói bằng chi tiết (luật 2.1 mục 14), không dùng Katastrophe / Drama.
4. **Bỏ**: dấu „|“ + tên chuyên mục (#3, #4, #5, đặc thù kênh tin), cặp dự tính → thực tế (#6, luật 2.1 mục 9), từ cấm „verrät“ (#8).
5. **Đối thủ cùng đề đều dùng „gefangen / festsitzen / Chaos“** (bị giam / mắc kẹt / hỗn loạn). Raumzeugen đi ngược chiều: hỏi **vì sao** và **thật ra là gì**. Không dùng lại chữ „gefangen“.

## 4. Sáu đến tám nháp tiêu đề (8 nháp, đếm ký tự kể cả khoảng trắng)
| # | Tiêu đề DE | Nghĩa VI | Ký tự | Khuôn | Neo (vị trí) | Đối chiếu facts | Kết quả |
|---|---|---|---:|---|---|---|---|
| N1 | Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte | Starliner: Vì sao NASA không đưa tổ bay về bằng tàu Boeing | 63 | K5 | Starliner (1) | F24, F21, Q04 | **TOP 1** |
| N2 | Starliner: „Nicht gestrandet“ – was auf der ISS wirklich geschah | Starliner: „Không mắc kẹt“ – điều thật sự xảy ra trên ISS | 64 | K6 | Starliner (1) | Q05 ⚠, F30-F34 | **TOP 2** (cần Q05 đối chiếu đạt) |
| N3 | Starliner 2024: Erster Crewflug zur ISS – dann fielen Triebwerke aus | Starliner 2024: Chuyến chở người đầu tiên lên ISS – rồi động cơ tắt | 68 | K10 | Starliner (1) | F08, F12, F15 | **TOP 3** |
| N4 | Starliner: Warum Boeings Raumschiff die ISS ohne Crew verließ | Starliner: Vì sao tàu Boeing rời ISS không có tổ bay | 61 | K5 | Starliner (1) | F24, F27 | Loại: lộ kết cục ngay trên tiêu đề, cùng khuôn với N1 nhưng yếu hơn |
| N5 | ISS: Warum zwei NASA-Astronauten nicht mit Starliner heimkehrten | ISS: Vì sao hai phi hành gia NASA không về bằng Starliner | 64 | K5 | ISS (1); „Starliner“ ở ký tự 44 | F24, F35 | Loại: từ khóa chính „Starliner“ nằm sau ký tự 40 (yếu cho tìm kiếm, R7) |
| N6 | Boeing Starliner: Das Raumschiff, das ohne seine Crew zurückkam | Boeing Starliner: Con tàu trở về mà không có tổ bay | 63 | K3 | Boeing Starliner (1) | F24, F29 | Loại: K3 dành cho người; lộ kết cục |
| N7 | Starliner: Die Minuten vor der ISS, die über neun Monate entschieden | Starliner: Những phút trước ISS đã quyết định chín tháng | 68 | K1 | Starliner (1) | F15, F16, F36 | Loại: quan hệ nhân quả quá mạnh so với nguồn (quyết định là ngày 24/08, F24); hai mốc ngầm gần cặp dự tính → thực tế |
| N8 | Starliner 2024: Anflug auf die ISS – dann fielen fünf Triebwerke aus | Starliner 2024: Tiếp cận ISS – rồi năm động cơ tắt | 68 | K10 | Starliner (1) | F15 | Loại: „fünf“ dễ bị hiểu là 5 động cơ tắt hẳn (F16: cứu lại 4); kém N3 |

Soát chung cho 8 nháp:
- Không có từ cấm (NASA bestätigt, verrät, jetzt, neu…).
- Không dùng nhãn Katastrophe / Desaster / Tragödie / Drama.
- Không có „geplant für“ hay cặp dự tính → thực tế.
- Không có dấu „|“.
- Không dùng K4.
- Không in hoa cả từ (trừ NASA, ISS).
- Ngoặc kép kiểu Đức „…“, gạch ngang có cách hai bên „ – “.

## 5. Bảng Top 3 bộ đôi (Tiêu đề + Hook + Khuôn v2.1)
Hook: 2 dòng IN HOA, Barlow Condensed ExtraBold, viền đen `stroke_ratio 0.062`, dòng 1 trắng `#FFFFFF` nhỏ hơn, dòng 2 vàng `#FFD400` to hơn, ≤ 14 ký tự/dòng, không ngắt gạch nối, tối đa 1 con số.

| Hạng | Tiêu đề DE (ký tự · khuôn K) | Nghĩa VI | Hook PA1: dòng 1 / dòng 2 (ký tự) | Nghĩa VI hook | Khuôn PA1 | Khuôn PA2 + hook PA2 | Zero Spoiler / lặp chữ |
|---|---|---|---|---|---|---|---|
| **#1 (khuyên, tạm khóa)** | Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte (63 · K5 · **vidIQ 83**) | Starliner: Vì sao NASA không đưa tổ bay về bằng tàu Boeing | **STARLINER** (9) / **STEUERUNG WEG?** (14); stat **200 M** | Starliner: mất điều khiển? (200 m) | **T4 Con số** (hook 3 từ ≤ 4) | **T2 Bằng chứng**: DIESE BOX (9) / WAR SCHULD? (11). Nghĩa: cái hộp này là thủ phạm? | Câu hỏi, không có đáp án. Chỉ trùng từ neo „Starliner“. Không trùng danh từ hay động từ tường thuật nào (NASA, Crew, Boeing, zurückholte) |
| #2 | Starliner: „Nicht gestrandet“ – was auf der ISS wirklich geschah (64 · K6 · **vidIQ 82**) | Starliner: „Không mắc kẹt“ – điều thật sự xảy ra trên ISS | **STARLINER** (9) / **ODER DRAGON?** (12) | Starliner hay Dragon? | **T3 Đối chiếu** (2 ảnh thật) | **T5 Nhân chứng**: BUTCH & SUNI (12) / VERGESSEN? (10). Nghĩa: Butch & Suni bị quên lãng? (`portrait_approved` chờ Sếp) | Không lộ ai bay tàu nào. Không lặp „gestrandet“, „wirklich“, „geschah“ |
| #3 | Starliner 2024: Erster Crewflug zur ISS – dann fielen Triebwerke aus (68 · K10 · **vidIQ 81**) | Starliner 2024: Chuyến chở người đầu tiên lên ISS – rồi động cơ tắt | **28 DÜSEN** (8) / **WAS STREIKT?** (12) | 28 động cơ đẩy: cái nào bãi công? | **T2 Bằng chứng** | **T5 Nhân chứng**: ISS IN SICHT (12) / UND DANN? (9). Nghĩa: đã thấy ISS, rồi sao? (`portrait_approved` chờ Sếp) | Không nói 5 cái tắt. „Düsen“ là từ khác „Triebwerke“. „dann“ chỉ là hư từ (sửa gọn từ 15 → 12 ký tự đúng trần ≤ 14) |

Thứ tự khuyên dùng:
- **#1** gần mẫu thắng nhất (#3, 158,9K) và có lời hứa rõ nhất (một quyết định). Lời hứa được trả giữa tập (Ch5, khoảng 55%), sớm hơn nhiều so với mốc 75%.
- **#2** hợp góc gỡ huyền thoại nhất, nhưng phụ thuộc Q05 (⚠).
- **#3** treo tình huống tốt, nhưng 68 ký tự dễ bị điện thoại cắt phần „aus“.

## 6. Phác ý thumbnail PA1 và PA2 (PA1 != PA2, mặc định 0 mũi tên)
### Phương án #1 (tạm khóa)
**PA1, khuôn T4 Con số**:
- **Phải (35-40%)**: Starliner tiếp cận ISS 06/06/2024, ảnh NASA PD chụp từ ISS (tìm trong images.nasa.gov / bộ ảnh `iss071e…`, ≥ 640 px cạnh ngắn). Tách nền `real_cutout`, tràn sát mép trên và dưới, thấy rõ Module Dịch vụ và doghouse.
- **Trái-trên**: con số khổng lồ **200 M**, khối to nhất (`stat > hook_l2 > hook_l1`). Màu trắng, hoặc vàng `#FFD400` nếu tương phản tốt hơn.
- **Trái-dưới (`bl`)**: hook 2 dòng „STARLINER / STEUERUNG WEG?“.
- **Nền**: ISS / quỹ đạo Trái Đất ảnh thật NASA hoặc `ai_bg` 9router, có kết cấu; cấm nền đen trơn.
- **Phụ kiện**: 0. Không mũi tên, vì không có `arrow_reason` quỹ đạo cần chỉ.
- **Phép thử 1 giây**: tàu + trạm + „200 M“ + „mất điều khiển?“ cho ra câu hỏi „chuyện gì ở sát trạm?“.
- **Đúng sự thật**: tạm mất điều khiển 6 bậc tự do theo PIT (F16, F16a, khóa M4); điểm chờ khoảng 200 m (F16). Hook là câu hỏi, không khẳng định mất hẳn.

**PA2, khuôn T2 Bằng chứng**:
- **Ảnh**: cắt sát một „doghouse“ trên Module Dịch vụ Starliner, ảnh NASA PD lúc tàu đậu ở Harmony (06-09/2024), cạnh ngắn vùng cắt ≥ 640 px, cấm upscale tạo sinh.
- **Nền**: phần tàu và trạm còn lại làm mờ.
- **Phụ kiện**: 1 khung 4 góc `focus-bracket` `#FFD400` quanh doghouse. Không mũi tên.
- **Hook** (`bl` hoặc `tl` tùy vùng tối): „DIESE BOX / WAR SCHULD?“.
- **Zero Spoiler**: không nói Teflon, không nói nhiệt; chỉ hỏi.
- **Đúng sự thật**: doghouse là nơi xảy ra cơ chế lỗi (F13, F20, F20a).

**Khác hướng PA1 / PA2**: khác khuôn (T4 / T2), khác chủ thể (cả con tàu trước trạm / một chi tiết phần cứng), khác câu hỏi (chuyện gì xảy ra / thủ phạm là gì).

### Phương án #2 (dự phòng)
**PA1, khuôn T3 Đối chiếu**:
- Trái: Starliner đậu ở Harmony (06/2024).
- Phải: Crew-9 Dragon „Freedom“ đậu ở ISS (29/09/2024).
- Cả 2 đều ảnh thật NASA PD, chuyển mượt trong dải 15-25%, khai `subject_group`.
- Hook `bl`: „STARLINER / ODER DRAGON?“.
- 0 phụ kiện.

**PA2, khuôn T5 Nhân chứng**:
- Ảnh PD Wilmore và Williams trên ISS (họp báo từ trạm 13/09/2024, NASA).
- Kèm Starliner nhỏ phía sau.
- Hook „BUTCH & SUNI / VERGESSEN?“.
- Bắt buộc `face_note`. **`portrait_approved: false` (chờ Sếp)**. 0 phụ kiện.

### Phương án #3 (dự phòng)
**PA1, khuôn T2 Bằng chứng**:
- Cắt sát cụm động cơ RCS trên doghouse.
- Khung 4 góc `#FFD400`.
- Hook „28 DÜSEN / WAS STREIKT?“.
- Con số 28 có ở F13 và F15, nằm trong 60 giây đầu.

**PA2, khuôn T5 Nhân chứng**:
- Khung hình phát sóng NASA 06/06/2024: tổ bay trong khoang Starliner lúc tiếp cận. Cần kiểm độ phân giải trước khi dùng.
- Hook „ISS IN SICHT / UND DANN?“.
- **`portrait_approved: false` (chờ Sếp)**.

## 7. Lời hứa kịch bản phải trả (theo Phương án #1)
| Lời hứa | Xuất hiện / móc trong 60 s đầu | Trả ở (≤ mốc 75% ≈ 18:20 trên 24:30) | Mã |
|---|---|---|---|
| Tiêu đề: vì sao NASA không đưa tổ bay về bằng tàu Boeing | 0:00-0:60: Starliner, NASA, Boeing được gọi tên; 3 câu hỏi đảo khung xong trước 1:45 | **Ch5, khoảng 13:20-14:00** (khoảng 55%): Q04 Stich „zu viel Unsicherheit in der Vorhersage der Triebwerke“ + quyết định 24/08, đồng thuận. Ch4 (9:35-12:05) đặt nền: Boeing coi 27 động cơ là đủ, kỹ sư NASA phản bác | F21, F24, Q03, Q04 |
| Con số trên thumbnail „200 M“ | **Bắt buộc nói trước 0:60**: „Haltepunkt rund 200 Meter vor der Station“ (điểm chờ khoảng 200 m trước trạm) | Mở đầu 0:00-1:45 | F16 |
| Hook „STEUERUNG WEG?“ | **Trước 0:60**: động cơ tắt lần lượt, 5 trong 28; Wilmore lái tay | Câu trả lời đầu: mở đầu (4 trong 5 động cơ cứu lại được). Câu trả lời trọn: Ch8 khoảng 20:30, PIT xác nhận tạm mất điều khiển 6 bậc tự do. Đây là cài #1, khoản thưởng sau khi lời hứa chính đã trả, không thay lời hứa chính | F15, F16, F16a, F38 |
| PA2 „DIESE BOX / WAR SCHULD?“ | Doghouse được nhắc trong sa bàn trước 2:00 | **Ch4, 9:35-12:05**: nghịch lý bình giữ nhiệt; Ch8 nói thêm lỗi tổ chức (không đổ hết cho cái hộp) | F13, F20, F20a, F20b, F39 |
| Hai con số khóa | **Trước 0:60**: „rund acht Tage“ / „286 Tage“, „neun Monate“ (chỉ trong lời đọc, **không** đưa lên tiêu đề hay thumbnail theo luật 2.1 mục 9) | — | F12 (M1), F36 (M2) |

Nếu Sếp chọn **#2**:
- Q05 phải được đối chiếu băng hoặc bài gốc ĐẠT trước cổng kịch bản.
- „Dragon“ phải được gọi tên trong 60 s đầu.
- Lời hứa trả ở Ch7 khoảng 18:20 (Q05). Mốc này sát 75%, nên dời Q05 lên khoảng 17:40.

Nếu Sếp chọn **#3**:
- „erster Crewflug“ cùng 28 động cơ phải có trong 60 s đầu.
- Lời hứa trả ở mở đầu và Ch4.

## 8. Dữ kiện đã đối chiếu `facts.md`
| Chữ trên tiêu đề / hook | Dòng facts | Mức | Ghi chú |
|---|---|---|---|
| Starliner, Boeing, NASA, ISS | F01, F12, Thực thể | 2+ | — |
| „die Crew nicht mit Boeing zurückholte“ | F24 (quyết định 24/08/2024 về không người), F30, F35 (về bằng Crew-9 Dragon) | 2+ | Đúng sự thật: tổ bay về bằng SpaceX, không về bằng Starliner |
| 200 M | F16 („điểm chờ khoảng 200 m“) | 2+ (độc lập) | Lời và hình nói „rund 200 Meter“ |
| STEUERUNG WEG? | F16, F16a, khóa M4 | 2+ | Câu hỏi; diễn biến kể theo PIT 02/2026 |
| DIESE BOX (doghouse) | F13, F20, F20a | 2+ / 1 | F20a một nguồn, lời không viết mạnh hơn PIT |
| „Nicht gestrandet“ (#2) | Q05 | 1 ⚠ | Phải đối chiếu bản ghi 02/2025 từng chữ |
| DRAGON (#2) | F22, F30, F31 | 2+ | — |
| 2024, Erster Crewflug (#3) | F08, F12, Thực thể „Crew Flight Test“ | 2+ | CFT là chuyến chở người đầu tiên của Starliner |
| „fielen Triebwerke aus“ (#3) | F15, F16 | 2+ | Không nêu số, để không ngụ ý tắt hẳn |
| 28 DÜSEN (#3) | F13, F15 | 2+ | Có trong 60 s đầu („5 von 28“) |
| BUTCH & SUNI, VERGESSEN? | F08, Q05 | 2+ / 1 ⚠ | Câu hỏi huyền thoại, Ch7 trả lời |

Không dùng trên tiêu đề / thumbnail:
- „8 Tage“ + „286 Tage“ cùng nhau (cặp dự tính → thực tế).
- „Type-A“ (spoiler, và là mã trơ).
- „fünf Lecks“ (khóa M3).
- Nhãn thảm họa.
- Tên Ulrich Walter (F46).

## 9. Việc máy cần chạy trước khi trình Sếp
1. Chạy `check_title.py "<tiêu đề>" --anchor Starliner --thumb "<dòng 1> <dòng 2>" --topic "Starliner,ISS,NASA" --e008 --register` cho cả 3 phương án. Em đếm ký tự bằng tay; máy phải xác nhận lại.
2. Chạy `vidiq_score_title` cho 3 tiêu đề. Top 3 phải ≥ 85 (skill `dat-tieu-de` nhánh A). Phương án nào < 85 thì báo lại để Opus viết lại; không tự đổi chữ.
3. Sau khi Sếp duyệt: ghi `research/so-dong-goi.md` (E012 · raumzeugen · K5 · T4 (PA1) / T2 (PA2) · không | · ngày chốt), rồi chạy `facts.md` soát lại con số trên tiêu đề với F12 / F36. Tiêu đề #1 không có con số.


## Brief
# Brief E012: Boeing Starliner & die ISS (8 ngày thành 286 ngày)
- **Đề (Sếp chọn 2026-12-16, `status.yaml topic`)**: „Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden“ (Boeing Starliner và ISS: 8 ngày trên vũ trụ thành chín tháng như thế nào). Đây là **tên làm việc**, không phải tiêu đề. Luật 2.1 mục 9 cấm cặp "dự tính → thực tế" trên tiêu đề và thumbnail (xem `research/vidiq_outliers_e012.md` mục 3).
- **Kênh / bộ áo**: raumzeugen. Kênh đích MrBeast chốt.
- **Nhóm độ dài**: 22-26 phút, nhắm **khoảng 24:00-24:40**. Lời đọc **2.850-2.950 chữ Đức** (130 chữ/phút ≈ 22:00-22:40). Cộng khoảng 1:40 tiếng gốc (9-10 đoạn) và khoảng 25 s nghỉ / end screen.
- **Kiểu cấu trúc (A.6)**: **K3 Câu hỏi lớn**, dạng điều tra gỡ huyền thoại "bị bỏ rơi trên vũ trụ" (gestrandet / im Stich gelassen). E011 dùng K2 Giải cứu (Voyager 1), nên E012 đổi kiểu đúng mặc định "hai tập liền nhau hai kiểu khác nhau". K3 gần video Nhện nhất, nên soát kỹ A.1 mục 7 (xem mục 11).
- **Hook**: ngắn, mở giữa cảnh khoảng 60 s, rồi đảo khung và nêu 3 câu hỏi. Đảo khung xong trước 1:45.
- **Thí nghiệm (hiến pháp Điều 6)**: không.
- **Độ nhạy**: không ai chết trong sứ mệnh. Challenger 1986 và Columbia 2003 chỉ xuất hiện qua lời Bill Nelson (F24): một câu, **không hình tai nạn, không âm thanh tai nạn** (luật cứng 5).
- **Sửa sau fact-check v1 (2026-12-16)**: Ch8 bám nguyên văn thật Q07 (họp báo 31/03/2025), đổi tên chương và bậc 7; Ch7 sửa chủ thể F32 (đội NASA Crew-9), Q05 nguồn CNN không băng, bỏ "36-mal"; mở đầu Q02 chỉ diễn giải; PIT ghi 19/02/2026; Ch3 "khoảng 18 lần".

---

## 1. Câu hỏi lớn
**„Wurden Butch Wilmore und Suni Williams im All zurückgelassen, und wenn nicht: was ist dann wirklich passiert?“** (Wilmore và Williams có bị bỏ lại trên vũ trụ không, và nếu không thì chuyện thật là gì?)

Câu trả lời thật (trả dần, chốt ở chương 7-8):
- Họ không bị bỏ rơi. Họ được giữ lại vì tàu của họ không còn đáng tin để chở người về.
- Lỗi không nằm ở một người. Lỗi nằm ở một hộp cách nhiệt, một gioăng Teflon, và một mục tiêu chương trình ("phải có hai nhà cung cấp") đã đè lên quyết định kỹ thuật (F20, F39, Q08). Chính người chỉ huy nói trách nhiệm thuộc về Boeing, NASA, "cả chuỗi từ trên xuống dưới", và bắt đầu bằng chính mình (Q07).

Điều câu chuyện nói về thế giới của người xem: an toàn đôi khi trông giống như "bỏ mặc", và một câu „Ich fange bei mir an“ (tôi bắt đầu từ chính tôi) của người chỉ huy nặng hơn mọi tít báo.

## 2. Thang câu hỏi (7 bậc, leo thang) và re-hook
Mỗi bậc trả lời xong thì mở bậc sau lớn hơn. Mỗi bậc là **một câu hỏi thật có dấu "?"** trong lời đọc. Tổng 8-10 câu hỏi thật cả tập.

| Bậc | Mốc | Câu hỏi (DE → nghĩa VI) | Trả ở | Leo thang vì |
|---|---|---|---|---|
| 1 | 0:25 | „Warum fallen an einem nagelneuen Raumschiff 200 Meter vor der Station die Triebwerke aus?“ (vì sao tàu mới tinh mất động cơ cách trạm 200 m?) | Ch4 (cơ chế) | Câu hỏi kỹ thuật, ở mức một chuyến bay |
| 2 | 2:00 | „Wie konnte ein Vertrag über 4,2 Milliarden Dollar hierher führen, und wusste man es vorher?“ (hợp đồng 4,2 tỷ USD dẫn tới đây thế nào, người ta có biết trước không?) | Ch1-Ch2 | Mở từ một chuyến bay ra cả chương trình |
| 3 | 7:00 | „Warum können die Ingenieure das kaputte Teil nicht einfach anschauen?“ (vì sao kỹ sư không thể xem phần hỏng?) | Ch3 | Bằng chứng tự cháy, nên phải giữ tàu ở trạm |
| 4 | 9:40 | „Was genau schnürt die Triebwerke ab, und halten sie auf dem Heimweg?“ (cái gì bóp nghẹt động cơ, đường về có trụ không?) | Ch4 | Từ "vì sao hỏng" sang "có chở người về được không" |
| 5 | 12:10 | „Wer entscheidet, und warum schickt niemand sofort einen Dragon?“ (ai quyết, sao không phóng ngay một tàu Dragon?) | Ch5 | Xung đột NASA–Boeing, mạng người |
| 6 | 14:40 | „Sind die beiden jetzt gestrandet?“ (giờ hai người có bị mắc kẹt không?) | Ch6-Ch7 | Đúng huyền thoại cả thế giới tin |
| 7 | 19:00 | „Wer trägt die Schuld?“ (ai có lỗi?) | Ch8 (đỉnh, khoảng 78-86%) | Từ kỹ thuật sang trách nhiệm, lật bằng chính lời Wilmore: chỉ huy nhận lỗi về mình trước, rồi nói "tất cả chúng ta" |
| Kết | 22:30 | „Soll Starliner je wieder Menschen fliegen?“ (Starliner có nên chở người lần nữa?) | Ch9, mở cho người xem | Thành câu hỏi tranh luận (CTA 2) |

**Lịch re-hook chống "thung lũng chán" phút 5-15** (bảng chấm E010+, mục hấp dẫn + giữ chân 45/100). Không để quá 2:30 không có móc. Cú rẽ nhỏ (doch / aber / allerdings) khoảng 30-60 s một cú.

| Mốc | Loại re-hook | Nội dung |
|---|---|---|
| 0:55 | Vòng mở | Teaser: „Und Ende August kommt aus dem Lautsprecher ein Geräusch, das um die Welt geht.“ (cuối tháng Tám, từ loa phát ra một âm thanh lan khắp thế giới), trả ở 14:40 |
| 1:40 | 3 câu hỏi | Đảo khung: triệu chứng → hợp đồng → "bị bỏ rơi?" |
| 4:20 | Câu móc cuối chương | „Und dieses eine Leck lassen sie drin.“ (và họ để nguyên chỗ rò đó) |
| 5:45 | Bộ đếm leo thang | Rò heli 1 → 3 trong đêm đầu (thẻ đếm, F14) |
| 6:50 | Kết thúc giả #1 | Ghép nối xong, Q01 đã nghe ở mở đầu → „Angedockt. Aber Calypso kann nicht mehr nach Hause.“ (đã ghép nối, nhưng Calypso không về được nữa); lúc này đã đủ 5 chỗ rò |
| 8:10 | Hé lộ | Module Dịch vụ tự cháy, bằng chứng mất. Tàu thử trong sa mạc New Mexico làm lại lỗi (F19) |
| 9:30 | Câu móc | „In der Wüste passiert dasselbe wie im Orbit.“ (trong sa mạc xảy ra đúng như trên quỹ đạo) |
| 10:40 | Nghịch lý | Bình giữ nhiệt tự bóp nghẹt mình (F20a) |
| 11:30 | Kết thúc giả #2 | 27/07: 27 động cơ chạy gần bình thường (F21). Boeing: an toàn → „Die NASA-Ingenieure sehen das anders.“ (kỹ sư NASA thấy khác) |
| 12:10 | Đếm ngược quyết định | 24/08, họp ở Houston |
| 13:40 | Tiếng gốc | Nelson / Stich (OT03) |
| 14:40 | Trả vòng mở | Tiếng "sonar" (OT04) |
| 15:40 | Kết thúc giả #3 | Calypso hạ cánh an toàn, nhưng lỗi mới ở chính khoang lái (F28) |
| 16:45 | Giải tỏa | Crew-9 ghép nối với 2 ghế trống và 2 bộ đồ, có đường về → **CTA 1** |
| 17:30 | Gỡ huyền thoại | Chỉ huy trạm, đi bộ ngoài trạm, kỷ lục (F33, F34), Q05 (CNN, chỉ lời kể/chữ) |
| 19:00 | Lật lớn | Wilmore: „Ich fange bei mir an.“ … „Verantwortung bei Boeing? Ja. Verantwortung bei der NASA? Ja. … Wir alle tragen das.“ (Q07, OT06b) |
| 20:30 | Trả cài #1 | Báo cáo PIT 19/02/2026: mất điều khiển 6 bậc tự do, Type-A |
| 22:30 | Thời sự | Starliner-1 không người, sớm nhất đầu 2027 |

## 3. Cài trước, trả sau (5 cặp; 2 cặp chính đúng A.5, 3 cặp phụ ngắn)
| # | Cài (chương, mốc) | Trả (chương, mốc) | Mã |
|---|---|---|---|
| **#1 (chính)** | Mở đầu 0:45: „Was in diesen Minuten wirklich passiert, schreibt die NASA erst knapp zwei Jahre später offiziell auf.“ (những phút này thật ra ra sao, gần hai năm sau NASA mới ghi chính thức) | Ch8 khoảng 20:30: báo cáo PIT (19/02/2026) xác nhận mất điều khiển 6 bậc tự do; đối chứng cách nói 06/2024 („damals hieß es …“) | F16, F16a, F38 (khóa M4) |
| **#2 (chính)** | Mở đầu và Ch5: tít báo „gestrandet“ / „im Stich gelassen“ (mắc kẹt / bị bỏ rơi) | Ch7 khoảng 18:20: Wilmore trên CNN: „Wir fühlen uns nicht im Stich gelassen …“ (Q05, lời kể dẫn nguồn, không băng) | Q05, F30, F32-F34 |
| #3 | Ch2 4:00: Williams đặt tên tàu „Calypso“ theo tàu của Cousteau (12/2019) | Ch6 khoảng 15:30: „Touchdown, Calypso“. Tàu hạ cánh mà không có người đặt tên cho nó | F07, F29, OT05 |
| #4 | Ch5 13:50: bộ đồ xanh của Boeing không cắm được vào Dragon; chỗ nằm tạm trên sàn Crew-8 | Ch6 16:30: Crew-9 mang 2 bộ đồ SpaceX may theo số đo và 2 ghế trống | F22, F23, F31 |
| #5 | Ch2 4:10: trước phóng, chấp nhận 1 chỗ rò heli, "vẫn bay an toàn dù rò tệ hơn 100 lần" | Ch8 21:10: báo cáo không đổ cho một chỗ rò; nó nêu một **mục tiêu** đã chi phối quyết định "nhất là trong và ngay sau sứ mệnh". Lời không nói việc chấp nhận chỗ rò trước phóng là do mục tiêu đó (PIT không nói vậy) | F11, F39, Q08 |

## 4. Bố cục từng chương
Tên chương trên hình chỉ ghi tên, không "KAPITEL" hay số. Ước chữ là lời đọc, không gồm tiếng gốc.

| Chương | Mốc | Chữ | Mã facts | Tiếng gốc | Giữ chân / cài-trả |
|---|---|---|---|---|---|
| Mở: **Zweihundert Meter** (hai trăm mét) | 0:00-1:45 | 190 | F12, F15, F16, F17, F36, (Q02 diễn giải) | **OT02 (Q01)** khoảng 0:40, 6 s | Hook, cài #1, cài #2, vòng mở "sonar", sa bàn 3D trước 2:00 |
| 1 **Der Festpreis** (giá cố định) | 1:45-4:15 | 300 | F01, F02, F03, F04, F05, F06 | — | Bậc 2; cú rẽ: SpaceX bay từ 2020, Boeing thì chưa |
| 2 **Ein akzeptiertes Leck** (một chỗ rò được chấp nhận) | 4:15-7:00 | 310 | F07, F08, F09, F10, F11, F12, F14, F14a, F14b, F17 | **OT01** khoảng 5:20, 8 s | Cài #3, cài #5, bộ đếm rò heli, kết thúc giả #1 |
| 3 **Beweise, die verglühen** (bằng chứng cháy rụi) | 7:00-9:35 | 290 | F18, F19, F13 (phần cấu tạo) | — | Bậc 3; hé lộ White Sands |
| 4 **Die Thermoskanne** (bình giữ nhiệt) | 9:35-12:05 | 320 | F13, F20, F20a, F20b, F21 | — | Bậc 4, trả bậc 1; nghịch lý; kết thúc giả #2 |
| 5 **Der 24. August** (ngày 24 tháng Tám) | 12:05-14:35 | 290 | F24, F25, F21, F22, F23, F30 | **OT03 (Q03 + Q04)** khoảng 13:20, 18 s + 7 s | Bậc 5; cài #4; đổi sắc thái sang nghiêm |
| 6 **Calypso fliegt allein** (Calypso bay một mình) | 14:35-17:05 | 310 | F26, F27, F28, F29, F31, F23 | **OT04** khoảng 14:50, 10 s; **OT05** khoảng 15:35, 5 s; **Q06** khoảng 16:00, 5 s | Bậc 6; trả vòng mở; trả #3, #4; kết thúc giả #3; **CTA 1** khoảng 16:50 |
| 7 **Neun Monate** (chín tháng) | 17:05-19:30 | 320 | F32, F33, F34, F42, F45, F35, F36, Q05 | **Q05: không băng** (CNN, không PD): lời kể dẫn nguồn, có thể kèm chữ trích ngắn trên hình; **OT06** khoảng 19:00, 5 s | Gỡ huyền thoại (trả #2), DACH 1 |
| 8 **Wer trägt die Schuld?** (ai có lỗi?) | 19:30-22:10 | 290 | F38, F39, F16a, F11, Q07, Q08 | **OT06b (Q07)** khoảng 19:45, 2 đoạn: A khoảng 10-15 s, B khoảng 8-10 s; Q08 chữ trên hình | Bậc 7 = **đỉnh / lật**; trả #1, #5 |
| 9 **Nach heutigem Stand** (theo tình hình hôm nay) | 22:10-24:30 | 270 | F37, F40, F43, F44, F41, F41a, F41b | — | DACH 2; **CTA 2**; quay về hình mở; **CTA 3** 8-10 s cuối |
| **Tổng** | khoảng 24:30 | **2.890** | | **9-10 đoạn**, khoảng 1:35-1:45 | |

Đủ tiếng gốc trong 6 phút đầu: **OT02 (0:40) và OT01 (5:20)**, vượt mức tối thiểu 1 đoạn. Mật độ khoảng 2,5-3 phút một đoạn. Có quãng không tiếng gốc 0:45-5:20 (Ch1 là bối cảnh hợp đồng), nên Ch1 phải giữ nhịp bằng cú rẽ và hình tư liệu OFT-1, OFT-2. Không kể biên niên khô. Ch7 không còn băng Q05, nên giữ nhịp bằng OT06 và hình đời sống trạm / đi bộ ngoài trạm.

### Mở: Zweihundert Meter (0:00-1:45, khoảng 190 chữ)
- Câu đầu ở giữa cảnh, thì hiện tại: 06/06/2024, Starliner tiếp cận ISS. Động cơ RCS của Module Dịch vụ lần lượt bị phần mềm ngắt, **5 trong 28** (F15). **Không nêu hướng đặt động cơ.**
- Wilmore chuyển sang lái tay, giữ tàu ở **điểm chờ khoảng 200 m** trước trạm (F16). Houston xin miễn trừ luật bay, đốt thử xung ngắn, cứu lại 4 trong 5.
- Diễn biến kể theo **PIT 19/02/2026** (khóa M4). **Q02 chỉ diễn giải, không ngoặc kép, không chữ trích trên hình** (chưa mở bài gốc Ars Technica): sau động cơ thứ hai, chỉ còn đúng một lỗi nữa là mất điều khiển 6 bậc tự do; phải miễn trừ luật bay để không phải rời trạm; rồi tạm mất điều khiển 6 bậc tự do. Mẫu: „Später erzählt Wilmore: Nach dem zweiten Ausfall trennte sie nur noch ein einziger weiterer Fehler vom Verlust der Steuerung in allen sechs Freiheitsgraden.“
- Ghép nối 17:34 UTC, „mehr als eine Stunde später als geplant“ (trễ hơn kế hoạch hơn một giờ) (F17). **Chỉ được nói "hơn một giờ"**, không nói 73 hay 80 phút.
- **OT02 / Q01**: „Schön, an der großen Stadt am Himmel angedockt zu sein.“
- Hai con số, bắt buộc trước 0:60: kế hoạch **rund acht Tage** ở ISS (khóa M1, không viết "eine Woche" hay "8 bis 14 Tage"), thực tế **286 Tage**, neun Monate (F36, khóa M2). Không nêu tỉ lệ giữa hai con số.
- Cài #1 (câu "gần hai năm sau mới ghi chính thức"), cài #2 (tít „gestrandet“), vòng mở tiếng loa.
- 3 câu hỏi đảo khung (bậc 1 + hé bậc 2 + bậc 6). **Không** mời đăng ký.
- **Sa bàn chiều sâu 8-10 s trước 2:00** (khoảng 1:05-1:15): mô hình 3D Technical Studio Model Starliner (Khoang lái + Module Dịch vụ, 4 „doghouses“) ở điểm chờ trước ISS. PNG nền trong qua 9router, có `refs`, ghi bảng màu vật liệu thật. **Không SVG** (luật cứng 19). Chủ thể cách đáy ≥ 180 px.

### Ch1: Der Festpreis (1:45-4:15, khoảng 300 chữ)
- 16/09/2014: Boeing 4,2 tỷ, SpaceX 2,6 tỷ, giá cố định, tối đa 6 chuyến (F01). Cú rẽ: Boeing nhận nhiều tiền hơn mà về sau.
- OFT-1 12/2019: đồng hồ lệch 11 giờ, không tới được trạm, 80 khuyến nghị (F02). OFT-2: 13 van kẹt vì axit nitric (F03); bay lại 05/2022 có trục trặc (F04). 06/2023: dây dù, băng keo dễ cháy (F05).
- Crew Dragon bay vận hành từ 2020. Boeing lỗ **mehr als zwei Milliarden Dollar** (F06). Giải thích giá cố định bằng một so sánh đời thường.
- Móc cuối chương: vẫn chưa ai bay trên Starliner, cho tới tháng 6/2024.

### Ch2: Ein akzeptiertes Leck (4:15-7:00, khoảng 310 chữ)
- Con người: Wilmore 61 tuổi, Williams 58 tuổi, **„ehemalige Testpiloten der US Navy“** (cả hai từng là phi công thử nghiệm Hải quân Mỹ), chuyến thứ 3 (F08). **Mỗi người một chi tiết đời thường**. Williams đặt tên **Calypso** (F07, cài #3).
- Atlas V chở người lần đầu sau Mercury-Atlas 9 của Gordon Cooper, 61 năm (F09). Hai lần hủy: van rung kêu vo ve, máy tính dừng ở T−3:50 (F10).
- **1** chỗ rò heli. Không thay gioăng. Câu nguyên văn "100 times worse" chỉ dùng ý, dịch sát (F11 ⚠, cài #5). Không nêu mm.
- **OT01** phóng 05/06/2024 14:52 UTC (F12). Chỉ dùng câu nghe rõ trên băng.
- Đêm đầu thêm 2 chỗ rò, thành **3** (F14). Sau ghép nối là chỗ thứ **4**, tuần sau chỗ thứ **5** (F14a, F14b). Bộ đếm trên hình theo khóa M3, **không viết "fünf Lecks beim Start"**.
- Kết thúc giả #1: ghép nối xong (Q01 đã dùng ở mở đầu, không phát lại; chỉ nhắc bằng lời).

### Ch3: Beweise, die verglühen (7:00-9:35, khoảng 290 chữ)
- Module Dịch vụ không có lá chắn nhiệt và cháy trong khí quyển, nên phần hỏng không bao giờ về đất. Vì vậy Starliner phải ở lại trạm suốt mùa hè (F18).
- 07/2024 White Sands: bắn một động cơ cùng loại theo đúng chuỗi xung lúc bay lên. Lời chỉ nói **„Hunderte Zündimpulse“** (hàng trăm xung) hoặc không nêu số (F19 ⚠).
- Cấu tạo ngắn: 28 RCS + 20 OMAC, phần lớn gom trong 4 doghouse; OMAC mạnh hơn **khoảng 18 lần** („rund 18-mal so stark“, F13). Hệ mét: khoảng 378 N và 6.670 N. Không lbf.
- Móc: động cơ trong sa mạc tụt lực đúng như trên quỹ đạo.

### Ch4: Die Thermoskanne (9:35-12:05, khoảng 320 chữ)
- Cơ chế: gioăng poppet Teflon mềm ra, phồng, trồi, bóp dòng N₂O₄; dòng oxy hóa hai pha (F20). **Không nêu số độ.** Câu PIT dịch sát, có thể hiện bằng chữ trên hình.
- **Nghịch lý doghouse** (F20a): lớp cách nhiệt làm ra để giữ ấm thì lại giữ nhiệt khi xung dồn dập. So sánh đời thường: bình giữ nhiệt. Sa bàn 3D doghouse cắt lớp, chuyển động camera; khối trừu tượng dùng `sabaan_abstract`.
- Trước CFT chưa từng thử cả cụm doghouse đủ chu trình nhiệt (F20b).
- 27/07: 27 động cơ chạy gần bình thường. Boeing coi là đủ; kỹ sư NASA phản bác: không đoán được lúc đốt rời quỹ đạo (F21). Kết thúc giả #2, trả bậc 1.

### Ch5: Der 24. August (12:05-14:35, khoảng 290 chữ)
- Họp Agency Flight Readiness Review ở Houston; quyết định đồng thuận (F24).
- **OT03**: Nelson (Q03, câu 2 + câu 3, ≤ 20 s) và Stich (Q04, khoảng 7 s). Nhắc Challenger / Columbia đúng một câu, theo lời Nelson.
- Boeing không có người phát biểu ở họp báo: **„Boeing beugt sich der Entscheidung“** (Boeing chấp nhận quyết định). **Không dùng câu Nappi** (F25 ⚠).
- Phương án sơ tán trên Crew-8 Endeavour: **„provisorische Plätze am Kabinenboden“** (chỗ nằm tạm trên sàn khoang); không nêu C5 / C7 (F22 ⚠). Bộ đồ không cắm chéo được (F23, cài #4).
- Vì sao không phóng Dragon rỗng: trạm không khẩn cấp, nên đưa hai người vào biên chế đoàn trạm và chuyến luân phiên Crew-9 (F30). **Không nêu chi phí.**

### Ch6: Calypso fliegt allein (14:35-17:05, khoảng 310 chữ)
- **OT04** tiếng "sonar" 31/08 (bản thu NASA gốc, không lấy bản đài lồng nhạc). Tin lan khắp thế giới. NASA giải thích là hồi tiếp âm thanh (F26). Đây là huyền thoại nhỏ.
- 06/09 22:04 UTC tách trạm không người, chuỗi xung ngắn; không nêu "12" (F27 ⚠). Trên đường về có **lỗi mới, thứ ba, lần này ở chính khoang lái** (F28). Kết thúc giả #3.
- **OT05** „Touchdown, Calypso“ (⚠ đối chiếu băng). 04:01 UTC 07/09 ở White Sands (F29). **Không nói "đầu tiên đáp đất bằng túi khí"**. Trả #3.
- **Q06** Williams 13/09: „Das ist mein Glücksort …“ Đổi sắc thái sang ấm.
- Crew-9: Cardman và Wilson bị rút. 28/09 phóng với Hague và **Alexander Gorbunow**, 2 ghế trống, 2 bộ đồ. 29/09 ghép nối (F31, F23, trả #4). **Điểm giải tỏa, ngay sau đó là CTA 1.**

### Ch7: Neun Monate (17:05-19:30, khoảng 320 chữ)
- Tiếp tế đều. **Con số nghiên cứu là của đội NASA Crew-9 (Nick Hague, Suni Williams, Butch Wilmore)**, không riêng hai người (F32). Mẫu: „Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.“ **Cấm** viết "die beiden" làm chủ ngữ của con số này.
- Williams làm chỉ huy ISS lần thứ hai từ 22/09/2024 (F33). Đi bộ ngoài trạm 30/01/2025; kỷ lục nữ 62 giờ 6 phút, vượt Peggy Whitson (F34).
- **Gỡ huyền thoại (Q05, nguồn CNN *Anderson Cooper 360*, 13/02/2025)**: **không phải Public Domain, cấm băng [O-TON], cấm hình CNN**. Lời kể dẫn nguồn, có thể kèm chữ trích ngắn trên hình (không chữ nguồn trên hình, luật cứng 14). Mẫu: „In einem Interview mit dem US-Sender CNN sagt Wilmore im Februar 2025: Sie fühlen sich nicht im Stich gelassen, nicht festgesteckt, nicht gestrandet. Man solle die Erzählung ändern: in ‚vorbereitet und entschlossen‘.“ Trả #2.
- DACH 1 (khoảng 40 s): Columbus, điều hành từ Oberpfaffenhofen (F42, nói chung, không bịa thí nghiệm). Suất ghế ESA đi theo phía Mỹ (F45, có rào; xem mục 7).
- Crew-10 tới; 18/03/2025 21:57 UTC đáp biển gần Tallahassee, Golf von Mexiko, cá heo (F35). **OT06** (⚠ nguyên văn theo băng).
- **286 Tage, 4.576 Erdumrundungen, rund 195 Millionen Kilometer** (F36). **Không dùng "36-mal so lang wie geplant"** (khác phạm vi, khóa M2). Không phải kỷ lục Mỹ (Rubio 371 ngày).
- Móc: „Und dann sagt der Kommandant einen Satz, mit dem niemand gerechnet hat.“ (rồi người chỉ huy nói một câu không ai ngờ)

### Ch8: Wer trägt die Schuld? (19:30-22:10, khoảng 290 chữ). ĐỈNH
- Dẫn vào: họp báo hậu sứ mệnh, 31/03/2025, Johnson Space Center, Houston. Câu hỏi bậc 7 „Wer trägt die Schuld?“ đặt ngay trước băng.
- **OT06b / Q07** (băng họp báo NASA, PD), bám **đúng nguyên văn**, 2 đoạn cắt theo A.8:
  - Đoạn A (khoảng 10-15 s): "I'll start with me. There were questions that I, as the commander of the spacecraft, that I should have asked, and I did not. … I'll start and point the finger and I'll blame me." → phụ đề: „Ich fange bei mir an. Es gab Fragen, die ich als Kommandant des Raumschiffs hätte stellen sollen – und ich habe sie nicht gestellt. … Ich zeige mit dem Finger auf mich und gebe mir selbst die Schuld.“
  - Lời kể nối (diễn giải, không ngoặc kép): Wilmore nói thêm, lúc đó ông không biết phải hỏi, những câu trả lời ấy có thể đã xoay chuyển tình thế.
  - Đoạn B (khoảng 8-10 s): "Responsibility with Boeing? Yes. Responsibility with NASA? Yes. All the way up and down the chain. We all are responsible. We all own this." → „Verantwortung bei Boeing? Ja. Verantwortung bei der NASA? Ja. Die ganze Kette rauf und runter. Wir alle sind verantwortlich. Wir alle tragen das.“
  - Khoảng lặng 1-1,5 s sau đoạn B. Hợp chỗ dùng „ihr“.
  - ⚠ Người chạy máy đo mốc giây, nghe đối chiếu từng chữ trên băng để căn phụ đề. **Cấm** dựng lại chuỗi hỏi-đáp „Hat Boeing versagt? Ja … Habe ich versagt? Ja“; **cấm** gán câu „Ich habe versagt“ cho Wilmore.
- Cú lật: người ta chờ một lời đổ lỗi cho Boeing; người chỉ huy nhận lỗi về mình trước, rồi nói trách nhiệm thuộc về cả chuỗi.
- 19/02/2026 báo cáo PIT: **„die höchste Stufe der NASA-Unfallklassifizierung“** (Type-A). Không nêu số trang, không nêu ngưỡng thiệt hại (F38 ⚠). Trả #1: „Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.“ (F16a)
- Q08 Isaacman, 1-2 câu bằng chữ trên hình: mục tiêu "hai nhà cung cấp" đã chi phối quyết định (F39). Trả #5, có rào như ở mục 3. Lời Wilmore "cả chuỗi" và lời Isaacman "NASA đã để mục tiêu chương trình chi phối" đặt cạnh nhau: hai phía cùng nhận trách nhiệm.

### Ch9: Nach heutigem Stand (22:10-24:30, khoảng 270 chữ)
- 24/11/2025: số chuyến cam kết của Boeing từ 6 xuống 4; Starliner-1 thành chuyến chở hàng không người (F37). Mốc 04/2026 trong thông cáo đó là **mốc cũ, không nêu** (F37a).
- Theo lịch NASA/Boeing 2026: **„Nach heutigem Stand: frühestens Anfang 2027, ohne Besatzung“** (khóa M5, F40). Chuyến chở người sớm nhất 2028, chỉ là kế hoạch. ISS ngừng khoảng 2030 (F40). **Không nêu tên tổ bay Starliner cũ**, không dùng lịch 2025/2026.
- DACH 2 (khoảng 40 s): Orion bay nhờ Module Dịch vụ châu Âu, lắp ở Bremen, 24 động cơ điều khiển tư thế từ Lampoldshausen; Artemis I bay theo kế hoạch (F43, F44). Chỉ đặt đối chiếu; xem mục 7.
- Cái giá con người: đó là chuyến bay cuối của cả hai. Wilmore nghỉ 08/2025 sau 25 năm; Williams nghỉ 27/12/2025, tổng 608 ngày trên vũ trụ (F41, F41a, F41b). Kể ngắn, ấm.
- **CTA 2**, rồi quay về hình mở (điểm chờ 200 m), rồi **CTA 3**.

## 5. Ba CTA (luật v5.8, A.12 mục 3-5; từ E010 là điều kiện Đạt/Trượt)
1. **Mời đăng ký, đúng 1 câu, 3-5 s**, ở **khoảng 16:50 (khoảng 69%)**, ngay sau điểm giải tỏa "Crew-9 ghép nối, 2 ghế trống, 2 bộ đồ: đã có đường về" (trả #4).
   - Không trong 2 phút đầu. Không giữa cao trào: đỉnh nằm ở Ch8, từ 19:30.
   - Mẫu (người viết được đổi chữ, giữ độ dài): „Wenn ihr solche Geschichten bis zum letzten Dokument verfolgen wollt: abonniert Raumzeugen.“ (nếu các bạn muốn theo những chuyện thế này tới tài liệu cuối cùng, hãy đăng ký Raumzeugen)
   - Cả tập chỉ 1 câu; máy coi hơn 1 câu là LỖI.
2. **Câu hỏi gợi tranh luận ở chương cuối**, Ch9 khoảng 23:20, sau đoạn Starliner-1.
   - Chính: „Hättet ihr Butch und Suni mit Starliner heimfliegen lassen, mit 27 funktionierenden Triebwerken und einer Vorhersage, der niemand ganz traute?“ (các bạn có để Butch và Suni bay về bằng Starliner không, với 27 động cơ còn chạy và một dự đoán không ai tin hẳn?)
   - Dự phòng: „Würdet ihr 2028 in einen Starliner steigen?“ (năm 2028 các bạn có bước vào một chiếc Starliner không?)
   - Cùng câu này (hoặc bản gọn) vào bình luận ghim (C.5).
3. **8-10 s cuối là cầu nối**, **tuyệt đối không lời chào** (không tschüss, không bis zum nächsten Mal, không danke fürs Zuschauen).
   - Mẫu nối sang **E004 Skylab 4** (cùng mạch "huyền thoại về phi hành gia trên trạm"): „Gestrandet waren die beiden nie. Über drei andere Astronauten erzählt man sich seit 1974 etwas viel Hartnäckigeres: einen Streik im All.“ (hai người chưa bao giờ mắc kẹt. Về ba phi hành gia khác, người ta kể từ 1974 một chuyện còn dai dẳng hơn nhiều: một cuộc đình công trên vũ trụ)
   - E004 phải đã đăng hoặc có trong kho. Không thì dùng E003 Hubble. Chốt ở gói end screen (C.5).
   - Mốc năm 1974 phải soát với `facts.md` của E004 trước khi dùng.

## 6. Điều mới so với video tiếng Đức cùng đề
Theo vidIQ 2026-12-16 (`research/vidiq_outliers_e012.md` mục 2): chỉ có bản tin ngắn 6-9 phút từ 2024 (WELT 70K, Niklas Kolorz 79K, tagesschau 52K), tất cả bám góc „Gefangen im Weltall“ (bị giam trên vũ trụ). **Chưa có phim tài liệu tiếng Đức dài nào kể trọn từ 06/2024 tới 2026.** Điều mới của E012:
1. **Báo cáo PIT 19/02/2026 và Type-A** (F38, Q08): sau mọi video tiếng Đức hiện có. Đối chiếu cách nói 06/2024 với kết luận 2026 (khóa M4).
2. **Cơ chế Teflon và nghịch lý doghouse** (F20, F20a, F20b), dựng sa bàn 3D: các bản tin chỉ nói "lỗi động cơ".
3. **Bằng chứng tự cháy** (F18), nên tàu phải ở trạm, và thử ở White Sands (F19).
4. **Lời Wilmore „Ich fange bei mir an … Wir alle tragen das“** (Q07, nguyên văn họp báo 31/03/2025) và Q05 (CNN): chính nhân vật gỡ huyền thoại và nhận trách nhiệm.
5. **Chi tiết hậu cần ít ai kể**: bộ đồ không cắm chéo, chỗ nằm tạm trên sàn Crew-8, 2 ghế trống của Crew-9 (F22, F23, F31).
6. **Thời sự đến cuối 2026**: hợp đồng 6 xuống 4, Starliner-1 không người, sớm nhất đầu 2027, nghỉ hưu của cả hai (F37, F40, F41a, F41b).
7. Không trùng đề Sternenakte (không thuộc danh sách cấm làm lại).

## 7. Góc DACH (chuẩn theo facts.md, khoảng 1:20 tổng, chia 2 chỗ)
- **Ch7 (khoảng 40 s)**:
  - Wilmore và Williams làm việc cả trong Columbus, phòng thí nghiệm ESA, do Col-CC của DLR ở **Oberpfaffenhofen gần München** điều hành 24/7 (F42). **Nói chung**, không nêu thí nghiệm cụ thể.
  - Phi hành gia ESA lên ISS qua suất phía Mỹ; khi Boeing chưa chở người, mọi suất phía Mỹ đi bằng Crew Dragon (F45). Tên DACH: Gerst, Maurer (Đức), Sieber (Thụy Sĩ); **Possnig (Áo) là đội dự bị**, phải nói đúng vậy.
  - **"Nút thắt ghế" là suy luận**: chỉ dùng dạng có rào („jeder Platz zählt“, mỗi chỗ đều quý) hoặc câu hỏi. **Không khẳng định ai mất suất, không trình như sự thật đã chứng minh.**
- **Ch9 (khoảng 40 s)**:
  - Orion bay nhờ **Module Dịch vụ châu Âu (ESM)**: ESA cung cấp, Airbus làm nhà thầu chính, lắp ở **Bremen**, 24 động cơ 220 N của ArianeGroup ở **Lampoldshausen** (F43, F44). Artemis I khoảng 25,5 ngày, hoạt động theo kế hoạch.
  - **CẤM**: nói ESM "không một lỗi nhỏ"; kết luận "Đức làm tốt hơn" (thiết kế và môi trường nhiệt khác hẳn); nêu Beyond Gravity / Magna Steyr (không nguồn).
  - Chỉ đặt đối chiếu: cùng loại bộ phận, NASA giao cho châu Âu.
- **KHÔNG dẫn Ulrich Walter** dưới bất kỳ dạng nào (F46: không có câu gốc, ngày, kênh).
- Tư liệu ESA (CC BY-SA IGO) chỉ dùng nếu giấy phép không đòi ghi công trên hình (luật cứng 14). Ghi công ở mô tả.

## 8. 30 giây đầu so với E001 (A.12 mục 1)
**Chưa có số giữ chân 30 giây (Analytics) của E001**, nên mới so được về cách làm, chưa có số để chứng minh.

| Điểm | E001 (Apollo 8) | E012 | Vì sao giữ chân không kém |
|---|---|---|---|
| Hình mở | Phòng điều khiển Houston, không tín hiệu (tàu sau Mặt Trăng: cảnh chờ, không có hình chính sự kiện) | Cảnh tiếp cận ISS thật 06/06/2024 (NASA PD), chính khoảnh khắc nguy hiểm; GPT xếp hạng ở `hook.yaml` | Hình đúng sự kiện, có chuyển động thật |
| Mối nguy | "Một động cơ phải đánh lửa, không có đường thứ hai" (giả định, chưa xảy ra) | Động cơ đang tắt từng cái, 5 trong 28, cách trạm 200 m (đang xảy ra) | Nguy hiểm hiện tại, đếm được |
| Câu hỏi lớn | Khoảng 0:25: „Warum schickt die NASA drei Menschen ausgerechnet so zum Mond?“ | Khoảng 0:25: bậc 1 (vì sao mất động cơ), cộng con số 8 → 286 trước 0:60 | Câu hỏi đến cùng mốc, kèm cú tương phản số |
| Tiếng gốc | Không có trong 30 giây đầu | OT02 khoảng 0:40 (Q01) | Có nhân chứng ngay từ phút đầu (A.8) |
| Nhịp cắt | Theo luật cũ (5-8 s) | Lần chuyển cảnh đầu 5,0-6,5 s, thẻ hook Cấp 1 ≤ 7,0 s, cảnh mở sạch (v5.9) | Nhịp nhanh hơn, đúng chuẩn mới |

Khi có số E001: điền vào `qa/` và cập nhật mục này trước cổng kịch bản.

## 9. Tiêu đề và Hook text thumbnail (tạm, chờ Sếp duyệt)
- **Tiêu đề và Hook text thumbnail do Opus soạn 3 phương án ở bước `dong-goi` (skill `dat-tieu-de` / `tao-thumbnail`, nhánh A vidIQ) ngay sau brief này**, rồi **trình Sếp duyệt cùng lúc với kịch bản final**. Đây là cách làm của tập này theo yêu cầu điều phối, khác thứ tự mặc định của cổng 2 bước.
- **Tạm lấy PA1 để khóa `promise.md`**. Brief và kịch bản bám lời hứa này; Sếp đổi phương án thì soát lại các chỗ trả lời hứa.
  - PA1 tạm (K5, không trùng E011 K4): „Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“ (Starliner: vì sao NASA không đưa tổ bay về bằng tàu Boeing), 63 ký tự.
  - Hook text tạm: dòng 1 trắng „5 TRIEBWERKE AUS“ (5 động cơ tắt), dòng 2 vàng „200 M VOR DER ISS“ (cách ISS 200 m). Không lặp chữ của tiêu đề.
  - **Lời hứa được trả ở**: Ch5, khoảng 13:20-14:00 (Q04 „zu viel Unsicherheit“, quá nhiều bất định). Trước mốc 75% (18:20). Con số trên hook (5, 200 m) xuất hiện trong 60 giây đầu.
- Cấm (đã ghi trong bảng vidIQ): cặp „Geplant für 8 Tage“ / "dự tính → thực tế"; Katastrophe, Desaster, Tragödie, Drama; „jetzt“, „neu“, „verrät“. Không dùng khuôn K4. Mọi con số trên tiêu đề soát với F12 / F36.

## 10. Hình và sàn tư liệu (định hướng cho `ke-hoach-chuong`)
- Ước tư liệu thật **khoảng 78-82%**, đạt sàn 75%, không cần `floor_override`. Nguồn NASA PD dồi dào: phóng, tiếp cận / ghép nối, họp báo, đời sống ISS, đi bộ ngoài trạm, hạ cánh White Sands, đáp biển, Crew-9, họp báo hậu sứ mệnh 31/03/2025.
- **Không dùng hình hay băng CNN** (Q05) dưới bất kỳ dạng nào.
- Chỗ cần minh họa: cơ chế doghouse / Teflon (Ch4), cấu tạo 28 + 20 động cơ (Ch3), sa bàn điểm chờ 200 m (mở đầu). Chỉ PNG nền trong: ưu tiên 3D Technical Studio Model, sau đó ảnh thật NASA xóa nền. **Không SVG.** Khối minh họa liền ≤ 30 s.
- Báo cáo PIT, hợp đồng, Q08: trang tài liệu gốc có chuyển động camera, được tính vào tư liệu thật.
- Năm hình phải khớp: OFT-1 2019, OFT-2 2022, CFT 2024, không lẫn. Không dùng ảnh Crew Dragon khác chuyến làm hình Crew-9 khi lời khẳng định đúng chuyến (`stand_in`).
- Thẻ: thẻ nhân vật Wilmore và Williams (tuổi lúc phóng, F08), thẻ mốc (05/06/2024 · Cape Canaveral; 24/08/2024 · Houston; 18/03/2025 · Golf von Mexiko; 31/03/2025 · Houston), thẻ tàu (Starliner · 28 RCS). Trần 4 lớp chữ mỗi phút. Không chữ nguồn trên hình.

## 11. Chốt chặn cho người viết (soát trước khi chạy TTS)
- Khóa M1-M5 của `facts.md`: chỉ dùng cách viết ở cột "Khóa".
- Mọi dòng ⚠ (Q03, Q04, Q05, Q07, OT01, OT04-OT06b, F11, F16, F17, F19, F22, F25, F27, F38, F44, F45) phải đối chiếu băng hoặc bài gốc trước cổng kịch bản. Không khớp thì bỏ ngoặc kép, chỉ diễn giải.
- **Q02: chỉ diễn giải, không ngoặc kép, không chữ trích trên hình.** **Q05: nguồn CNN, cấm băng/hình, chỉ lời kể dẫn nguồn hoặc chữ trích ngắn.** **Q07: chỉ nguyên văn họp báo 31/03/2025; cấm chuỗi „Hat Boeing versagt? Ja …“ và cấm gán „Ich habe versagt“ cho Wilmore.**
- **F32: con số 150 thí nghiệm / 900 giờ là của đội NASA Crew-9 (Hague, Williams, Wilmore), không "die beiden".** **F36: không "36-mal".** **F13: "rund 18-mal".** **F08: „ehemalige Testpiloten der US Navy“.** **Tên: „Alexander Gorbunow“.**
- **F46 Walter: không dùng. F25 Nappi: không trích. F29: không "đầu tiên". F44: không "không lỗi nhỏ". F45: không khẳng định nút thắt ghế. F17: chỉ "hơn một giờ". F37a: không nêu mốc 04/2026.**
- A.1 mục 7 (K3 dễ trượt): không „Damit hätte die Geschichte enden können“, không „Die eigentliche Frage war also nicht mehr …, sondern …“, không „[X] ist nicht hier, weil …“. A.1 mục 8: không câu sáo giật tít.
- Xưng „ihr“ 2-3 lần (CTA 1, Ch8, CTA 2). Không „Sie“. Hệ mét. Không câu nào báo AI.
- Câu hỏi thật 8-10. Kết thúc giả 3 lần (chuyện không có người chết, nên được tối đa 4). Gỡ huyền thoại: 1 chính („gestrandet“), 1 phụ (tiếng sonar).
- Không lặp chương: Q01 chỉ phát ở mở đầu; Ch2 nhắc ghép nối bằng lời, không phát lại băng.


## facts.md
# facts.md: E012 Boeing Starliner & die ISS – wie aus 8 Tagen 286 wurden
Mọi con số, ngày, lời trích trong `script.de.md` phải có dòng ở đây. Giờ: **UTC** trừ khi ghi khác (EDT = UTC−4, MDT = UTC−6). Đơn vị trong lời đọc: hệ mét (A.1 mục 4); số gốc lbf/dặm chỉ ghi ở đây để đối chiếu.

**Mức**: `2+` = dòng có ≥ 2 mã nguồn khác nhau (ghi "độc lập" khi khác tổ chức); `1` = chỉ 1 nguồn (sổ lỗi 88: `facts_xcheck.py` tự liệt kê, người chấm soi kỹ; lời đọc không được viết mạnh hơn nguồn); `⚠` = có điều kiện, xem cột Dữ kiện (chỉ dùng như ghi, hoặc phải đối chiếu băng/bài gốc trước khi đưa vào ngoặc kép).
**Bố cục bảng**: cột Nguồn để **cuối dòng** vì `facts_xcheck.single_source()` đọc mã `[NGUỒN]` ở ô cuối; để Mức cuối thì máy không bắt được dòng một nguồn.
**Chưa có `promise.md`** (Bước 2 của cổng duyệt đầu tập: tiêu đề + hook thumbnail). Bảng này bám `status.yaml topic`; khi Sếp chốt tiêu đề thì soát lại con số trên tiêu đề với F12/F36.
**Sửa sau cổng fact-check v1 (2026-12-16, `qa/fact-check_v1.md`, 82/100)**: Q07 thay bằng nguyên văn thật họp báo 31/03/2025 (bỏ chuỗi hỏi-đáp chế); F32 sửa chủ thể thành đội NASA Crew-9; Q05 chuyển nguồn CNN (cấm O-Ton); Q02 bỏ ngoặc kép, chỉ diễn giải; F38 và M4 ghi ngày PIT 19/02/2026; F40 tách mốc cũ / lịch 2026; F13 "khoảng 18 lần"; F36 bỏ "36 lần" và lý giải múi giờ; F08 "ehemalige Testpiloten der US Navy"; thống nhất "Alexander Gorbunow".

## Nguồn
NASA, thông cáo (News Releases):
- [NASA-14-256] NASA Release 14-256 (16/09/2014), CCtCap: https://www.nasa.gov/news-release/nasa-chooses-american-companies-to-transport-u-s-astronauts-to-international-space-station/
- [NASA-20-071] NASA Release 20-071 (07/07/2020), kết thúc rà soát OFT-1: https://www.nasa.gov/news-release/nasa-and-boeing-complete-orbital-flight-test-reviews/
- [NASA-24-074] NASA Release 24-074 (05/06/2024), phóng CFT: https://www.nasa.gov/news-release/liftoff-nasa-astronauts-pilot-first-starliner-crewed-test-to-station/
- [NASA-24-103] NASA Release 24-103 (24/08/2024), quyết định Starliner về không người: https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/
- [NASA-24-108] NASA Release 24-108 (30/08/2024), đổi tổ bay Crew-9 (trang sứ mệnh): https://www.nasa.gov/mission/nasa-spacex-crew-9/ (cùng URL với [NASA-CREW9]: coi là một nguồn NASA, không tính hai nguồn độc lập)
- [NASA-24-111] NASA Release 24-111 (07/09/2024), Starliner hạ cánh không người: https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/
- [NASA-25-034] NASA Release 25-034 (18/03/2025), Crew-9 về: https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/
- [NASA-CONTRACT-2025] NASA Release (24/11/2025), sửa hợp đồng Commercial Crew với Boeing: https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/
- [NASA-PIT-2026] NASA Release (**19/02/2026**), báo cáo Program Investigation Team (PIT) về CFT, phân loại Type-A Mishap: https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/

NASA, blog và trang sứ mệnh:
- [NASA-CFTBLOG] NASA Boeing Crew Flight Test Blog (05-09/2024): https://blogs.nasa.gov/boeing-crew-flight-test/ (bài 24/05, 06/06, 25/07, 07/08, 06/09/2024; bài ghép nối: https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/boeing-starliner-docks-to-station-with-nasa-astronauts/)
- [NASA-CCBLOG] NASA Commercial Crew Program Blog (2021-2024): https://blogs.nasa.gov/commercialcrew/ (bài 25/05/2022, 01/06/2023)
- [NASA-CFT] NASA mission page Boeing Crew Flight Test + press kit / Reporter's Notebook + cập nhật chương trình 2026: https://www.nasa.gov/mission/boeing-crew-flight-test/
- [NASA-CREW9] NASA mission page Crew-9 (blog 28-29/09/2024, họp báo hậu sứ mệnh 31/03/2025 tại JSC): https://www.nasa.gov/mission/nasa-spacex-crew-9/
- [NASA-ISSBLOG] NASA Space Station Blog (22/09/2024, 13/09/2024, 30/01/2025): https://www.nasa.gov/blogs/spacestation/
- [NASA-YT] Kênh NASA (họp báo, phát sóng CFT/Crew-9; Public Domain): https://www.youtube.com/@NASA ; kho https://images.nasa.gov/ , https://plus.nasa.gov/

NASA, báo cáo giám sát:
- [NASA-OIG] NASA Office of Inspector General, báo cáo Commercial Crew (gồm IG-24-005): https://oig.nasa.gov/
- [NASA-ASAP] NASA Aerospace Safety Advisory Panel, báo cáo năm 2023, 2025/2026: https://www.nasa.gov/asap/

NASA, tiểu sử phi hành gia:
- [NASA-BIO-BW] Barry E. Wilmore: https://www.nasa.gov/people/barry-e-wilmore/
- [NASA-BIO-SW] Sunita L. Williams: https://www.nasa.gov/people/sunita-l-williams/

Boeing, ULA, báo chí:
- [BOEING-SEC] Boeing SEC Form 10-K / 10-Q (2024, 2025), các khoản lỗ trước thuế Starliner: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000012927
- [ULA-CFT] ULA CFT Mission Booklet (Atlas V N22), dẫn qua trang NASA CFT: https://www.nasa.gov/mission/boeing-crew-flight-test/
- [SPO] SpacePolicyOnline (24/08/2024), dẫn thông điệp Boeing: https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/
- [ARS] Eric Berger, Ars Technica, phỏng vấn Butch Wilmore (04/2025): https://arstechnica.com/space/ (**chưa mở được bài gốc, chưa có link bài cụ thể** → chỉ dùng làm diễn giải theo tóm tắt phỏng vấn, kèm PIT; cấm ngoặc kép nguyên văn cho tới khi đối chiếu bài gốc từng chữ)
- [CNN-AC360] CNN, *Anderson Cooper 360*, phỏng vấn Wilmore và Williams từ ISS (13/02/2025): https://www.cnn.com/ (**không phải Public Domain**: cấm dùng băng/hình làm O-Ton hay tư liệu; chỉ trích chữ/diễn giải ngắn, dẫn nguồn trong lời đọc, không chữ nguồn trên hình, luật cứng 14)

ESA / DLR / Đức:
- [DLR-COLCC] DLR, Columbus-Kontrollzentrum Oberpfaffenhofen: https://www.dlr.de/de/rb/institut/columbus-kontrollzentrum
- [ESA-COL] ESA, Columbus: https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Columbus
- [ESA-ESM] ESA, Orion European Service Module: https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/European_Service_Module
- [ESA-ESM-PROP] ESA, ESM Propulsion (ArianeGroup Lampoldshausen): https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/Propulsion
- [ESA-ASTRO] ESA, Astronauts (đội phi hành gia, đội dự bị): https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts
- [TUM-LRT] TU München, Lehrstuhl für Raumfahrttechnik (Ulrich Walter): https://www.asg.ed.tum.de/lrt/ (trang tổ chức, **không chứa lời bình Starliner cụ thể**, xem F46)

## Khóa mâu thuẫn nguồn
Năm chỗ raw.md mục 6 đánh dấu. Kịch bản và thẻ trên hình chỉ được dùng cách viết ở cột "Khóa".

| # | Chỗ lệch | Khóa | Dòng |
|---|---|---|---|
| M1 | Kế hoạch ban đầu: "about a week" / "minimum of eight days" / "8-14 days" | **Rund acht Tage an der ISS** (kế hoạch tối thiểu chính thức). Không viết "eine Woche", không viết "8 bis 14 Tage". Tổng phóng-đáp kế hoạch ~9-10 ngày chỉ ghi ở đây, lời không nêu | F12 |
| M2 | Tổng thời gian: 286 hay 287 ngày | **286 Tage** (14:52 UTC 05/06/2024 → 21:57 UTC 18/03/2025 = 286 ngày 7 giờ 5 phút; đổi sang giờ CET là 22:57 CET vẫn ngày 18/03/2025, vẫn 286 ngày). 287 không dùng. Đi kèm khóa: **4.576 Erdumrundungen**, **rund 195 Millionen Kilometer** (121.347.491 dặm). "Neun Monate" là làm tròn của 286 ngày (≈ 9,4 tháng), được dùng. Không nhân/chia tỉ lệ 286 với 8 (khác phạm vi: 8 ngày là thời gian ở ISS, 286 ngày là cả sứ mệnh) | F36 |
| M3 | Số vết rò heli: 1, 3 hay 5 | Theo mốc: **1** dưới đất (05/2024) → **+2** trên đường bay đêm 05→06/06 (= **3**) → **+1** sau ghép nối 06/06 (= 4) → **+1** tuần sau (= **5**). Không viết "fünf Lecks beim Start" | F11, F14, F14a, F14b |
| M4 | Mức nghiêm trọng 06/06/2024: thông cáo 06/2024 vs báo cáo PIT 19/02/2026 | Diễn biến kể theo **PIT 19/02/2026** (tạm mất khả năng điều khiển 6 bậc tự do, phải miễn trừ luật bay). Cách nói 06/2024 chỉ dùng làm **đối chứng** ("damals hieß es …"), không làm sự thật. Không gán cụm "phần mềm hơi nhạy" thành lời trích nguyên văn (raw.md không có câu gốc) | F15, F16, F16a, F38 |
| M5 | Lịch bay lại Starliner-1: 2025/2026 có người (nguồn 2024) vs 04/2026 (thông cáo 24/11/2025) vs không người đầu 2027 (lịch 2026) | **Starliner-1 ohne Besatzung, frühestens Anfang 2027** (nói rõ "nach heutigem Stand", vì tập đăng sau 12/2026). Tuyệt đối không dùng lịch 2025/2026 có người, không dùng mốc 04/2026 như mốc hiện hành, không nêu tên tổ bay cũ (Tingle, Fincke, Kutryk, Yui) như tổ bay Starliner hiện tại | F37, F37a, F40 |

## Dữ kiện
| Mã | Dữ kiện | Mức | Nguồn |
|---|---|---|---|
| F01 | 16/09/2014: NASA trao 2 hợp đồng giá cố định CCtCap: Boeing 4,2 tỷ USD (CST-100 Starliner), SpaceX 2,6 tỷ USD (Crew Dragon); mỗi hợp đồng gồm chứng nhận và tối đa 6 chuyến vận hành. Nguyên văn: "Boeing received $4.2 billion and SpaceX received $2.6 billion to certify their crew transportation systems and fly up to six operational missions." | 2+ | [NASA-14-256]; [NASA-OIG] |
| F02 | 20/12/2019 OFT-1 (không người): đồng hồ sứ mệnh (MET) lệch 11 giờ, tàu đốt nhiên liệu sai, không ghép nối được ISS; đáp sớm 22/12/2019. Nhóm rà soát độc lập NASA-Boeing đưa ra 80 khuyến nghị. Nguyên văn: "The review team identified 80 recommendations for NASA and Boeing to address prior to the second uncrewed flight test." | 2+ | [NASA-20-071]; [NASA-OIG] |
| F03 | 08/2021: OFT-2 hoãn ngay trước phóng vì 13 van chất oxy hóa trong hệ đẩy Module Dịch vụ bị kẹt (hơi ẩm + N₂O₄ → axit nitric ăn mòn) | 1 | [NASA-CCBLOG] |
| F04 | 19-25/05/2022 OFT-2: ghép nối ISS và đáp an toàn; 2 động cơ OMAC ngắt sớm khi vào quỹ đạo, trục trặc ở RCS và hệ làm mát lúc tiếp cận trạm | 1 | [NASA-CCBLOG] |
| F05 | 06/2023: chuyến có người dự kiến 07/2023 hoãn vô thời hạn: đai nối mềm (soft links) của hệ 3 dù chịu tải thấp hơn tính toán; băng keo P213 quấn bó dây có thể cháy trong điều kiện nhất định | 2+ | [NASA-CCBLOG]; [NASA-ASAP] |
| F06 | Hợp đồng giá cố định: nhà thầu tự gánh phần vượt chi. Đến đầu 2025 tổng lỗ trước thuế của Boeing cho Starliner vượt khoảng 2 tỷ USD → lời: "mehr als zwei Milliarden Dollar Verlust". Crew Dragon bay vận hành từ 2020 | 2+ (độc lập) | [BOEING-SEC]; [NASA-OIG] |
| F07 | Tàu CFT là Spacecraft 3 (đã bay OFT-1), được Suni Williams đặt tên „Calypso“ (12/2019) theo tàu nghiên cứu của Jacques-Yves Cousteau | 1 | [NASA-CFT] |
| F08 | Tổ bay CFT: chỉ huy Barry „Butch“ Wilmore (sinh 29/12/1962, 61 tuổi lúc phóng), phi công Sunita „Suni“ Williams (sinh 19/09/1965, 58 tuổi lúc phóng); **cả hai đều từng là phi công thử nghiệm Hải quân Mỹ** (sĩ quan US Navy) → lời: „ehemalige Testpiloten der US Navy“; với cả hai đây là chuyến bay vũ trụ thứ 3 | 2+ | [NASA-BIO-BW]; [NASA-BIO-SW] |
| F09 | Tên lửa ULA Atlas V N22 (không chóp tải, 2 tầng đẩy phụ nhiên liệu rắn, Centaur 2 động cơ RL10A-4-2). Chuyến chở người đầu tiên trên tên lửa họ Atlas kể từ Mercury-Atlas 9 của Gordon Cooper (05/1963), sau 61 năm | 2+ | [ULA-CFT]; [NASA-CFT] |
| F10 | Lần đếm ngược 06/05/2024 hủy khoảng 2 giờ trước phóng: van xả áp oxy lỏng trên tầng Centaur rung, kêu vo ve. 01/06/2024: máy tính mặt đất (Ground Launch Sequencer) tự dừng ở T−3 phút 50 giây | 1 | [NASA-CFTBLOG] |
| F11 | Sau lần hủy 06/05: phát hiện **1** vết rò heli nhỏ ở mặt bích dẫn tới một động cơ RCS của Module Dịch vụ. NASA và Boeing chấp nhận bay mà không tháo Module Dịch vụ thay gioăng. Nguyên văn: "Teams determined that Starliner could still fly safely even if that single helium leak rate grew to 100 times worse." So sánh "nhỏ cỡ cúc áo" là hình ảnh của raw.md, không phải số đo → lời được dùng như so sánh đời thường, không nêu mm | 1 ⚠ | [NASA-CFTBLOG] |
| F12 | Phóng từ SLC-41, Cape Canaveral Space Force Station, Florida: **14:52:15 UTC 05/06/2024** (10:52 EDT). Kế hoạch: **khoảng 8 ngày ở ISS** (khóa M1), về bằng dù + túi khí ở miền Tây nước Mỹ | 2+ | [NASA-24-074]; [NASA-25-034] |
| F13 | Hệ đẩy Starliner: Khoang lái (tái dùng) có 12 động cơ RCS hydrazine (~445 N / 100 lbf) dùng khi tái nhập; Module Dịch vụ (dùng một lần) có 20 động cơ OMAC (~6.670 N / 1.500 lbf) và 28 động cơ RCS của Aerojet Rocketdyne (~378 N / 85 lbf; MMH + MON-3/N₂O₄, nén heli), **phần lớn gom trong 4 hộp cách nhiệt lồi ra ngoài** gọi là „doghouses“. OMAC mạnh hơn RCS **khoảng 18 lần** (1.500/85 = 17,65) → lời: „rund 18-mal so stark“ | 2+ | [NASA-CFT]; [NASA-PIT-2026] |
| F14 | Đêm 05→06/06/2024 trên quỹ đạo: thêm **2** vết rò heli mới → tổng **3**; tổ bay đóng các van heli trong giờ ngủ để giữ áp | 1 | [NASA-CFTBLOG] |
| F14a | Sau ghép nối 06/06/2024: phát hiện vết rò thứ **4** | 1 | [NASA-CFTBLOG] |
| F14b | Tuần sau đó (06/2024): vết rò nhỏ thứ **5** → tổng cộng **5** điểm rò heli trên Module Dịch vụ trong sứ mệnh (khóa M3) | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F15 | 06/06/2024, lúc tiếp cận ISS: **5 trong 28** động cơ RCS của Module Dịch vụ lần lượt bị phần mềm phát hiện-cô lập lỗi (FDIR) ngắt vì lực đẩy/áp suất buồng đốt tụt. Hướng đặt của các động cơ này: lời không nêu hướng | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F16 | Mất liên tiếp động cơ làm suy giảm điều khiển **6 bậc tự do** (tiến-lùi, trái-phải, lên-xuống, chúc, liệng, lăn) trong vùng tiếp cận. Diễn giải (không ngoặc kép) theo tóm tắt phỏng vấn Eric Berger 04/2025 + PIT 19/02/2026: sau khi mất động cơ thứ hai, Wilmore rơi vào trạng thái **chỉ còn chịu được đúng một lỗi nữa** (single fault tolerance) trước khi mất điều khiển 6 bậc tự do; luật bay khi đó đòi lùi xa khỏi trạm, nên phải **miễn trừ luật bay để không phải rời trạm**; sau đó tàu **tạm mất điều khiển 6 bậc tự do**. Wilmore chuyển sang lái tay giữ tàu ở điểm chờ khoảng 200 m trước trạm; Houston gửi lệnh đốt thử xung ngắn; cứu lại **4 trong 5** động cơ, 1 động cơ tắt hẳn tới hết chuyến. Phần kỹ thuật lấy theo PIT; [ARS] chưa có link bài cụ thể → chỉ dùng diễn giải, không trích nguyên văn | 2+ (độc lập) ⚠ | [NASA-PIT-2026]; [ARS] |
| F16a | Khóa M4: cách trình bày tháng 06/2024 nhẹ hơn (nói tới động cơ bị ngắt, không nhấn mạnh mất điều khiển 6 bậc tự do); báo cáo PIT công bố 19/02/2026 xác nhận tạm mất điều khiển 6-DOF (06/2024 → 02/2026 = khoảng 1 năm 8 tháng). Lời: "Erst knapp zwei Jahre später steht es in einem offiziellen Bericht." | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F17 | Ghép nối tự động vào cổng hướng trước của Harmony (IDA-2) **17:34 UTC 06/06/2024** (13:34 EDT), 26 giờ 42 phút sau phóng; mở cửa sập 19:45 UTC. Trễ so với kế hoạch: raw.md ghi "73 phút" nhưng mốc mục tiêu 12:15 EDT → thực tế 13:34 EDT là khoảng 80 phút → lời chỉ nói "mehr als eine Stunde später als geplant" | 1 ⚠ | [NASA-CFTBLOG] |
| F18 | Module Dịch vụ không có lá chắn nhiệt, bị tách và cháy trong khí quyển trước khi khoang lái đáp → không thu hồi được phần cứng lỗi; vì vậy Starliner được giữ ở ISS suốt mùa hè 2024 để tái dựng lỗi trên mặt đất | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F19 | 07/2024, NASA White Sands Test Facility (New Mexico): một động cơ RCS cùng loại bay được bắn mô phỏng đúng chuỗi xung lúc bay lên ISS, kèm các kịch bản đốt rời quỹ đạo. Số liệu "hơn 1.000 xung", "5 kịch bản" chỉ một nguồn → lời nói "Hunderte Zündimpulse" hoặc không nêu số | 1 ⚠ | [NASA-CFTBLOG] |
| F20 | Cơ chế: xung RCS dày + nhiệt từ OMAC bên cạnh bị nhốt trong doghouse → con dấu poppet bằng Teflon (PTFE) trong van chất oxy hóa mềm, phồng, trồi biến dạng, bóp dòng N₂O₄; kèm dòng oxy hóa hai pha (hóa hơi, xâm thực). Nguyên văn PIT: "Proximate technical causes included two-phase oxidizer flow (vaporization and cavitation) and Teflon poppet extrusion in oxidizer valves restricting propellant flow under severe thermal environments." Ngưỡng "~200 °C" trong raw.md không có nguồn rõ → lời không nêu số độ | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F20a | Nghịch lý doghouse: lớp cách nhiệt được làm để giữ ấm đường nhiên liệu trong lạnh vũ trụ, cùng lớp đó giữ lại nhiệt khi bắn xung dồn dập (so sánh đời thường: bình giữ nhiệt / nồi kín) | 1 | [NASA-PIT-2026] |
| F20b | Trước CFT chưa từng thử đốt tích hợp cả cụm doghouse đủ chu trình nhiệt như lúc bay thật (thử từng động cơ rời) | 1 | [NASA-PIT-2026] |
| F21 | 27/07/2024: bắn thử khi đang ghép ở trạm 27 động cơ RCS còn dùng được; lực đẩy gần bình thường. Boeing coi số liệu này là đủ để chở tổ bay về; kỹ sư NASA phản bác: biến dạng Teflon không dự đoán được cho lần đốt rời quỹ đạo và lúc tách Module Dịch vụ | 2+ | [NASA-CFTBLOG]; [NASA-24-103] |
| F22 | 07-09/2024: phương án sơ tán khẩn cấp trên Crew-8 Dragon (Endeavour) đang đậu ở trạm: chỗ nằm tạm cho Wilmore và Williams trên sàn khoang, dưới 4 ghế tiêu chuẩn. Chi tiết "đệm mút chở hàng, vị trí C5 và C7" chỉ một nguồn → lời nói "provisorische Plätze am Kabinenboden", không nêu C5/C7 | 1 ⚠ | [NASA-CCBLOG] |
| F23 | Bộ đồ trong khoang màu xanh của Boeing và bộ đồ trắng-đen của SpaceX dùng đầu nối dây rốn (oxy, làm mát, liên lạc) khác chuẩn, không cắm chéo được; Crew-9 mang lên 2 bộ đồ SpaceX may theo số đo hai người | 2+ | [NASA-24-103]; [NASA-CREW9] |
| F24 | 24/08/2024, Agency Flight Readiness Review ở Johnson Space Center (Houston): NASA quyết định Starliner về không người lái, Wilmore và Williams ở lại ISS. Bill Nelson nói quyết định là đồng thuận (unanimous) và nhắc bài học Challenger (1986) và Columbia (2003). Boeing vẫn cho rằng tàu đủ an toàn | 2+ (độc lập) | [NASA-24-103]; [SPO] |
| F25 | Boeing không có người phát biểu ở họp báo NASA 24/08/2024; Boeing ra thông điệp ủng hộ quyết định. Câu "I know this is not the decision we had hoped for…" gán cho Mark Nappi qua thư nội bộ: chỉ một nguồn thứ cấp → **không dùng làm lời trích**; lời chỉ nói "Boeing beugt sich der Entscheidung" | 1 ⚠ | [SPO] |
| F26 | 31/08/2024: Wilmore báo Houston tiếng lạ từ loa trong Starliner, đưa micro lại gần; Houston mô tả "pulsing noise, almost like a sonar ping"; tin lan khắp thế giới. NASA ngày 02/09/2024: hồi tiếp âm thanh (audio feedback) do cấu hình liên lạc giữa trạm và Starliner, vô hại | 2+ | [NASA-CFTBLOG]; [NASA-YT] |
| F27 | **22:04 UTC 06/09/2024** (18:04 EDT): Starliner tách khỏi Harmony không người, dùng chuỗi xung đốt ngắn ("breakout burn", raw.md: 12 xung) để rời trạm nhanh, giảm tải nhiệt cho RCS. Số "12" chỉ một nguồn → lời không nêu | 1 ⚠ | [NASA-CFTBLOG] |
| F28 | Trên đường về không người (06-07/09/2024): một động cơ RCS ở Module Dịch vụ nóng hơn dự kiến; **1 trong 12 động cơ RCS của Khoang lái hỏng** (không đánh lửa; lỗi chưa từng gặp trước đó); dẫn đường GPS mất tín hiệu tạm thời. Lời: "ein neuer, dritter Fehler – diesmal an der Kapsel selbst" (lỗi thứ 3 tính theo loại: rò heli → RCS Module Dịch vụ → RCS Khoang lái) | 2+ | [NASA-24-111]; [NASA-CFTBLOG] |
| F29 | Khoang lái bung 3 dù, túi khí, đáp ở White Sands Space Harbor (New Mexico) **04:01:35 UTC 07/09/2024** (22:01 MDT tối 06/09). **Sửa raw.md**: KHÔNG phải "khoang Mỹ đầu tiên đáp đất liền bằng túi khí" (Starliner OFT-1 đã đáp ở White Sands bằng túi khí năm 2019) → không dùng câu "đầu tiên" | 2+ | [NASA-24-111]; [NASA-20-071] |
| F30 | NASA không phóng riêng một Dragon rỗng đi đón: trạm không có tình huống khẩn cấp; đưa Wilmore và Williams vào biên chế Expedition 71/72 và vào chuyến luân phiên định kỳ Crew-9. Chi phí "hàng trăm triệu USD" là suy luận của raw.md → lời không nêu số | 2+ | [NASA-24-103]; [NASA-CREW9] |
| F31 | Zena Cardman (chỉ huy dự kiến) và Stephanie Wilson được rút khỏi Crew-9 (công bố khoảng 30/08/2024); Crew-9 (Dragon „Freedom“) phóng **28/09/2024** từ SLC-40 với 2 người: Nick Hague (NASA) và **Alexander Gorbunow** (Roscosmos; NASA viết dạng Latin là *Aleksandr Gorbunov*; kịch bản Đức, thẻ, phụ đề chỉ dùng „Alexander Gorbunow“), mang 2 ghế trống và 2 bộ đồ SpaceX; ghép nối ISS **29/09/2024**. Từ đây tàu đưa họ về đậu sẵn ở trạm | 2+ | [NASA-24-108]; [NASA-CREW9] |
| F32 | Trạm được tiếp tế đều (Cygnus NG-21 08/2024, Progress MS-28/29, SpaceX CRS-31 11/2024). **Đội NASA của Crew-9 (Nick Hague, Suni Williams và Butch Wilmore)** cùng góp vào **hơn 150 thí nghiệm** và **khoảng 900 giờ nghiên cứu** trong sứ mệnh (con số là của **cả ba người**, không riêng Wilmore và Williams; Gorbunow không tính trong con số này) → lời: „Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.“ Cấm viết "die beiden" làm chủ ngữ của con số này | 1 | [NASA-25-034] |
| F33 | 22/09/2024: Suni Williams nhận quyền chỉ huy ISS (Expedition 72) từ Oleg Kononenko, lần thứ hai bà làm chỉ huy ISS; giữ tới 07/03/2025 | 1 | [NASA-ISSBLOG] |
| F34 | 30/01/2025: Williams và Wilmore đi bộ ngoài trạm (US EVA 92) 5 giờ 26 phút. Tổng EVA của Williams lên 62 giờ 6 phút qua 9 lần, vượt kỷ lục nữ của Peggy Whitson (60 giờ 21 phút) | 2+ | [NASA-ISSBLOG]; [NASA-BIO-SW] |
| F35 | Crew-10 tới 16/03/2025. Crew-9 tách ISS 05:05 UTC 18/03/2025 với Hague, Gorbunow, Wilmore, Williams; đáp biển ngoài khơi Tallahassee (Florida, vịnh Mexico, tiếng Đức „Golf von Mexiko“) **21:57 UTC 18/03/2025** (17:57 EDT); đàn cá heo bơi quanh khoang | 2+ | [NASA-25-034]; [NASA-YT] |
| F36 | **286 ngày** (khóa M2), **4.576 vòng quỹ đạo**, 121.347.491 dặm = **khoảng 195,3 triệu km** → lời: „286 Tage, 4.576 Erdumrundungen, rund 195 Millionen Kilometer“. Không tính tỉ lệ so với kế hoạch 8 ngày (khác phạm vi, khóa M2). Không phải kỷ lục Mỹ: Frank Rubio 371 ngày (2022-2023) | 2+ | [NASA-25-034]; [NASA-BIO-SW] |
| F37 | **24/11/2025**: sửa hợp đồng: số chuyến vận hành cam kết của Boeing từ 6 xuống 4 (2 chuyến còn lại thành tùy chọn); Starliner-1 đổi thành chuyến **chở hàng không người lái** | 1 | [NASA-CONTRACT-2025] |
| F37a | **Mốc CŨ, không dùng trong lời**: thông cáo 24/11/2025 ghi Starliner-1 sớm nhất **04/2026** (fact-check v1 xác nhận); mốc này đã trượt (xem F40). Nguồn 2024 ghi 2025/2026 có người: cũng không dùng (khóa M5) | 1 | [NASA-CONTRACT-2025] |
| F38 | **19/02/2026**: NASA công bố báo cáo PIT về CFT; Giám đốc NASA Jared Isaacman xếp sự cố CFT là **Type-A Mishap** (mức nặng nhất trong phân loại sự cố của NASA). Độ dày "hơn 300 trang" và ngưỡng thiệt hại "≥ 2 triệu USD" trong raw.md chưa đối chiếu → lời chỉ nói "die höchste Stufe der NASA-Unfallklassifizierung", không nêu số trang/ngưỡng | 1 ⚠ | [NASA-PIT-2026] |
| F39 | Báo cáo PIT (19/02/2026): nguyên nhân tổ chức: mục tiêu chương trình "phải có hai nhà cung cấp" đã chi phối quyết định kỹ thuật và vận hành, nhất là trong và ngay sau sứ mệnh (xem Q08) | 1 | [NASA-PIT-2026] |
| F40 | **Lịch cập nhật NASA/Boeing 2026** (thay mốc cũ 04/2026 ở F37a): Boeing sửa vách nhiệt trong doghouse và vật liệu/kết cấu gioăng van oxy hóa; **Starliner-1 không người lái, mục tiêu đầu năm 2027 (sớm nhất 01/2027)** (khóa M5) → lời: „nach heutigem Stand frühestens Anfang 2027, ohne Besatzung“. Chuyến chở người tiếp theo sớm nhất 2028 (chỉ nói "frühestens 2028", là kế hoạch, không phải chắc chắn). ISS dự kiến ngừng khoảng 2030 | 2+ | [NASA-CFT]; [NASA-ASAP] |
| F41 | Với cả hai, CFT/Crew-9 là chuyến bay vũ trụ cuối cùng của sự nghiệp | 2+ | [NASA-BIO-BW]; [NASA-BIO-SW] |
| F41a | Butch Wilmore nghỉ hưu khỏi NASA **08/2025**, sau **25 năm** ở NASA | 1 | [NASA-BIO-BW] |
| F41b | Suni Williams nghỉ hưu, **hiệu lực 27/12/2025**, NASA **công bố 01/2026**, sau **27 năm** ở NASA; tổng **608 ngày** trong vũ trụ qua 3 chuyến bay | 1 | [NASA-BIO-SW] |
| F42 | Columbus (phòng thí nghiệm ESA trên ISS) được điều hành 24/7 từ Columbus-Kontrollzentrum (Col-CC) của DLR ở Oberpfaffenhofen gần München (Bayern). Wilmore và Williams làm việc trong Columbus như mọi tổ bay ISS: raw.md không có danh sách thí nghiệm cụ thể → lời nói chung ("auch im europäischen Labor Columbus, betreut aus Oberpfaffenhofen"), không bịa thí nghiệm | 2+ (độc lập) | [DLR-COLCC]; [ESA-COL] |
| F43 | Tàu Orion (Artemis) dùng Module Dịch vụ châu Âu (ESM) do ESA cung cấp, nhà thầu chính Airbus, lắp ráp ở Bremen | 2+ | [ESA-ESM]; [ESA-ESM-PROP] |
| F44 | Mỗi ESM có 24 động cơ điều khiển tư thế 220 N do ArianeGroup làm ở Lampoldshausen (Baden-Württemberg); ESM bay Artemis I (khoảng 25,5 ngày) và hoạt động theo kế hoạch. **Sửa raw.md**: không viết "không một lỗi nhỏ" và không kết luận "Đức làm tốt hơn" (thiết kế, môi trường nhiệt khác hẳn Starliner) → lời chỉ đặt đối chiếu: cùng loại bộ phận, NASA giao cho châu Âu. Linh kiện từ Thụy Sĩ/Áo (Beyond Gravity, Magna Steyr) trong raw.md không có nguồn → không dùng | 2+ ⚠ | [ESA-ESM-PROP]; [ESA-ESM] |
| F45 | ESA bay phi hành gia lên ISS qua suất ghế đối tác của phía Mỹ (USOS); khi Boeing chưa chở người, toàn bộ suất phía Mỹ đi bằng Crew Dragon. Phi hành gia vùng DACH: Alexander Gerst, Matthias Maurer (Đức), Marco Sieber (Thụy Sĩ, đội ESA 2022); Carmen Possnig (Áo) thuộc **đội dự bị** ESA. "Nút thắt ghế" (Sitzplatz-Engpass) là **suy luận** của raw.md, không có văn bản ESA nói thẳng → lời chỉ dùng dạng đặt câu hỏi/nhận định có rào ("jeder Platz zählt"), không khẳng định ai mất suất | 1 ⚠ | [ESA-ASTRO] |
| F46 | Ulrich Walter (TU München, bay STS-55/D-2 năm 1993) có bình luận Starliner trên truyền thông Đức, nhưng raw.md **không có câu gốc, ngày, kênh** → **KHÔNG dùng** lời bình hay ý của Walter trong kịch bản cho tới khi có nguồn cụ thể (bài/đoạn phát sóng có ngày) | 1 ⚠ không dùng | [TUM-LRT] |

## Lời trích nguyên văn & O-Ton
Phụ đề DE dịch sát nghĩa (`title-thumbnail-rules.md` K9). Dòng `⚠`: đối chiếu băng/bài gốc từng chữ trước cổng kịch bản; không khớp thì chỉ dùng diễn giải, không ngoặc kép. Câu trích dài phải cắt theo A.8 (5-20 giây mỗi đoạn tiếng gốc). Dấu "..." trong nguyên văn = có lược bỏ; hai phần hai bên dấu "..." khi dựng là **hai đoạn cắt riêng**, không ghép như câu liền.

| Mã | Người nói · ngày · hoàn cảnh | Nguyên văn (EN) | Phụ đề DE | Mức | Nguồn · O-Ton |
|---|---|---|---|---|---|
| Q01 | Butch Wilmore (chỉ huy CFT) · 06/06/2024 · qua vô tuyến ngay sau khi ghép nối ISS | "Nice to be attached to the big city in the sky." | „Schön, an der großen Stadt am Himmel angedockt zu sein.“ | 2+ | [NASA-CFTBLOG]; [NASA-YT] · OT02 |
| Q02 | Butch Wilmore · phỏng vấn Eric Berger 04/2025 (nhắc lại lúc tiếp cận 06/06/2024) | **KHÔNG trích nguyên văn** (chưa mở bài gốc). Chỉ diễn giải theo tóm tắt phỏng vấn + PIT 19/02/2026: sau động cơ thứ hai, tàu chỉ còn chịu được đúng một lỗi nữa trước khi mất điều khiển 6 bậc tự do (single fault tolerance); phải miễn trừ luật bay để không phải rời trạm; rồi tạm mất điều khiển 6 bậc tự do (xem F16) | Diễn giải trong lời (không ngoặc kép, không chữ trích trên hình): „Später erzählt Wilmore: Nach dem zweiten Ausfall trennte sie nur noch ein einziger weiterer Fehler vom Verlust der Steuerung in allen sechs Freiheitsgraden. Um nicht von der Station wegzumüssen, musste eine Flugregel ausgesetzt werden.“ | 1 ⚠ diễn giải | [ARS] · không băng, không ngoặc kép |
| Q03 | Bill Nelson (Giám đốc NASA) · 24/08/2024 · họp báo JSC Houston | "Spaceflight is risky, even at its safest and even at its most routine. And a test flight, by nature, is neither safe nor routine. The decision to keep Butch and Suni aboard the International Space Station and bring Boeing's Starliner home uncrewed is the result of our commitment to safety: our core value and our North Star." (raw.md bỏ "even at its" và "And": theo băng họp báo) | „Raumfahrt ist riskant – selbst dann, wenn sie am sichersten und am meisten Routine ist. Und ein Testflug ist von Natur aus weder sicher noch Routine. Die Entscheidung, Butch und Suni an Bord der Internationalen Raumstation zu lassen und Boeings Starliner ohne Besatzung zurückzuholen, ist das Ergebnis unseres Bekenntnisses zur Sicherheit: unser Grundwert und unser Polarstern.“ | 2+ ⚠ | [NASA-24-103]; [NASA-YT] · OT03 (dùng câu 2 + câu 3, ≤ 20 s) |
| Q04 | Steve Stich (Commercial Crew Program Manager, NASA) · 24/08/2024 · cùng họp báo | "The bottom line relative to bringing Starliner back is there was just too much uncertainty in the prediction of the thrusters." | „Unterm Strich: Für die Rückkehr mit Starliner gab es einfach zu viel Unsicherheit in der Vorhersage der Triebwerke.“ | 1 ⚠ | [NASA-YT] (họp báo 24/08/2024; trang [NASA-24-103]) · OT03 |
| Q05 | Butch Wilmore · **phỏng vấn CNN *Anderson Cooper 360*, 13/02/2025**, từ ISS | "We don't feel abandoned, we don't feel stuck, we don't feel stranded... Help us change the narrative. Let's change it to prepared and committed." | „Wir fühlen uns nicht im Stich gelassen, nicht festgesteckt, nicht gestrandet … Helft uns, die Erzählung zu ändern. Ändern wir sie in: vorbereitet und entschlossen.“ | 1 ⚠ | [CNN-AC360] · **KHÔNG phải Public Domain NASA: CẤM dùng làm băng [O-TON]**, cấm dùng hình CNN; chỉ trích chữ ngắn / diễn giải, lời đọc dẫn nguồn („in einem Interview mit dem US-Sender CNN“), không chữ nguồn trên hình (luật cứng 14) |
| Q06 | Suni Williams · 13/09/2024 · họp báo trực tuyến từ ISS, một tuần sau khi Starliner về không người | "This is my happy place. I love being up here in space." | „Das ist mein Glücksort. Ich liebe es, hier oben im All zu sein.“ | 2+ | [NASA-ISSBLOG]; [NASA-YT] · O-Ton (họp báo 13/09/2024) |
| Q07 | Butch Wilmore · **31/03/2025** · họp báo hậu sứ mệnh Crew-9, NASA Johnson Space Center, Houston | "I'll start with me. There were questions that I, as the commander of the spacecraft, that I should have asked, and I did not. At the time I didn't know I needed to, and maybe you could call that hindsight, but I'll start and point the finger and I'll blame me. I could have asked some questions and the answers to those questions could have turned the tide. ... Responsibility with Boeing? Yes. Responsibility with NASA? Yes. All the way up and down the chain. We all are responsible. We all own this." | „Ich fange bei mir an. Es gab Fragen, die ich als Kommandant des Raumschiffs hätte stellen sollen – und ich habe sie nicht gestellt. Damals wusste ich nicht, dass ich sie stellen musste, vielleicht nennt man das Weisheit im Nachhinein. Aber ich fange an, zeige mit dem Finger auf mich und gebe mir selbst die Schuld. Ich hätte Fragen stellen können, und die Antworten darauf hätten das Blatt wenden können. … Verantwortung bei Boeing? Ja. Verantwortung bei der NASA? Ja. Die ganze Kette rauf und runter. Wir alle sind verantwortlich. Wir alle tragen das.“ | 2+ ⚠ (băng) | [NASA-CREW9]; [NASA-YT] · O-Ton OT06b (băng họp báo NASA, PD): người chạy máy tìm mốc giây, nghe đối chiếu từng chữ để căn phụ đề. **Cấm** dựng lại chuỗi hỏi-đáp „Hat Boeing versagt? Ja … Habe ich versagt? Ja“ và cấm gán câu „Ich habe versagt“ cho Wilmore |
| Q08 | Jared Isaacman (Giám đốc NASA) · 19/02/2026 · thông cáo công bố báo cáo PIT | "While Boeing built Starliner, NASA accepted it and launched two astronauts to space... Beyond technical issues, it is clear that NASA permitted overarching programmatic objectives of having two providers capable of transporting astronauts to-and-from orbit, influence engineering and operational decisions, especially during and immediately after the mission. We are correcting those mistakes." | „Boeing hat Starliner gebaut – aber die NASA hat ihn abgenommen und zwei Astronauten ins All geschickt … Über die technischen Probleme hinaus ist klar: Die NASA hat zugelassen, dass das übergeordnete Programmziel, zwei Anbieter für den Flug in den Orbit und zurück zu haben, technische und operative Entscheidungen beeinflusst hat – besonders während und unmittelbar nach der Mission. Wir korrigieren diese Fehler.“ | 1 | [NASA-PIT-2026] · văn bản: trích bằng chữ trên hình (rút 1-2 câu) hoặc lời kể; O-Ton chỉ khi có video họp báo PD |

**Băng tiếng gốc (O-Ton, Public Domain NASA; khai ở `oton.yaml` bước 2a):**

| Mã | Khoảnh khắc | Câu nghe được (EN) → phụ đề DE | Mốc theo raw.md (người chạy máy đo lại) | Nguồn |
|---|---|---|---|---|
| OT01 | Phóng Atlas V N22, 05/06/2024 14:52:15 UTC | Lời bình phóng / tổ bay; chỉ dùng câu nghe rõ trên băng (raw.md ghi "Let's put some fire in this rocket", "Go Atlas, Go Centaur, Go Starliner": ⚠ đối chiếu băng) | luồng phát sóng ~03:59:10-04:00:30 | [NASA-YT] |
| OT02 | Ghép nối 06/06/2024 17:34 UTC | = Q01 | video "Starliner Docks to Station" ~00:45-01:35 | [NASA-YT]; [NASA-CFTBLOG] |
| OT03 | Họp báo 24/08/2024 | = Q03, Q04 | Nelson ~00:01:15-00:03:10 | [NASA-YT] |
| OT04 | Tiếng "sonar" 31/08/2024 | Wilmore: "There's a strange noise coming through the speaker… I don't know what's making it." → „Aus dem Lautsprecher kommt ein seltsames Geräusch … Ich weiß nicht, woher es kommt.“ · Houston: "It was kind of like a pulsing noise, almost like a sonar ping." → „Eine Art pulsierendes Geräusch, fast wie ein Sonar-Ping.“ ⚠ đối chiếu băng loop gốc; chỉ dùng bản thu NASA, không bản lồng nhạc của đài | đoạn trao đổi ~1:35 | [NASA-YT]; [NASA-CFTBLOG] |
| OT05 | Tách trạm 06/09/2024 22:04 UTC & chạm đất 07/09/2024 04:01:35 UTC | Williams: "She is on her way home…" → „Sie ist auf dem Weg nach Hause …“ · "Touchdown, Calypso" ⚠ đối chiếu băng | phát sóng tách trạm / hạ cánh | [NASA-YT]; [NASA-24-111] |
| OT06 | Đáp biển Crew-9 18/03/2025 21:57 UTC | câu xác nhận đáp biển trên luồng NASA (⚠ nguyên văn theo băng) → „Splashdown bestätigt – willkommen zu Hause, Crew-9.“ | luồng đáp biển | [NASA-YT]; [NASA-25-034] |
| OT06b | Họp báo hậu sứ mệnh Crew-9, 31/03/2025, JSC | **Chỉ Q07** (Q05 là CNN, không PD, không thuộc băng này). Cắt theo A.8 thành 2 đoạn ≤ 20 s: đoạn A "I'll start with me. There were questions … and I did not." (có thể kéo tới "… I'll blame me."); đoạn B "Responsibility with Boeing? Yes. … We all own this." ⚠ đo mốc giây và đối chiếu từng chữ trên băng | ~00:05:00-00:18:00 (đo lại) | [NASA-YT]; [NASA-CREW9] |

## Thực thể
Tên đúng như trong kịch bản Đức | loại. **Dạng gạch đầu dòng là bắt buộc**: `coverage.entities()` chỉ đọc dòng `- Tên | loại` (regex `^\s*[-*]\s*…\|`), không đọc dòng bảng `| … |`. Tên người (loại `người`) được nhắc trong kịch bản cần ảnh chân dung `P0x` trong `footage.yaml` (V9). Phi hành gia Roscosmos dùng dạng Đức „Alexander Gorbunow“ (dạng NASA: Aleksandr Gorbunov; xem F31).
- Butch Wilmore | người
- Suni Williams | người
- Bill Nelson | người
- Steve Stich | người
- Jared Isaacman | người
- Nick Hague | người
- Alexander Gorbunow | người
- Zena Cardman | người
- Stephanie Wilson | người
- Oleg Kononenko | người
- Peggy Whitson | người
- Frank Rubio | người
- Gordon Cooper | người
- Jacques-Yves Cousteau | người
- Alexander Gerst | người
- Matthias Maurer | người
- Marco Sieber | người
- Carmen Possnig | người
- Cape Canaveral | nơi
- Florida | nơi
- Houston | nơi
- White Sands | nơi
- New Mexico | nơi
- Tallahassee | nơi
- Golf von Mexiko | nơi
- Pazifik | nơi
- Oberpfaffenhofen | nơi
- München | nơi
- Bayern | nơi
- Bremen | nơi
- Lampoldshausen | nơi
- Baden-Württemberg | nơi
- Starliner | tàu
- Calypso | tàu
- Crew Dragon | tàu
- Endeavour | tàu
- Freedom | tàu
- ISS | tàu
- Harmony | tàu
- Columbus | tàu
- Atlas V | tàu
- Centaur | tàu
- Orion | tàu
- Cygnus | tàu
- Progress | tàu
- Mercury-Atlas 9 | sự việc
- OFT-1 | sự việc
- OFT-2 | sự việc
- Crew Flight Test | sự việc
- Crew-8 | sự việc
- Crew-9 | sự việc
- Crew-10 | sự việc
- Expedition 72 | sự việc
- Starliner-1 | sự việc
- Artemis I | sự việc
- Challenger | sự việc
- Columbia | sự việc
- Doghouse | vật
- Teflon | vật
- Helium | vật
- NASA | tổ chức
- Boeing | tổ chức
- SpaceX | tổ chức
- ULA | tổ chức
- Aerojet Rocketdyne | tổ chức
- Roscosmos | tổ chức
- ESA | tổ chức
- DLR | tổ chức
- Airbus | tổ chức
- ArianeGroup | tổ chức
- Ars Technica | tổ chức
- CNN | tổ chức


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

## Sổ tay A (kịch bản)
## A. Kịch bản

### A.1 Điều cần đạt trước khi chạy TTS
1. Không xin đăng ký, like, bấm chuông trong 0–30 giây đầu và cấm xin sub thô (`CTA Standard v6.0`, xem A.12; với tập cũ trước `cta_v6.from` giữ mốc cấm 2 phút đầu). **[S]** Bản chép thua 3k xin đăng ký ở 1:21 kiểu sáo rỗng.
2. Xưng hô:
   - Mặc định kể ngôi thứ ba.
   - Gọi thẳng người xem bằng "ihr" (các bạn) 1-3 lần mỗi tập.
   - Không xưng "Sie" (ngài). **[D]** 10/10 video thắng không xưng "Sie".
3. Không lặp chương, không kể cùng một chuyện hai lần. **[S]**
4. Bản địa hóa: hệ mét, °C, km/h, tên riêng đọc đúng (thử TTS trước).
5. Tiêu đề hứa gì thì trả bằng một điều cụ thể trước mốc 75%. Con số trên tiêu đề phải xuất hiện trong 60 giây đầu.
6. Câu đầu tiên đặt người xem vào giữa một cảnh. Không chào, không "Willkommen".
7. **Khuôn câu của đối thủ cấm chép** (thuộc hiến pháp Điều 3 mục 8), kể cả khi thay vài chữ:
   - "Damit hätte die Geschichte enden können." (Câu chuyện đáng lẽ đã có thể kết thúc ở đây.)
   - "Und damit sind wir wieder bei der Szene vom Anfang." (Và thế là ta quay lại cảnh lúc đầu.)
   - "Und ganz ehrlich…" (Và thật lòng mà nói…)
   - "[X] ist nicht hier, weil … [X] ist hier, weil …" ([X] ở đây không phải vì…, mà vì…)
   - "ein Name, den in Deutschland kaum jemand kennt" (một cái tên ở Đức hầu như không ai biết)
   - "Die eigentliche Frage war also nicht mehr …, sondern …" (câu hỏi thật không còn là…, mà là…)
   - Các khuôn tiêu đề trong `title-thumbnail-rules.md` 2.1 mục 9.
8. Câu sáo bị cấm (giọng kênh giật tít):
   - "Doch dann geschah etwas Unglaubliches" (rồi chuyện khó tin xảy ra).
   - "Was dann passierte, ist unfassbar" (điều xảy ra sau đó không thể tin nổi).
   - "Die Antwort wird euch schockieren" (câu trả lời sẽ khiến các bạn sốc).
   - "Bleibt bis zum Ende dran" (hãy xem đến cuối).

### A.2 Bản sắc giọng: khác Sternenakte ở đâu
Giọng mặc định là giọng **người dẫn một cuộc điều tra điềm tĩnh**, đưa người xem tới gần các nhân chứng (tiếng gốc, tài liệu gốc, người trong cuộc).

| | Sternenakte (tham chiếu tay nghề) | Raumzeugen |
|---|---|---|
| Nhân vật trung tâm | Con vật, đồ vật dễ thương | Con người ra quyết định dưới áp lực |
| Chứng cứ | Lời kể lại, ảnh | Tiếng gốc, tài liệu gốc, trích có nguồn |
| Sắc thái | Ấm, tinh nghịch | Ấm, chính xác, tiết chế. Hài rất ít |
| Điểm nhấn kết | Hình ảnh thơ | Một câu nói thật, hoặc một hệ quả còn thấy hôm nay |

### A.3 Giọng văn: tay nghề từng câu
Lấy từ video nhiều view nhất của Sternenakte: "Spinne ins All" (con nhện lên vũ trụ), 679k view. Số đo ở `style-reference-spinne.md`.

| # | Mặc định | Khoảng tham chiếu |
|---|---|---|
| 1 | Thì hiện tại kể chuyện (Präsens) cho diễn biến. Quá khứ cho đánh giá, phân tích, hậu chuyện | Video Nhện kể diễn biến ở Präsens suốt, kể cả đoạn năm 2011 |
| 2 | Nhịp câu (L1, A.13) | TB 10–14 chữ ngoài khối thời gian thực. Câu ≤ 5 chữ ≤ 15%, đứng sau câu dài hơn (khuyến nghị ≥ 10 chữ). ≤ 1 câu > 22 chữ/chương. Độ đan xen CV khoảng ≥ 0,35 chỉ là số đo, không phải chỉ tiêu |
| 3 | Câu thông tin, rồi câu cụt chốt lại | ≤ 1 câu chốt mỗi đoạn, không 2 đoạn liền nhau ("Sie tut es nicht.") |
| 4 | Bộ ba: liệt kê ba vế để tạo nhịp | Bộ ba chỉ khi 3 vế là 3 vật thấy trên hình. Tính vào ngân sách L3. *Kein…×3* ≤ 1/tập |
| 5 | Điệp khúc: một vế ngắn lặp ở 2 chỗ, gắn với nhân vật. Tối đa 1 điệp khúc mỗi đơn vị câu chuyện | "…Judith schon." (…Judith thì có.) |
| 6 | Nhân vật có tên, có vai. Gọi tên thay đại từ. Người đã mất thì gọi tên thật, không đặt biệt danh | Tên nhân vật chính xuất hiện đều suốt tập |
| 7 | So sánh đời thường | **Đúng 1** so sánh có F-id mỗi khái niệm kỹ thuật. Không giải thích lại |
| 8 | Con số ít mà đắt (L2) | 1 số chủ + hệ quả mỗi đoạn. ≤ 2 số/đoạn và ≤ 2 số/câu. Cặp quy đổi đơn vị tính là 1 |
| 9 | Hài khô, rất ít. Đề thảm họa: tối đa 1-2 chỗ và chỉ trước biến cố. Không bao giờ hài ở đoạn có nạn nhân | Nhện có 4-5 chỗ trong 12 phút. Raumzeugen ít hơn |
| 10 | Giọng nói, không phải giọng văn viết | Mở bằng liên từ (*Und, Doch, Aber, Dann, Also, Denn, Oder*) ≤ 12% câu, không 2 câu liền, không dùng làm khuôn móc. Lời bình của người kể 2-3 lần mỗi tập |

### A.4 Khung tập theo độ dài
**Chọn nhóm độ dài** (hiến pháp Điều 7). Đề quyết định độ dài, ghi trong phiếu đề xuất:
| Nhóm | Hợp với | Thang câu hỏi | Chương | Số chữ (130 chữ/phút, trừ phần không lời) |
|---|---|---|---|---|
| **15-20 phút** | Một thí nghiệm, một chi tiết lạ, một quyết định, sóng nóng cần làm nhanh | 4-5 bậc, 1-2 đơn vị câu chuyện | 6-8 chương | 15 phút: khoảng 1.650 chữ; 18 phút: khoảng 2.050; 20 phút: khoảng 2.300 (trừ khoảng 2 phút) |
| **22-26 phút (chuẩn)** | Một sự cố có nhân vật, có điều tra, có hệ quả | 6-7 bậc, 2-3 đơn vị | 8-10 chương | 22 phút: khoảng 2.550; 24 phút: khoảng 2.850; 26 phút: khoảng 3.100 (trừ 2-2,5 phút) |
| **27-30 phút** | Chuyện lớn, kho tư liệu rất dày, nhiều tầng | 8-9 bậc, 3 đơn vị | 10-11 chương | 27 phút: khoảng 3.200; 30 phút: khoảng 3.600 (trừ 2-2,5 phút) |

**[S]** Căn cứ chọn mức chuẩn:
- Trong mẫu khoảng 400 video của 13 kênh, nhóm 24-31 phút có view gấp 1,27-1,36 lần trung vị của kênh, cao nhất các nhóm.
- Trong cùng kênh lớn, video 20-35 phút hơn video 12-20 phút khoảng 1,4 lần.
- Hit lớn nhất của ngách (Nhện, Leonov, Venera) dài 9-13 phút, đến từ kênh lớn hoặc ăn đúng sóng. Vì vậy chuyện nhỏ, lạ vẫn có chỗ ở nhóm 15-20 phút.
- Mẫu nhỏ và lẫn yếu tố đề tài. Sau khoảng 8-10 tập, so tổng giờ xem và view/ngày theo nhóm (mục E) rồi chỉnh lại mức chuẩn.

**Khung nhóm 15-20 phút**: dựa trên khung video Nhện (một đơn vị câu chuyện 12 phút), kéo rộng thêm một đơn vị ngắn hoặc nhiều chương bối cảnh hơn.
- Mốc theo % giữ như bảng dưới, gộp "Đơn vị 3: ý nghĩa" vào phần hậu chuyện.
- Kết thúc giả 1-2 lần. Câu hỏi thật 4-6 câu. Hook ngắn (30-60 giây).

Phần còn lại của A.4 tả **khung dài**, dùng cho nhóm chuẩn và nhóm dài. Bảng mốc tính cho bản 27 phút; với bản 22-26 phút thì giữ nguyên % và đổi ra phút.
Ghép hai nguồn:
- **Tay nghề từng câu và nhịp nhỏ** lấy từ video Nhện.
- **Khung lớn** lấy từ các video dài thắng. Gần với kênh mình nhất là **Challenger của Akte Ernstfall** (31:42, tư liệu NASA/NARA, 14 chương có tên, 51k view). Thêm Apollo 40 phút của Kosmos Archiv (71,5k và 49,8k).

**Thang câu hỏi.** Mỗi tập có một câu hỏi lớn, chia thành nhiều bậc: **4-5 bậc** ở nhóm 15-20 phút, **6-7** ở nhóm chuẩn, **8-9** ở nhóm dài (**[T]**).
- Mỗi bậc được trả lời thì mở ra bậc sau, lớn hơn bậc trước.
- Video Nhện có 4 bậc trong 12 phút.
- Video Challenger đi từ "cô ấy là ai" → "vì sao không ai thấy" → "các kỹ sư tìm thấy gì" → "họ có biết mình ngồi trên cái gì không".

Viết thang câu hỏi trước khi viết lời, ghi ở đầu kịch bản.

**Chương.** Số chương theo bảng nhóm độ dài ở trên, **trung bình 2,5-3 phút mỗi chương**, có tên ngắn và cụ thể ("Eis in Florida", tức băng ở Florida).
- **[S]** Challenger có 14 chương, trung bình khoảng 2:15 mỗi chương.
- Mỗi chương thường là một bậc câu hỏi hoặc một bước diễn biến, kết bằng **một câu móc cụ thể**. **[D]** 9/10 video thắng có câu móc cuối chương khoảng 2-3,5 phút một lần; Challenger có khoảng 10 lần trong 31 phút.

**Các mốc của một tập 27 phút.** Đây là khung mặc định, các mốc nối tiếp nhau đủ 100%. Dời mốc theo kiểu cấu trúc ở A.6. Phần cơ chế và chương DACH **nằm bên trong** các đơn vị, không cộng thêm.
| Mốc | % (phút ở bản 27) | Việc phải có | Căn cứ |
|---|---|---|---|
| Mở giữa cảnh | 0-3% (0:00-0:50) | Präsens. Một con số hoặc khoảnh khắc gây sốc. Nơi chốn, người hoặc vật trung tâm. **Cài chi tiết #1** | Challenger: "73 giây", cài ngày của bản ghi nhớ (2%). Nhện: 47 giây |
| Đảo khung, câu hỏi lớn | 3-8% (0:50-2:10) | Chuyển sang người và lý do đứng sau. Nêu câu hỏi lớn, hoặc 3 câu hỏi tập sẽ trả lời. **Không** có câu nói rõ giọng tổng hợp (từ E002, Sếp chốt 2026-12-05) | Nhện ở khoảng 13%. Apollo đưa ra 5 câu hỏi trong 2 phút đầu |
| Con người và bối cảnh | 8-22% (2:10-6:00) | 1-3 nhân vật, mỗi người một chi tiết đời thường. **Cài chi tiết #2** | Challenger: tổ bay, mỗi người một chi tiết, cài "ô cửa sổ" (14%) |
| Đơn vị 1: biến cố hoặc diễn biến chính | 22-37% (6:00-10:00) | Kể theo từng giây, từng bước. Cơ chế (so sánh đời thường) chen vào nơi cần. Kết bằng **kết thúc giả** hoặc một câu hỏi mới | Challenger: vụ nổ ở 31%; vòng chữ O "phồng như quả bóng" |
| Đơn vị 2: điều tra, hồi tưởng | 37-63% (10:00-17:00) | Lần theo những cảnh báo và quyết định. Chương DACH chỉ khi đẩy chuyện (L7); cấm trong ~60 s sau cao trào (tập DACH-core: khai `dach_core: true`). **Trả cài #1**. Kết bằng một kết thúc giả mở sang đỉnh | Challenger trả ngày của bản ghi nhớ ở 54%; Spacelab D1, Oberpfaffenhofen |
| Đỉnh hoặc lật lớn | 63-75% (17:00-20:15) | Khoảnh khắc quyết định, có chứng cứ (ưu tiên tiếng gốc). Mở ra điều người xem từng tin. Hợp chỗ để dùng "ihr" | **[D]** 7/10 video thắng lật trong khoảng 50-80%. Challenger 71%, Apollo 75% |
| Hệ quả, cái giá con người | 75-85% (20:15-23:00) | Kể ngắn, tôn trọng. Gỡ huyền thoại #2. **Trả cài #2** | Challenger: gỡ "nổ như bom", trả "ô cửa sổ" |
| Đơn vị 3: ý nghĩa | 85-94% (23:00-25:20) | Điều tra, phát hiện sau đó, người còn sống hôm nay | Thí nghiệm cốc nước đá của Feynman ở 86% |
| Hậu chuyện | 94-96% (25:20-25:55) | Đến hôm nay | Challenger: Barbara Morgan bay năm 2007 |
| Kết | 96-100% (25:55-27:00) | Lời kết dưới 30 giây, chậm lại, quay về hình ảnh mở đầu. Tiếp theo là màn hình kết (từ E003 bỏ màn hình ghi nguồn) (khoảng 20-30 giây), đã tính trong phần 2-2,5 phút không lời khi tính số chữ | Challenger kết bằng tờ ghi nhớ "đã viết, đã đọc, rồi cất vào hồ sơ" |

**Hook: hai cách mặc định.**
- **Ngắn** (30-60 giây): mở giữa cảnh, kết bằng một nhận định hoặc lời hứa. Hợp với đề một sự kiện. Challenger 37 giây, Nhện 47 giây.
- **Dài** (95-140 giây): liệt kê nhiều điều lạ rồi đưa 3-5 câu hỏi. Hợp với đề lớn nhiều tầng như Apollo. **[S]** Video Apollo thắng của Kosmos Archiv có hook 95-135 giây. Khi dùng hook dài, mốc "đảo khung" dời tới khoảng 2:20-3:00.

**Móc hiện tại.** **[D]** 8/10 video thắng có một trong các móc sau:
- Mốc kỷ niệm.
- Chương trình đang chạy (Artemis).
- "Đồng hồ người còn sống" ("chỉ còn 4 người, đều ngoài 90").

**Số chữ.** Tính ở khoảng 130 chữ/phút, đã gồm khoảng nghỉ (Konrad đo ngày 2026-12-04, `docs/voice-konrad.md`). Trừ khoảng 2-2,5 phút cho tiếng gốc, màn hình kết. Tập dùng nhiều tiếng gốc hơn thì giảm số chữ tương ứng.
- **[S]** Nhện đọc 126 chữ/phút, Challenger khoảng 145. Kênh AI đọc 160-170 chữ/phút bị chê "lải nhải".
- 25 phút: khoảng 2.950 chữ. 27 phút: khoảng 3.200. 30 phút: khoảng 3.600. `script_check.py` ước độ dài theo tốc độ này.

**Đề thiếu chất liệu**: số bậc câu hỏi hoặc tư liệu không đủ cho nhóm đã chọn thì Opus tự chuyển xuống nhóm ngắn hơn (hiến pháp Điều 7). Nhóm 15-20 phút vẫn không đủ khoảng 75% tư liệu thật thì trả đề về Sếp. Không kể chậm để kéo dài.

### A.5 Nhịp giữ chân
| Thiết bị | Mặc định cho khung dài (nhóm 15-20 phút: giảm theo tỉ lệ) | Căn cứ |
|---|---|---|
| **Cú rẽ nhỏ** | Cú rẽ = thông tin hoặc hệ quả mới, khoảng 30–90 giây một cú. Đo bằng nội dung, không bằng từ nối *Doch/Aber* hay `[RẼ]` | A.13 (v1.5) |
| **Câu móc cuối chương** | Mỗi chương một câu, cụ thể, luân phiên 3 kiểu (L5) | Challenger khoảng 10 câu trong 31 phút |
| **Câu hỏi thật** (có dấu "?") | Chỉ tính câu treo ≥ 30 s (DE ≈ 65 từ). Câu hỏi Nhịp 2 không tính. ≤ 2 câu/chương ngoài Cold Open (L4) | A.13 (v1.5) |
| **Vòng mở bằng câu khẳng định** | Ưu tiên hơn câu hỏi | Nhện |
| **Kết thúc giả** | 2-4 lần, đề thảm họa tối đa 2 lần **[T]** | Nhện 1 lần nói thẳng, 2 chỗ ngắt tương tự |
| **Cài trước, trả sau** | 1-2 cặp | Challenger 2 cặp, video NASA không quay lại 2 cặp |
| **Gỡ huyền thoại** | 1-2 lần khi đề có huyền thoại thật. Không tự dựng huyền thoại để gỡ | **[D]** 7/10 video thắng |
| **Đổi sắc thái cảm xúc** | Khoảng 1-2 phút một lần | Nhện |
| **Khoảng lặng** | 1-1,5 giây sau cú lật và trước câu kết | |

### A.6 Kiểu cấu trúc: thực đơn, không phải khuôn
Mặc định: hai tập liền nhau dùng hai kiểu khác nhau. Được tạo kiểu mới (K5, K6…); ghi vào đây khi đã dùng.

| Kiểu | Hợp với | Xương sống | Mốc dời so với A.4 |
|---|---|---|---|
| **K1 Đếm ngược** | Thảm họa | Phút trước biến cố → biến cố → điều tra những cảnh báo bị bỏ qua → điều đã thay đổi | Biến cố sớm (25-35%), lật ở phần điều tra. Hài tối đa 1-2 chỗ, chỉ trước biến cố |
| **K2 Giải cứu** | Suýt hỏng (Apollo 13, Gemini 8, cứu Skylab) | Sự cố → 3-4 vấn đề nối tiếp, mỗi vấn đề một lời giải → lời giải cuối → người trong cuộc hôm nay | Mỗi vấn đề là một bậc câu hỏi. Đỉnh ở lời giải cuối |
| **K3 Câu hỏi lớn** | Chuyện vì sao, thí nghiệm lạ | Câu hỏi → các bậc câu hỏi lớn dần → câu trả lời thật → điều nó nói về thế giới của người xem | Giống video Nhện nhất, nên soát kỹ A.1 mục 7 |
| **K4 Chân dung** | Con người, góc DACH | Một khoảnh khắc của nhân vật → đời trước sứ mệnh → sứ mệnh → biến cố → người đó sau này | Thang câu hỏi xoay quanh lựa chọn của nhân vật |

### A.7 Đoạn mẫu giọng Raumzeugen
Kiểu K2, đề Apollo 13, khoảng 50 giây. Đoạn này viết để minh họa giọng; **phải kiểm dữ kiện trong `facts.md` trước khi dùng thật**.

> Montagabend in Houston, der 13. April 1970. Apollo 13 ist seit fast 56 Stunden unterwegs. Die Erde liegt mehr als 300.000 Kilometer hinter ihr. Die Crew hat gerade eine Fernsehübertragung beendet. Kaum ein Sender hat sie gezeigt. Der Flug zum Mond ist Routine geworden. Dann kommt aus Houston eine kleine Bitte. Jack Swigert soll die Tanks umrühren. Er legt die Schalter um. Eineinhalb Minuten lang passiert nichts. Dann ein Knall. Das Raumschiff ruckt. Auf den Anzeigen fällt ein Wert nach dem anderen. Swigert funkt nach unten.
> `[O-TON: Apollo 13 Air-to-Ground, Swigert | DE: „Okay, Houston, wir hatten hier ein Problem."]`
> Im Raumschiff sitzen drei Männer, und ihr Sauerstoff entweicht ins All. Bis nach Hause sind es fast vier Tage.

Dịch ý: Tối thứ Hai theo giờ Houston, 13/4/1970. Apollo 13 đã bay gần 56 giờ, Trái Đất đã ở xa phía sau hơn 300.000 km. Tổ bay vừa xong một buổi truyền hình mà hầu như không đài nào phát, vì bay lên Mặt Trăng đã thành chuyện thường. Rồi Houston nhờ một việc nhỏ: Jack Swigert khuấy các bình chứa. Anh gạt công tắc. Một phút rưỡi không có gì. Rồi một tiếng nổ. Con tàu giật mạnh. Trên màn hình, chỉ số này đến chỉ số khác tụt xuống. Swigert gọi về mặt đất. *(tiếng gốc: "Okay, Houston, chúng tôi vừa gặp sự cố ở đây.")* Trong tàu có ba người, oxy của họ đang thoát ra không gian. Còn gần bốn ngày mới về tới nhà.

### A.8 Viết quanh tiếng gốc
- Đánh dấu trong kịch bản: `[O-TON: nguồn, mốc giờ | phụ đề DE: "…"]`.
- Trước đoạn tiếng gốc: nói ai đang nói, trong hoàn cảnh nào.
- Sau đoạn tiếng gốc: **1 câu** hệ quả hoặc ý nghĩa, không diễn lại / dịch lại lời trích.
- Tiếng gốc là "nhân chứng" của kênh. Dùng ở chỗ trả lời một bậc câu hỏi hoặc ở cú lật.
- **Tiếng gốc sớm** (bài học E001, sổ lỗi 43): trong 6 phút đầu có ít nhất 1-2 đoạn tiếng gốc hoặc lời nhân chứng có nguồn (băng, phỏng vấn, biên bản). Không để đoạn mở toàn lời kể biên niên.
- **Mật độ tiếng gốc** (một chuẩn duy nhất, dùng chung với B.2): khoảng 2,5-3 phút một đoạn, mỗi đoạn 5-20 giây, có phụ đề tiếng Đức dịch sát nghĩa (`title-thumbnail-rules.md` K9). Theo nhóm độ dài: 15-20 phút có 4-6 đoạn; 22-26 phút có 6-9 đoạn; 27-30 phút có 8-11 đoạn. Tập thiếu băng gốc thì ít hơn.
- Không phát âm thanh lúc tổ bay tử nạn (hiến pháp Điều 3 mục 5). Được nói rằng băng đó tồn tại, và trích 1 câu ngắn bằng phụ đề nếu thật cần, kèm nguồn.

### A.9 Kiểm tự động trước khi chạy TTS
Chạy script đo trên kịch bản tiếng Đức, ghi kết quả vào nhật ký tập. Từ `storytelling_v15.from` (DE E013+, EN E002+), số đo nhịp nằm ở mục **Storytelling v1.5** (`storytelling_v15.py`); **số đo không phải điểm cộng** (0 `errs` mới, chỉ `warns` + `info`):
- Độ dài câu trung bình, CV, % câu ≤ 5 chữ, câu quá dài, mở liên từ, mốc ngày lịch / mở ngày, ngân sách L3, vùng thời gian thực (mục `## Storytelling v1.5`).
- Có xưng "Sie" không. Có câu sáo hay khuôn cấm (A.1 mục 7-8) không.
- Có đơn vị Mỹ không: "Meilen", "Fuß", "Zoll", "Fahrenheit", "Pfund" (dặm, feet, inch, độ F, pound). Có thì đổi sang hệ mét.
- Không có câu nào báo AI trong lời đọc: giọng tổng hợp, ảnh AI (từ E002, hiến pháp Điều 3 mục 9).
- Lặp chương, và lời hứa của tiêu đề đã được trả trước 75% chưa. Hai mục này kiểm trên toàn kịch bản.

### A.10 Viết về cái chết và đề dính Quốc xã
Phần chi tiết của hiến pháp Điều 3 mục 5 và 6:
- **Từ ngữ**: dùng "Unglück", "Tragödie" (tai nạn, bi kịch), "die letzten Minuten" (những phút cuối). Không tả thi thể. Không dùng cảnh nổ cận làm điểm nhấn.
- **Độ dài**: đoạn kể sự mất mát 30-60 giây, toàn dữ kiện có nguồn, không nhạc bi. Kết đoạn bằng một hình ảnh dịu. Đây là cách video Nhện và video Challenger làm.
- **60 giây đầu** không mô tả chi tiết cái chết (lý do quảng cáo, mục F).
- **Đề dính Quốc xã**:
  - Nói rõ lao động cưỡng bức ở Mittelbau-Dora, việc von Braun là đảng viên NSDAP và SS.
  - Không gọi von Braun là "Genie" (thiên tài).
  - Tiêu đề theo `title-thumbnail-rules.md` 2.1 mục 8.
  - Mẫu tham khảo: video Apollo 40 phút của Kosmos Archiv kể von Braun kèm phê phán rõ ràng.

### A.11 Bản giao cho dựng
- Mỗi kịch bản có bản lược tiếng Việt (`script.vi.md`) cho Sếp đọc, không chặn tiến độ (`docs/pipeline.md` mục 0).
- Đầu kịch bản ghi:
  - Kiểu cấu trúc.
  - Thang câu hỏi.
  - Các cặp cài trước và trả sau.
  - "Điều mới" của tập.
  - Thí nghiệm (nếu có).
- File kịch bản chia theo chương, mỗi câu một dòng, đoạn văn cách nhau một dòng trống (mỗi đoạn là một lượt TTS). Có các dòng `[O-TON …]`, `[PAUSE 1.5s]`, `[KAPITEL: Tên]`, `[RẼ]`.
- Từ điển phát âm cho viết tắt: ESA đọc "E-S-A", NSDAP đọc từng chữ. Cắt lượt TTS theo đoạn văn (dòng trống).
- Comment `<!-- cast: … -->`, `<!-- echtzeit -->`, `<!-- cta2 -->` là **tùy chọn**; máy `storytelling_v15.py` tự nhận tên từ `facts.md`/`brief.md`/`promise.md`, tự nhận vùng thời gian thực và tự nhận Nhịp 2.

### A.12 Mở, giọng thật, và Bộ luật CTA 3 Nhịp Chuẩn Mới (`CTA Standard v6.0`, Sếp duyệt 2026-12-16)
Căn cứ: quyết định Sếp duyệt 2026-12-16 (`space-studio-core v1.4.0`, thay bộ 3 CTA v5.8 và bộ 4 CTA cũ). Áp từ tập mở sau theo luật cứng 17 (`core/config.yaml cta_v6.from`: DE từ **E013+**, EN từ **E001+**; các tập E008–E012 đang chạy/đã mở giữ v5.8 cũ). Máy: `script_check.py`.
1. **30 giây đầu**: khi đã có số giữ chân 30 giây của E001 (Analytics), lấy E001 làm chuẩn: brief ghi 30 giây đầu tập mới so với E001 ở điểm nào (hình mở, câu hỏi lớn, nhịp cắt), và vì sao giữ chân sẽ không kém. Chưa có số thì ghi "chưa có số E001".
2. **Lượt nghe mù "độ thật" giọng AI** (cổng giọng, skill `giong`; tờ luật `review-brief.md` mục Giọng): nghe như người bản ngữ không biết đây là giọng tổng hợp; soi phát âm từ ghép và thuật ngữ (nhấn đúng âm tiết), câu sáo kiểu dịch máy. Đoạn nghe "máy" mà có băng radio gốc thì **ưu tiên băng radio gốc có phụ đề** (`[O-TON]`) thay vì đọc lại.
- **Nguyên tắc cốt lõi `100% Native Spoken Documentary` (Sếp chốt 2026-12-16, `space-studio-core v1.4.0`, áp cho TOÀN BỘ kịch bản & cả 3 nhịp CTA mới):**
  - **DE (`Raumzeugen`):** chuẩn văn nói phim tài liệu DACH cao cấp (*ARTE / Terra X / Simplicissimus*), sắc gọn, gần gũi nhưng nghiêm túc; **cấm tuyệt đối giọng hành chính khô cứng (`Amtsdeutsch`, kiểu *"Wer ..., kann ... abonnieren"*)**, cấm dấu vết dịch từ tiếng Anh/Việt, cấm cấu trúc bị động rườm rà; dùng ngôi `du` tự nhiên ở các nhịp CTA.
  - **EN (`Spaceflight Archive`):** 100% Native American English (14đ Native + 6đ TTS, câu ngắn, động từ mạnh, rút gọn nói tự nhiên, cấm giọng học thuật/hành chính khô cứng & cấm dấu dịch-từ-Đức). Cấu hình chi tiết từng kênh nằm tại `studio-profile.yaml` (`native_voice` & `cta_brand`).
3. **Nhịp 1 — Cuối Hook (~0:35–0:60, dài 1–2 câu ≤ 10 giây):** Kêu gọi **đăng ký kênh** tự nhiên, dẫn chuyện liền mạch từ đỉnh căng thẳng mở màn kéo thẳng vào Chương 1. **Duy nhất 1 lần nhắc đăng ký trong toàn video**; **cấm đặt ở 0–30 giây đầu**; cấm xin sub thô; cấm nhắc sub lần 2 ở giữa hoặc cuối video. Máy: nhắc trong 0–30 s đầu, nhắc > 1 lần, hoặc xin sub thô là **LỖI chặn**; thiếu hoặc dài > 10 s là cảnh báo.
4. **Nhịp 2 — Nút thắt suy ngẫm (~70–85% video):** Đúng 1 câu hỏi suy ngẫm trực diện lồng tự nhiên ngay tại nút thắt quyết định nhân văn/kỹ thuật của câu chuyện (**KHÔNG nhắc từ "comment/bình luận"** ở nhịp này để không cắt mạch).
5. **Nhịp 3 — Chữ ký nhớ kênh + Like & Comment (10–15 giây cuối):** 1–2 câu kết mang dấu ấn thương hiệu giúp người xem **nhớ đến tên kênh** (đọc từ `studio-profile.yaml` mục `cta_brand`) + mời bấm **Thích & Bình luận** nối lại câu hỏi Nhịp 2 (kèm Pinned Comment trong gói sau đăng C.5). **Bỏ hẳn yêu cầu lời đọc cầu nối End Screen 8–10 s cũ** (thẻ End Screen tự hiện trên nền nhạc nhẹ cuối phim); **cấm tuyệt đối câu chào tạm biệt sáo rỗng** (*"Danke fürs Zuschauen"*, *"Bis zum nächsten Mal"*, *"Thanks for watching"*, *"See you next time"*, *"Tschüss"*…). Máy: câu chào tạm biệt sáo rỗng trong 10–15 s cuối là **LỖI chặn**.
   - **Mẫu chữ ký DE (`Raumzeugen`, `studio-profile.yaml cta_brand`):** *"Wir waren nicht dabei. Aber die Protokolle waren es. Das ist Raumzeugen."* (linh hoạt biến tấu cùng tinh thần biên bản/nhân chứng, dùng ngôi `du`, câu mời Like + Comment nối lại câu hỏi Nhịp 2).
   - **Mẫu chữ ký EN (`Spaceflight Archive`, `studio-profile.yaml cta_brand`):** *"Every mission leaves a paper trail. We read it so the people in it aren't forgotten. This is Spaceflight Archive."* (100% Native American English, câu mời Like + Comment dạng bình chọn/góc nhìn như *"SCE to AUX, or abort?"*).
6. **Cổng kịch bản (điều kiện Đạt/Trượt)**: đủ 3 nhịp CTA chuẩn v6.0 (mục 3, 4, 5) là điều kiện Đạt/Trượt bắt buộc; vi phạm là **LỖI NẶNG** (`docs/qc-checklist.md` mục "Kịch bản").

### A.13 Cinema Storytelling & Anti-AI Fingerprint Standard (v1.5, MrBeast/Sếp duyệt 2026-12-17)
Áp từ `core/config.yaml storytelling_v15.from` (DE từ **E013+**, EN từ **E002+**; tập đang chạy giữ chuẩn cũ theo luật cứng 16/17). Máy `storytelling_v15.py` chỉ trả `warns` + `rows` + `info`, **0 `errs` mới**.
- **Miễn trừ tự động:** dòng `[O-TON …]` (cắt mạch hỏi–đáp & chuỗi câu cụt); trích dẫn `„…“ »…« «…» "…" “…”` (giữ dấu kết câu); 25 s chữ ký `cta_brand`; câu hỏi Nhịp 2; vùng thời gian thực (khối kể từng giây ≤ 15% số từ, máy tự nhận khi ≥ 2 mốc giờ/MET và ≥ 60% câu ≤ 12 chữ, hoặc `<!-- echtzeit -->` tùy chọn).
- **Cold Open:** ~100 từ đầu (DE).

#### L0. Mốc thời gian điện ảnh: 4 kỹ thuật bắt buộc
> Nguyên tắc gốc: **lời đọc gánh cảm giác thời gian, màn hình gánh ngày tháng chính xác.**
1. **Trần mốc ngày lịch tuyệt đối trong lời thoại:**
   - Trần mặc định: cả tập **≤ 5 mốc ngày lịch** (ngày + tháng, hoặc tháng + năm); tập ngắn DE 15–20 phút: **≤ 4**.
   - **Ngoại lệ L0 (Sếp chốt 2026-12-17):** **chấp nhận > 5 mốc (hoặc > 4 với tập ngắn) nếu mốc thời gian đó thực sự rất quan trọng và người xem cần biết chính xác** (không thay bằng khoảng cách tương đối mà mất nghĩa/mất mạch). Máy vẫn cảnh báo mềm `[L0]` từ mốc thứ 6 (thứ 5 với tập ngắn); Neon High đánh dấu `bỏ: [L0] ~dòng N — mốc bản lề đặc biệt quan trọng cần biết chính xác (ngoại lệ L0)` (0 điểm trừ) khi mốc thật sự xứng đáng.
   - **Chuỗi niên biểu:** cấm ≥ 3 năm khác nhau trong 1 đoạn (số kỹ thuật 4 chữ số như `1800 Grad`, `2000 Watt` không tính là năm).
   - **Mốc đồng hồ (giờ, MET, T-minus):** ngoài vùng thời gian thực ≤ 1/chương; trong vùng thời gian thực không giới hạn.
2. **Chỉ đọc thành lời khi là mốc lịch sử / cột mốc thật sự:**
   - Hạn mức chỉ dành cho cột mốc bản lề gắn xương sống & `promise.md` (ngày phóng, biến cố, hạ cánh / mất tín hiệu, bước ngoặt lịch sử lớn).
   - **Cấm tuyệt đối đọc thành lời** ngày họp, ký biên bản, nộp báo cáo, thử nghiệm phụ, bổ nhiệm — **kể cả khi chưa chạm trần 5** (Neon trừ −2 ở `L0-ii`).
3. **Ngày phụ — làm đồng thời hai việc:** lời đọc đổi sang khoảng cách hoặc áp lực thời gian (*„drei Tage später“*, *„noch 48 Stunden“*, *„knapp zwei Monate nach der Wasserung“*) **và** màn hình gánh ngày chính xác bằng hệ thống thẻ 2 cấp (`card-rules.md` mục 7–8): Cấp 1 `HeroCard` (Cold Open / cao trào) hoặc Cấp 2 `infocard` mốc (`ngày · giờ · nơi`, ≤ 10 chữ, 3–6 s; tôn trọng trần 4 lớp chữ/phút, không chép lại ngày đã đọc thành lời). Ngày phụ không cần thiết thì bỏ hẳn.
4. **Dẫn bằng hành động / cảm giác / hệ quả, không mở bằng *„Am <ngày>…“*:** tối đa 1 câu mở bằng ngày lịch trong cả tập ngoài vùng thời gian thực (`date_open_re`); câu thứ 2+ bị máy cảnh báo `[L0]` (vào `self_fix`). Biến thể máy không bắt (*„Es ist der 5. September 1977.“*, *„1969: …“*) do Neon chấm tay ở `L0-iv`.

#### L1–L7 (tóm tắt luật viết bắt buộc)
- **L1 (Nhịp câu):** câu cụt (≤ 5 chữ) đứng sau câu dài hơn (khuyến nghị ≥ 10 chữ). Ngoài cao trào/Cold Open không để ≥ 3 câu cụt liền nhau (`AI-06`; 2 câu liền = `AI-06s`, 0đ). Mở bằng liên từ ≤ 12% (`AI-06o`, −1 một lần/tập). Câu quá dài (> 22 chữ): ≤ 1/chương (`L1`, chỉ trừ ở nhãn Native "câu rườm rà"). TB 10–14 chữ và CV (~0,35) chỉ là số đo.
- **L2 (Một đoạn, một con số chủ):** 1 số chủ gắn hệ quả cảm nhận được; ≤ 2 số/đoạn và ≤ 2 số/câu (không tính năm, giờ, ngày, mã tàu/động cơ, số thứ tự; cặp quy đổi đơn vị = 1 số). Miễn trừ: vùng thời gian thực, `[O-TON]`.
- **L3 (Câu chốt, bộ ba, châm ngôn — ngân sách 1/chương):** tổng `AI-01`, `AI-02`, `AI-04` ≤ 1 câu/chương (câu đầu tiên = `info`, không trừ, không tự sửa; từ câu thứ 2 = `[L3]`). *Kein…×3* / *ohne…×3* ≤ 1/tập.
- **L4 (Không tự hỏi tự đáp, không chỉ đường):** câu hỏi chỉ hợp lệ khi trả lời sau ≥ 30 s (≈ 65 từ) hoặc không trả lời thẳng; ngoài Cold Open ≤ 2 câu/chương (Nhịp 2 được miễn, nhưng câu kế không được trả lời ngay). Lời dặn meta (*Merk dir…*, *Schauen wir…*) ≤ 1/tập (lần 1 = `info`).
- **L5 (Móc cuối chương luân phiên):** xoay vòng 3 kiểu: (a) hình ảnh cụ thể, (b) `[O-TON]`, (c) sự thật chưa giải thích. Không 2 chương liền kết bằng *Doch/Aber/Und/Dann* + điều sắp tới (`AI-08`); cấm khuôn đúc sẵn. *Noch heute…* là dữ kiện, không phải móc.
- **L6 (Người có tên hành động, cái giá thay tính từ):** mỗi chương (≥ 80 từ) có ≥ 1 người có tên hoặc vai cụ thể hành động, quyết định hoặc chờ (`L6`, −2 Mục 3, một lần/chương). Mỗi đỉnh căng nói cái giá nếu hỏng. Cấm nhãn cảm xúc rỗng (`AI-10`, Mục 5) khi ±1 câu không có điều kiện/hạn chót.
- **L7 (Bối cảnh đẩy chuyện; giải thích một lần):** góc DACH chỉ vào khi gắn mạch chính, cấm trong ~60 s (~130 từ) sau cao trào (trừ tập DACH-core: `status.yaml dach_core: true` hoặc máy tự nhận ≥ 50% chương). Cấm lối nói đi đường vòng (*übrigens, hat nichts zu tun*) và giải thích lại (`AI-11`).

#### Danh mục chống dấu vân tay AI — DE (`AI-01`…`AI-15`, thước ARTE / Terra X / Simplicissimus)
- `AI-01` (ngân sách L3): đối xứng (*nicht X, sondern Y* ≤ 14 từ; *Nicht X. Sondern Y.*; *Kein X. Nur Y.*; *Es geht nicht um X…*; cặp lặp chủ ngữ).
- `AI-02` (ngân sách L3): *Kein×3*, *ohne×3* (≤ 1/tập); 3 câu liền mở cùng một từ (trừ mạo từ, đại từ).
- `AI-03` (Mục 5 AI): từ sáo hạng A (*unscheinbar, schicksalhaft, unausweichlich, tiefgreifend, faszinierend, bemerkenswert, eindrucksvoll, Meilenstein, Paradebeispiel, letztlich, letzten Endes, mehr als nur, nichts weniger als, Geschichte schreiben, verändert alles, ein Zeugnis für, entpuppt sich als, verhängnisvoll, folgenschwer, Wendepunkt, bahnbrechend, beispiellos, gnadenlos, atemberaubend, im Kern*, `^Genau hier/dort/das liegt/beginnt/zeigt sich`); hạng B ≤ 1/gốc/tập (*entscheidend, Stille/still, unbemerkt, gewaltig, enorm, unheimlich, beeindruckend*; *genau in diesem Moment/Augenblick* ≤ 2/tập).
- `AI-04` (ngân sách L3): châm ngôn/nhân hóa (*wird zur Falle*; *Der Weltraum verzeiht keine Fehler*, *Die Physik verhandelt nicht*; kết chương *Manchmal / Am Ende / Letztlich / Was bleibt…*).
- `AI-05` (Mục 5 AI): tương phản giả (*Auf den ersten Blick, In Wahrheit, In Wirklichkeit, Doch der Schein trügt, So einfach ist es nicht, Klingt nach Routine. Ist es aber nicht.*).
- `AI-06` (Mục 5 AI): nhịp điện tín (≥ 3 câu ≤ 5 từ ngoài cao trào/Cold Open); `AI-06o` (> 12% mở liên từ, −1 một lần/tập); `AI-06s` (2 câu cụt liền, 0đ).
- `AI-07` (Mục 5 AI): tự hỏi tự đáp (*Warum…? Weil…*, *Was bedeutet das?*, *Und jetzt?*).
- `AI-08` (Mục 2): móc cuối chương đúc khuôn (*mit dem kaum jemand gerechnet hat, das war erst der Anfang, ahnt noch niemand…*) hoặc 2 chương liền kết bằng liên từ + điều sắp tới.
- `AI-09` (Mục 5 AI): lời dặn meta (lần 2+) & mở chương công thức (*Doch der Reihe nach, Um zu verstehen warum…, Spulen wir zurück, Unsere Geschichte beginnt, Alles beginnt mit…*).
- `AI-10` (Mục 5 AI): nhãn cảm xúc rỗng (*heikel, dramatisch, ernsteste Krise, nervenaufreibend, beängstigend, erschreckend, verheerend, Anspannung, bange Minuten, Albtraum, atemlos, hält den Atem an, alles andere als leicht*) khi ±1 câu không có điều kiện/hạn chót.
- `AI-11` (Mục 2): giải thích lại (*Genau so, Kurz gesagt, Mit anderen Worten, Zusammengefasst, Das heißt:*).
- `AI-12` (Mục 5 AI): văn essay / chuỗi danh từ hóa (*Angesichts, Aufgrund, Vor dem Hintergrund, Getrieben von…*, `X-ung der Y-ung` với ≥ 3 danh từ trừu tượng ngoài danh từ kỹ thuật).
- `AI-13` (Mục 5 AI): sáo không khí (*Die Uhr tickt, Wettlauf gegen die Zeit, Die Welt hält den Atem an, Die Zeit stand still, ohrenbetäubende Stille*).
- `AI-14` (Mục 5 AI): phó từ đệm ≤ 1/gốc/tập (*buchstäblich, regelrecht, förmlich, geradezu, schlichtweg, absolut, wirklich, im wahrsten Sinne*).
- `AI-15` (Mục 5 AI): dấu hai chấm / gạch kịch tính (*Das Ergebnis:, Das Problem dabei:, Der Haken:, Die Folge:, Was niemand weiß:, – und dann: Stille.*).

#### Kỹ thuật viết thay (cho Opus)
1. Động từ của người có tên, đặt cạnh một đồng hồ, thay cho tính từ.
2. Tương phản bằng 2 hành động đặt cạnh nhau, không bằng 2 danh từ.
3. Mỗi con số phải trả lời câu "rồi sao?".
4. Kết chương bằng thứ quay được: màn hình, một câu `[O-TON]`, một vật.
5. Không nói thành lời bài học.
6. Nhịp đến từ độ dài câu khác nhau, không từ việc câu nào cũng ngắn.
7. Không thêm mệnh đề phân từ / mệnh đề giải thích gắn đuôi để "giải thích ý nghĩa" sự kiện.

---

## Tiếng gốc
# Tiếng gốc dùng trong tập E012 (sổ tay A.8, B.2). Khai ở đây rồi đặt [O-TON oNN] trong kịch bản.
# src: id nguồn trong footage.yaml (TBD_NASA = chưa tải; người chạy máy thay bằng mã footage.yaml sau checkpoint tư liệu).
# in/dur: giây trong file nguồn (in 0.0 = chưa đo; dur = ước theo câu, đo lại khi có băng).
# sub: phụ đề tiếng Đức (ngoặc „…“), dịch sát nghĩa theo facts.md.
# who: người nói · ngày. speaker_checked: false cho tới khi đối chiếu bản ghi lời gốc (không tin Whisper).
# Toàn bộ là nguồn NASA Public Domain. Q05 (CNN) KHÔNG có ở đây: chỉ diễn giải trong lời. Q02, Q08 không băng.
# Đánh số theo thứ tự xuất hiện trong script.de.md.

o01:
  src: TBD_NASA
  in: 0.0
  dur: 6
  sub: '„Schön, an der großen Stadt am Himmel angedockt zu sein.“'
  who: 'Butch Wilmore · 6. Juni 2024'
  en: 'Nice to be attached to the big city in the sky.'
  facts: 'Q01, OT02, F17'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, Video „Starliner Docks to Station“, ca. 00:45-01:35; NASA-CFTBLOG). Chờ tải media sau checkpoint. Mở đầu, khoảng 1:10.'

o02:
  src: TBD_NASA
  in: 0.0
  dur: 8
  sub: '„Los, Atlas! Los, Centaur! Los, Starliner!“'
  who: 'Startkommentar NASA/ULA · 5. Juni 2024 (Sprecher am Band prüfen)'
  en: 'Go Atlas, go Centaur, go Starliner!'
  facts: 'OT01, F12'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, luồng phát sóng phóng CFT, ca. 03:59:10-04:00:30). ⚠ Câu theo raw.md, phải đối chiếu băng; không khớp thì chỉ dùng câu nghe rõ trên băng (ví dụ "Let''s put some fire in this rocket") và sửa sub + who. Chờ tải media sau checkpoint. Ch2, khoảng 5:40.'

o03:
  src: TBD_NASA
  in: 0.0
  dur: 18
  sub: '„Und ein Testflug ist von Natur aus weder sicher noch Routine. Die Entscheidung, Butch und Suni an Bord der Internationalen Raumstation zu lassen und Boeings Starliner ohne Besatzung zurückzuholen, ist das Ergebnis unseres Bekenntnisses zur Sicherheit: unser Grundwert und unser Polarstern.“'
  who: 'Bill Nelson, NASA-Administrator · 24. August 2024'
  en: 'And a test flight, by nature, is neither safe nor routine. The decision to keep Butch and Suni aboard the International Space Station and bring Boeing''s Starliner home uncrewed is the result of our commitment to safety: our core value and our North Star.'
  facts: 'Q03 (câu 2 + câu 3), OT03, F24'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, họp báo JSC 24/08/2024, Nelson ca. 00:01:15-00:03:10). ⚠ Đối chiếu từng chữ trên băng; giữ ≤ 20 s. Chờ tải media sau checkpoint. Ch5.'

o04:
  src: TBD_NASA
  in: 0.0
  dur: 7
  sub: '„Unterm Strich: Für die Rückkehr mit Starliner gab es einfach zu viel Unsicherheit in der Vorhersage der Triebwerke.“'
  who: 'Steve Stich, Leiter Commercial Crew Program (NASA) · 24. August 2024'
  en: 'The bottom line relative to bringing Starliner back is there was just too much uncertainty in the prediction of the thrusters.'
  facts: 'Q04, OT03, F21, F24'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, cùng họp báo 24/08/2024). ⚠ Đối chiếu băng. Đây là câu trả lời hứa tiêu đề PA#1. Chờ tải media sau checkpoint. Ch5.'

o05:
  src: TBD_NASA
  in: 0.0
  dur: 10
  sub: '„Aus dem Lautsprecher kommt ein seltsames Geräusch … Ich weiß nicht, woher es kommt.“ – „Eine Art pulsierendes Geräusch, fast wie ein Sonar-Ping.“'
  who: 'Butch Wilmore / Houston (CAPCOM) · 31. August 2024'
  en: 'There''s a strange noise coming through the speaker… I don''t know what''s making it. / It was kind of like a pulsing noise, almost like a sonar ping.'
  facts: 'OT04, F26'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT / NASA-CFTBLOG, đoạn trao đổi ca. 1:35). ⚠ Chỉ dùng bản thu loop gốc của NASA, không lấy bản đài lồng nhạc; đối chiếu từng chữ; hai người nói, phụ đề tách 2 dòng. Chờ tải media sau checkpoint. Ch6.'

o06:
  src: TBD_NASA
  in: 0.0
  dur: 5
  sub: '„Sie ist auf dem Weg nach Hause …“'
  who: 'Suni Williams · 6. September 2024'
  en: 'She is on her way home…'
  facts: 'OT05, F27'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, phát sóng tách trạm 06/09/2024 22:04 UTC; NASA-24-111). ⚠ Đối chiếu băng, xác nhận người nói là Williams. Chờ tải media sau checkpoint. Ch6.'

o07:
  src: TBD_NASA
  in: 0.0
  dur: 5
  sub: '„Das ist mein Glücksort. Ich liebe es, hier oben im All zu sein.“'
  who: 'Suni Williams · 13. September 2024'
  en: 'This is my happy place. I love being up here in space.'
  facts: 'Q06'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, họp báo trực tuyến từ ISS 13/09/2024; NASA-ISSBLOG). Chờ tải media sau checkpoint. Ch6.'

o08:
  src: TBD_NASA
  in: 0.0
  dur: 6
  sub: '„Splashdown bestätigt – willkommen zu Hause, Crew-9.“'
  who: 'Kommentar NASA-Übertragung · 18. März 2025 (Sprecher am Band prüfen)'
  en: 'TBD (câu xác nhận đáp biển trên luồng NASA)'
  facts: 'OT06, F35'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT, luồng đáp biển Crew-9 21:57 UTC; NASA-25-034). ⚠ Nguyên văn theo băng: người chạy máy chép câu gốc vào en, sửa sub cho sát nghĩa. Chờ tải media sau checkpoint. Ch7.'

o09:
  src: TBD_NASA
  in: 0.0
  dur: 18
  sub: '„Ich fange bei mir an. Es gab Fragen, die ich als Kommandant des Raumschiffs hätte stellen sollen – und ich habe sie nicht gestellt. Damals wusste ich nicht, dass ich sie stellen musste, vielleicht nennt man das Weisheit im Nachhinein. Aber ich fange an, zeige mit dem Finger auf mich und gebe mir selbst die Schuld.“'
  who: 'Butch Wilmore · 31. März 2025'
  en: 'I''ll start with me. There were questions that I, as the commander of the spacecraft, that I should have asked, and I did not. At the time I didn''t know I needed to, and maybe you could call that hindsight, but I''ll start and point the finger and I''ll blame me.'
  facts: 'Q07 (đoạn A, liền mạch, không lược), OT06b'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT / NASA-CREW9, họp báo hậu sứ mệnh Crew-9, JSC Houston, ca. 00:05:00-00:18:00). ⚠ Đo mốc giây, nghe đối chiếu từng chữ; nếu > 20 s thì cắt tại "...and I did not." (khoảng 8 s) và chuyển phần còn lại sang lời kể. CẤM dựng chuỗi „Hat Boeing versagt? Ja …“, cấm gán „Ich habe versagt“. Chờ tải media sau checkpoint. Ch8.'

o10:
  src: TBD_NASA
  in: 0.0
  dur: 10
  sub: '„Verantwortung bei Boeing? Ja. Verantwortung bei der NASA? Ja. Die ganze Kette rauf und runter. Wir alle sind verantwortlich. Wir alle tragen das.“'
  who: 'Butch Wilmore · 31. März 2025'
  en: 'Responsibility with Boeing? Yes. Responsibility with NASA? Yes. All the way up and down the chain. We all are responsible. We all own this.'
  facts: 'Q07 (đoạn B, cắt riêng sau dấu lược), OT06b'
  speaker_checked: false
  mute_music: true
  note: 'NASA PD (NASA-YT / NASA-CREW9, cùng họp báo 31/03/2025). ⚠ Đoạn cắt riêng (sau "..." trong Q07), không ghép liền với o09; đối chiếu từng chữ. Sau đoạn này có [PAUSE 1.2s]. Chờ tải media sau checkpoint. Ch8.'

