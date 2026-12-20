# Gói phiên Opus: sua-noi-dung ch01,ch09 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **12,044 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch01+ch09 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch01+ch09 (dòng lỗi) | 2,780 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch01+ch09 (edl theo chương) | 2,163 |  |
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

## Phiếu chương ch01+ch09 (dòng lỗi)
(trích 12 dòng từ qc-chapter_ch01_v4.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 00:34–00:38 (s157, Suni Williams áo xanh navy) | **nặng** | **LỖI NẶNG v5.9:** chữ „6. Juni 2024“ và đường kẻ thanh chương nằm đè lên áo của Suni Williams ở góc dưới trái (ô 00:35, 00:37). Chủ thể tràn xuống tận mép đáy. Lỗi đã chuyển từ ảnh ghép sang, vẫn còn nguyên. | Dời và phóng lại khung (anchor lên trên, scale khoảng 1,15) để phần thân nằm trên vạch thanh chương, chừa khoảng 60–80 px nền trống ở đáy. Nếu không được thì đổi sang ảnh Williams có nền trống phía dưới. |
| ~00:56–00:58 (Starliner tiếp cận, viền Trái Đất phía trên) | **nặng** | **LỖI NẶNG v5.9:** khoang tàu nằm sát đáy khung (khoảng 40 px), đường kẻ thanh chương cắt ngang phần dưới của tàu (ô 00:57). Cùng dạng lỗi với s157. | Đẩy khung xuống hoặc trượt máy lên để tàu cách đáy ít nhất 180 px. Có thể lấy đoạn khác của cùng clip, lúc tàu ở giữa khung. |
| 00:06–00:22 (MCC và camera ghép nối xanh lục) | **nặng** | Logo NASA TV „NASA · LIVE“ của phim nguồn nằm đúng góc phải trên, chồng lên logo R của kênh suốt khoảng 16 s (ô 00:07–00:21). Ở ô 00:07 và 00:09 chữ R gần như hòa vào logo NASA. Đây vừa là watermark của bên khác, vừa là chữ tư liệu nằm dưới logo. | Phóng cắt khoảng 110–115% với anchor dưới trái để đẩy logo NASA ra khỏi khung, hoặc dùng bản feed sạch không có bug (ví dụ bản NASA PD của cùng lúc ghép nối). |
| 00:49–00:52 (trang báo cáo điều tra) | nhẹ | Hai dải tối dọc mép trái và phải còn sót. Dòng tiêu đề „…Crewed Flight Test – Investigation Report“ bị cắt ở mép trên (ô 00:51). Trang đang dùng là trang chữ ký, ít nói hơn trang bìa. | Dùng trang bìa của báo cáo, phóng đầy khung, bỏ dải tối. Nếu giữ trang này thì để tiêu đề nằm trọn trong khung. |
| ~01:04–01:06 (phòng cổ điển, màn hình có hai phi hành gia) | nhẹ | Lời nói „Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten“ nhưng hình là một buổi nối sóng trong phòng nghi lễ. Tôi không nhận ra đây là sự kiện nào, và hình không gợi được "tin báo". | Đổi sang cảnh họp báo hoặc tư liệu truyền thông mùa hè 2024 (phòng họp báo JSC/KSC). Nếu giữ thì khai `stand_in`. |
| ~01:06–01:08 (người đeo đèn đầu, cười) | nhẹ | Tôi không nhận ra người này (tóc bạc, đeo kính, không chắc là Wilmore). Ảnh cười tươi nằm dưới câu „im All zurückgelassen“ nên sắc thái lệch. Lời không gọi tên ai, nên chưa thành lỗi nặng. | Thay bằng ảnh Wilmore hoặc Williams trên ISS với sắc thái trung tính. Nếu giữ thì xác minh danh tính trong ảnh ghép. |
| 01:10–01:16 (phòng điều khiển dưới đất) | nhẹ | Lời nói „Aus einem Lautsprecher **an Bord** dringt … ein Geräusch“ nhưng hình là phòng điều khiển dưới đất. | Đổi sang cảnh trong cabin Starliner hoặc ISS (loa, bảng âm thanh). Cũng có thể dời cảnh phòng điều khiển sớm hơn và chèn cảnh cabin đúng từ „Lautsprecher“. |
| 01:16–01:26 so với 00:44–00:48 | nhẹ | Cùng cảnh Starliner chụp thẳng mũi trên nền đen xuất hiện lại (có vẻ cùng clip nguồn). Đoạn 01:16–01:22 gần như chỉ là nền đen với một chấm tàu nhỏ, khoảng 6 s, nên chùng nhịp dưới hai câu hỏi lớn. | Ở 01:16–01:22 dùng đoạn khác (cận cảnh khoang dịch vụ với các „Doghouses“ cho câu „vier Kästen“, hoặc cận tàu tiếp cận). Nếu giữ clip thì cắt ngắn và phóng vào tàu. |
- Hai lỗi nặng thanh chương đè chủ thể ở 00:35 và 00:57.
- Không thấy vật sai thời đại.
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 3

(trích 16 dòng từ qc-chapter_ch09_v4.md)
- Tôi **không xác nhận được** các câu này có đủ và đọc đúng hay không. Không có bằng chứng lỗi nên tôi không trừ điểm, nhưng phải kiểm lại (xem hàng 9).
| Mốc | Mức | Lỗi | Cách sửa |
| 01:40–01:49 (s010c_ch09) | **nặng** | **Hình không khớp lời ở câu then chốt, sai thời điểm.** Lời: „Starliner hatte vorúbergehend die Steuerung in allen sechs Freiheitsgraden verloren. Damals hieß es nur …“ (01:36–01:49). Đây là đoạn trả cho cài trước #1, lật lại toàn bộ chuyện. Ô 01:41–01:47 cho thấy Starliner chỉ cách cổng ghép của ISS vài mét và trôi nhẹ sang trái, ra xa cấu trúc trạm. Kế hoạch đã xác định đây là cảnh tàu rời trạm không người lái ngày 6/9/2024. Sự cố mất điều khiển xảy ra ở điểm chờ khoảng 200 m ngày 6/6/2024. Cảnh không có nhãn thời điểm và lời khẳng định đúng sự kiện. B
| 02:02–02:12 (s013_ch09) | **nặng** | **Hình không khớp lời ở câu then chốt của chương, sai sắc thái, có logo bên khác.** Lời là lời nhận lỗi cốt lõi của Isaacman: „Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste …“. Hình là quầy bán đồ ăn ở trụ sở NASA, có băng rôn nhãn hàng „GOOD COMPANY, GOOD NEIGHBOR“, mã QR và hộp pizza. Cảnh dài khoảng 9 s. | Thay bằng trang PIT, phóng vào gạch đầu dòng „NASA CCP's culture prioritized provider success over technical rigor“ (đã thấy ở ô 01:11–01:13), dùng khung cắt khác. Hoặc dùng cảnh họp đội quản lý sứ m
| 01:48–01:54 (s295) | nhẹ | Lời: „Erst knapp zwei Jahre später steht es in einem offiziellen Bericht“. Hình là sảnh trưng bày ở trụ sở NASA (mô hình tháp thoát hiểm Orion, áp phích SLS). Đây là phần cứng Artemis, không phải báo cáo. Câu này không phải mở/rẽ/kết của chương nên xếp nhẹ, nhưng là câu trả cho cài trước #1. | Thay bằng trang bìa hoặc phần đầu báo cáo PIT, hay trang thông cáo NASA ngày 19/2/2026, lia chậm. |
| 01:58–02:02 | nhẹ | Ngay sau câu gọi tên Isaacman, lời gián tiếp của Isaacman („Der NASA sei es wichtig gewesen, zwei Anbieter …“) lại nằm trên Mike Fincke đang nói trước micro (đọc được tên trên đồ bay). Người xem dễ tưởng người đang nói là Isaacman. Ảnh này cũng là ảnh cũ của chương trình Commercial Crew. | Thay bằng tư liệu thể hiện "hai nhà cung cấp": Starliner và Crew Dragon cạnh nhau, hoặc tư liệu công bố hợp đồng năm 2014. Không dùng người đang nói. |
| 01:14–01:22 | nhẹ | Isaacman cười trên bục Farnborough International, sự kiện tháng 7/2026, sau mốc cuối của thanh chương (Feb. 2026). Cảnh này nằm dưới câu về mức Type-A cao nhất. Chữ „FARNBOROUGH INTERNATIONAL“ chiếm hơn 15% khung (dấu hiệu khuôn mẫu 10a). Đúng người, nhưng sai bối cảnh và sắc thái. | Đổi sang Isaacman ở NASA HQ trong giai đoạn 2026. Nếu bắt buộc giữ cảnh này thì phóng cắt bỏ băng chữ. |
| 01:36–01:40 | nhẹ | Rác tư liệu: logo NASA kèm chữ đỏ „● LIVE“ của luồng phát trực tiếp nằm dưới logo R. Chủ thể gần như không nhận ra (lóa nắng, đốm xanh), thời lượng khoảng 4 s, vẫn trong trần cảnh nhòe. | Phóng 115% và dời khung để đẩy logo ra ngoài, hoặc che. Xác nhận nguồn có đúng ngày 6/6/2024 không. |
| 01:28–01:36 | nhẹ | Chữ của trang báo cáo chạy dưới logo R ở góc phải trên. | Thu nhỏ hoặc dời trang sang trái để vùng logo trống chữ. |
| 01:10–01:13 | nhẹ | Trang báo cáo trượt vào từ góc dưới phải. Ở ô 01:11 khoảng 70% khung là nền đen trơn, chữ tài liệu chạy xuống sát thanh chương. | Cho trang vào giữa khung ngay từ đầu, lia nhẹ. |
| 01:01.6–01:30 | nhẹ (cần kiểm) | Whisper bỏ trống đoạn chứa Nhịp 2, „19. Februar 2026“, „Isaacman“, „Type-A Mishap“. Không xác nhận được câu có đủ, có đúng chữ không. | Chạy lại Whisper riêng cho đoạn 01:00–01:32 (tắt điều kiện theo câu trước) hoặc nghe tay. Đối chiếu từng chữ với kịch bản. |
| 02:13–02:15 | nhẹ (?) | Whisper ghi „räumte er ein“, kịch bản là „räumt er ein“. Có thể TTS đọc sai thì, cũng có thể Whisper ghi lệch. | Nghe lại. Nếu đúng là „räumte“ thì tạo lại đoạn giọng này. |
| 00:00–00:18 | nhẹ | Cảnh mở chương là một cú máy flycam liên tục khoảng 18 s, quá trần 12 s, dễ chùng. | Cắt khoảng 00:09 sang góc đáp biển thứ hai hoặc cảnh tổ bay ra khỏi khoang. |
| 00:24–01:10 | nhẹ | Cùng một góc cận Wilmore khoảng 46 s, có vài lần đổi khung cùng góc. Không thấy được chuyển động nên không xác nhận có giật hay không. Ở 01:02–01:10, môi Wilmore vẫn mấp máy dưới câu hỏi Nhịp 2 của người dẫn. | Ở 01:02, sau o10, cắt sang khoảnh khắc Wilmore lặng nghe hoặc toàn cảnh bàn họp báo. |
- Tôi **không tính là lỗi nặng v5.9**.
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 76; LỖI NẶNG: 2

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


## Cảnh ch01+ch09 (edl theo chương)
{"id": "s011_ch01", "ch": "ch01", "at": "ch01_1", "kind": "illus", "year": 2024, "illus_method": "b", "illus_reason": "fallback v5.3: ảnh thật NASA PD tách nền (I03) + nền quỹ đạo 3D (e012_bg_orbit_dark) có chiều sâu trước 2:00", "depth": true, "illus": "(code minh họa, xem edl)"}
{"id": "s249", "ch": "ch01", "at": 68.4, "kind": "clip", "src": "F29", "in": 69.0, "year": 2024, "ref": "F01"}
{"id": "s251", "ch": "ch01", "at": 73.87, "kind": "clip", "src": "F28", "in": 8.0, "year": 2024, "ref": "F01"}
{"id": "s013_ch01", "ch": "ch01", "at": "ch01_2", "kind": "clip", "ref": "F01", "src": "F28", "in": 39.3, "year": 2024}
{"id": "s253", "ch": "ch01", "at": "ch01_2:Über", "kind": "clip", "src": "F01", "in": 400.0, "year": 2024, "ref": "F01"}
{"id": "s160", "ch": "ch01", "at": "o01", "kind": "still", "ref": "I41", "img": "I41", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s221", "ch": "ch01", "at": "ch01_3", "kind": "still", "ref": "I145", "img": "I145", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.25}}
{"id": "s157", "ch": "ch01", "at": 97.4, "kind": "still", "year": 2024, "img": "I22"}
{"id": "s254", "ch": "ch01", "at": 100.93, "kind": "still", "ref": "I169", "img": "I169", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s162", "ch": "ch01", "at": 103.87, "kind": "still", "ref": "I87", "img": "I54", "motion": "out", "year": 2025, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s163", "ch": "ch01", "at": 106.8, "kind": "still", "ref": "F01", "year": 2024, "img": "I36", "motion": "in", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s256", "ch": "ch01", "at": 110.5, "kind": "doc", "year": 2026, "img": "D01", "motion": "in", "focus": {"at": 0.5, "x": 0.5, "y": 0.42, "scale": 2.4}}
{"id": "s019_ch01", "ch": "ch01", "at": "ch01_4:Wilmore", "kind": "clip", "year": 2025, "src": "F24", "in": 86.95}
{"id": "s257", "ch": "ch01", "at": 118.33, "kind": "clip", "ref": "F01", "src": "F01", "in": 163.2, "year": 2024}
{"id": "s258", "ch": "ch01", "at": "ch01_4:Damit", "kind": "clip", "src": "F01", "in": 45.2, "year": 2024, "ref": "F01"}
{"id": "s168", "ch": "ch01", "at": "ch01_5", "kind": "still", "ref": "I102", "img": "I102", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.3}}
{"id": "s212", "ch": "ch01", "at": 129.29, "kind": "still", "ref": "I87", "img": "I87", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s021_ch01_s2", "ch": "ch01", "at": 131.14, "kind": "clip", "year": 2024, "src": "F04", "in": 137.57}
{"id": "s022_ch01", "ch": "ch01", "at": "ch01_5:Aus", "kind": "clip", "src": "F15", "in": 419.6, "year": 2024, "ref": "F15", "stand_in": "Mission Control Houston 6/9/2024 (Starliner còn nối ISS, trước khi rời trạm), thay buổi nghe tiếng lạ từ loa 31/8/2024; lời không chỉ vào hình"}
{"id": "s170", "ch": "ch01", "at": "ch01_6", "kind": "still", "ref": "F01", "year": 2024, "img": "I35", "motion": "in", "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s259", "ch": "ch01", "at": "ch01_6:Weshalb", "kind": "clip", "src": "F15", "in": 1400.0, "year": 2024, "ref": "F15"}
{"id": "s161", "ch": "ch01", "at": "ch01_6:Spur", "kind": "still", "ref": "I40", "img": "I40", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}

{"id": "s001_ch09", "ch": "ch09", "at": "ch09", "kind": "clip", "year": 2025, "src": "F30", "in": 72.0}
{"id": "s028", "ch": "ch09", "at": "ch09_2", "kind": "clip", "year": 2025, "src": "F30", "in": 97.9}
{"id": "s003_ch09", "ch": "ch09", "at": "ch09_3", "kind": "clip", "src": "F24", "in": 316.5, "year": 2025}
{"id": "s004_ch09", "ch": "ch09", "at": "ch09_3:Presse", "kind": "clip", "year": 2025, "src": "F24", "in": 269.3}
{"id": "s005_ch09", "ch": "ch09", "at": "ch09_4", "kind": "clip", "year": 2025, "src": "F24", "in": 216.2}
{"id": "s005_ch09_p2", "ch": "ch09", "at": 1030.04, "kind": "clip", "year": 2025, "src": "F24", "in": 222.07}
{"id": "s029", "ch": "ch09", "at": 1042.967, "kind": "clip", "year": 2025, "src": "F24", "in": 4.2}
{"id": "s029_z2", "ch": "ch09", "at": 1047.8, "kind": "clip", "year": 2025, "src": "F24", "in": 186.3}
{"id": "s283", "ch": "ch09", "at": "ch09_6", "kind": "doc", "year": 2026, "img": "D04", "motion": "in", "focus": {"at": 0.3, "x": 0.45, "y": 0.17, "scale": 2.4}}
{"id": "s246", "ch": "ch09", "at": 1056.44, "kind": "still", "year": 2026, "img": "I176", "motion": "in", "anchor": {"x": 0.33, "y": 0.35}}
{"id": "s031", "ch": "ch09", "at": "ch09_6:Die#2", "kind": "clip", "year": 2025, "src": "F30", "in": 43.3}
{"id": "s032", "ch": "ch09", "at": "ch09_6:Als#2", "kind": "doc", "year": 2026, "img": "D02", "motion": "in", "focus": {"at": 0.3, "x": 0.4, "y": 0.55, "scale": 2.4}}
{"id": "s010_ch09", "ch": "ch09", "at": "ch09_7", "kind": "clip", "year": 2024, "src": "F28", "in": 0.0}
{"id": "s010c_ch09", "ch": "ch09", "at": 1081.6, "kind": "clip", "year": 2024, "motion": "out", "anchor": {"x": 0.5, "y": 0.4}, "src": "F15", "in": 1206.0}
{"id": "s299", "ch": "ch09", "at": 1086.3, "kind": "clip", "year": 2024, "src": "F15", "in": 1212.8, "stand_in": "Starliner CFT rời ISS 6/9/2024 thay pha tiếp cận 6/6/2024; lời không khẳng định thời điểm"}
{"id": "s295", "ch": "ch09", "at": "ch09_7:Erst", "kind": "still", "year": 2026, "img": "I88", "motion": "in"}
{"id": "s204", "ch": "ch09", "at": "ch09_8", "kind": "still", "year": 2026, "img": "I179", "motion": "in", "anchor": {"x": 0.7, "y": 0.45}, "stand_in": "Jared Isaacman (đúng người), Farnborough 07/2026, khác dịp; lời không khẳng định cảnh"}
{"id": "s296", "ch": "ch09", "at": 1099.22, "kind": "still", "year": 2014, "img": "I34", "motion": "in"}
{"id": "s013_ch09", "ch": "ch09", "at": "ch09_8:Die#2", "kind": "still", "year": 2026, "img": "I89", "motion": "in"}
{"id": "s014_ch09", "ch": "ch09", "at": "ch09_9", "kind": "clip", "year": 2024, "src": "F06", "in": 65.0}
{"id": "s015_ch09", "ch": "ch09", "at": "ch09_9:Wilmore", "kind": "clip", "year": 2025, "src": "F24", "in": 251.5}
{"id": "s287", "ch": "ch09", "at": 1124.3, "kind": "still", "year": 2026, "img": "I180", "motion": "in", "anchor": {"x": 0.5, "y": 0.25}}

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
