# Gói phiên Opus: sua-noi-dung ch01 (phần 1/4) · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **59,219 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch01 (dòng cần sửa) | 1,355 |  |
| Phiếu chương ch01 (dòng lỗi) | 0 | chưa có |
| Tờ thay thế (chỉ mục) | 13,779 |  |
| Cảnh ch01 (edl theo chương) | 0 | bỏ (ưu tiên thấp) |
| Trang tờ thay thế | 43,656 |  |

Đã bỏ/cắt để vừa trần: Cảnh ch01 (edl theo chương) (~679)

## Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+)
LUẬT CỨNG CẤM SVG TRONG VIDEO (Sếp chốt 2026-12-13, áp từ E011+):
- TUYỆT ĐỐI KHÔNG tạo cảnh `illus.method: "a"` thuần SVG và KHÔNG dùng `illus.items` (`path`/`line`/`circle`/`rect`/`text`/shapes) để vẽ hình tròn, hộp, đường nét hay vật thể phẳng.
- Mọi cảnh minh họa (`kind: "illus"`) BẮT BUỘC có ≥ 1 lớp PNG nền trong chủ thể (`role: "subject"`, mặc định) — KHÔNG tính lớp nền `role: "bg"` / `under`.
- Thứ tự ưu tiên tạo đối tượng PNG nền trong:
  1. Ưu tiên #1 (Tốt nhất): Dựng **3D Technical Studio Model** (`method: "c"`, `kind: "sabaan"`, có `materials` + `refs` cho tàu/thiết bị có tên, rim-light `#8fd3ff`, không giả ảnh chụp) qua 9router; tra và lưu tái sử dụng cho vật thể dùng nhiều tập trong kho chung `asset_library` (`config.yaml paths.asset_library`, `check_cutout.py lib-add`).
  2. Ưu tiên #2: Dùng **ảnh thật NASA/ESA đã xóa nền** (PNG nền trong, `method: "b"`, `origin: real_cutout`).
- Nhãn/khung chỉ dùng `callouts` và `brackets` v5.9 (HTML/CSS thuần, 0 `<svg>`).
- Khi ảnh AI vượt trần `asset=2` (`qa/asset_fallback.json`): **CẤM rơi về nền đen + hình vẽ SVG/vòng tròn trống** — bắt buộc chuyển sang **ảnh thật PD/CC/Wikimedia** (tư liệu thật) hoặc **ảnh thật NASA/ESA xóa nền**.

## GPT soi ảnh ghép ch01 (dòng cần sửa)
(cảnh có lượt soi ảnh ghép mới nhất là SỬA, từ qa/gpt_review.jsonl)
| Cảnh | Lỗi | Cách sửa | Trang |
|---|---|---|---|
| s012_ch01 | Sai bối cảnh sự kiện. Cả ba khung là tư liệu huấn luyện mặt đất có Wilmore và Williams, trong khi lời kể và thanh chương đang nói về việc khôi phục bốn động cơ đẩy ngày 6/6/2024, lúc hai phi hành gia đang ở trên Starliner ngoài không gian. | Thay bằng tư liệu Starliner tiếp cận ISS hoặc phòng điều khiển Houston đúng ngày xảy ra sự cố. Nếu thiếu tư liệu phù hợp, dựng minh họa kỹ thuật bằng asset PNG nền trong thể hiện bốn động cơ được khôi phục và một động cơ vẫn ngừng hoạt động. | page_02.jpg |
| s015_ch01 | Khung trích lời Wilmore chỉ có nền tối, logo R và thanh chương; không có hình minh họa hoặc chữ trích dẫn cho đoạn tiếng gốc dài 4,9 giây. | Xác minh nguồn tiếng radio ngày 6/6/2024, đặt trên tư liệu ghép nối đúng ngày và thêm phụ đề lời Wilmore ở vùng trống, không đè tàu. | page_03.jpg |
| s016_ch01 | Ảnh tĩnh đúng tàu Starliner, đúng giai đoạn ghép nối và không lệch sắc thái, nhưng không có Suni Williams trong khung khi lời giới thiệu bà là phi công. | Mở cảnh bằng tư liệu NASA có Suni Williams trong chuyến CFT năm 2024, rồi chuyển về ảnh Starliner khi lời nói đến kế hoạch trở về bằng chính khoang đó. | page_03.jpg |
| s017_ch01 | Cả ba khung là Crew-9 phóng lên năm 2024, trong khi lời kể Wilmore và Williams trở về bằng khoang SpaceX sau hơn chín tháng. | Thay bằng tư liệu Crew Dragon của Crew-9 đáp biển hoặc được thu hồi ngày 18/3/2025; sửa năm sự kiện trong dữ liệu cảnh thành 2025. | page_03.jpg |
| s018_ch01 | Ảnh đúng khoang Starliner và có sắc thái trung tính, nhưng chụp lúc lắp ráp dưới đất năm 2023, không minh họa sự cố trước ISS năm 2024 hay báo cáo chính thức công bố sau đó. | Dùng tư liệu tiếp cận ISS ngày 6/6/2024 ở vế đầu, rồi chuyển sang trang báo cáo chính thức có chuyển động máy ở vế sau; bỏ mốc sự kiện 2023 khỏi dữ liệu cảnh. | page_03.jpg |
| s019_ch01 | Khung 1 cắt mất một phần mặt ở góc trên phải; cả đoạn B-roll thao tác trong ISS không cho thấy rõ Wilmore đang hồi tưởng sự cố. | Thay bằng đoạn Wilmore kể lại sự cố, chọn khung thấy trọn mặt và ghi đúng ngày ghi hình nếu khác ngày sự cố. | page_04.jpg |
| s020_ch01 | LỖI NẶNG v5.9: chữ «200 m vor ISS» chạm phần vỏ Starliner ở góc dưới phải trong cả ba khung. Dấu NASA LIVE cũng nằm dưới logo R. | Dùng góc tiếp cận cùng sự kiện có nền tối trống ở vị trí mốc phải; chọn bản sạch hoặc cắt bỏ dấu NASA LIVE mà không xén tàu. | page_04.jpg |
| s021_ch01 | Cả ba khung là bảng chờ họp báo NASA ngày 13/9, không phải các tiêu đề báo chí mà lời đang kể; bảng chữ nguồn đứng yên suốt cảnh. | Thay bằng các trang báo thật năm 2024 có tiêu đề về hai phi hành gia, dùng chuyển động máy nhẹ và giữ thanh chương ngoài vùng chữ báo. | page_04.jpg |
| s022_ch01 | Cả bốn khung là buổi họp báo của hai phi hành gia, không phải tư liệu về lần Wilmore báo tiếng lạ phát từ loa trên Starliner. | Dùng bản liên lạc gốc lúc Wilmore báo tiếng lạ, kèm tư liệu Starliner đang ghép ISS đúng giai đoạn và mốc ngày 31/8/2024 ở vùng trống. | page_04.jpg |
| s024_ch01 | LỖI NẶNG v5.9: chữ «200 m vor ISS» chạm vỏ Starliner ở góc dưới phải cả ba khung. Cú máy còn lặp s020 và vẫn là cảnh tiếp cận khi lời đã chuyển sang quyết định đưa tổ bay về. | Thay bằng tư liệu NASA công bố quyết định cho Starliner trở về không người lái ngày 24/8/2024; chọn khung có vùng trống cho chữ, không chạm người hay thiết bị. | page_04.jpg |
| s025_ch01 | Ảnh tĩnh cho thấy Starliner trong nhà lắp ráp, không thấy rõ bốn hộp trên mô-đun dịch vụ. Thẻ «200 m vor ISS» biến ảnh mặt đất thành hình của pha tiếp cận ISS. | Bỏ thẻ tiếp cận ISS. Thay bằng ảnh Boeing/NASA đúng mô-đun dịch vụ, có góc nhìn cho thấy vị trí bốn hộp; nếu đánh dấu, dùng khung bốn góc và đặt chữ ở vùng trống. | page_05.jpg |

## Tờ thay thế (chỉ mục)
# Tờ ứng viên E012 thay

114 trang cho 114 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 166,046 token ảnh. Khung: cache 186, file 619.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · s002_ch00 · `ch00_1+5.5` · lời 0.0 s (thay)
> 
- A `hiện tại F28@20.0` F28 20.0-24.0 s · (cảnh đang dùng)
- B `F01@74.0` F01 74.0-78.4 s · Vật thể tối nhỏ nổi trên nền mây trắng phủ Trái Đất · nơi Không gian phía trên Trái Đất
- C `F01@78.4` F01 78.4-82.8 s · Vật thể tối nhỏ dịch nhẹ trên nền các dải mây chéo · nơi Không gian phía trên Trái Đất

## page_02.jpg · s004_ch00 · `ch00_1:Kommandant` · lời 0.0 s (thay)
> 
- A `hiện tại F01@75.0` F01 75.0-79.0 s · (cảnh đang dùng)
- B `F01@78.4` F01 78.4-82.8 s · Vật thể tối nhỏ dịch nhẹ trên nền các dải mây chéo · nơi Không gian phía trên Trái Đất
- C `F28@39.2` F28 39.2-45.0 s · Vành kim loại tròn với các chi tiết cơ khí bên trong · nơi Bên ngoài tàu vũ trụ · hỏng: Lóa cục bộ quanh các đèn

## page_03.jpg · s008_ch00 · `ch00_3` · lời 0.0 s (thay)
> 
- A `F30@19.0` F30 20.0-26.9 s · Khoang hình nón và xuồng nhỏ nổi xa, cạnh vùng nước lấp lánh · nơi Biển khơi, nhìn từ trên cao
- B `I08` I08 ảnh · CFT Crew Portrait Suni Williams and Butch Wilmore

## page_04.jpg · s012_ch01 · `ch01_1:Vier` · lời 0.0 s (thay)
> 
- A `hiện tại F07@144.9` F07 144.9-148.9 s · (cảnh đang dùng)
- B `F07@139.0` F07 139.0-141.7 s · Ba người cầm tài liệu; người bên trái đưa tay lên mặt rồi xòe tay · nơi Phòng điều khiển
- C `F07@124.8` F07 124.9-131.9 s · Nhóm người bên dãy màn hình; một người đứng cầm giấy và ra hiệu bằng tay · nơi Phòng điều khiển

## page_05.jpg · s015_ch01 · `o01` · lời 0.0 s (thay)
> 

## page_06.jpg · s016_ch01 · `ch01_3` · lời 0.0 s (thay)
> 
- A `F01@319.0` F01 319.0-324.8 s · Cận cảnh cửa ghép nối tròn với đèn đỏ phía trên và đèn trắng bên trái · nơi Bên ngoài tàu hoặc trạm không gian · hỏng: Nhiễu hạt ở vùng tối.
- B `F01@324.8` F01 324.8-330.5 s · Vành cửa ghép nối ánh xanh vàng dịch dần về mép phải · nơi Bên ngoài tàu hoặc trạm không gian · hỏng: Nhiễu hạt ở vùng tối.

## page_07.jpg · s017_ch01 · `ch01_3:Daraus` · lời 0.0 s (thay)
> 
- A `hiện tại F20@57.3` F20 57.3-61.3 s · (cảnh đang dùng)
- B `F01@319.0` F01 319.0-324.8 s · Cận cảnh cửa ghép nối tròn với đèn đỏ phía trên và đèn trắng bên trái · nơi Bên ngoài tàu hoặc trạm không gian · hỏng: Nhiễu hạt ở vùng tối.
- C `F01@324.8` F01 324.8-330.5 s · Vành cửa ghép nối ánh xanh vàng dịch dần về mép phải · nơi Bên ngoài tàu hoặc trạm không gian · hỏng: Nhiễu hạt ở vùng tối.

## page_08.jpg · s018_ch01 · `ch01_4` · lời 0.0 s (thay)
> 
- A `F29@69.0` F29 70.0-75.6 s · Các dãy bàn cong với nhiều màn hình sáng và người ngồi làm việc. · nơi Phòng điều khiển nhiệm vụ.
- B `F29@75.6` F29 75.6-82.1 s · Toàn cảnh các bàn điều khiển và màn hình dữ liệu trên tường. · nơi Phòng điều khiển nhiệm vụ.

## page_09.jpg · s019_ch01 · `ch01_4:Wilmore` · lời 0.0 s (thay)
> 
- A `hiện tại F17@30.0` F17 30.0-34.0 s · (cảnh đang dùng)
- B `F29@69.0` F29 70.0-75.6 s · Các dãy bàn cong với nhiều màn hình sáng và người ngồi làm việc. · nơi Phòng điều khiển nhiệm vụ.
- C `F29@75.6` F29 75.6-82.1 s · Toàn cảnh các bàn điều khiển và màn hình dữ liệu trên tường. · nơi Phòng điều khiển nhiệm vụ.

## page_10.jpg · s020_ch01 · `ch01_4:Damit` · lời 0.0 s (thay)
> 
- A `hiện tại F28@93.0` F28 93.0-97.0 s · (cảnh đang dùng)
- B `F29@69.0` F29 70.0-75.6 s · Các dãy bàn cong với nhiều màn hình sáng và người ngồi làm việc. · nơi Phòng điều khiển nhiệm vụ.
- C `F29@75.6` F29 75.6-82.1 s · Toàn cảnh các bàn điều khiển và màn hình dữ liệu trên tường. · nơi Phòng điều khiển nhiệm vụ.

## page_11.jpg · s021_ch01 · `ch01_5` · lời 0.0 s (thay)
> 
- A `hiện tại F27@0.0` F27 0.0-4.0 s · (cảnh đang dùng)
- B `F27@130.0*` F27 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F27@135.0*` F27 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_12.jpg · s022_ch01 · `ch01_5:Aus` · lời 0.0 s (thay)
> 
- A `hiện tại F27@421.0` F27 421.0-425.0 s · (cảnh đang dùng)
- B `F27@130.0*` F27 130.0-135.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F27@135.0*` F27 135.0-140.0 s · (chưa có danh mục cảnh) · chưa có danh mục

## page_13.jpg · s024_ch01 · `ch01_6:Weshalb` · lời 0.0 s (thay)
> 
- A `hiện tại F28@100.0` F28 100.0-104.0 s · (cảnh đang dùng)
- B `F28@83.5` F28 90.0-90.8 s · Một phần vành tròn với đèn đỏ và trắng ở bên phải khung · nơi Bên ngoài tàu vũ trụ
- C `F28@90.8` F28 90.8-98.1 s · Cung vành kim loại sáng sát mép phải, còn lại chủ yếu là nền tối · nơi Bên ngoài tàu vũ trụ

## page_14.jpg · s025_ch01 · `ch01_6:Spur` · lời 0.0 s (thay)
> 
- A `F28@83.5` F28 90.0-90.8 s · Một phần vành tròn với đèn đỏ và trắng ở bên phải khung · nơi Bên ngoài tàu vũ trụ
- B `F28@90.8` F28 90.8-98.1 s · Cung vành kim loại sáng sát mép phải, còn lại chủ yếu là nền tối · nơi Bên ngoài tàu vũ trụ

## page_15.jpg · s040 · `ch02_1` · lời 0.0 s (thay)
> 
- A `hiện tại F03@292.7` F03 292.7-296.7 s · (cảnh đang dùng)
- B `F03@296.8` F03 296.8-300.9 s · Cờ Mỹ tung bay, bảng đếm ngược còn vài giây · nơi Bãi cỏ ngoài trời

## page_16.jpg · s040_p2 · `163.88` · lời 0.0 s (thay)
> 
- A `hiện tại F03@278.0` F03 278.0-282.0 s · (cảnh đang dùng)
- B `F03@296.8` F03 296.8-298.0 s · Cờ Mỹ tung bay, bảng đếm ngược còn vài giây · nơi Bãi cỏ ngoài trời

## page_17.jpg · s053 · `ch02_1:Beide` · lời 0.0 s (thay)
> 
- A `hiện tại F03@404.1` F03 404.1-408.1 s · (cảnh đang dùng)
- B `F03@418.0` F03 418.0-424.1 s · Tên lửa rời bệ với luồng lửa sáng, khói cuộn lan dưới chân tháp · nơi Bãi phóng bên kia mặt nước
- C `F03@422.0` F03 422.0-424.1 s · Tên lửa vượt lên khỏi tháp với đuôi lửa sáng · nơi Bầu trời phía trên bệ phóng

## page_18.jpg · s001 · `ch02_2:Borduhr` · lời 0.0 s (thay)
> 
- A `hiện tại F10@765.0` F10 765.0-769.0 s · (cảnh đang dùng)
- B `F10@179.6` F10 180.0-186.6 s · Luồng lửa phóng vọt lên khỏi khung, khói dày lan ngang bệ. · nơi Bãi phóng ngoài trời ban đêm.
- C `F10@768.4` F10 768.4-772.8 s · Luồng sáng trắng xanh cuộn phía trên một bề mặt cong tối · nơi Không rõ · hỏng: Viền đen hai bên; vùng sáng bị lóa

## page_19.jpg · s005_ch02 · `ch02_2:Ein` · lời 0.0 s (thay)
> 
- A `hiện tại F10@5.0` F10 5.0-9.0 s · (cảnh đang dùng)
- B `F10@179.6` F10 180.0-186.6 s · Luồng lửa phóng vọt lên khỏi khung, khói dày lan ngang bệ. · nơi Bãi phóng ngoài trời ban đêm.
- C `F10@764.0` F10 764.0-768.4 s · Quầng sáng xanh trắng cuộn phía sau mép một thân cong tối. · hỏng: Viền đen hai bên.

## page_20.jpg · s006_ch02 · `ch02_3` · lời 0.0 s (thay)
> 
- A `I20` I20 ảnh · Suni Williams Starliner (NHQ201912220012)

## page_21.jpg · s002 · `ch02_4:Feuchtigkeit` · lời 0.0 s (thay)
> 
- A `hiện tại F13@245.0` F13 245.0-249.0 s · (cảnh đang dùng)
- B `F12@89.6` F12 90.0-94.1 s · Thân trụ trắng cạnh tháp thép, nhìn từ dưới lên · nơi Ngoài trời, chân tháp
- C `F12@98.6` F12 98.6-103.1 s · Mặt tháp mang logo ULA, thân trụ trắng ở giữa · nơi Ngoài trời, trước tháp ULA

## page_22.jpg · s010_ch02 · `ch02_4:Die#3` · lời 0.0 s (thay)
> 
- A `hiện tại F12@100.8` F12 100.8-104.8 s · (cảnh đang dùng)
- B `F12@89.6` F12 90.0-94.1 s · Thân trụ trắng cạnh tháp thép, nhìn từ dưới lên · nơi Ngoài trời, chân tháp
- C `F12@94.1` F12 94.1-98.6 s · Tháp thép và thân trụ trắng với mặt trời bên trái · nơi Ngoài trời, chân tháp

## page_23.jpg · s013 · `ch02_5:Zudem` · lời 0.0 s (thay)
> 
- A `hiện tại F01@600.0` F01 600.0-604.0 s · (cảnh đang dùng)
- B `I21` I21 ảnh · Starliner parachute drop test (KSC-20200919-PH-BOE01_0005)

## page_24.jpg · s013_ch02 · `ch02_5:Der#2` · lời 0.0 s (thay)
> 
- A `hiện tại F07@125.8` F07 125.8-129.8 s · (cảnh đang dùng)
- B `I21` I21 ảnh · Starliner parachute drop test (KSC-20200919-PH-BOE01_0005)

## page_25.jpg · s041 · `ch02_6` · lời 0.0 s (thay)
> 
- A `hiện tại F20@13.6` F20 13.6-17.6 s · (cảnh đang dùng)
- B `F20@4.8` F20 4.8-7.3 s · Cận cảnh phi hành gia trên ghế ngả; người bên cạnh nhấc dây đai · nơi Phòng chuẩn bị
- C `F20@19.8` F20 19.8-26.1 s · Hai phi hành gia bước ra cửa, đi xuống dốc; một người giơ tay chào. · nơi Lối ra của tòa nhà có biểu trưng NASA.

## page_26.jpg · s002_ch03 · `ch03_1:Beide` · lời 0.0 s (thay)
> 
- A `hiện tại F06@30.8` F06 30.8-34.8 s · (cảnh đang dùng)
- B `F06@45.0` F06 45.0-48.5 s · Hai người mặc bộ đồ bay xanh, một người đưa tay chỉnh kính và mũ · nơi Trước tòa nhà có cửa thông gió lớn
- C `F07@139.0` F07 139.0-140.0 s · Ba người cầm tài liệu; người bên trái đưa tay lên mặt rồi xòe tay · nơi Phòng điều khiển

## page_27.jpg · s005_ch03 · `ch03_2` · lời 0.0 s (thay)
> 
- A `hiện tại F01@655.0` F01 655.0-659.0 s · (cảnh đang dùng)
- B `F02@12.4` F02 12.4-16.0 s · Ba người mặc đồ bay xanh đi về phía máy quay, hai người phía trước cầm hoa. · nơi Hành lang
- C `F03@194.2` F03 194.2-198.5 s · Vòi phun giữa lóe lửa vàng ở cuối cảnh · nơi Bên dưới cụm động cơ tại bệ phóng

## page_28.jpg · s006_ch03 · `ch03_2:Gordon` · lời 0.0 s (thay)
> 
- A `hiện tại F03@5.0` F03 5.0-9.0 s · (cảnh đang dùng)
- B `F02@12.4` F02 12.4-16.0 s · Ba người mặc đồ bay xanh đi về phía máy quay, hai người phía trước cầm hoa. · nơi Hành lang
- C `F03@194.2` F03 194.2-198.5 s · Vòi phun giữa lóe lửa vàng ở cuối cảnh · nơi Bên dưới cụm động cơ tại bệ phóng

## page_29.jpg · s008_ch03 · `ch03_3` · lời 0.0 s (thay)
> 
- A `hiện tại F05@120.8` F05 120.8-124.8 s · (cảnh đang dùng)
- B `F05@125.7` F05 125.7-131.2 s · Tên lửa đầu trắng bên tháp giàn thép tối màu · nơi Bệ phóng gần vùng nước rộng, dưới trời nhiều mây
- C `F05@131.2` F05 131.2-136.7 s · Tên lửa và tháp giàn thép nhìn từ trên cao · nơi Khu bệ phóng có đường nội bộ, cây xanh và mặt nước phía sau

## page_30.jpg · s009_ch03 · `ch03_3:Beim#2` · lời 0.0 s (thay)
> 
- A `hiện tại F05@127.0` F05 127.0-131.0 s · (cảnh đang dùng)
- B `F05@119.8` F05 120.0-125.7 s · Tên lửa dựng trên bệ, bao quanh bởi các tháp giàn thép · nơi Khu bệ phóng giữa vùng cây xanh, có mặt nước phía xa
- C `F05@131.2` F05 131.2-136.7 s · Tên lửa và tháp giàn thép nhìn từ trên cao · nơi Khu bệ phóng có đường nội bộ, cây xanh và mặt nước phía sau

## page_31.jpg · s010_ch03 · `ch03_3:knapp` · lời 0.0 s (thay)
> 
- A `hiện tại F05@133.0` F05 133.0-137.0 s · (cảnh đang dùng)
- B `F05@119.8` F05 120.0-125.7 s · Tên lửa dựng trên bệ, bao quanh bởi các tháp giàn thép · nơi Khu bệ phóng giữa vùng cây xanh, có mặt nước phía xa
- C `F05@125.7` F05 125.7-131.2 s · Tên lửa đầu trắng bên tháp giàn thép tối màu · nơi Bệ phóng gần vùng nước rộng, dưới trời nhiều mây

## page_32.jpg · s011_ch03 · `ch03_4` · lời 0.0 s (thay)
> 
- A `hiện tại F29@152.6` F29 152.6-156.6 s · (cảnh đang dùng)
- B `F05@20.6` F05 20.6-24.9 s · Phần trên tháp trắng với logo ULA và cờ Mỹ · nơi Giữa vùng cây xanh và các dải mặt nước
- C `F05@6.1` F05 10.0-11.2 s · Tháp giàn cao và hai cột sét nhìn từ trên không · nơi Khu phóng cạnh mặt nước, bao quanh bởi thảm cây xanh

## page_33.jpg · s014_ch03 · `ch03_4:Nach#2` · lời 0.0 s (thay)
> 
- A `hiện tại F03@34.4` F03 34.4-38.4 s · (cảnh đang dùng)
- B `F05@20.6` F05 20.6-24.9 s · Phần trên tháp trắng với logo ULA và cờ Mỹ · nơi Giữa vùng cây xanh và các dải mặt nước
- C `F05@6.1` F05 10.0-11.2 s · Tháp giàn cao và hai cột sét nhìn từ trên không · nơi Khu phóng cạnh mặt nước, bao quanh bởi thảm cây xanh

## page_34.jpg · s018_ch03 · `ch03_6` · lời 0.0 s (thay)
> 
- A `hiện tại F01@5.0` F01 5.0-9.0 s · (cảnh đang dùng)
- B `F01@27.5` F01 27.5-31.8 s · Các dãy bàn điều khiển có người trực, phía trước là màn hình lớn · nơi Phòng điều khiển
- C `F01@23.0` F01 23.0-27.5 s · Hai bình luận viên đeo tai nghe, ngồi trước các dãy màn hình. · nơi Phòng điều khiển

## page_35.jpg · s020_ch03 · `ch03_7` · lời 0.0 s (thay)
> 
- A `hiện tại F01@58.5` F01 58.5-62.5 s · (cảnh đang dùng)
- B `F01@504.4` F01 504.4-509.9 s · Khối tối phản sáng tiếp tục đổi hướng bên trong cửa khoang. · nơi Cửa thông giữa các khoang của mô-đun không gian.

## page_36.jpg · s001_ch04 · `ch04_1` · lời 0.0 s (thay)
> 
- A `hiện tại F16@240.0` F16 240.0-244.0 s · (cảnh đang dùng)
- B `F16@262.9` F16 262.9-268.9 s · Đốm sáng trắng hiện giữa các khối mây tối · nơi Bầu trời nhiều mây trong ảnh hồng ngoại · năm 2024
- C `F16@244.4` F16 244.4-249.8 s · Đốm sáng trắng dưới dấu chữ thập, cạnh vòng ngắm · nơi Bầu trời xám trong ảnh hồng ngoại · năm 2024

## page_37.jpg · s002_ch04 · `ch04_1:Bei#2` · lời 0.0 s (thay)
> 
- A `hiện tại F16@5.0` F16 5.0-9.0 s · (cảnh đang dùng)
- B `F16@262.9` F16 262.9-268.9 s · Đốm sáng trắng hiện giữa các khối mây tối · nơi Bầu trời nhiều mây trong ảnh hồng ngoại · năm 2024
- C `F16@244.4` F16 244.4-249.8 s · Đốm sáng trắng dưới dấu chữ thập, cạnh vòng ngắm · nơi Bầu trời xám trong ảnh hồng ngoại · năm 2024

## page_38.jpg · s003_ch04 · `ch04_1:Vor` · lời 0.0 s (thay)
> 
- A `hiện tại F29@163.2` F29 163.2-167.2 s · (cảnh đang dùng)
- B `F16@262.9` F16 262.9-268.9 s · Đốm sáng trắng hiện giữa các khối mây tối · nơi Bầu trời nhiều mây trong ảnh hồng ngoại · năm 2024
- C `F16@244.4` F16 244.4-249.8 s · Đốm sáng trắng dưới dấu chữ thập, cạnh vòng ngắm · nơi Bầu trời xám trong ảnh hồng ngoại · năm 2024

## page_39.jpg · s004_ch04 · `ch04_1:Was` · lời 0.0 s (thay)
> 
- A `hiện tại F16@262.0` F16 262.0-266.0 s · (cảnh đang dùng)
- B `F16@262.9` F16 262.9-268.9 s · Đốm sáng trắng hiện giữa các khối mây tối · nơi Bầu trời nhiều mây trong ảnh hồng ngoại · năm 2024
- C `F16@244.4` F16 244.4-249.8 s · Đốm sáng trắng dưới dấu chữ thập, cạnh vòng ngắm · nơi Bầu trời xám trong ảnh hồng ngoại · năm 2024

## page_40.jpg · s042 · `ch04_2` · lời 0.0 s (thay)
> 
- A `hiện tại F09@5.0` F09 5.0-9.0 s · (cảnh đang dùng)
- B `F09@14.9` F09 14.9-19.3 s · Khoang tàu Boeing màu bạc treo trên cáp, có cờ Mỹ trên thân. · nơi Nhà xưởng có cầu trục và cờ Mỹ lớn.
- C `F09@9.5` F09 9.5-12.2 s · Hai người mặc áo phản quang nhìn về phía khoang tàu đang treo · nơi Nhà xưởng lắp ráp

## page_41.jpg · s042_b · `417.7` · lời 0.0 s (thay)
> 
- A `hiện tại F09@15.0` F09 15.0-19.0 s · (cảnh đang dùng)
- B `F09@9.5` F09 9.5-12.2 s · Hai người mặc áo phản quang nhìn về phía khoang tàu đang treo · nơi Nhà xưởng lắp ráp
- C `F09@25.1` F09 25.1-29.1 s · Khoang tàu lơ lửng trên mô-đun trắng; nhân viên đi lại bên dưới. · nơi Nhà xưởng có cờ Mỹ lớn treo trên tường.

## page_42.jpg · s007_ch04 · `ch04_3` · lời 0.0 s (thay)
> 
- A `hiện tại F09@31.6` F09 31.6-35.6 s · (cảnh đang dùng)
- B `F09@25.1` F09 25.1-29.1 s · Khoang tàu lơ lửng trên mô-đun trắng; nhân viên đi lại bên dưới. · nơi Nhà xưởng có cờ Mỹ lớn treo trên tường.
- C `F09@29.1` F09 29.1-31.5 s · Góc thấp nhìn đáy khoang tàu đang treo ngay trên mô-đun trắng. · nơi Sàn thao tác có lan can vàng trong nhà xưởng.

## page_43.jpg · s007_ch04_b · `428.1` · lời 0.0 s (thay)
> 
- A `hiện tại F09@36.9` F09 36.9-40.9 s · (cảnh đang dùng)
- B `F09@14.9` F09 16.9-19.3 s · Khoang tàu Boeing màu bạc treo trên cáp, có cờ Mỹ trên thân. · nơi Nhà xưởng có cầu trục và cờ Mỹ lớn.
- C `F09@25.1` F09 25.1-29.1 s · Khoang tàu lơ lửng trên mô-đun trắng; nhân viên đi lại bên dưới. · nơi Nhà xưởng có cờ Mỹ lớn treo trên tường.

## page_44.jpg · s008_ch04 · `ch04_3:Die` · lời 0.0 s (thay)
> 
- A `hiện tại F09@9.6` F09 9.6-13.6 s · (cảnh đang dùng)
- B `F09@25.1` F09 25.1-29.1 s · Khoang tàu lơ lửng trên mô-đun trắng; nhân viên đi lại bên dưới. · nơi Nhà xưởng có cờ Mỹ lớn treo trên tường.
- C `F09@29.1` F09 29.1-31.5 s · Góc thấp nhìn đáy khoang tàu đang treo ngay trên mô-đun trắng. · nơi Sàn thao tác có lan can vàng trong nhà xưởng.

## page_45.jpg · s008_ch04_b · `433.9` · lời 0.0 s (thay)
> 
- A `hiện tại F12@30.1` F12 30.1-34.1 s · (cảnh đang dùng)
- B `F12@46.8` F12 46.8-50.1 s · Khoang tàu và thân tên lửa trắng nhìn chéo từ trên cao · nơi Bên trong giàn kỹ thuật

## page_46.jpg · s055 · `ch04_4` · lời 0.0 s (thay)
> 
- A `hiện tại F15@913.0` F15 913.0-917.0 s · (cảnh đang dùng)
- B `F15@898.0` F15 898.0-905.9 s · Mép bề mặt cong ở bên trái, với quầng sáng trắng và đốm cam rực ở góc dưới · nơi Không rõ · hỏng: Nhiễu hạt, chói sáng bên trái, phần lớn khung rất tối
- C `F15@913.9` F15 913.9-921.8 s · Quầng cam ở góc dưới trái và các đốm xanh trên nền tối · nơi Không rõ · hỏng: Nhiễu hạt, chói sáng bên trái, phần lớn khung rất tối

## page_47.jpg · s055_p2 · `449.03` · lời 0.0 s (thay)
> 
- A `hiện tại F24@21.8` F24 21.8-25.8 s · (cảnh đang dùng)
- B `F24@33.8` F24 33.8-40.0 s · Người phụ nữ tóc đen mặc đồ bay xanh phát biểu, đưa hai tay lên trước ngực · nơi Bàn họp báo trước rèm xanh đen
- C `F24@41.0` F24 41.0-41.8 s · Người phụ nữ mặc bộ đồ bay xanh nói và đưa hai tay lên minh họa. · nơi Bàn họp báo trước rèm tối, chiếu đèn xanh.

## page_48.jpg · s015 · `ch04_4:Wilmore` · lời 0.0 s (thay)
> 
- A `hiện tại F01@250.0` F01 250.0-254.0 s · (cảnh đang dùng)

## page_49.jpg · s012_ch04 · `ch04_5` · lời 0.0 s (thay)
> 
- A `hiện tại F08@90.0` F08 90.0-94.0 s · (cảnh đang dùng)
- B `F08@93.6` F08 93.6-98.1 s · Cụm thiết bị cố định trên bệ, luồng phụt sáng bên dưới · nơi Khu thử nghiệm, nhìn qua kết cấu kim loại · hỏng: Viền đen hai bên

## page_50.jpg · s013_ch04 · `ch04_5:Der#4` · lời 0.0 s (thay)
> 
- A `hiện tại F08@5.0` F08 5.0-9.0 s · (cảnh đang dùng)
- B `F08@93.6` F08 93.6-98.1 s · Cụm thiết bị cố định trên bệ, luồng phụt sáng bên dưới · nơi Khu thử nghiệm, nhìn qua kết cấu kim loại · hỏng: Viền đen hai bên

## page_51.jpg · s056 · `ch05_1` · lời 0.0 s (thay)
> 
- A `hiện tại F12@34.2` F12 34.2-38.2 s · (cảnh đang dùng)
- B `F12@46.8` F12 46.8-53.2 s · Khoang tàu và thân tên lửa trắng nhìn chéo từ trên cao · nơi Bên trong giàn kỹ thuật
- C `F12@30.0` F12 30.0-34.2 s · Thân tên lửa mang chữ ULA cạnh tháp giàn · nơi Ngoài trời, cạnh tháp giàn

## page_52.jpg · s056_b · `483.4` · lời 0.0 s (thay)
> 
- A `hiện tại F12@40.5` F12 40.5-44.5 s · (cảnh đang dùng)
- B `F12@46.8` F12 46.8-53.2 s · Khoang tàu và thân tên lửa trắng nhìn chéo từ trên cao · nơi Bên trong giàn kỹ thuật
- C `F12@30.0` F12 30.0-34.2 s · Thân tên lửa mang chữ ULA cạnh tháp giàn · nơi Ngoài trời, cạnh tháp giàn

## page_53.jpg · s056_c · `489.4` · lời 0.0 s (thay)
> 
- A `hiện tại F12@46.9` F12 46.9-50.9 s · (cảnh đang dùng)
- B `F12@30.0` F12 30.0-34.2 s · Thân tên lửa mang chữ ULA cạnh tháp giàn · nơi Ngoài trời, cạnh tháp giàn
- C `F12@53.2` F12 53.2-55.0 s · Máy tính xách tay, dụng cụ và các bó cáp · nơi Khu làm việc có nhiều thiết bị · NGẮN

## page_54.jpg · s056_d · `495.4` · lời 0.0 s (thay)
> 
- A `hiện tại F08@128.6` F08 128.6-132.6 s · (cảnh đang dùng)
- B `F08@132.0` F08 132.0-136.4 s · Người đàn ông áo xanh nhạt đeo tai nghe, quay đầu trước máy tính · nơi Dãy bàn máy tính trong phòng điều khiển
- C `F08@145.7` F08 145.7-146.9 s · Hai người ngồi trước màn hình; phía sau có người đeo tai nghe. · nơi Phòng điều khiển · NGẮN

## page_55.jpg · s005_ch05 · `ch05_2` · lời 0.0 s (thay)
> 
- A `hiện tại F09@0.0` F09 0.0-4.0 s · (cảnh đang dùng)
- B `F09@14.9` F09 14.9-19.3 s · Khoang tàu Boeing màu bạc treo trên cáp, có cờ Mỹ trên thân. · nơi Nhà xưởng có cầu trục và cờ Mỹ lớn.
- C `F09@9.5` F09 9.5-12.2 s · Hai người mặc áo phản quang nhìn về phía khoang tàu đang treo · nơi Nhà xưởng lắp ráp

## page_56.jpg · s057 · `ch05_3` · lời 0.0 s (thay)
> 

## page_57.jpg · s062 · `ch05_4` · lời 0.0 s (thay)
> 
- A `hiện tại F17@47.4` F17 47.4-51.4 s · (cảnh đang dùng)
- B `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## page_58.jpg · s016 · `542.82` · lời 0.0 s (thay)
> 
- A `hiện tại F01@840.0` F01 840.0-844.0 s · (cảnh đang dùng)
- B `F01@847.5` F01 847.5-855.0 s · Đồ họa Launch America chuyển sang logo Boeing xanh rồi trở lại.
- C `F01@855.0` F01 855.0-860.0 s · Đồ họa Launch America nhường chỗ cho logo NASA với nét chéo đỏ.

## page_59.jpg · s010_ch05 · `ch05_5:Bei#3` · lời 0.0 s (thay)
> 
- A `hiện tại F14@64.3` F14 64.3-68.3 s · (cảnh đang dùng)
- B `F14@375.8` F14 375.8-383.3 s · Sáu người ngồi sau bàn dài có màn hình NASA, phía sau là ảnh Trái Đất. · nơi Phòng họp báo
- C `F14@388.6` F14 388.6-390.0 s · Người đàn ông tóc bạc đeo kính nói và đưa tay ra hiệu; hai chai nước trên bàn · nơi Bàn họp trước phông hình Trái Đất

## page_60.jpg · s017 · `ch05_6` · lời 0.0 s (thay)
> 
- A `hiện tại F22@38.9` F22 38.9-42.9 s · (cảnh đang dùng)
- B `I07` I07 ảnh · Starliner at Harmony Port (July 2024)

## page_61.jpg · s001_ch06 · `ch06_1` · lời 0.0 s (thay)
> 
- A `hiện tại F14b@30.0` F14b 30.0-34.0 s · (cảnh đang dùng)
- B `F14b@34.3` F14b 34.3-39.7 s · Toàn cảnh bục phát biểu và bàn sáu người, màn hình NASA dưới mặt bàn. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất
- C `F14b@39.7` F14b 39.7-45.0 s · Người ở bục quay về phía bàn dài; một người ngồi bên trái cúi xuống. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất

## page_62.jpg · s003_ch06 · `ch06_1:Wilmore` · lời 0.0 s (thay)
> 
- A `hiện tại F02@8.0` F02 8.0-12.0 s · (cảnh đang dùng)
- B `F14b@34.3` F14b 34.3-39.7 s · Toàn cảnh bục phát biểu và bàn sáu người, màn hình NASA dưới mặt bàn. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất
- C `F14b@39.7` F14b 39.7-45.0 s · Người ở bục quay về phía bàn dài; một người ngồi bên trái cúi xuống. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất

## page_63.jpg · s004_ch06 · `ch06_1:Bill` · lời 0.0 s (thay)
> 
- A `hiện tại F15@600.0` F15 600.0-604.0 s · (cảnh đang dùng)
- B `F14b@34.3` F14b 34.3-39.7 s · Toàn cảnh bục phát biểu và bàn sáu người, màn hình NASA dưới mặt bàn. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất
- C `F14b@39.7` F14b 39.7-45.0 s · Người ở bục quay về phía bàn dài; một người ngồi bên trái cúi xuống. · nơi Phòng họp báo NASA, có cờ Hoa Kỳ và phông Trái Đất

## page_64.jpg · s005_ch06 · `o03` · lời 0.0 s (thay)
> 

## page_65.jpg · s006_ch06 · `ch06_2` · lời 0.0 s (thay)
> 
- A `hiện tại F14@120.0` F14 120.0-124.0 s · (cảnh đang dùng)
- B `F14@133.5` F14 133.5-140.8 s · Người mặc vest xanh đậm ngẩng lên phát biểu, trước mặt có micro và chai nước. · nơi Phòng họp báo, phông Trái Đất và bầu trời sao
- C `F14@126.3` F14 126.3-133.5 s · Người đàn ông thắt cà vạt xanh ngẩng lên khi phát biểu · nơi Bàn họp báo, phông xanh hình Trái Đất và các đốm sáng

## page_66.jpg · s007_ch06 · `ch06_2:Auf` · lời 0.0 s (thay)
> 
- A `hiện tại F08@122.4` F08 122.4-126.4 s · (cảnh đang dùng)
- B `F14@133.5` F14 133.5-140.8 s · Người mặc vest xanh đậm ngẩng lên phát biểu, trước mặt có micro và chai nước. · nơi Phòng họp báo, phông Trái Đất và bầu trời sao
- C `F14@126.3` F14 126.3-133.5 s · Người đàn ông thắt cà vạt xanh ngẩng lên khi phát biểu · nơi Bàn họp báo, phông xanh hình Trái Đất và các đốm sáng

## page_67.jpg · s008_ch06 · `ch06_2:Für#2` · lời 0.0 s (thay)
> 
- A `hiện tại F23@30.0` F23 30.0-34.0 s · (cảnh đang dùng)
- B `F14@133.5` F14 133.5-140.8 s · Người mặc vest xanh đậm ngẩng lên phát biểu, trước mặt có micro và chai nước. · nơi Phòng họp báo, phông Trái Đất và bầu trời sao
- C `F14@126.3` F14 126.3-133.5 s · Người đàn ông thắt cà vạt xanh ngẩng lên khi phát biểu · nơi Bàn họp báo, phông xanh hình Trái Đất và các đốm sáng

## page_68.jpg · s019 · `ch06_3` · lời 0.0 s (thay)
> 
- A `hiện tại F01@320.0` F01 320.0-324.0 s · (cảnh đang dùng)
- B `F01@324.8` F01 324.8-330.5 s · Vành cửa ghép nối ánh xanh vàng dịch dần về mép phải · nơi Bên ngoài tàu hoặc trạm không gian · hỏng: Nhiễu hạt ở vùng tối.

## page_69.jpg · s043 · `ch06_3:Für#2` · lời 0.0 s (thay)
> 
- A `hiện tại F20@26.1` F20 26.1-30.1 s · (cảnh đang dùng)
- B `F20@44.0` F20 44.0-46.1 s · Hai phi hành gia mặc đồ trắng đi cạnh nhau về phía máy quay · nơi Hành lang kín có cửa sổ lớn hai bên
- C `F20@4.8` F20 6.1-7.3 s · Cận cảnh phi hành gia trên ghế ngả; người bên cạnh nhấc dây đai · nơi Phòng chuẩn bị

## page_70.jpg · s044 · `ch06_3:Ihre` · lời 0.0 s (thay)
> 

## page_71.jpg · s020 · `ch06_4` · lời 0.0 s (thay)
> 
- A `hiện tại F03@219.2` F03 219.2-223.2 s · (cảnh đang dùng)
- B `F20@44.0` F20 44.0-46.8 s · Hai phi hành gia mặc đồ trắng đi cạnh nhau về phía máy quay · nơi Hành lang kín có cửa sổ lớn hai bên
- C `F20@63.4` F20 63.4-65.0 s · Tên lửa vọt lên khỏi bệ, khói trắng lan rộng bên dưới · nơi Toàn cảnh khu phóng nhìn từ trên cao

## page_72.jpg · s015_ch06 · `ch06_5` · lời 0.0 s (thay)
> 
- A `hiện tại F13@60.0` F13 60.0-64.0 s · (cảnh đang dùng)
- B `F14@479.0` F14 480.0-486.4 s · Sáu người ngồi sau bàn dài; một người đưa tay về phía giấy trên bàn. · nơi Phòng họp báo NASA, phông Trái Đất

## page_73.jpg · s021 · `o04` · lời 0.0 s (thay)
> 

## page_74.jpg · s018_ch07 · `o05` · lời 0.0 s (thay)
> 

## page_75.jpg · s046 · `ch07_2` · lời 0.0 s (thay)
> 
- A `hiện tại F01@650.0` F01 650.0-654.0 s · (cảnh đang dùng)
- B `F01@661.2` F01 661.2-664.2 s · Cả nhóm tụ lại trước máy quay, hai người mặc bộ đồ xanh ở hàng trước. · nơi Khoang tàu vũ trụ
- C `F01@654.6` F01 654.6-661.2 s · Cảnh nhóm người trong khoang chuyển sang toàn cảnh phòng điều khiển đang chiếu hình ảnh từ khoang. · nơi Khoang tàu vũ trụ và phòng điều khiển · hỏng: Có mối cắt sang phòng điều khiển.

## page_76.jpg · s022_ch07 · `ch07_3:Eine` · lời 0.0 s (thay)
> 
- A `hiện tại F15@1218.0` F15 1218.0-1222.0 s · (cảnh đang dùng)
- B `F15@1219.5` F15 1219.5-1226.3 s · Cận cảnh cổng ghép tròn, nắp mở lệch lên góc phải · nơi Bên ngoài khoang tàu, trong không gian
- C `F15@1205.8` F15 1205.8-1212.7 s · Khoang tàu trắng lùi sang trái, khe hở với cụm ghép nối rộng dần · nơi Ngoài không gian · hỏng: Vỏ tàu hơi cháy sáng, viền ám màu

## page_77.jpg · s023_ch07 · `ch07_3:Suni` · lời 0.0 s (thay)
> 
- A `F15@1219.5` F15 1219.5-1226.3 s · Cận cảnh cổng ghép tròn, nắp mở lệch lên góc phải · nơi Bên ngoài khoang tàu, trong không gian
- B `F15@1205.8` F15 1205.8-1212.7 s · Khoang tàu trắng lùi sang trái, khe hở với cụm ghép nối rộng dần · nơi Ngoài không gian · hỏng: Vỏ tàu hơi cháy sáng, viền ám màu

## page_78.jpg · s022 · `o06` · lời 0.0 s (thay)
> 

## page_79.jpg · s025_ch07 · `ch07_4` · lời 0.0 s (thay)
> 
- A `hiện tại F08@139.9` F08 139.9-143.9 s · (cảnh đang dùng)
- B `F15@2118.1` F15 2118.1-2125.0 s · Khoang tàu nhỏ dịch chuyển trên nền đen, cuối cảnh thấy các dải trên thân · nơi Ngoài không gian · hỏng: Đầu cảnh vật thể quá sáng, ít chi tiết
- C `F15@2111.0` F15 2111.0-2118.1 s · Từ góc rộng có mép kết cấu sang góc gần hơn với vật thể trắng tròn · nơi Ngoài không gian · hỏng: Mối cắt đổi góc; vật thể trắng mất chi tiết

## page_80.jpg · s027_ch07 · `ch07_4:Für` · lời 0.0 s (thay)
> 
- A `hiện tại F21@118.0` F21 118.0-122.0 s · (cảnh đang dùng)
- B `F15@2118.1` F15 2118.1-2125.0 s · Khoang tàu nhỏ dịch chuyển trên nền đen, cuối cảnh thấy các dải trên thân · nơi Ngoài không gian · hỏng: Đầu cảnh vật thể quá sáng, ít chi tiết
- C `F15@2111.0` F15 2111.0-2118.1 s · Từ góc rộng có mép kết cấu sang góc gần hơn với vật thể trắng tròn · nơi Ngoài không gian · hỏng: Mối cắt đổi góc; vật thể trắng mất chi tiết

## page_81.jpg · s030_ch07 · `ch07_5` · lời 0.0 s (thay)
> 
- A `hiện tại F16@330.0` F16 330.0-334.0 s · (cảnh đang dùng)
- B `F16@354.8` F16 354.8-360.0 s · Các tán dù bung rộng, dây dài treo một vật sáng · nơi Bầu trời nhiều mây
- C `I05` I05 ảnh · Starliner CFT Recovery at White Sands (Sept 2024)

## page_82.jpg · s031_ch07 · `ch07_5:Airbags` · lời 0.0 s (thay)
> 
- A `hiện tại F16@355.8` F16 355.8-359.8 s · (cảnh đang dùng)
- B `I05` I05 ảnh · Starliner CFT Recovery at White Sands (Sept 2024)

## page_83.jpg · s032_ch07 · `ch07_5:Die` · lời 0.0 s (thay)
> 
- A `F16@354.8` F16 354.8-360.0 s · Các tán dù bung rộng, dây dài treo một vật sáng · nơi Bầu trời nhiều mây
- B `I05` I05 ảnh · Starliner CFT Recovery at White Sands (Sept 2024)

## page_84.jpg · s025 · `o07` · lời 0.0 s (thay)
> 

## page_85.jpg · s037_ch07 · `ch07_7:Zena` · lời 0.0 s (thay)
> 
- A `hiện tại F21@180.0` F21 180.0-184.0 s · (cảnh đang dùng)
- B `F21@194.0` F21 194.0-200.3 s · Thân tên lửa trắng có các khoang sẫm màu, luồng lửa kéo xuống mép khung · nơi Bầu trời xám
- C `F21@183.1` F21 183.1-187.2 s · Tên lửa vọt lên, để lại luồng lửa sáng và vệt khói mờ · nơi Bầu trời xám

## page_86.jpg · s047 · `ch07_8` · lời 0.0 s (thay)
> 

## page_87.jpg · s001_ch08 · `ch08` · lời 0.0 s (thay)
> 

## page_88.jpg · s002_ch08 · `ch08_1:Oleg` · lời 0.0 s (thay)
> 
- A `P02` P02 ảnh · Suni Williams aboard ISS (Nov 2024)
- B `P10` P10 ảnh · Oleg Kononenko (jsc2023e052791)

## page_89.jpg · s026 · `ch08_2` · lời 0.0 s (thay)
> 
- A `hiện tại F18@69.4` F18 69.4-73.4 s · (cảnh đang dùng)
- B `F18@10.8` F18 10.8-14.4 s · Người áo đỏ, đeo găng xanh, đưa ống trụ trong suốt có vạch vàng về phía máy quay · nơi Khoang trạm vũ trụ với cửa tròn và nhiều dây cáp
- C `F18@18.3` F18 18.3-22.2 s · Dụng cụ cầm tay và khoang thiết bị có cửa tròn · nơi Bên trong trạm vũ trụ

## page_90.jpg · s004_ch08 · `ch08_2:Zusammen` · lời 0.0 s (thay)
> 
- A `hiện tại F18@12.0` F18 12.0-16.0 s · (cảnh đang dùng)
- B `F18@18.3` F18 18.3-22.2 s · Dụng cụ cầm tay và khoang thiết bị có cửa tròn · nơi Bên trong trạm vũ trụ
- C `F18@24.7` F18 24.7-26.7 s · Hai người giữa các cụm thiết bị, người phía trước vẫy tay · nơi Bên trong trạm vũ trụ

## page_91.jpg · s027 · `ch08_2:Zusammen+5.0` · lời 0.0 s (thay)
> 
- A `hiện tại F18@4.0` F18 4.0-8.0 s · (cảnh đang dùng)
- B `F18@10.8` F18 10.8-14.4 s · Người áo đỏ, đeo găng xanh, đưa ống trụ trong suốt có vạch vàng về phía máy quay · nơi Khoang trạm vũ trụ với cửa tròn và nhiều dây cáp
- C `F18@18.3` F18 18.3-22.2 s · Dụng cụ cầm tay và khoang thiết bị có cửa tròn · nơi Bên trong trạm vũ trụ

## page_92.jpg · s048 · `ch08_4` · lời 0.0 s (thay)
> 

## page_93.jpg · s051 · `ch08_5:mit` · lời 0.0 s (thay)
> 
- A `hiện tại F21@126.9` F21 126.9-130.9 s · (cảnh đang dùng)
- B `F21@133.5` F21 133.5-140.2 s · Tên lửa nhấc lên khỏi bệ, khói trắng trào ra bên dưới. · nơi Bệ phóng ven biển.
- C `F21@140.2` F21 140.2-146.9 s · Thân tên lửa mang logo NASA vút qua khung hình, để lại luồng lửa và mây khói. · nơi Bệ phóng ven biển.

## page_94.jpg · s015_ch08 · `ch08_6` · lời 0.0 s (thay)
> 
- A `hiện tại F22@300.0` F22 300.0-304.0 s · (cảnh đang dùng)
- B `F30@73.7` F30 73.7-80.7 s · Xuồng nhỏ bên trái khoang nổi, tàu lớn có khung nâng ở phía sau · nơi Biển khơi dưới trời xanh
- C `F30@66.6` F30 66.6-73.7 s · Khoang nổi ở giữa khung, xuồng khuất dần sau khoang, tàu lớn xuất hiện bên phải · nơi Biển khơi, thấy đường chân trời

## page_95.jpg · s003_ch09 · `ch09_3` · lời 0.0 s (thay)
> 
- A `hiện tại F24@15.8` F24 15.8-19.8 s · (cảnh đang dùng)
- B `F24@33.8` F24 33.8-35.0 s · Người phụ nữ tóc đen mặc đồ bay xanh phát biểu, đưa hai tay lên trước ngực · nơi Bàn họp báo trước rèm xanh đen
- C `F24@4.0` F24 10.0-11.5 s · Người đàn ông mặc đồ bay xanh phát biểu và ra hiệu bằng tay sau micro bàn · nơi Bàn họp báo trước rèm xanh đen

## page_96.jpg · s005_ch09_p2 · `1030.04` · lời 0.0 s (thay)
> 
- A `hiện tại F03@123.9` F03 123.9-127.9 s · (cảnh đang dùng)
- B `F03@137.1` F03 137.1-143.3 s · Tên lửa cạnh tháp, hơi trắng phụt ra gần chân · nơi Bệ phóng ngoài trời
- C `F03@130.9` F03 130.9-137.1 s · Tên lửa trắng dựng cạnh tháp giàn thép · nơi Bệ phóng ngoài trời

## page_97.jpg · s005_ch09_p3 · `1036.22` · lời 0.0 s (thay)
> 
- A `hiện tại F03@204.6` F03 204.6-208.6 s · (cảnh đang dùng)
- B `F03@194.2` F03 194.2-198.5 s · Vòi phun giữa lóe lửa vàng ở cuối cảnh · nơi Bên dưới cụm động cơ tại bệ phóng
- C `F03@189.8` F03 189.8-194.2 s · Các miệng vòi phun hình chuông và khung đỡ kim loại · nơi Bên dưới cụm động cơ tại bệ phóng

## page_98.jpg · s030 · `ch09_6` · lời 0.0 s (thay)
> 
- A `hiện tại F24@120.0` F24 120.0-124.0 s · (cảnh đang dùng)
- B `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_99.jpg · s033 · `ch09_7:Erst` · lời 0.0 s (thay)
> 
- A `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)
- B `F28@7.8` F28 7.8-15.0 s · Cụm thiết bị hình tròn với đèn trắng, xanh và đỏ · nơi Bên ngoài tàu vũ trụ · hỏng: Lóa đèn che nhiều chi tiết

## page_100.jpg · s012_ch09 · `ch09_8` · lời 0.0 s (thay)
> 
- A `P06` P06 ảnh · NASA Administrator Jared Isaacman (2026)
- B `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_101.jpg · s013_ch09 · `ch09_8:Die#2` · lời 0.0 s (thay)
> 
- A `P06` P06 ảnh · NASA Administrator Jared Isaacman (2026)
- B `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_102.jpg · s015_ch09 · `ch09_9:Wilmore` · lời 0.0 s (thay)
> 
- A `hiện tại F06@80.0` F06 80.0-84.0 s · (cảnh đang dùng)
- B `F06@68.7` F06 68.7-73.5 s · Hai xe mui trần đỏ và người mặc đồ bay xanh vừa đi vừa vẫy tay · nơi Sân bãi phóng, có tên lửa và các tháp ở hậu cảnh
- C `F06@79.0` F06 79.0-79.8 s · Cận cảnh người đội mũ và đeo kính râm ngồi trong xe mui trần đỏ · NGẮN

## page_103.jpg · s034 · `ch09_9:Wir` · lời 0.0 s (thay)
> 
- A `hiện tại F24@40.0` F24 40.0-44.0 s · (cảnh đang dùng)
- B `F06@68.7` F06 68.7-73.5 s · Hai xe mui trần đỏ và người mặc đồ bay xanh vừa đi vừa vẫy tay · nơi Sân bãi phóng, có tên lửa và các tháp ở hậu cảnh
- C `F06@79.8` F06 79.8-85.0 s · Ô tô mui trần đỏ, tài xế giơ tay · nơi Đường nội bộ cạnh hàng rào và các công trình công nghiệp

## page_104.jpg · s001_ch10 · `ch10_1` · lời 0.0 s (thay)
> 
- A `hiện tại F05@180.5` F05 180.5-184.5 s · (cảnh đang dùng)
- B `F05@185.2` F05 185.2-190.9 s · Tên lửa dựng đứng cạnh tháp giàn thép · nơi Bãi phóng, phía sau là rừng và vùng nước
- C `F05@199.5` F05 199.5-206.7 s · Tên lửa, tháp phóng và các công trình quanh chân bệ · nơi Bãi phóng cạnh vùng nước rộng

## page_105.jpg · s003_ch10 · `ch10_1:Der#3` · lời 0.0 s (thay)
> 
- A `hiện tại F05@200.5` F05 200.5-204.5 s · (cảnh đang dùng)
- B `F05@179.5` F05 180.0-185.2 s · Toàn cảnh tên lửa đứng giữa các tháp thép dưới trời mây · nơi Khu bệ phóng giữa vùng cây xanh, có công trình trắng ở xa
- C `F05@185.2` F05 185.2-190.9 s · Tên lửa dựng đứng cạnh tháp giàn thép · nơi Bãi phóng, phía sau là rừng và vùng nước

## page_106.jpg · s059 · `ch10_2` · lời 0.0 s (thay)
> 
- A `hiện tại F16@250.9` F16 250.9-254.9 s · (cảnh đang dùng)
- B `F16@262.9` F16 262.9-268.9 s · Đốm sáng trắng hiện giữa các khối mây tối · nơi Bầu trời nhiều mây trong ảnh hồng ngoại · năm 2024
- C `F16@244.4` F16 244.4-249.8 s · Đốm sáng trắng dưới dấu chữ thập, cạnh vòng ngắm · nơi Bầu trời xám trong ảnh hồng ngoại · năm 2024

## page_107.jpg · s060 · `ch10_2:Nach` · lời 0.0 s (thay)
> 
- A `hiện tại F15@900.0` F15 900.0-904.0 s · (cảnh đang dùng)
- B `F15@905.9` F15 905.9-913.9 s · Bề mặt cong khuất dần vào bóng tối, với các đốm sáng xanh và cam · nơi Không rõ · hỏng: Nhiễu hạt, chói sáng bên trái, phần lớn khung rất tối
- C `F15@913.9` F15 913.9-920.0 s · Quầng cam ở góc dưới trái và các đốm xanh trên nền tối · nơi Không rõ · hỏng: Nhiễu hạt, chói sáng bên trái, phần lớn khung rất tối

## page_108.jpg · s006_ch10 · `ch10_3` · lời 0.0 s (thay)
> 
- A `hiện tại F01@720.5` F01 720.5-724.5 s · (cảnh đang dùng)
- B `F01@724.0` F01 724.0-728.5 s · Cả nhóm mỉm cười; người mặc đồ bay xanh bên phải cầm micro. · nơi Bên trong mô-đun không gian.
- C `F01@743.5` F01 743.5-748.6 s · Người mặc đồ bay xanh cầm micro; người áo đen giữa nhóm đưa tay lên cằm. · nơi Bên trong mô-đun không gian.

## page_109.jpg · s035 · `ch10_4:Airbus` · lời 0.0 s (thay)
> 
- A `hiện tại F26@136.2` F26 136.2-140.2 s · (cảnh đang dùng)
- B `F26@179.3` F26 180.0-181.7 s · Dãy tấm đen, dây trên sàn và hai bảng trắng · nơi Xưởng kỹ thuật, nhìn từ trên cao
- C `F26@196.0` F26 196.0-202.3 s · Một người mặc đồ bảo hộ đi dọc dãy tấm đen · nơi Xưởng kỹ thuật, nhìn từ trên cao

## page_110.jpg · s010_ch10 · `ch10_4:Beim` · lời 0.0 s (thay)
> 
- A `hiện tại F02@2.8` F02 2.8-6.8 s · (cảnh đang dùng)
- B `F26@179.3` F26 180.0-181.7 s · Dãy tấm đen, dây trên sàn và hai bảng trắng · nơi Xưởng kỹ thuật, nhìn từ trên cao
- C `F26@196.0` F26 196.0-202.3 s · Một người mặc đồ bảo hộ đi dọc dãy tấm đen · nơi Xưởng kỹ thuật, nhìn từ trên cao

## page_111.jpg · s015_ch10 · `ch10_6:Sie` · lời 0.0 s (thay)
> 
- A `hiện tại F03@285.7` F03 285.7-289.7 s · (cảnh đang dùng)
- B `F19@96.5` F19 96.5-101.7 s · Người mặc áo đỏ đưa micro lên, tóc bồng quanh đầu · nơi Khoang quan sát nhiều cửa sổ của trạm vũ trụ
- C `F19@101.7` F19 101.7-106.8 s · Người mặc áo đỏ nói vào micro và đưa tay lên · nơi Khoang quan sát nhiều cửa sổ của trạm vũ trụ

## page_112.jpg · s038 · `ch10_7` · lời 0.0 s (thay)
> 
- A `hiện tại F05@150.0` F05 150.0-154.0 s · (cảnh đang dùng)
- B `F28@83.5` F28 83.5-90.0 s · Một phần vành tròn với đèn đỏ và trắng ở bên phải khung · nơi Bên ngoài tàu vũ trụ
- C `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_113.jpg · s017_ch10 · `ch10_7:Rund` · lời 0.0 s (thay)
> 
- A `hiện tại F28@77.0` F28 77.0-81.0 s · (cảnh đang dùng)
- B `F28@83.5` F28 83.5-90.0 s · Một phần vành tròn với đèn đỏ và trắng ở bên phải khung · nơi Bên ngoài tàu vũ trụ
- C `D01` D01 ảnh · NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026)

## page_114.jpg · s039_p2 · `1263.56` · lời 0.0 s (thay)
> 
- A `hiện tại F23@42.6` F23 42.6-46.6 s · (cảnh đang dùng)
- B `F23@36.2` F23 36.2-42.5 s · Đốm trắng có vệt sáng ngắn cạnh dấu chữ thập · nơi Vùng trời có mây qua camera theo dõi · năm 2025
- C `F23@48.8` F23 48.8-55.0 s · Đốm sáng mờ dần rồi không còn thấy rõ cạnh dấu chữ thập · nơi Vùng trời có mây qua camera theo dõi · năm 2025

## Mốc không có ứng viên (sửa bảng phủ hoặc --more --src/--range)
- s015_ch01: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s015: không có ứng viên thay trong đoạn bảng phủ ch04_4 (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s057: không có ứng viên thay trong đoạn bảng phủ ch05_3 (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s005_ch06: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s044: không có ứng viên thay trong đoạn bảng phủ ch06_3 (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s021: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s018_ch07: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s022: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s025: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s047: không có ứng viên thay trong đoạn bảng phủ ch07_8 (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s001_ch08: không có ứng viên thay trong đoạn bảng phủ ? (Opus: --more --src/--range hoặc sửa bảng phủ): 
- s048: không có ứng viên thay trong đoạn bảng phủ ch08_4 (Opus: --more --src/--range hoặc sửa bảng phủ): 


## Trang tờ thay thế (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_03.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_05.jpg` (~226 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_06.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_07.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_08.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_09.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_10.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_11.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_12.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_13.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_14.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_15.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_16.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_17.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_18.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_19.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_20.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_21.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_22.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_23.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_24.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_25.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_26.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_27.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_28.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/candidates/thay/page_29.jpg` (~1,700 token)
