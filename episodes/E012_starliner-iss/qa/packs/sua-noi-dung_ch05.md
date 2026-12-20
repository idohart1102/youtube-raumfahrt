# Gói phiên Opus: sua-noi-dung ch05 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **10,187 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch05 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch05 (dòng lỗi) | 1,826 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch05 (edl theo chương) | 1,260 |  |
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

## Phiếu chương ch05 (dòng lỗi)
(trích 27 dòng từ qc-chapter_ch05_v4.md)
| # | Lỗi lượt 3 | Tình trạng |
| 3 | 0:05–0:10: không thấy gioăng | **Hết phần nặng**. Đã đúng vật (van), nhưng gioăng Teflon chưa được chỉ ra. Phần này hạ thành lỗi nhẹ mới, xem bảng. |
| 5 | 0:16–0:20: xưởng lắp | **Hết phần nặng**. Chưa thấy gioăng phồng hay đường dẫn bị hẹp lại. Hạ thành lỗi nhẹ. |
| 6 | 0:20–0:26: van cổng có tay quay | **Còn** (nhẹ). |
| 9 | 0:44–0:56: Pad Abort | **Hết phần nặng**. Hình không còn đi ngược lời, nhưng chưa cho thấy thử nghiệm. Lỗi nhẹ mới. |
| 10 | 0:56–1:00: chân dung người lạ | **Đã hết**. Giờ là Starliner ghép ở trạm. Lỗi chữ mốc đè vỏ (ghi chú ảnh ghép s159) **còn**, nặng. |
| 12 | 1:08–1:12: lời về Boeing đặt trên hình Nelson | **Còn** (nhẹ). |
| 13 | 1:14–1:26, 1:32–1:38: họp báo 24/8 | **Còn** (nhẹ). |
| 14 | 1:27–1:31: s010_ch05 | **Còn** (nhẹ). |
| 15 | 0:01: tên chương chạm người | Người không còn, nhưng tên chương giờ chạm ống van. Lỗi mới, nặng, xem bảng. |
| 16 | ~1:27: „Service? -Moduls“ | **Còn** (nhẹ, nghi). Whisper vẫn ghi đúng như vậy. |
| Mốc | Mức | Lỗi | Cách sửa |
| 0:01 (s267) | **nặng** | LỖI NẶNG v5.9: tên chương „Die Thermoskanne“ chạm mép dưới ống trái của van, tức chủ thể sa bàn. Chữ „Thermoskanne“ nằm sát và đè lên viền dưới của ống và mặt cắt đỏ. | Dời tên chương lên vùng tối trống phía trên bên trái. Hoặc thu van nhỏ lại và đẩy sang phải hoặc lên trên, để chữ cách mép ống ít nhất khoảng 40 px. |
| 0:57–1:01 (s159) | **nặng** | LỖI NẶNG v5.9 (còn từ ghi chú ảnh ghép): chữ mốc „August 2024“ nằm trên dải đen đục lỗ và vỏ Starliner ở góc dưới phải (0:57, 0:59). „Juli 2024“ chạm mép vỏ bên trái. Vỏ tàu tràn tới đáy khung. | Thu và nâng ảnh để đáy khung là trời hoặc mây trống dưới hai mốc. Hoặc đổi sang góc Starliner ghép trạm có nền trống ở đáy, khác góc với cảnh kết 1:39. |
| ~1:04–1:06 (cuối s166 / đầu s273) | **nặng** | Khung đen hoàn toàn ở 1:05, chỉ còn logo và thanh chương. Đây là rác tư liệu: đầu clip s273 đen, như ảnh ghép đã báo, và vẫn chưa được cắt. | Dời điểm vào (in-point) của clip s273 qua hết các khung đen. Kiểm lại chuyển cảnh s166 → s273 để không còn khung đen nào. |
| 0:05–0:10 (s267) | nhẹ | Lời „Darin sitzt eine kleine Dichtung aus Teflon“, nhưng trên mô hình van không có gì chỉ ra gioăng. Người xem không biết gioăng nằm ở đâu. | Thêm khung 4 góc hoặc chú thích neo (gập 45°, hộp nhãn „Teflondichtung“ ở vùng trống) vào gioăng đế van. Không dùng vòng nét đứt. |
| 0:09→0:11 (s267→s109) | nhẹ | Cùng một „Ventil“, nhưng mô hình đổi từ van thân chữ T sang van thẳng khác kiểu. Người xem dễ tưởng đây là hai van khác nhau. | Dùng một mô hình van xuyên suốt 0:00–0:20, hoặc nối bằng cú đẩy máy vào bên trong cùng một van. |
| 0:10–0:20 (s109, s268) | nhẹ | Lời „wird weich … quillt auf … verengt den Weg“. Ở 0:11–0:19 chỉ thấy đế van phát sáng, không thấy gioăng phồng hay tiết diện đường dẫn hẹp lại. s109 và s268 gần như trùng hình, cùng vị trí. | Dựng 2–3 trạng thái của gioăng (bình thường → mềm, phồng → lấn vào đường dẫn) trên cùng asset, cắt hoặc mờ chuyển theo từ khóa ở 0:12,2, 0:15 và 0:18. |
| 0:20–0:26 (s002_ch05) | nhẹ | (còn) Van cổng công nghiệp có tay quay, không giống van động cơ đẩy trên tàu. | Thay bằng asset van điện từ RCS 3D, có `refs`. Giữ ý bọt khí. |
| 0:39–0:43 (s061) | nhẹ | Tư liệu thử động cơ mờ và cháy sáng góc trên trái. Vẫn nhận ra cụm động cơ. | Phóng ít hơn hoặc lấy bản nguồn nét hơn. Hạ highlight. |
| 0:44–0:56 (s271, s009_ch04) | nhẹ | Lời nói về thử từng vòi và chưa ai thử trọn một doghouse. Hình là khoang chở người đang được cẩu ghép trong xưởng. Không sai sự thật nhưng không minh họa việc thử. s009_ch04 gần như đứng yên khoảng 10 s, dễ chùng. | Đặt tư liệu bệ thử RCS hoặc WSTF (khai stand_in) dưới câu „einzeln getestet“. Có thể dùng lại mô hình doghouse 3D cho câu „im Ganzen geprüft“. Rút s009_ch04 xuống ≤ 6 s. |
| 0:45 (s271) | nhẹ | Chữ „August 2024“ chạm công nhân áo cam ở góc dưới phải. Công nhân là người nền, không phải chủ thể. | Cắt hoặc đẩy khung lên để đáy phải là sàn trống. |
| 1:05–1:09 (s273) | nhẹ | Lời về kết quả thử („Bis auf eines laufen alle Steuertriebwerke … Schub fast im Normalbereich“). Hình đứng thay là khoang chở người năm 2019 treo trong xưởng, không có hệ động cơ mô-đun phục vụ. Đây là lần thứ ba trong chương có cảnh khoang cẩu trong xưởng (0:45, 0:47–0:55, 1:07). | Thay bằng tư liệu thử đốt động cơ (WSTF 2019, khai stand_in) hoặc mô hình doghouse với 27/28 động cơ sáng. Bỏ cảnh xưởng thứ ba. |
| 1:09–1:12 (s167) | nhẹ | (còn) Lời „Boeing hält das für ausreichend“ trên hình Bill Nelson và lãnh đạo NASA. Cảnh đã đổi nhưng vẫn là nhóm người này. | Đặt hình Boeing (đội Boeing hoặc xưởng Boeing 2024) cho câu này. Dời hình NASA sang câu „Die Ingenieure der NASA widersprechen“. |
| 1:27–1:31 (s010_ch05) | nhẹ | (còn) Phòng điều khiển năm 2019, chưa khai stand_in. | Khai `stand_in`, không thêm nhãn. Hoặc đổi sang tư liệu điều khiển CFT 2024. |
| ~1:27 (tiếng) | nhẹ (nghi) | (còn) Whisper ghi „Service? -Moduls“. Tôi không nghe được để xác nhận. | Nghe lại đoạn 1:26–1:28. Nếu bị vỡ hay ngắt thì tạo lại đoạn giọng. |
KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 3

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


## Cảnh ch05 (edl theo chương)
{"id": "s267", "ch": "ch05", "at": "ch05_1", "kind": "illus", "year": 2024, "illus_method": "c", "illus_reason": "Van oxy hóa poppet của động cơ RCS có gioăng Teflon (F20): không có ảnh thật bên trong van; mặt cắt 3D Technical Studio Model, nối tiếp sang trạng thái gioăng phồng.", "illus": "(code minh họa, xem edl)"}
{"id": "s109", "ch": "ch05", "at": 487.6, "kind": "clip", "year": 2019, "src": "F09", "in": 29.1, "stand_in": "Starliner Servicemodul von unten, Montage 2019"}
{"id": "s268", "ch": "ch05", "at": 489.4, "kind": "illus", "year": 2024, "illus_method": "c", "illus_reason": "Gioăng Teflon mềm, phồng, trồi vào đường dẫn, bóp dòng oxy hóa (F20): cùng mô hình van ở trạng thái quá nhiệt.", "illus": "(code minh họa, xem edl)"}
{"id": "s002_ch05", "ch": "ch05", "at": "ch05_1:Zugleich", "kind": "illus", "year": 2024, "illus_method": "c", "illus_reason": "Oxy hóa bay hơi thành bọt khí trong ống, không có tư liệu; mặt cắt 3D ống dẫn có bọt khí.", "illus": "(code minh họa, xem edl)"}
{"id": "s274", "ch": "ch05", "at": "ch05_2", "kind": "illus", "year": 2024, "illus_method": "c", "illus_reason": "Hundehütte cách nhiệt giữ ấm đường dẫn (F13, F20a): mô hình 3D cụm doghouse trên module dịch vụ.", "illus": "(code minh họa, xem edl)"}
{"id": "s270", "ch": "ch05", "at": "ch05_2:Beim", "kind": "illus", "year": 2024, "illus_method": "c", "illus_reason": "Nghịch lý bình giữ nhiệt (F20a): lớp cách nhiệt doghouse giữ nhiệt bên trong, OMAC bên cạnh nung thêm; không có ảnh thật mặt cắt.", "illus": "(code minh họa, xem edl)"}
{"id": "s061", "ch": "ch05", "at": "ch05_2:Die#6", "kind": "clip", "year": 2019, "src": "F08", "in": 51.1, "stand_in": "Hundehütte (Doghouse) am Starliner-Servicemodul-Testmodul, Heißfeuertest White Sands 2019"}
{"id": "s271", "ch": "ch05", "at": "ch05_3", "kind": "clip", "year": 2019, "src": "F09", "in": 31.6, "stand_in": "Khoang + mô-đun dịch vụ Starliner lắp ráp 2019, không phải CFT"}
{"id": "s009_ch04", "ch": "ch05", "at": 524.9, "kind": "still", "img": "I26", "year": 2022, "stand_in": "Mô-đun dịch vụ Starliner OFT-2 (KSC 3/2022) với các doghouse, không phải phần cứng CFT; lời không khẳng định"}
{"id": "s159", "ch": "ch05", "at": "ch05_4", "kind": "still", "year": 2024, "img": "I39", "motion": "in", "anchor": {"x": 0.5, "y": 0.0}}
{"id": "s166", "ch": "ch05", "at": 539.0, "kind": "still", "year": 2024, "img": "I100", "motion": "out", "anchor": {"x": 0.5, "y": 0.25}}
{"id": "s273", "ch": "ch05", "at": 542.82, "kind": "clip", "year": 2019, "src": "F09", "in": 5.1, "stand_in": "Khoang Starliner treo cáp khi lắp ráp 2019, thay lần đốt thử 7/2024; lời không khẳng định"}
{"id": "s167", "ch": "ch05", "at": 546.6, "kind": "still", "year": 2024, "img": "I111", "motion": "in", "anchor": {"x": 0.5, "y": 0.2}}
{"id": "s008_ch00", "ch": "ch05", "at": 549.82, "kind": "still", "year": 2024, "img": "I08", "motion": "in", "anchor": {"x": 0.5, "y": 0.15}}
{"id": "s008_ch05", "ch": "ch05", "at": "ch05_5", "kind": "clip", "year": 2024, "src": "F14", "in": 376.8}
{"id": "s009_ch05", "ch": "ch05", "at": "ch05_5:Unklar", "kind": "clip", "year": 2024, "src": "F14", "in": 5.0}
{"id": "s010_ch05", "ch": "ch05", "at": "ch05_5:Bei#3", "kind": "clip", "year": 2019, "src": "F08", "in": 122.37, "stand_in": "Kontrollraum des Testteams, Heißfeuertest White Sands 2019"}
{"id": "s011_ch05", "ch": "ch05", "at": "ch05_5:Mit", "kind": "clip", "year": 2024, "src": "F14", "in": 360.0}
{"id": "s016_ch01", "ch": "ch05", "at": "ch05_6", "kind": "still", "year": 2024, "img": "I03", "motion": "out"}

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
