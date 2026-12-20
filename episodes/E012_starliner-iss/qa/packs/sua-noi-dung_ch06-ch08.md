# Gói phiên Opus: sua-noi-dung ch06,ch08 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **13,167 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch06+ch08 (dòng cần sửa) | 435 |  |
| Phiếu chương ch06+ch08 (dòng lỗi) | 3,718 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch06+ch08 (edl theo chương) | 1,913 |  |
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

## GPT soi ảnh ghép ch06+ch08 (dòng cần sửa)
(cảnh có lượt soi ảnh ghép mới nhất là SỬA, từ qa/gpt_review.jsonl)
| Cảnh | Lỗi | Cách sửa | Trang |
|---|---|---|---|
| s292 | Khung đêm thuộc đợt thu hồi Starliner sau khi hạ cánh tháng 9, nhưng lời và mốc 24/8 đang kể quyết định cho tàu về không người lái. Đúng sứ mệnh, sai sự kiện. | Dùng tư liệu họp báo NASA ngày 24/8/2024 ở đoạn công bố quyết định; dành ảnh thu hồi cho đoạn kể cuộc hạ cánh tháng 9. | page_134.jpg |

(cảnh có lượt soi ảnh ghép mới nhất là SỬA, từ qa/gpt_review.jsonl)
| Cảnh | Lỗi | Cách sửa | Trang |
|---|---|---|---|
| s008_ch08_x1 | Lời gọi tên Peggy Whitson, nhưng cả ba khung là góc nhìn EVA từ tư liệu về kỷ lục của Suni Williams; không nhận ra Whitson trong hình. | Thay bằng chân dung thật của Peggy Whitson (P11) hoặc tư liệu EVA đã xác minh là của bà. | page_142.jpg |
| s049 | Cả ba khung là Wilmore và Williams làm việc trong ISS, trong khi lời nói về phi hành gia châu Âu lên trạm bằng suất bay phía Mỹ. Hình dễ khiến người xem nhầm hai người trong khung là phi hành gia châu Âu. | Đổi sang tư liệu NASA hoặc ESA có phi hành gia ESA lên ISS bằng tàu Mỹ, chẳng hạn Alexander Gerst trên Crew Dragon thì không phù hợp; dùng Matthias Maurer trong nhiệm vụ Crew-3. | page_142.jpg |

## Phiếu chương ch06+ch08 (dòng lỗi)
(trích 18 dòng từ qc-chapter_ch06_v3.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 0:12–0:16 (s169) | nặng | Lời gọi đích danh „Wilmore und Williams bleiben an der ISS“ (13,9 s). Khung nhận ra Williams. Người đàn ông bên cạnh tóc đen dày, đeo kính, **không giống Wilmore**; nguồn ảnh ghi Mike Barratt. Người xem dễ nhận nhầm người. | Thay bằng ảnh NASA có cả Wilmore và Williams trên ISS, mặt đủ rõ, ví dụ cảnh ở 1:35–1:41 (một cảnh khác thì tránh lặp). |
| 0:16–0:24 (s110) | nặng | **LỖI NẶNG v5.9:** chữ „Entscheidung“ của thanh chương đè lên vai áo vest của Nelson (ô 0:17–0:23). Ngoài ra đây là chân dung chính thức cười tươi, không phải ngày 24.08.2024, mà lại nằm dưới câu then chốt nhắc Challenger và Columbia: sai thời điểm và sai sắc thái. | Dùng đoạn Nelson phát biểu tại họp báo 24.08.2024 (cùng nguồn với ô 0:09–0:11, nhưng chọn khung khác). Để hai đầu thanh chương nằm trên nền trống. |
| 0:24–0:38 (s225) | nặng | Trong lúc phát o03 của Nelson, khung là cảnh walkout của Crew-9 tháng 9/2024 (bộ đồ trắng SpaceX, xe Tesla, người vẫy tay). Phụ đề „Butch und Suni an Bord der ISS zu lassen“ nằm ngay trên hai phi hành gia này, nên người xem sẽ hiểu đó là Butch và Suni. Sai người, sai sự kiện, ở câu trích then chốt. | Đặt o03 trên hình Nelson tại bục họp báo 24/8. Sau đó mới chuyển sang ảnh Butch và Suni trên ISS. |
| 0:38–0:40 (s112) | nặng | **LỖI NẶNG v5.9:** chữ „Entscheidung“ đè lên bộ đồ bay xanh của người đứng sát mép phải (ô 0:39, phòng mặc đồ Boeing). | Cắt khung hoặc đổi góc để người tiền cảnh phải ra khỏi vùng đáy phải, hoặc dời cảnh sang 1:21–1:27 (xem hàng 1:20–1:28). |
| 0:40–0:44 (s006_ch06) | nặng | **LỖI NẶNG v5.9:** chữ „Entscheidung“ đè lên vòng ghép nối vàng của Starliner. Logo **NASA LIVE** của bên khác nằm dưới logo R (ô 0:41, 0:43). | Chọn góc ghép nối Starliner không có logo nguồn, hoặc phóng cắt bỏ góc trên phải. Bố cục để vòng ghép nối nằm trên 180 px tính từ đáy. |
| 0:44–0:50 (s190) | nặng | Lời khẳng định cụ thể „Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing“. Khung là người xem phóng qua cửa kính, cảnh vụ phóng Crew-8 tháng 3/2024. Sai sự kiện, không có bục họp báo nào trong hình. | Thay bằng toàn cảnh bục họp báo NASA 24.08.2024, cho thấy thành phần ngồi trên bục. Có thể dùng một đoạn khác trong cùng nguồn với cảnh mở 0:00–0:08. |
| 0:50–0:58 | nặng | Lời nói về Starliner: „Für den Heimflug müssten die Triebwerke mehrmals zünden…“. Khung lại là một **Crew Dragon** (nắp mũi mở ra bên hông), nhỏ ở góc trên trái, giữa nền đen gần như trống khoảng 8 s. Sai tàu, và chủ thể quá nhỏ. | Dùng tư liệu Starliner trên quỹ đạo hoặc cận cảnh cụm động cơ / doghouse. Chủ thể phải chiếm phần lớn khung. |
| 1:04–1:14 (s019) | nặng | Lời: „…in die angedockte Crew Dragon **Endeavour** von Crew-8“. Khung là góc ghép nối Starliner, lặp lại đúng cảnh 0:40–0:44. **LỖI NẶNG v5.9:** chữ „Entscheidung“ đè lên vòng ghép nối (ô 1:05–1:13). | Thay bằng tư liệu Endeavour (Crew-8) đang ghép với ISS, giai đoạn tháng 6–9/2024. Bố cục để chữ thanh chương không chạm tàu. |
| 1:14–1:20 (s192) | nặng | Lời mô tả chỗ nằm tạm trên sàn khoang Endeavour, dưới các ghế chính. Khung là ngoại cảnh một Dragon đang tiếp cận trên viền Trái Đất. Theo hồ sơ ảnh ghép đây là Freedom của Crew-9. Sai tàu, và không thể hiện được bố trí chỗ ngồi. | Dùng ảnh nội thất Endeavour, hoặc sa bàn PNG 3D đúng cấu hình khoang Crew-8 có khung 4 góc chỉ vị trí dưới ghế. Không dùng SVG. |
| 1:42–1:54 | nặng | Hai khuôn mặt **khác nhau** cùng được trình bày là Steve Stich. Chân dung ở 1:43–1:49 (tóc xám dày, cà vạt đỏ) xuất hiện đúng lúc lời gọi tên Stich. Người nói ở 1:51–1:53 (tóc cắt ngắn bạc, cà vạt xanh) mang dòng tên „Steve Stich · 2024“. Ít nhất một trong hai là sai người. Tôi không xác định được người nào đúng. | Đối chiếu băng họp báo 24/8, lát F14 lúc 376 s, để biết ai đang nói câu o04. Sau đó thay chân dung hoặc sửa dòng tên cho khớp. Chân dung và người nói phải là cùng một người. |
| 1:54–1:58 | nặng | Đang chạy o04 của Stich, phụ đề „sondern eine technische Meinungsverschiedenheit…“, thì khung chuyển sang **chân dung Nelson cười**. Người xem sẽ gán câu nói cho Nelson. Đây là câu kết chương (kiểu kết b, o04). | Giữ hình người nói thật suốt khối o04, hoặc dùng cảnh bục họp báo. Bỏ chân dung Nelson ở đây. |
| 1:58–2:05 | nhẹ | Phần cuối o04 nằm trên hình không liên quan: phòng có màn hình gọi xuống ISS (1:59), rồi Dragon trên nền đen (2:01–2:03). Dragon nhỏ, nền đen chiếm gần hết khung. | Kéo dài hình người nói hoặc hình bục họp báo tới hết o04. |
| 1:20–1:28 | nhẹ | Lời nói „Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX“ nhưng khung chỉ có cửa nối và dây cáp, tóc Williams che một phần (ô 1:23). Không thấy bộ đồ xanh. Đoạn này cùng buổi quay với cảnh 0:58–1:04 (Williams đeo đèn PETZL ở cửa nối), nên gần như lặp hình. | Dời cảnh phòng mặc đồ Boeing (0:38–0:40, sau khi đã sửa chữ đè) về câu này. Cảnh 0:38–0:40 thay bằng hình khác. |
| 1:14–1:20 / 1:28–1:34; 0:40 / 1:04; 0:50 / 2:00 | nhẹ | Lặp tư liệu trong chương: cùng clip Dragon tiếp cận dùng hai lần, cùng góc ghép nối Starliner dùng hai lần, Dragon trên nền đen dùng hai lần. | Mỗi đoạn tư liệu chỉ dùng một lần. Thay các lần lặp theo các hàng sửa ở trên. |
| 1:43,7 | nhẹ | Whisper đánh dấu nghe kém ở „Commercial Crew **Programm?**“. Có thể giọng đọc từ ghép Anh–Đức chưa liền. | Nghe lại khoảng 1:44–1:47. Nếu nghe ra vỡ tiếng thì thêm „Commercial-Crew-Programm“ vào lexicon và tạo lại đoạn giọng. |
| Chữ trên hình (4 chỗ thanh chương đè chủ thể, dòng tên Stich nghi sai người) | 5/15 |
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 52; LỖI NẶNG: 11

(trích 16 dòng từ qc-chapter_ch08_v3.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 00:03 → hết chương (thanh dòng thời gian) | nhẹ (cần đối chiếu `facts.md`) | Mốc trái ghi „Okt. 2024“, nhưng câu đầu chương kể sự kiện tháng 9/2024: Williams nhận quyền chỉ huy và Crew-9 phóng (28.9.2024). Mốc đầu thanh sớm hơn cái chương kể. Nếu `facts.md` ghi ngày nhận chỉ huy là tháng 9 thì nâng lên **nặng**. | Đổi mốc trái thành „Sept. 2024“ (hoặc đúng ngày nhận chỉ huy trong `facts.md`). |
| 00:24–00:28 | nhẹ | Cảnh mặc đồ EVA trong airlock nằm dưới câu „…rund 900 Stunden Forschung“, sớm hơn câu EVA. Wilmore (áo đen) **không mặc đồ**, chỉ giúp hai người khác. Đây là chuyến EVA khác, nên mâu thuẫn với câu kế tiếp „Williams und Wilmore steigen gemeinsam aus“. | Thay bằng cảnh chuẩn bị US-EVA 92 (Williams + Wilmore) đặt đúng ở 00:28.8. Nếu không có thì bỏ cảnh này, kéo dài cảnh cây trồng 00:20–00:24 thêm 4 s. |
| 00:34–00:44 | nhẹ | Ảnh EVA (cần trục Canadarm2) đứng gần như y hệt qua 5 ô: không thấy chuyển động camera trong ~10 s. Không nhận ra người trong bộ đồ, không chắc là Williams dưới câu kỷ lục 62 giờ. | Thêm đẩy/trượt máy chậm (nếu không, cảnh này không tính tư liệu thật). Xác nhận ảnh là US-EVA 92 có Williams. Nếu không phải thì cắt còn ≤ 6 s và nối cảnh helmet cam. |
| 00:44–00:52 | nhẹ | Câu then chốt góc DACH „im europäischen Labor Columbus … DLR-Kontrollzentrum in Oberpfaffenhofen“ nằm trên cận cảnh tay làm việc trong một rack ống. Không nhận ra đây là Columbus. Không có hình Col-CC Oberpfaffenhofen. | Đổi sang tư liệu thật có dấu hiệu Columbus (logo ESA, rack Columbus) có Williams/Wilmore. Hoặc chèn 3–4 s cảnh phòng điều khiển Col-CC (DLR/ESA) ngay ở chữ „Oberpfaffenhofen“ (~00:50). |
| 00:52–01:02 | nhẹ | Hai người trong module (nam áo xám, nữ tóc xoăn): không nhận ra người. Họ nằm dưới câu „Europas Astronauten erreichen die Station…“ và „Solange Boeing keine Menschen fliegt…“. Người nữ có vẻ không phải Williams. | Xác minh danh tính. Dưới câu „Europas Astronauten“, ưu tiên tư liệu phi hành gia ESA trên Crew Dragon (Gerst/Maurer, đã có trong lexicon). |
| 01:02–01:08 | nhẹ | Hình Starliner trên bệ phóng xuất hiện **trễ ~3 s**. Nó nằm dưới „…laufen alle diese Plätze über Crew Dragon. Für Alexander Gerst, Matthias Maurer…“: lời nói Crew Dragon mà hình là Starliner. Câu „Solange Boeing keine Menschen fliegt“ (00:57.9–01:00.5) lại nằm trên cảnh trong trạm. | Dời cảnh Starliner lên đầu mốc 00:57.9. Từ ~01:01 chuyển sang Crew Dragon hoặc phi hành gia ESA (Maurer Crew-3, Gerst). |
| 01:09–01:33 | nhẹ | Đoạn RẼ: câu cài-trước → trả-sau (Wilmore trả lời CNN về „gestrandet“) nằm trên ~24 s B-roll làm thí nghiệm chung chung (cận găng tay, lọ mẫu, đĩa kim loại). Có Wilmore ở 01:09, nhưng không có gì gợi buổi phỏng vấn. Đoạn này chùng. | Đặt ở 01:09–01:16 một cảnh Wilmore/Williams nói qua đường truyền xuống mặt đất (downlink tháng 2/2025, tư liệu NASA). Cắt bớt cảnh lọ mẫu/đĩa 01:15–01:28 còn ~6 s. Giữ cảnh Williams bay qua cửa (01:28–01:33) cho câu „…was an Bord passiert“, sắc thái đúng. |
| 01:38–01:44 | nhẹ | Cảnh tháo neo của Freedom là hình Crew Dragon (render/ảnh tách nền, **không phải SVG**, mũi mở đúng trạng thái tháo neo). Nhưng nó kẹt ở góc trên trái, chiếm < 15% khung, còn ~85% là nền đen trơn (không phải lưới `#05080f`). Trông như lớp bị đặt sai vị trí, sai tỉ lệ. Đây là ~6 s không tính tư liệu thật. | Thay bằng tư liệu thật NASA: Freedom tháo neo ngày 18.3.2025 (có trên NASA TV). Nếu giữ minh họa thì đặt Dragon giữa khung, cỡ ≥ 40% bề ngang, trên nền lưới `#05080f`, có trượt máy. |
| 01:51–01:55 | nhẹ | Câu kết chương „…und Delfine ziehen ihre Kreise um sie“ là hình ảnh cụ thể, nổi tiếng, có tư liệu NASA thật. Nhưng hình đã chuyển sang phòng theo dõi, màn hình còn dù đang rơi. Không có cá heo. | Chèn 3–4 s tư liệu NASA cá heo quanh khoang Freedom (18.3.2025) ở 01:51–01:55. Đẩy cảnh phòng theo dõi + o08 ra sau. |
| 01:52.5 (Whisper „…2025 und? Delfine“) | nhẹ | Whisper đánh „?“ ở „und“: có thể ngắt hoặc ngữ điệu lên lạ giữa câu (kịch bản: „…2025, und Delfine…“). Tôi không nghe được để xác nhận. | Nghe lại đoạn giọng 01:50–01:54. Nếu ngữ điệu lên/ngắt sai thì tạo lại đoạn giọng câu cuối. |
- **Thanh dòng thời gian:** mảnh, Mono, chạy từ sau tên chương, không giống slide. Chỉ còn vấn đề mốc trái (xem bảng lỗi).
- **Vật hình bầu dục viền vàng trên bàn** (01:53, 02:01): vật này dịch chuyển cùng hình nền khi máy đẩy, nên nhiều khả năng là vật thật trong tư liệu (miếng lót hay huy hiệu), không phải vòng khoanh đồ họa. Tôi không tính lỗi. Nếu đó là lớp đồ họa thì là lỗi nặng v5.9.
- **Logo R:** có mặt ở mọi ô. Trên nền sáng (00:19–00:27, 00:53–01:01) logo mờ nhưng vẫn thấy, không tính lỗi.
| 01:38–01:44, Dragon trên nền đen | Có (Crew Dragon, mũi mở) | Có (trước khi tách thân sau) | Có, nhưng bố cục lỗi (xem bảng) |
KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0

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


## Cảnh ch06+ch08 (edl theo chương)
{"id": "s001_ch06", "ch": "ch06", "at": "ch06_1", "kind": "clip", "year": 2024, "src": "F14b", "in": 30.0}
{"id": "s292", "ch": "ch06", "at": "ch06_1:Die#2", "kind": "still", "year": 2024, "img": "I91"}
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

{"id": "s122", "ch": "ch08", "at": "ch08", "kind": "clip", "year": 2024, "src": "F21", "in": 179.05}
{"id": "s002_ch08", "ch": "ch08", "at": "ch08_1:Oleg", "kind": "still", "year": 2022, "img": "P10", "anchor": {"x": 0.5, "y": 0.15}, "motion": "out"}
{"id": "s199", "ch": "ch08", "at": "ch08_2", "kind": "still", "dur": 5.9, "img": "I94", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.4}}
{"id": "s004_ch08", "ch": "ch08", "at": "ch08_2:Zusammen", "kind": "clip", "year": 2025, "src": "F18", "in": 14.6}
{"id": "s006_ch08", "ch": "ch08", "at": "ch08_2:Zusammen+2.5", "kind": "clip", "year": 2025, "src": "F18", "in": 26.8}
{"id": "s006b_ch08", "ch": "ch08", "at": 883.7, "kind": "clip", "year": 2025, "src": "F18", "in": 50.2}
{"id": "s007_ch08", "ch": "ch08", "at": "ch08_3", "kind": "clip", "year": 2025, "src": "F19", "in": 44.5, "infocard": {"type": "time", "text": "30. Januar 2025 · Außeneinsatz US-EVA 92", "at": 0.3}}
{"id": "s008_ch08", "ch": "ch08", "at": "ch08_3:Danach", "kind": "still", "year": 2025, "img": "I06", "anchor": {"x": 0.55, "y": 0.5}, "motion": "left"}
{"id": "s008_ch08_x1", "ch": "ch08", "at": "ch08_3:Den", "kind": "clip", "year": 2025, "src": "F19", "in": 70.0}
{"id": "s153", "ch": "ch08", "at": "ch08_4", "kind": "clip", "year": 2024, "src": "F17", "in": 202.3}
{"id": "s298", "ch": "ch08", "at": "ch08_4:betreut", "kind": "clip", "year": 2024, "motion": "in", "anchor": {"x": 0.5, "y": 0.5}, "src": "F17", "in": 207.9}
{"id": "s049", "ch": "ch08", "at": "ch08_4:Europas", "kind": "clip", "year": 2024, "src": "F17", "in": 120.82}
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
