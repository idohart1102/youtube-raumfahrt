# Gói phiên Opus: sua-noi-dung ch06,ch10 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **11,977 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch06+ch10 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch06+ch10 (dòng lỗi) | 2,680 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch06+ch10 (edl theo chương) | 2,196 |  |
| Trang tờ thay thế | 5,708 |  |

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## Phiếu chương ch06+ch10 (dòng lỗi)
(trích 11 dòng từ qc-chapter_ch06_v4.md)
| 0:40 vỏ Starliner (s224) | Có, Starliner | Có | Có. Lỗi nằm ở chữ đè lên vỏ (xem bảng lỗi) |
| Mốc | Mức | Lỗi | Cách sửa |
| 0:40–0:44 (s224) | **nặng** | LỖI NẶNG v5.9: cận vỏ Starliner phủ kín khung. Thanh chương („Entscheidung“ và đường tiến độ, ô 0:41 và 0:43) nằm thẳng trên lớp bọc trắng của vỏ, tức chữ đè chủ thể. Ghi chú ảnh ghép đã chuyển sang vòng này và tôi thấy tận mắt trên khung. | Đổi sang ảnh Starliner bố cục rộng, ví dụ Starliner đậu ở Harmony nhìn từ camera ngoài ISS, để vỏ cách đáy ít nhất 180 px. Giữ nguyên vị trí thanh chương. Cận cảnh kín khung không thể chỉnh khung cho thoáng đáy, nên phải thay ảnh. |
| ~1:20–1:28 | nhẹ | Lời nói cụ thể „Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX“, nhưng hình là cửa nối ISS và Williams mặc đồ thường, không thấy bộ đồ xanh nào. Câu này là cài trước #4, không phải câu mở, rẽ hay kết chương, nên xếp nhẹ. | Thay bằng tư liệu NASA cảnh Wilmore và Williams mặc bộ đồ xanh Boeing (mặc đồ ngày phóng 5/6/2024) có máy đẩy. |
| 1:04–~1:20 | nhẹ | Khoảng 16 s một chiếc Dragon nhỏ (chừng 5% khung) trên nền đen trơn, gần như khung trống, gây chùng. Từ 1:13 sang 1:15 chiếc tàu đổi vị trí và hướng: nếu đó là hai cảnh kề thì gần trùng hình. Câu „provisorische Plätze am Kabinenboden, unter den regulären Sitzen“ (1:15–1:21) nói về bên trong khoang mà hình là vỏ ngoài. | Tách đoạn: phần câu Endeavour dùng tư liệu thật Endeavour (Crew-8) đậu ở ISS. Phần câu Kabinenboden dùng cảnh bên trong khoang Crew Dragon. Không có tư liệu thì phóng to chủ thể lên khoảng 30–40% khung và rút cảnh dưới 8 s. |
| 1:04–~1:20 | nhẹ | Không xác định được chiếc Dragon tách nền là Endeavour, trong khi lời gọi đích danh. Nếu là chiếc khác thì phải khai `stand_in`, và đặt dưới câu gọi tên cụ thể sẽ thành lỗi nặng. | Kiểm nguồn ảnh. Nếu không phải Endeavour, đổi sang ảnh Endeavour. |
| 0:12–0:16 và 1:34–1:42 | nhẹ | Cùng một đoạn tư liệu dùng hai lần trong chương: cùng góc máy, cùng cảnh Wilmore cầm vật, Williams cúi lấy túi lạnh (lỗi vặt #16). | Giữ lần ở 1:34 (câu „Stammbesatzung“). Thay lần ở 0:12 bằng cảnh ISS khác có cả hai người, ví dụ ảnh nhóm Expedition 71. |
| 0:58–1:04 và ~1:20–1:28 | nhẹ | Hai cảnh cùng một cửa nối, cùng nhãn vàng, gần như cùng clip, chỉ cách nhau 16 s. | Thay một trong hai, ưu tiên thay cảnh 1:20 theo hàng sửa bộ đồ xanh ở trên. |
| 1:55–2:02 | nhẹ | Phụ đề o04 khối hai chạy **3 dòng** („sondern eine technische / Meinungsverschiedenheit über das Risiko für die / Triebwerke.“), vượt trần 2 dòng. | Ngắt lại thành 2 dòng, ví dụ „sondern eine technische Meinungsverschiedenheit / über das Risiko für die Triebwerke.“, hoặc tách thành hai khối. |
| 1:43–1:49 | nhẹ, cần nghe lại | Whisper ghi „Commercial Crew Programm?“ có dấu nghi, nghi đọc kém ở từ ghép Anh–Đức. Không nghe được để xác nhận. | Nghe lại đoạn giọng. Nếu vỡ âm, thêm „Commercial-Crew-Programm“ vào lexicon rồi tạo lại đoạn giọng. |
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 1

(trích 18 dòng từ qc-chapter_ch10_v4.md)
| Mốc | Mức | Lỗi | Cách sửa |
| ~1:23,5–1:30 (s247) | **nặng** | Lời: „Wilmore verlässt die NASA fünf Monate nach der Rückkehr, nach 25 Jahren“. Hình là một buổi tiếp khách trong phòng khách sang trọng. Williams ngồi giữa, còn Wilmore chỉ thấy lưng hoặc nghiêng ở góc dưới trái, không nhận ra mặt. Trả lời 3 câu hỏi F4: (1) Đúng vật? Không, Wilmore không rõ. (2) Đúng thời điểm? Không, đây không phải lúc ông rời NASA. (3) Đúng sắc thái? Tạm được. Đây là câu khép lại nhân vật chính ở đoạn kết tập. GPT đã chuyển cảnh này sang sau 2/2 lượt và nó vẫn chưa sửa. | Thay bằng ảnh chân dung Wilmore rõ mặt, ví dụ ảnh chính thức NASA ho
| ~0:18–0:20 | nhẹ | Thẻ logo Boeing trên nền đen nằm dưới câu „Boeing verbessert den Hitzeschutz in den Hundehütten und ändert … Ventildichtungen“. Hình không nói gì về doghouse hay van. Đây là đồ họa phẳng nên không tính vào tư liệu thật. | Đổi sang tư liệu doghouse/RCS của Servicemodul, hoặc cảnh thử động cơ White Sands chưa dùng trong tập. |
| ~0:20–0:24 | nhẹ | Cảnh động cơ thoát hiểm phụt lửa giữa sa mạc, nhiều khả năng là Pad Abort Test 2019 ở White Sands. Cảnh này đặt dưới câu về việc cải tiến hiện nay, nên người xem dễ hiểu đó là thử nghiệm sau cải tiến. Lời không khẳng định điều đó nên chỉ là lỗi nhẹ. | Rút cảnh này hoặc thay bằng tư liệu doghouse/van. Nếu giữ, chỉ để dưới câu chung chung. |
| ~0:24–0:28 | nhẹ | Thẻ logo NASA trên nền đen dưới câu „Starliner-1 frühestens Anfang 2027, ohne Besatzung“. Đây là thẻ logo thứ hai trong 10 giây, không mang thông tin gì. | Thay bằng tư liệu Starliner/Atlas V trong nhà xưởng hoặc trên bệ, hoặc nối dài cảnh VIF ở 0:29. |
| ~0:30–0:36 | nhẹ | Khung gần đen khoảng 6 s: chỉ có vài chấm sao và quầng đỏ ở góc phải dưới, không nhận ra chủ thể. Luật cho cảnh nhòe/tối tối đa 4 s. Cảnh nằm dưới câu „Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten“. | Thay bằng cảnh đêm của bệ phóng có chủ thể rõ, hoặc cắt còn ≤ 2 s rồi nối tư liệu cụm van. |
| ~0:58–1:06 | nhẹ | Khung đỡ/bệ vận chuyển trống, có cột đánh số 1-2-3, nằm dưới câu „Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen“. Không thấy mô-đun ESM hay động cơ nào. | Đổi sang tư liệu ESM đang lắp ở Bremen, hoặc cận cảnh cụm động cơ RCS của ESM. |
| ~1:44–1:50 | nhẹ | Cánh tay Canadarm2 trên nền Trái Đất, dưới câu „Die Protokolle … stehen heute im Bericht der NASA“. Hình chung chung, không gợi tới bản báo cáo. | Thay bằng trang báo cáo PIT 19/02/2026 có máy trượt (không ghi nguồn trên hình), hoặc dời cảnh docking lên sớm hơn. |
| ~1:50–1:54 | nhẹ | Logo „NASA LIVE“ của nguồn phát nằm ở góc phải trên, chồng đúng lên logo R của kênh. Đây vừa là logo bên khác, vừa là chữ tư liệu nằm dưới logo R. | Phóng hoặc cắt khung như ở 1:55 (lúc đó bug đã mất), hoặc dùng bản nguồn sạch. |
| ~2:07–2:22 (vùng màn hình kết) | nhẹ | Lời đã hết ở 2:08,7, nhưng vùng end screen vẫn có một mô hình capsule Starliner nhỏ trôi trên nền đen. Thiết kế yêu cầu nền tối chỉ có logo R, và vật trôi sẽ va với ô end screen của YouTube. | Bỏ lớp capsule, để nền tối và logo R. |
| ~2:22–2:28 (vùng màn hình kết) | nhẹ (phải sửa) | Một đoạn mô phỏng rendezvous (3D, mũi tên vàng, bảng telemetry đầy chữ và số) lọt vào 6 s cuối tập. Khung bị lệch tỉ lệ, có viền hồng ở mép trên. Đây là đuôi clip thừa và có chữ trong vùng màn hình kết (lỗi vặt 20). | Cắt điểm ra của cảnh trước ở 2:08,7. Toàn bộ 2:08,7–2:28,2 chỉ để nền tối và logo R. |
| 1:00 (Whisper) | nhẹ "?" | Whisper ghi „Lagerregelungstriebwerke“ (kịch bản: Lageregelungs-) và „Lampholzhausen“. Lampoldshausen nằm trong lexicon_ok, nên tôi không chê cách đọc đã duyệt. Tôi không xác định được giọng có thật sự đọc thành „Lager-“ hay „-holz-“ không. | Nghe lại khoảng 0:59–1:05. Nếu sai thì tạo lại đoạn giọng hoặc thêm lexicon „Lage-regelungs-“. |
- Duy nhất s247 là lỗi nặng.
- Dòng „Untertitelung des ZDF, 2020“ ở 2:26,7 là ảo giác quen thuộc của Whisper trên đoạn nhạc hoặc nền. Không có phụ đề thật nào trên hình, nên không tính lỗi. Dòng này chỉ cho thấy vùng end screen vẫn còn âm thanh.
- Không thấy cảnh SVG hay đồ họa vẽ phẳng thay vật thể. Hai thẻ logo là logo thật của tổ chức, không phải vật thể vẽ lại. Chúng được ghi lỗi nhẹ vì khớp lời yếu.
- **Logo R:** thấy ở mọi khung. Riêng 1:51–1:53 bị bug NASA LIVE chồng lên (đã ghi lỗi ở trên).
- **Thời đại / vật:** Atlas V/Starliner, ESM và Orion đều đúng loại. Pad Abort Test 2019 đặt dưới câu cải tiến là lỗi nhẹ (đã ghi).
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 1

## Tờ thay thế (chỉ mục)
# Tờ ứng viên E012 thay

11 trang cho 11 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 5,708 token ảnh. Khung: cache 18.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · s240 · `ch00_1:Kommandant` · lời 0.0 s (thay)
> 
- A `F01@78.4` F01 78.4-82.8 s · Vật thể tối nhỏ dịch nhẹ trên nền các dải mây chéo · nơi Không gian phía trên Trái Đất
- B `F28@39.2` F28 39.2-45.0 s · Vành kim loại tròn với các chi tiết cơ khí bên trong · nơi Bên ngoài tàu vũ trụ · hỏng: Lóa cục bộ quanh các đèn

## page_02.jpg · s158 · `77.0` · lời 0.0 s (thay)
> 

## page_03.jpg · s159 · `ch01_6:Weshalb` · lời 0.0 s (thay)
> 
- A `F28@83.5` F28 90.0-90.8 s · Một phần vành tròn với đèn đỏ và trắng ở bên phải khung · nơi Bên ngoài tàu vũ trụ
- B `F28@90.8` F28 90.8-98.1 s · Cung vành kim loại sáng sát mép phải, còn lại chủ yếu là nền tối · nơi Bên ngoài tàu vũ trụ

## page_04.jpg · s162 · `103.87` · lời 0.0 s (thay)
> 

## page_05.jpg · s164 · `110.5` · lời 0.0 s (thay)
> 

## page_06.jpg · s212 · `129.29` · lời 0.0 s (thay)
> 

## page_07.jpg · s224 · `68.4` · lời 0.0 s (thay)
> 

## page_08.jpg · s241 · `72.05` · lời 0.0 s (thay)
> 

## page_09.jpg · s242 · `73.87` · lời 0.0 s (thay)
> 

## page_10.jpg · s243 · `118.33` · lời 0.0 s (thay)
> 

## page_11.jpg · s244 · `ch01_4:Damit` · lời 0.0 s (thay)
> 
- A `F29@69.0` F29 70.0-75.6 s · Các dãy bàn cong với nhiều màn hình sáng và người ngồi làm việc. · nơi Phòng điều khiển nhiệm vụ.
- B `F29@75.6` F29 75.6-82.1 s · Toàn cảnh các bàn điều khiển và màn hình dữ liệu trên tường. · nơi Phòng điều khiển nhiệm vụ.

## Mốc không có ứng viên (sửa bảng phủ hoặc --more --src/--range)
- s017: không có trong edl.json: 
- s022: không có trong edl.json: 
- s025: không có trong edl.json: 
- s158: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s162: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s164: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s212: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s224: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s241: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s242: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s243: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 


## Cảnh ch06+ch10 (edl theo chương)
{"id": "s001_ch06", "ch": "ch06", "at": "ch06_1", "kind": "clip", "year": 2024, "src": "F14b", "in": 30.0}
{"id": "s302", "ch": "ch06", "at": "ch06_1:Die#2", "kind": "clip", "year": 2024, "src": "F14b", "in": 95.0}
{"id": "s275", "ch": "ch06", "at": "ch06_1:Wilmore", "year": 2024, "kind": "clip", "src": "F17", "in": 140.0}
{"id": "s276", "ch": "ch06", "at": "ch06_1:Bill", "year": 2024, "kind": "clip", "src": "F14b", "in": 175.0}
{"id": "s277", "ch": "ch06", "at": "o03", "year": 2024, "kind": "clip", "src": "F14b", "in": 214.9}
{"id": "s224", "ch": "ch06", "at": "ch06_2", "year": 2024, "kind": "still", "img": "I144"}
{"id": "s278", "ch": "ch06", "at": "ch06_2:Auf", "year": 2024, "kind": "clip", "src": "F14b", "in": 400.5}
{"id": "s279", "ch": "ch06", "at": "ch06_2:Für#2", "year": 2024, "kind": "clip", "src": "F01", "in": 197.6, "stand_in": "Starliner CFT bay tự do lúc tiếp cận 6.6.2024 (khai hỏa RCS) thay chuyến về; lời ở thể giả định „müssten“"}
{"id": "s018", "ch": "ch06", "at": "ch06_2:Bewiesen", "kind": "clip", "year": 2024, "src": "F17", "in": 38.32}
{"id": "s280", "ch": "ch06", "at": "ch06_3", "year": 2024, "kind": "still", "img": "I75", "motion": "in", "focus": {"at": 0.5, "x": 0.58, "y": 0.55, "scale": 2.4}}
{"id": "s191", "ch": "ch06", "at": "ch06_3:Für#2", "year": 2024, "kind": "still", "img": "I77", "motion": "out", "focus": {"at": 0.5, "x": 0.22, "y": 0.4, "scale": 2.4}, "stand_in": "Crew Dragon chụp từ ISS 2024 (cùng chuỗi iss071e0479xx); không có ảnh nội thất Endeavour có giấy phép"}
{"id": "s150", "ch": "ch06", "at": "ch06_3:Ihre", "kind": "clip", "year": 2024, "src": "F17", "in": 30.04}
{"id": "s193", "ch": "ch06", "at": "ch06_4", "kind": "still", "img": "I166", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s014_ch06", "ch": "ch06", "at": "ch06_4:Stattdessen", "kind": "clip", "year": 2024, "src": "F17", "in": 131.5}
{"id": "s113", "ch": "ch06", "at": "ch06_5", "kind": "still", "year": 2024, "img": "P04", "motion": "in"}
{"id": "s138", "ch": "ch06", "at": "o04", "year": 2024, "kind": "clip", "src": "F14", "in": 540.0}

{"id": "s214", "ch": "ch10", "at": "ch10_1", "kind": "still", "year": 2024, "img": "I38", "motion": "in", "anchor": {"x": 0.5, "y": 0.3}}
{"id": "s002_ch10", "ch": "ch10", "at": "ch10_1:Die#3", "kind": "clip", "year": 2024, "src": "F05", "in": 185.3}
{"id": "s229", "ch": "ch10", "at": 1147.1, "kind": "still", "year": 2024, "img": "I124", "motion": "out", "anchor": {"x": 0.5, "y": 0.35}, "stand_in": "Starliner CFT 2024 beim Heben in der VIF (Stand-in für künftige Starliner-Flüge); lời không khẳng định hình là chuyến chở hàng"}
{"id": "s059", "ch": "ch10", "at": 1150.8, "kind": "clip", "year": 2024, "src": "F01", "in": 848.0}
{"id": "s288", "ch": "ch10", "at": 1153.0, "kind": "still", "year": 2019, "img": "I84", "motion": "in", "anchor": {"x": 0.78, "y": 0.5}, "stand_in": "Starliner Pad Abort Test 2019: Bahn- und Lageregelungstriebwerke der Hundehütten zünden (Stand-in cho phần cứng doghouse/van trước sửa đổi); lời nói về sửa đổi, không khẳng định hình là bản mới"}
{"id": "s230a", "ch": "ch10", "at": "ch10_2:Nach", "kind": "clip", "year": 2024, "src": "F01", "in": 840.5}
{"id": "s230", "ch": "ch10", "at": 1160.6, "kind": "still", "year": 2024, "img": "I125", "motion": "in", "anchor": {"x": 0.5, "y": 0.35}, "stand_in": "Starliner CFT 2024 beim Heben in der VIF (Stand-in cho Starliner-1); lời không khẳng định hình là Starliner-1"}
{"id": "s297", "ch": "ch10", "at": 1163.27, "kind": "still", "year": 2024, "img": "I92", "stand_in": "Starliner CFT không người lái hạ cánh White Sands 7/9/2024 thay chuyến Starliner-1 không người lái; lời không khẳng định hình là Starliner-1"}
{"id": "s209", "ch": "ch10", "at": "ch10_3", "kind": "still", "year": 2024, "img": "I112", "motion": "in", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s007_ch10", "ch": "ch10", "at": "ch10_3:Um", "kind": "clip", "year": 2022, "src": "F13", "in": 223.25}
{"id": "s008_ch10", "ch": "ch10", "at": "ch10_4", "kind": "clip", "year": 2023, "src": "F26", "in": 190.15}
{"id": "s210", "ch": "ch10", "at": "ch10_4:Airbus", "kind": "still", "year": 2021, "img": "I81", "motion": "in", "anchor": {"x": 0.5, "y": 1.0}}
{"id": "s211", "ch": "ch10", "at": "ch10_4:Beim", "kind": "still", "img": "I33", "motion": "out", "year": 2022, "anchor": {"x": 0.5, "y": 0.4}}
{"id": "s036", "ch": "ch10", "at": "ch10_4:Vergleichen", "kind": "clip", "year": 2023, "src": "F25", "in": 36.7, "stand_in": "Khoang Orion Artemis II tại KSC 2023, dưới câu so sánh Orion với Starliner"}
{"id": "s036b", "ch": "ch10", "at": "ch10_4:und#2", "kind": "still", "year": 2021, "img": "I83", "motion": "in", "anchor": {"x": 0.5, "y": 0.45}}
{"id": "s219", "ch": "ch10", "at": "ch10_5", "kind": "still", "year": 2024, "img": "I146", "motion": "in", "anchor": {"x": 0.45, "y": 0.3}}
{"id": "s247", "ch": "ch10", "at": "ch10_5:Wilmore#2", "kind": "still", "year": 2025, "img": "I184", "motion": "out", "anchor": {"x": 0.5, "y": 0.25}}
{"id": "s014_ch10", "ch": "ch10", "at": "ch10_6", "kind": "clip", "year": 2025, "src": "F19", "in": 97.5}
{"id": "s015_ch10", "ch": "ch10", "at": "ch10_6:Sie", "kind": "clip", "year": 2024, "src": "F16", "in": 329.0}
{"id": "s213", "ch": "ch10", "at": "ch10_7", "kind": "still", "year": 2024, "img": "I42", "motion": "out", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s289", "ch": "ch10", "at": "ch10_7:Rund", "kind": "clip", "year": 2024, "src": "F28", "in": 84.0}
{"id": "s290", "ch": "ch10", "at": 1246.37, "kind": "clip", "year": 2024, "src": "F01", "in": 290.0}
{"id": "s215", "ch": "ch10", "at": 1249.57, "kind": "still", "year": 2024, "img": "I152", "motion": "out", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s238", "ch": "ch10", "at": 1252.77, "kind": "still", "year": 2024, "img": "I151", "motion": "in", "anchor": {"x": 0.5, "y": 0.1}}
{"id": "s039", "ch": "ch10", "at": "ch10_8:Aber", "kind": "clip", "year": 2024, "src": "F04", "in": 66.11}
{"id": "s291", "ch": "ch10", "at": 1258.5, "kind": "clip", "year": 2024, "src": "F15", "in": 1900.0, "stand_in": "Starliner CFT không người lái trôi xa ISS 6/9/2024, nền tối cho phần kết/end screen; lời không chỉ vào hình"}

## Trang tờ thay thế (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_02.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_03.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_04.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_05.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_06.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_07.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_08.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_09.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_10.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_11.jpg` (~1,300 token)
