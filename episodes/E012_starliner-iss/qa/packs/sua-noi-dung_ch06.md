# Gói phiên Opus: sua-noi-dung ch06 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **8,915 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch06 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch06 (dòng lỗi) | 1,066 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch06 (edl theo chương) | 748 |  |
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

## Phiếu chương ch06 (dòng lỗi)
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


## Cảnh ch06 (edl theo chương)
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
