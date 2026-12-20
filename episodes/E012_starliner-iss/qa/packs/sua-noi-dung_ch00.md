# Gói phiên Opus: sua-noi-dung ch00 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **8,551 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch00 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch00 (dòng lỗi) | 960 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch00 (edl theo chương) | 490 |  |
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

## Phiếu chương ch00 (dòng lỗi)
(trích 14 dòng từ qc-chapter_ch00_v4.md)
- Khác biệt chỉ nằm ở cách Whisper viết chữ („Service -Modul“, „soweit“), không phải lỗi đọc.
| ~16–24 s | **s240**: ảnh Wilmore đeo đèn đầu, mặc đồ thường, đang sửa thiết bị trong ISS | „Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet…“ | **Lỗi nặng**, xem bảng lỗi. Logo R vẫn thấy mờ ở góc phải trên; độ tương phản thấp không tính là lỗi. |
| ~24–30 s | Phần mũi và cơ cấu ghép của Starliner cạnh cổng ISS, mép Trái Đất | „Am Servicemodul schaltet die Bordsoftware…“ | Lệch vật, lỗi nhẹ. |
| ~36–42 s | Starliner **đã ghép** vào ISS | „…den Rückzug von der Station, ohne anzudocken“ | Hình lộ trước kết quả, lỗi nhẹ. |
2. **Đúng thời điểm?** **Sai.** Khung cho thấy ông ở trong ISS, mặc áo thun, đang làm bảo trì, tức là sau khi đã ghép. Lời kể đúng lúc ông đang lái tay trong buồng Starliner trước khi ghép.
| Mốc | Mức | Lỗi | Cách sửa |
| ~16–24 s (s240) | **nặng** | Hình không khớp lời ở câu then chốt của hook. Lời nói Wilmore chuyển sang lái tay và giữ capsule ở điểm chờ; hình là ảnh ông sửa thiết bị trong ISS, sai thời điểm và sai nơi (khung [00:17]–[00:23], Whisper [00:13.0–00:25.7]). | Thay bằng tư liệu buồng lái Starliner trong chuyến CFT (camera cabin, tổ bay mặc đồ Boeing xanh, 5–6/6/2024) nếu kho có. Nếu không có, dùng góc ngoài cho thấy Starliner đứng yên ở điểm chờ (khác clip ~6–12 s và ~30–36 s), còn tên Wilmore để lời mang. Không dùng lại ảnh trong ISS ở câu này. |
| ~24–30 s | nhẹ | Lời nói „Am Servicemodul… Steuertriebwerk“, nhưng hình chỉ thấy phần mũi và cơ cấu ghép, không thấy Servicemodul hay động cơ. | Đổi sang cảnh nhìn phía đuôi Starliner, thấy Servicemodul và các hộp động cơ (như clip ~52–62 s, nhưng lấy đoạn khác), hoặc dời cảnh này lên câu „zur ISS bringt“. |
| ~48–52 s | nhẹ | Rác tư liệu: logo NASA của nguồn nằm ngay dưới và chồng lên logo R ở góc phải trên (khung [00:49], [00:51]). | Phóng và cắt khung hoặc đặt `anchor` sang trái hay xuống dưới để loại logo NASA khỏi vùng góc phải trên; hoặc lấy bản clip sạch không watermark. |
| ~12–16 s / ~30–36 s | nhẹ | Hai cảnh Starliner chính diện trên nền đen gần trùng hình (cùng góc, cùng nền). | Đổi một trong hai cảnh sang góc khác, ví dụ cảnh có ISS ở tiền cảnh hoặc nhìn phía đuôi. |
| ~6–12 s | nhẹ (cần máy xác nhận) | Lần chuyển cảnh đầu nằm trong (5,0; 7,0] s; khung 2 s không chứng minh được nó ≤ 6,5 s. Dòng nhỏ đỏ „6. JUNI 2024 · 200 M VOR DER ISS“ có thể khó đọc ở 480p. | Kiểm mốc cắt trong `edl.json`, đặt trong 5,0–6,5 s. Tăng cỡ hoặc độ sáng dòng phụ của HeroCard nếu dưới chuẩn Mono 38. |
**Không thấy lỗi ở các điểm sau:**
- Không sai thời đại: toàn bộ hình thuộc 2024–2025.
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


## Cảnh ch00 (edl theo chương)
{"id": "s001_ch00", "ch": "ch00", "at": "ch00_1", "kind": "still", "year": 2024, "img": "I01", "anchor": {"x": 0.33, "y": 0.47}, "motion": "in"}
{"id": "s156", "ch": "ch00", "at": "ch00_1+5.5", "kind": "still", "year": 2024, "img": "I37", "anchor": {"x": 0.6, "y": 0.4}, "motion": "in", "hero": {"at": 0.3, "pos": "tl", "kicker": "6. Juni 2024 · 200 m vor der ISS", "head": "5 Triebwerke aus", "tone": "danger"}}
{"id": "s003_ch00", "ch": "ch00", "at": "ch00_1:Auftrag", "kind": "clip", "year": 2024, "src": "F01", "in": 178.6}
{"id": "s240", "ch": "ch00", "at": "ch00_1:Kommandant", "kind": "still", "year": 2024, "img": "I167"}
{"id": "s005_ch00", "ch": "ch00", "at": "ch00_2", "kind": "clip", "year": 2024, "src": "F01", "in": 219.0}
{"id": "s216", "ch": "ch00", "at": "ch00_2:Fünf", "kind": "still", "year": 2024, "img": "I141", "motion": "in", "anchor": {"x": 0.5, "y": 0.12}}
{"id": "s217", "ch": "ch00", "at": "ch00_2:Gehorcht", "kind": "still", "year": 2024, "img": "I143"}
{"id": "s142", "ch": "ch00", "at": "ch00_3", "kind": "still", "year": 2024, "img": "I50", "anchor": {"x": 0.5, "y": 0.4}, "motion": "in"}
{"id": "s009_ch00", "ch": "ch00", "at": "ch00_3:erst", "kind": "clip", "year": 2025, "src": "F30", "in": 5.0}
{"id": "s010_ch00", "ch": "ch00", "at": "ch00_4", "kind": "still", "year": 2024, "img": "I02", "anchor": {"x": 0.5, "y": 0.2}, "motion": "in"}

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
