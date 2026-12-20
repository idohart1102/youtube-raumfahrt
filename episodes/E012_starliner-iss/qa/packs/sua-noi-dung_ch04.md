# Gói phiên Opus: sua-noi-dung ch04 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **10,281 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch04 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch04 (dòng lỗi) | 1,948 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch04 (edl theo chương) | 1,232 |  |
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

## Phiếu chương ch04 (dòng lỗi)
(trích 18 dòng từ qc-chapter_ch04_v4.md)
| Mốc | Mức | Lỗi | Cách sửa |
| 0:43–0:46 (s265/s265c/s007, thử nóng 2019) | **nặng** | LỖI NẶNG v5.9: chữ kỹ thuật gốc của clip („20°/-31°“, „20°/-26°“) nằm trong dải 40 px đáy, chồng dưới nhãn „Juni 2024“ của thanh chương. Thấy rõ ở ô 0:43 và 0:45. | Phóng khoảng 108–110% và neo lên trên để cắt hết dải chữ đáy. Giữ ba miệng động cơ trong khung. |
| ~0:56–1:00 ([RẼ] „Auf dem NASA-Testgelände White Sands … spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand“) | **nặng** | Hình không khớp lời ở câu rẽ then chốt. Ô 0:57 và 0:59 là một đám đông đứng nghe giao ban ban đêm, có người mặc áo phản quang và đồ bay xanh, nhiều khả năng là đội thu hồi lúc hạ cánh. Hình không có kỹ thuật viên nào lắp động cơ vào bệ thử. Ba câu hỏi: đúng vật ✗, đúng thời điểm ✗ (đêm, nghi là tháng 9/2024, trong khi thanh chương ghi Juni–Juli), đúng sắc thái ✓. | Thay bằng tư liệu White Sands 2024 có bệ thử, cụm doghouse hoặc kỹ thuật viên bên động cơ. 
| ~1:00–1:04 (s178) | **nặng** | Ô 1:01 và 1:03 là giàn thử có bình cầu và cụm đẩy, tức mô-đun PQM của ESA (hệ thống Orion ESM), không phải Starliner. Câu „ein baugleiches Flugtriebwerk“ khẳng định cụ thể đây là động cơ cùng thiết kế với Starliner. Hình đứng thay khác hệ thống không được đặt dưới câu khẳng định cụ thể. Ba câu hỏi: đúng vật ✗. | Thay bằng tư liệu thử doghouse hoặc động cơ Starliner tại White Sands 2024. Nếu bắt buộc dùng hình đứng thay, phải là thiết bị Starliner. |
| 1:09 (cảnh xanh, ống kính mắt cá) | **nặng** | Bug „NASA +LIVE“ của nguồn nằm đúng góc phải trên, chồng lên vị trí logo R. Ở ô này không nhận ra logo R của kênh. Đây vừa là logo bên khác trên hình, vừa là chữ tư liệu nằm dưới logo. | Phóng hoặc cắt bỏ góc có bug, hoặc đổi sang đoạn khác của cùng nguồn không có bug. Kiểm logo R hiện rõ ở mọi khung. |
| 0:01–0:04 (s001) | nhẹ | Lời nói kỹ thuật viên tháo động cơ máy bay đưa lên bệ thử, nhưng hình là tên lửa Atlas V/Starliner đứng trên bệ phóng. Đây là câu so sánh giả định, không khẳng định một sự kiện, nên chưa nâng lên nặng. Dù vậy, câu mở chương vẫn lệch vật (đúng vật ✗). Tên chương trên nền này vẫn đọc tốt. | Dùng tư liệu thật cảnh tháo hoặc kiểm động cơ phản lực trên bệ thử, khai stand_in nội bộ, không nhãn. Tên chương đặt trên hình đó. |
| 0:11–0:22 (hồng ngoại cảnh cháy khi vào khí quyển) | nhẹ | (1) Bảng HUD gốc ở góc phải trên („NARR“, „FOCUS“, „IRIS“, „CI“, „HDR“, „FOV“ cùng mốc giờ) nằm ngay dưới logo R. (2) Vòng ngắm của HUD ở góc trái dưới chạm nhãn „Juni 2024“ của thanh chương. (3) Không xác định được vật đang cháy. Nếu đây là khoang Calypso vào khí quyển tháng 9/2024 thì hình là khoang đã về an toàn, ngược ý lời „verglüht … samt allen defekten Teilen“ (lời nói mô-đun dịch vụ cháy). (4) Cảnh dài khoảng 11–12 s, sát ngưỡng chùng. | Phóng cắt bỏ HUD phải trên và vòng ngắm trái dưới. Đối chiếu nguồn: nếu là khoang Calypso
| 0:28–0:34 | nhẹ | Lời giải thích 28 động cơ trên mô-đun và 12 động cơ trên khoang, nhưng hình là khung gần như đen với khoang tí hon chỉ còn vài đèn. Không thấy động cơ nào, người xem không nhận ra chủ thể. | Thay bằng cảnh cận mô-đun dịch vụ có thấy cụm RCS, hoặc sa bàn PNG 3D 9router có khung 4 góc chỉ cụm động cơ. |
| 0:46–0:52 | nhẹ | Lời nói „Düsen gebündelt in Kästen, die außen am Modul hervorstehen“, nhưng hình là phần trên của khoang và công nhân trên giàn. Không thấy rõ doghouse ở mô-đun dịch vụ. | Đổi sang cảnh có thấy doghouse nhô ra ở mô-đun dịch vụ, hoặc đảo thứ tự để ảnh doghouse (0:53) lên sớm hơn. |
| 0:52–0:56 | nhẹ | Ảnh doghouse dọc còn dải đen dọc ở cả hai mép trái và phải (viền chưa cắt). | Phóng lấp kín khung hoặc đặt trên nền mờ cùng ảnh. Không kéo méo. |
| 0:40–0:46, 1:04–1:08, 1:10–1:14, 1:18–1:24 | nhẹ | Cùng một clip thử nóng 2019 (góc nhìn ngửa lên đáy mô-đun) được dùng 4 lần trong 45 giây. Ở 1:07 → 1:09 → 1:11, hình cắt đi rồi quay lại đúng góc đó, gây cảm giác giật. Điều này khớp với cảnh báo s012 lặp góc của s265c. | Giữ tối đa 2 lần. Thay 1:05–1:07 bằng góc khác (bệ thử, phòng điều khiển White Sands). Bỏ kiểu xen kẽ giữa 1:07 và 1:11. |
| 1:13 | nhẹ (nghi) | Ở đáy trái, dưới thanh chương, có vệt giống chữ gốc. Không chắc vì độ phân giải ô thấp. | Soi từng khung 1:10–1:14. Nếu còn chữ thì phóng cắt như ở 0:43. |
| 1:18–1:24 | nhẹ | Hình đứng thay là cả mô-đun dịch vụ khai hỏa bình thường, nhiều luồng lửa, trong khi lời nói „Der Schub des Testtriebwerks bricht ein“. Hình không cho thấy lực đẩy sụt. | Nếu có, chọn đoạn có luồng lửa tắt hoặc chập chờn. Nếu không, dùng đồ thị lực đẩy dạng sa bàn PNG, không SVG. |
| ~1:08–1:10 | nhẹ | Cảnh mắt cá xanh chỉ có ở một ô, nhiều khả năng dài dưới 2 s. Nội dung khó nhận ra (lóa sáng trên quỹ đạo ban đêm). | Kéo cảnh lên ≥ 2,5 s và xử lý bug NASA như hàng ở trên, hoặc bỏ hẳn. |
| 1:24–1:34 | nhẹ | Ảnh khoang trong xưởng gần như đứng yên khoảng 9–10 s. Đây là cùng xưởng, cùng khoang với 0:46–0:52, có thể cùng một clip phóng gần. Doghouse (khối trắng nắp xanh) có trong khung, nên câu kết vẫn khớp. | Thêm chuyển động đẩy chậm về phía doghouse. Kiểm không trùng clip với 0:46–0:52. Nếu trùng thì đổi một trong hai. |
| ~0:53 ([RẼ]) | nhẹ | Whisper ghép „…Hundehütten.“ và „Auf dem NASA-Testgelände…“ vào cùng một đoạn, không có khoảng nghỉ trước cú rẽ. Không nghe được nhạc có hạ hay tắt không. | Chèn khoảng nghỉ 0,5–0,7 s trước câu rẽ, hạ hoặc tắt nhạc ở đó. |
- Các số 28, 12 (zwölf), 20 khớp kịch bản. Không có lỗi đọc.
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 4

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


## Cảnh ch04 (edl theo chương)
{"id": "s001_ch04", "ch": "ch04", "at": "ch04_1", "kind": "clip", "year": 2024, "src": "F05", "in": 199.55, "stand_in": "Starliner OFT-2 2022"}
{"id": "s002_ch04", "ch": "ch04", "at": "ch04_1:Bei#2", "kind": "clip", "year": 2024, "src": "F01", "in": 57.55}
{"id": "s263", "ch": "ch04", "at": "ch04_1:Vor", "kind": "clip", "year": 2024, "src": "F16", "in": 202.0, "stand_in": "Khoang hồi quy CFT lúc vào khí quyển 7/9/2024 (camera hồng ngoại), không phải mô-đun dịch vụ đang cháy; lời không khẳng định hình là mô-đun."}
{"id": "s004_ch04", "ch": "ch04", "at": "ch04_1:Was", "kind": "clip", "year": 2024, "src": "F16", "in": 261.87, "stand_in": "Khoang hồi quy CFT hạ dù 7/9/2024 (hồng ngoại); lời không khẳng định hình là mô-đun dịch vụ."}
{"id": "s005_ch04", "ch": "ch04", "at": "ch04_1:Calypso", "kind": "still", "year": 2024, "img": "I07", "anchor": {"x": 0.45, "y": 0.72}, "motion": "in"}
{"id": "s042", "ch": "ch04", "at": "ch04_2", "kind": "clip", "year": 2022, "src": "F13", "in": 79.3, "stand_in": "OFT-2 trên quỹ đạo 2022"}
{"id": "s042_b", "ch": "ch04", "at": 417.7, "kind": "clip", "year": 2019, "src": "F09", "in": 36.81}
{"id": "s042_c", "ch": "ch04", "at": 421.6, "kind": "clip", "year": 2019, "src": "F09", "in": 25.2}
{"id": "s007_ch04", "ch": "ch04", "at": "ch04_3", "kind": "clip", "year": 2019, "src": "F08", "in": 45.2, "stand_in": "Bắn thử mô-đun dịch vụ Starliner (mẫu thử) ở White Sands 22-23/5/2019, không phải đợt thử 7/2024 hay tàu CFT; lời không khẳng định hình là đợt 2024."}
{"id": "s025_ch01", "ch": "ch04", "at": 430.6, "kind": "still", "year": 2023, "img": "I15"}
{"id": "s264", "ch": "ch04", "at": "ch04_3:Die#3", "kind": "clip", "year": 2019, "src": "F08", "in": 72.5, "stand_in": "Bắn thử mô-đun dịch vụ Starliner (mẫu thử) ở White Sands 22-23/5/2019, không phải đợt thử 7/2024 hay tàu CFT; lời không khẳng định hình là đợt 2024."}
{"id": "s178a", "ch": "ch04", "at": "ch04_4", "kind": "still", "year": 2024, "img": "I28"}
{"id": "s178", "ch": "ch04", "at": 444.3, "kind": "still", "img": "I160", "motion": "out", "year": 2022, "anchor": {"x": 0.5, "y": 0.35}, "stand_in": "Kỹ thuật viên lắp mô-đun thử đẩy (ESA PQM) ở White Sands 2022, không phải động cơ Starliner 2024; lời không khẳng định."}
{"id": "s265", "ch": "ch04", "at": 449.03, "kind": "clip", "year": 2019, "src": "F08", "in": 20.3, "stand_in": "Bắn thử mô-đun dịch vụ Starliner (mẫu thử) ở White Sands 22-23/5/2019, không phải đợt thử 7/2024 hay tàu CFT; lời không khẳng định hình là đợt 2024."}
{"id": "s265b", "ch": "ch04", "at": 452.0, "kind": "clip", "year": 2024, "src": "F28", "in": 24.0}
{"id": "s265c", "ch": "ch04", "at": 455.3, "kind": "clip", "year": 2019, "src": "F08", "in": 28.0, "stand_in": "Bắn thử mô-đun dịch vụ Starliner (mẫu thử) ở White Sands 22-23/5/2019, không phải đợt thử 7/2024 hay tàu CFT; lời không khẳng định hình là đợt 2024."}
{"id": "s015", "ch": "ch04", "at": "ch04_4:Wilmore", "kind": "clip", "year": 2024, "src": "F17", "in": 84.25}
{"id": "s012_ch04", "ch": "ch04", "at": "ch04_5", "kind": "clip", "year": 2019, "src": "F08", "in": 34.52, "stand_in": "Bắn thử mô-đun dịch vụ Starliner (mẫu thử) ở White Sands 22-23/5/2019, không phải đợt thử 7/2024 hay tàu CFT; lời không khẳng định hình là đợt 2024."}
{"id": "s184", "ch": "ch04", "at": 469.45, "kind": "still", "year": 2022, "img": "I86", "stand_in": "Ghép mô-đun dịch vụ mới với khoang Starliner OFT-2 (KSC 3/2022), không phải phần cứng CFT; lời không khẳng định"}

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
