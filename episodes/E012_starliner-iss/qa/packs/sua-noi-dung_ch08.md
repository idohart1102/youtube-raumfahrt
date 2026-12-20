# Gói phiên Opus: sua-noi-dung ch08 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **9,937 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch08 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch08 (dòng lỗi) | 1,644 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch08 (edl theo chương) | 1,192 |  |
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

## Phiếu chương ch08 (dòng lỗi)
(trích 17 dòng từ qc-chapter_ch08_v4.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 00:00–00:12.7 (s122, s002_ch08) | **nặng** | Câu mở chương nói Williams nhận quyền chỉ huy ISS (22/09/2024). Hình lại là cảnh Falcon 9 phóng Crew-9 (28/09, **sau** sự kiện), rồi chân dung chính thức năm 2022 của Kononenko. Suni Williams và lễ bàn giao không xuất hiện ở khung nào. Theo 3 câu hỏi bắt buộc: **đúng thời điểm** sai, **đúng vật** thiếu chủ thể chính, mà đây là câu then chốt mở chương. | Thay 00:00–06 và 06–12 bằng video hoặc ảnh NASA lễ bàn giao chỉ huy (Change of Command) ngày 22/09/2024 có cả Kononenko và Williams. Cảnh phóng Crew-9 nếu giữ thì chỉ đặt dưới cụm „Kurz vor dem Sta
| 01:13.9–01:29 (s051, s139) | **nặng** | Đây là câu [RẼ] của chương và là chỗ trả cài đặt #2 „gestrandet“: Wilmore bác bỏ trong phỏng vấn CNN. Hình suốt đoạn là thao tác găng tay, ống mẫu, giá mẫu kim loại trong phòng thí nghiệm ISS năm 2024. Không có ai đang phát biểu, không có hình buổi phỏng vấn. Riêng ô 01:09 có Wilmore nên cụm „spricht Wilmore“ tạm khớp. Câu kể sự kiện cụ thể ở chỗ rẽ mà hình khác hẳn. | Dùng đoạn Wilmore (kèm Williams) trả lời phỏng vấn CNN tháng 2/2025 từ ISS, hoặc ít nhất là cảnh hai người nói vào camera trên trạm năm 2025, cho 01:13–01:29. Cảnh Williams bay qua cửa k
| 00:40–00:44 (s303) | **nặng** | LỖI NẶNG v5.9: chữ mốc phải „18. März 2025“ của thanh chương đè lên vai bộ đồ cam và phù hiệu cờ trong chân dung Peggy Whitson (thấy rõ ở ô 00:41 và 00:43). | Thu nhỏ chân dung còn khoảng 80% và nâng lên, chừa nền trống dưới vai phải cho chữ mốc. Giữ thanh chương ở cao độ chuẩn. |
| 00:52–00:56 (s304) | **nặng** | LỖI NẶNG v5.9: chữ mốc trái „Sept. 2024“ nằm đè lên bộ đồ phi hành gia trắng trong chân dung ESA (ô 00:53, 00:55). | Thu nhỏ và nâng chân dung, hoặc dịch chân dung sang phải để mốc trái nằm hẳn trên nền xám tối. |
| 00:44.4–00:57 | nhẹ | Lời nói tới Columbus và DLR Oberpfaffenhofen (góc DACH), nhưng hình là một khung thí nghiệm có ống dây không nhận ra là Columbus. Không có hình trung tâm Oberpfaffenhofen. | Đổi cho đoạn này: cảnh trong module Columbus có logo hay cờ ESA, rồi phòng điều khiển Col-CC Oberpfaffenhofen (ảnh DLR/ESA). |
| 00:52–00:56 và 01:03–01:08 | nhẹ | Chân dung (có vẻ là Matthias Maurer) hiện sớm khoảng 8 s, dưới câu chung „Europas Astronauten…“. Đến lúc lời đọc tên Gerst, Maurer, Sieber (01:03–01:08) thì hình lại là khói phóng Atlas V. | Dời chân dung về 01:03–01:08, hoặc ghép 3 chân dung Gerst, Maurer, Sieber mỗi ảnh khoảng 1,7 s (khai `montage_ok`). Cho 00:52–00:56 dùng cảnh Crew Dragon có astronaut ESA. |
| 00:34–00:40 | nhẹ | Ảnh EVA (bộ EMU, cần Canadarm) dưới câu „Williams insgesamt 62 Stunden…“: **không nhận ra người**, không chắc là Williams và đúng thời kỳ. | Xác minh nguồn ảnh. Nếu không phải Williams, thay bằng ảnh NASA Williams ở US-EVA 92 hoặc EVA 91 (1/2025). |
| 00:12–00:18 | nhẹ | Lời nói tàu hàng „aus den USA und aus Russland“. Hình chỉ có một tàu Cygnus đang xử lý dưới đất, không có Progress. | Ghép thêm cảnh Progress cập trạm (hoặc thay bằng Cygnus và Progress đang cập ISS năm 2024–25). |
| 01:34–01:38 | nhẹ | Cảnh Crew-10 tới trạm là bố cục chia 2 ô có khung viền, hơi giống slide. Tàu Crew-10 chỉ là chấm nhỏ ở ô trái. Đây không phải vật vẽ SVG nên không thuộc luật cấm SVG. | Dùng video NASA toàn khung cảnh Crew-10 Dragon tiếp cận hoặc cập trạm ngày 16/03/2025. |
| 01:51–01:53 | nhẹ | Rác tư liệu: watermark „NASA“ của bản gốc nằm ngay dưới logo R ở góc phải trên, hai thứ chồng lên nhau. | Phóng cắt khoảng 110% (anchor lệch trái dưới) hoặc che vùng watermark. Giữ nguyên cảnh cá heo vì khớp lời rất tốt. |
| 01:55–02:00 (o08) | nhẹ | Phụ đề „Splashdown – Crew-9 ist zurück auf der Erde!“ trong khi màn hình trong phòng vẫn đang chiếu dù, tàu chưa chạm nước. | Dời điểm vào của cảnh phòng theo đúng lúc chạm nước trên màn hình, hoặc đặt o08 trên cảnh tàu vừa chạm nước. |
| 01:47–01:54 | nhẹ | Whisper ghi „2025 und? Delfine“: chữ „und“ nghe kém hoặc lên giọng như câu hỏi. Tôi không nghe được để xác nhận. | Nghe lại đoạn ch08 cuối. Nếu ngữ điệu lệch thì tạo lại đoạn giọng câu cuối. |
| Kononenko | đúng | sai (ảnh 2022) | ổn |
- Chân dung Kononenko (00:07–00:11): mốc hai đầu nằm sát mép bộ đồ. Ô khung hình không đủ rõ để kết luận có đè hay không, nên tôi không tính lỗi. Người dựng nên kiểm lại cùng lúc sửa s303 và s304.
**6. Giọng.** Đọc đủ mọi câu, không thừa, không thiếu. Các số 62, 150, 900, 18. März 2025 đúng. Kononenko, Hague („Haig“), Gorbunow, Oberpfaffenhofen, Tallahassee, Crew-9 và Crew-10 khớp cách đọc đã duyệt. Chỉ còn nghi vấn „und?“ ghi ở bảng.
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 70; LỖI NẶNG: 4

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


## Cảnh ch08 (edl theo chương)
{"id": "s122", "ch": "ch08", "at": "ch08", "kind": "clip", "year": 2024, "src": "F21", "in": 179.05}
{"id": "s002_ch08", "ch": "ch08", "at": "ch08_1:Oleg", "kind": "still", "year": 2022, "img": "P10", "anchor": {"x": 0.5, "y": 0.15}, "motion": "out"}
{"id": "s199", "ch": "ch08", "at": "ch08_2", "kind": "still", "dur": 5.9, "img": "I94", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.4}}
{"id": "s004_ch08", "ch": "ch08", "at": "ch08_2:Zusammen", "kind": "clip", "year": 2025, "src": "F18", "in": 14.6}
{"id": "s006_ch08", "ch": "ch08", "at": "ch08_2:Zusammen+2.5", "kind": "clip", "year": 2025, "src": "F18", "in": 26.8}
{"id": "s006b_ch08", "ch": "ch08", "at": 883.7, "kind": "clip", "year": 2025, "src": "F18", "in": 50.2}
{"id": "s007_ch08", "ch": "ch08", "at": "ch08_3", "kind": "clip", "year": 2025, "src": "F19", "in": 44.5, "infocard": {"type": "time", "text": "30. Januar 2025 · Außeneinsatz US-EVA 92", "at": 0.3}}
{"id": "s008_ch08", "ch": "ch08", "at": "ch08_3:Danach", "kind": "still", "year": 2025, "img": "I06", "anchor": {"x": 0.55, "y": 0.5}, "motion": "left"}
{"id": "s303", "ch": "ch08", "at": "ch08_3:Den", "kind": "still", "year": 2001, "img": "P11", "motion": "in", "anchor": {"x": 0.5, "y": 0.3}}
{"id": "s153", "ch": "ch08", "at": "ch08_4", "kind": "clip", "year": 2024, "src": "F17", "in": 202.3}
{"id": "s298", "ch": "ch08", "at": "ch08_4:betreut", "kind": "clip", "year": 2024, "motion": "in", "anchor": {"x": 0.5, "y": 0.5}, "src": "F17", "in": 207.9}
{"id": "s304", "ch": "ch08", "at": "ch08_4:Europas", "kind": "still", "year": 2020, "img": "P15", "motion": "in", "anchor": {"x": 0.5, "y": 0.0}}
{"id": "s050", "ch": "ch08", "at": "ch08_4:Solange", "kind": "clip", "year": 2024, "src": "F05", "in": 38.23}
{"id": "s050_x1", "ch": "ch08", "at": "ch08_4:Crew", "kind": "clip", "year": 2024, "src": "F21", "in": 58.0}
{"id": "s012_ch08", "ch": "ch08", "at": "ch08_5", "kind": "clip", "year": 2025, "src": "F18", "in": 18.7}
{"id": "s051", "ch": "ch08", "at": "ch08_5:mit", "kind": "clip", "year": 2024, "src": "F17", "in": 61.0}
{"id": "s139", "ch": "ch08", "at": 934.03, "kind": "clip", "year": 2024, "src": "F17", "in": 219.2}
{"id": "s139_x1", "ch": "ch08", "at": 936.55, "kind": "clip", "year": 2024, "src": "F17", "in": 238.2}
{"id": "s154", "ch": "ch08", "at": 939.06, "kind": "clip", "year": 2024, "src": "F17", "in": 247.7}
{"id": "s124", "ch": "ch08", "at": 941.58, "kind": "clip", "year": 2024, "src": "F17", "in": 69.83}
{"id": "s014_ch08", "ch": "ch08", "at": "ch08_5:Die#3", "kind": "clip", "year": 2024, "src": "F17", "in": 180.5}
{"id": "s015_ch08", "ch": "ch08", "at": "ch08_6", "kind": "clip", "year": 2025, "src": "F22", "in": 300.0, "infocard": {"type": "time", "text": "16. März 2025 · Ankunft Crew-10", "at": 0.3}}
{"id": "s201", "ch": "ch08", "at": 956.3, "kind": "still", "dur": 6.6, "img": "I96", "motion": "in", "year": 2025, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s202", "ch": "ch08", "at": "ch08_6:Vor", "kind": "still", "dur": 8.2, "img": "I55", "motion": "in", "year": 2025, "anchor": {"x": 0.5, "y": 0.3}}
{"id": "s202_x1", "ch": "ch08", "at": "ch08_6:und#2", "kind": "clip", "year": 2025, "src": "F30", "in": 123.0}
{"id": "s203", "ch": "ch08", "at": 973.833, "kind": "still", "dur": 9.9, "img": "I19", "motion": "in", "year": 2025, "anchor": {"x": 0.5, "y": 0.35}}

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
