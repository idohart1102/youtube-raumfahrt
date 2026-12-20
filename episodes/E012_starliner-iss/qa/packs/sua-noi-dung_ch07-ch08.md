# Gói phiên Opus: sua-noi-dung ch07,ch08 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **13,262 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch07+ch08 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch07+ch08 (dòng lỗi) | 3,682 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch07+ch08 (edl theo chương) | 2,479 |  |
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

## Phiếu chương ch07+ch08 (dòng lỗi)
(trích 21 dòng từ qc-chapter_ch07_v4.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 00:00–00:04 (s045) | **nặng** | Câu mở chương nói Wilmore nghe tiếng lạ „aus einem Lautsprecher in Starliner“. Hình ở ô 00:01 và 00:03 là phòng thí nghiệm ISS, hai người đang làm việc. Không thấy Starliner, cũng không thấy loa. Hình chưa khai stand_in. | Thay bằng tư liệu bên trong Calypso khi đang cập trạm (cửa Harmony–Starliner, bảng liên lạc). Nếu không có tư liệu đó, dùng ảnh thật nội thất Starliner CFT tháng 6–8/2024 có máy đẩy, và viết lại câu để không khẳng định hình là lúc đó. |
| 00:04–00:10 (s045_b) | nhẹ | Lời nói „Er hält das Mikrofon näher heran“. Ô 00:05–00:09 là ba phi hành gia cầm tấm bảng trắng, không thấy micrô. | Thay bằng góc cận tay cầm micrô hoặc thiết bị liên lạc trên ISS năm 2024. Nếu không có, nối thẳng sang hình của o05. |
| 00:10–00:16 (trong o05) | **nặng** | Ô 00:11–00:15 là một khoang trắng có nắp mũi mở và gai ăng-ten bên trái. Dáng khoang trùng với clip **Crew Dragon** ở 02:23–02:27. Trong lúc đó tiếng gốc đang nói về tiếng ping trong **Starliner**, tức là sai vật. Clip này còn bị dùng lại hai lần trong chương. (Khung nhỏ, tôi nhận ra ở mức khá chắc, chưa chắc tuyệt đối.) | Đổi sang tư liệu Starliner Calypso đang cập Harmony, quay từ camera ngoài trạm năm 2024. Giữ clip Dragon chỉ cho đoạn 02:17–02:27. |
| 00:16–00:22 | nhẹ | Người đeo đèn đầu, đang cười cạnh bộ đồ EMU: **tôi không nhận ra người** (không chắc là Wilmore). Sắc thái vui cười nằm dưới đoạn ping bí ẩn. | Nếu không phải Wilmore hay Williams thì thay. Ưu tiên khung trung tính trong Starliner hoặc ISS cuối tháng 8/2024. |
| 00:22–00:26 | nhẹ | Hình chỉ có chân người mặc quần đỏ, không thấy mặt, dưới câu „Die Aufnahme geht um die Welt…“. Hình chung chung. | Thay bằng tư liệu Space-to-Ground, hoặc chuyển sang cảnh Wilmore/Williams sớm hơn. |
| 00:46–00:54 | nhẹ | Ảnh tĩnh Starliner nhìn qua cửa sổ, đứng yên khoảng 8 s, các ô không thấy máy đẩy. Không rõ ảnh chụp lúc tiếp cận tháng 6 hay lúc rời trạm 6/9. Lời đang nói „rasch auf Abstand“. Hình có thể đúng vật nhưng đúng thời điểm thì chưa chắc. | Nếu ảnh không phải ngày 6/9: dời sang câu „Suni Williams sieht ihr … nach“ hoặc thay bằng clip rời trạm (như ô 00:55). Thêm chuyển động máy. |
| 00:56–01:02 và 01:14–01:18 | nhẹ | Khung đêm vỡ khối (macroblock), có vệt trắng ngang, gần như nhiễu số. Cùng một clip dùng **hai lần**. Lần thứ hai nằm dưới câu GPS/„dritter Fehler“ nên không khớp lời. | Thay bằng bản tư liệu sạch hơn hoặc cắt bỏ. Lần thứ hai đổi sang phòng điều khiển hoặc đồ họa quỹ đạo bằng PNG. |
| 01:06–01:14 | nhẹ | Khoảng 8 s gần như toàn đen, chỉ có một chấm sáng và mép kết cấu trạm. Đoạn này chùng, sát mức „khung chỉ có nền“. | Cắt còn tối đa 3 s, phần còn lại dùng MCC hoặc tư liệu tàu trên đường về. |
| 01:19–01:22 (s023) | **nặng** | LỖI NẶNG v5.9: chữ „Ende Aug. 2024“ của thanh chương đè lên áo trắng của nhân viên tiền cảnh góc dưới trái (ô 01:19, 01:21). | Phóng hoặc căn khung lên, hoặc chọn góc máy có vùng trống ở góc dưới trái. Giữ thanh chương ở vị trí chuẩn. |
| 01:23–01:28 | nhẹ | Ô 01:25–01:27 là nền xám sương, không nhận ra chủ thể, kéo dài khoảng 4 s, chạm trần cảnh nhòe. | Rút còn ≤ 2 s hoặc cắt thẳng tới lúc dù bung. |
| 01:29–01:37 | nhẹ | Lời nói „drei Fallschirme“ nhưng các ô 01:33–01:37 chỉ thấy rõ 2 tán dù. | Căn khung rộng hơn hoặc chọn đoạn thấy đủ 3 dù. |
| 01:30–01:32 (s030_ch07) | **nặng** | LỖI NẶNG v5.9: vạch thanh chương chạm khoang Calypso ở ô 01:31 (khoang nằm sát đáy). | Căn khung lên để khoang cách đáy ≥ 180 px, hoặc chọn đoạn khoang còn ở cao. |
| 01:33–01:39 (s281) | **nặng** | Lời „Airbags fangen den Aufprall ab, und Calypso landet sicher“ (Whisper khoảng 01:33–01:39). Ô 01:33–01:37 vẫn là khoang đang treo dù trên cao, ô 01:39 nhảy sang xe cứu hộ. Không có cú chạm đất, nên hình ngược trạng thái lời khẳng định. | Cắt tới đoạn túi khí chạm đất ở White Sands (đêm 6–7/9/2024), khớp nhịp chữ „Airbags“. |
| 01:46–01:54 | nhẹ | Góc phải trên là logo NASA tròn của bản phát họp báo, nằm đúng chỗ logo R. Ở các ô này tôi không thấy logo R rõ. Đây là logo của bên khác và có thể làm mất logo R. | Phóng khoảng 110% hoặc cắt khung để bỏ logo NASA. Kiểm tra logo R hiện đủ. |
| 01:54–02:00 | nhẹ | Cảnh phóng Falcon 9 nằm dưới câu „zwei Plätze … freimachen“, trước khi lời kể việc phóng. Từ 02:07 lại có cảnh phóng thứ hai, thành ra hai cảnh phóng gần như cùng loại. | Câu „freimachen“ dùng ảnh/tư liệu Crew-9 hoặc cảnh huấn luyện. Chỉ giữ một cảnh phóng ở 02:07. |
| 02:00–02:04 | nhẹ | Chân dung đen trắng nghiêng mặt, đội mũ: **tôi không nhận ra người**, không xác nhận được đây là Zena Cardman. | Đối chiếu nguồn. Nếu không phải Cardman thì thay bằng chân dung chính thức của Cardman. |
| 02:04–02:07 (s121) | **nặng** | LỖI NẶNG v5.9: chữ mốc trái của thanh chương đè lên áo và miếng vá trên bộ đồ của Stephanie Wilson (ô 02:05). Ảnh còn là chân dung năm 2019, trước Crew-9; lời không khẳng định thời điểm nên phần này chỉ là ghi chú. | Bố cục lại ảnh để thân người nằm trên thanh chương. Ưu tiên ảnh Wilson năm 2024. |
| 02:22–02:27 | nhẹ | Câu kết chương (kiểu kết vật) là „zwei leere Sitze und zwei SpaceX-Anzüge, maßgeschneidert“. Hình lại là vỏ ngoài Dragon, không thấy ghế hay bộ đồ. Clip này cũng là clip bị dùng lại ở 00:11. | Dùng tư liệu nội thất Freedom (ghế trống, bộ đồ) khi cập trạm 29/9/2024. Nếu không có, giữ vỏ ngoài nhưng phải bỏ cảnh dùng ở 00:11. |
- **Đối chiếu lời:** Bản Whisper khớp đủ mọi câu của kịch bản ch07, không thiếu, không thừa, không lặp. „Kalypso“, „Sina Cartman“, „Nick Haig“, „Gorbunov“ là cách Whisper ghi chữ, phù hợp với cách đọc đã duyệt trong lexicon_ok. Không có bằng chứng đọc sai tên, số hay năm.
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 62; LỖI NẶNG: 6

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


## Cảnh ch07+ch08 (edl theo chương)
{"id": "s045", "ch": "ch07", "at": "ch07_1", "kind": "clip", "year": 2024, "src": "F17", "in": 151.8}
{"id": "s045_b", "ch": "ch07", "at": 715.24, "kind": "still", "year": 2024, "img": "I99", "motion": "in", "anchor": {"x": 0.5, "y": 0.5}}
{"id": "s300", "ch": "ch07", "at": "o05", "kind": "still", "year": 2024, "img": "I76", "motion": "out", "anchor": {"x": 0.5, "y": 0.5}, "stand_in": "Starliner nahe ISS, Juni 2024 (Funkspruch 31.08.2024 ohne Kamerabild)"}
{"id": "s117", "ch": "ch07", "at": 726.77, "kind": "still", "year": 2024, "img": "I170", "motion": "in", "anchor": {"x": 0.5, "y": 0.5}, "stand_in": "Wilmore auf der ISS 2024 (Raumanzug-Wartung), nicht der 31.08."}
{"id": "s046", "ch": "ch07", "at": "ch07_2", "kind": "clip", "year": 2024, "src": "F17", "in": 100.1}
{"id": "s058", "ch": "ch07", "at": "ch07_2:Die#4", "kind": "clip", "year": 2024, "src": "F17", "in": 159.35}
{"id": "s058_c", "ch": "ch07", "at": 741.35, "kind": "clip", "year": 2024, "src": "F17", "in": 163.94}
{"id": "s058_b", "ch": "ch07", "at": 745.9, "kind": "clip", "year": 2024, "src": "F17", "in": 93.05}
{"id": "s021_ch07", "ch": "ch07", "at": "ch07_3", "kind": "clip", "year": 2024, "src": "F15", "in": 1200.0}
{"id": "s195", "ch": "ch07", "at": "ch07_3:Eine", "kind": "still", "img": "I74", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s023_ch07", "ch": "ch07", "at": "ch07_3:Suni", "kind": "still", "year": 2024, "img": "I16"}
{"id": "s232", "ch": "ch07", "at": "o06", "kind": "still", "year": 2024, "img": "I140", "motion": "out", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s025_ch07", "ch": "ch07", "at": "ch07_4", "kind": "clip", "src": "F15", "in": 630.0, "year": 2024}
{"id": "s008", "ch": "ch07", "at": "ch07_4:Dann", "kind": "clip", "year": 2024, "src": "F15", "in": 2105.0}
{"id": "s233", "ch": "ch07", "at": "ch07_4:Für", "kind": "still", "year": 2024, "img": "I139", "motion": "in", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s023", "ch": "ch07", "at": "ch07_4:Es", "kind": "clip", "src": "F15", "in": 757.13, "year": 2024}
{"id": "s029_ch07", "ch": "ch07", "at": "ch07_4:Mit", "kind": "clip", "year": 2024, "src": "F16", "in": 125.0}
{"id": "s030_ch07", "ch": "ch07", "at": "ch07_5", "kind": "clip", "year": 2024, "src": "F16", "in": 354.9}
{"id": "s281", "ch": "ch07", "at": "ch07_5:Airbags", "kind": "clip", "year": 2024, "src": "F16", "in": 413.8}
{"id": "s032_ch07", "ch": "ch07", "at": "ch07_5:Die", "kind": "still", "img": "I90", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 1.0}}
{"id": "s024", "ch": "ch07", "at": "ch07_6:Williams", "kind": "clip", "year": 2024, "src": "F27", "in": 837.7}
{"id": "s119", "ch": "ch07", "at": "o07", "kind": "clip", "year": 2024, "src": "F27", "in": 420.05}
{"id": "s036_ch07", "ch": "ch07", "at": "ch07_7", "kind": "clip", "year": 2024, "src": "F20", "in": 69.23}
{"id": "s120", "ch": "ch07", "at": "ch07_7:Zena", "kind": "still", "year": 2024, "img": "P08", "motion": "in"}
{"id": "s121", "ch": "ch07", "at": 834.3, "kind": "still", "img": "P09", "motion": "in", "year": 2019, "anchor": {"x": 0.6, "y": 0.15}, "era_ok": true}
{"id": "s038_ch07", "ch": "ch07", "at": "ch07_7:Die#2", "kind": "clip", "year": 2024, "src": "F21", "in": 195.0}
{"id": "s301", "ch": "ch07", "at": "ch07_7:Nick", "kind": "clip", "year": 2024, "src": "F20", "in": 19.9}
{"id": "s197", "ch": "ch07", "at": "ch07_8", "kind": "still", "img": "I163", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s293", "ch": "ch07", "at": 853.67, "kind": "still", "year": 2024, "img": "I164", "motion": "none", "anchor": {"x": 0.5, "y": 0.0}}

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
