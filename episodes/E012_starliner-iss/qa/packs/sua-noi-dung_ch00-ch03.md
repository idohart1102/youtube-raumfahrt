# Gói phiên Opus: sua-noi-dung ch00,ch03 · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **11,261 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Luật cứng CẤM SVG & thứ tự tạo PNG (từ E011+) | 429 |  |
| GPT soi ảnh ghép ch00+ch03 (dòng cần sửa) | 0 | chưa có |
| Phiếu chương ch00+ch03 (dòng lỗi) | 2,574 |  |
| Tờ thay thế (chỉ mục) | 964 |  |
| Cảnh ch00+ch03 (edl theo chương) | 1,586 |  |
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

## Phiếu chương ch00+ch03 (dòng lỗi)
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

(trích 17 dòng từ qc-chapter_ch03_v4.md)
- Hình Atlas V trên bệ và cảnh lắp tầng tên lửa đúng vật, đúng năm của điều câu khẳng định. Tôi **không** xếp đây là sai thời đại.
- Thiếu hình 1963 cho vế „seit Gordon Cooper“ chỉ là lỗi nhẹ (xem bảng).
| Mốc | Mức | Lỗi | Cách sửa |
| 1:24–1:31 | **nặng** | **Hình ngược trạng thái lời khẳng định.** Lời: „Jetzt sind es drei. Während der Schlafphase bleiben die Heliumventile geschlossen“, tức tổ bay đang ngủ trên quỹ đạo, đêm đầu tiên. Hình: Wilmore, Williams và một phi hành gia khác mặc áo polo, tỉnh táo, ngồi nghe giao ban trong phòng điều khiển mặt đất (huấn luyện trước bay). Người xem đã nhận ra hai người này từ 0:01–0:13, nên sẽ hiểu họ đang ở Houston. Câu hỏi bắt buộc (2) „đúng thời điểm, trong/ngoài trạm“ bị sai. | Thay bằng tư liệu thật đúng giai đoạn bay: bên trong Starliner hoặc ISS ngày 6/6/2024, hoặc ngoại cảnh 
| 1:19–1:24 | nhẹ | Lời „In der ersten Nacht im Orbit…“ nhưng hình là Trái Đất ban ngày, mây sáng. Giữa khung có một **chấm đen tròn** (1:21, 1:23), là vết bẩn hoặc lỗi ống kính, tính là rác tư liệu. | Dùng cảnh Starliner trên quỹ đạo ban đêm có cực quang (hiện đang ở 1:31) cho câu này. Bỏ đoạn Trái Đất có chấm đen, hoặc cắt và phóng tránh chấm. |
| 1:04–1:20 | nhẹ | **Đảo trình tự.** Tên lửa đã bay lên trời (1:05–1:09), sau đó cắt ngược về bệ cho tiếng đếm ngược o02 „Drei, zwei, eins, Zündung“ và cảnh đánh lửa (1:11–1:19). Người xem thấy phóng hai lần, nhịp lộn xộn. | Đặt cảnh bệ trước đánh lửa (đoạn 1:11) dưới câu „Einen Tag vor dem Anflug…“ và mang thẻ mốc. Cho o02 chạy trên cảnh đánh lửa → rời bệ → bay lên (các đoạn 1:05–1:09). Nhạc vẫn tắt suốt o02. |
| 1:11–1:19 | nhẹ | Phụ đề o02 ghi „Atlas fünf“, tức viết theo cách đọc thay vì tên chuẩn. Hộp phụ đề nằm đúng chân tên lửa, che chỗ đánh lửa ở 1:17. | Sửa `sub` thành „…Start von Starliner und Atlas V!“. Dịch khung (`anchor`, phóng nhẹ, nâng tên lửa lên) để chân bệ và lửa không nằm dưới hộp phụ đề. |
| 0:24–0:28 | nhẹ | Rác tư liệu: số „4182“ in cứng của phim nguồn ở góc dưới trái, đúng vùng dành cho thẻ Cấp 2. | Phóng và cắt khung (crop 1,15× lệch phải trên) để loại số, hoặc đổi đoạn khác. |
| 0:40–0:48 | nhẹ | Rác tư liệu: mã „41Ø1“ in cứng ở góc dưới trái suốt khoảng 8 s. | Cắt hoặc phóng tránh như trên, hoặc lấy bản clip sạch. |
| 0:49–0:53 và 1:01–1:03 | nhẹ | Cùng một đoạn tư liệu dùng hai lần trong 10 s (flycam nhìn xuống Starliner trên bệ, có bãi xe bên phải). Đây là lỗi vặt số 16. | Thay đoạn ở 1:01–1:03 (câu „Die Dichtung bleibt…“) bằng cận cảnh mô-đun dịch vụ hoặc ảnh thật vùng doghouse. |
| 0:38–0:40 | nhẹ | Câu phát hiện rò heli „entdecken die Teams außerdem ein kleines Heliumleck“ là câu lõi của tên chương, nhưng hình là người ngồi trước màn mô phỏng cập trạm ISS, không liên quan rò rỉ. | Thay bằng tư liệu họp báo NASA/Boeing về rò heli tháng 5/2024. Hoặc dựng sa bàn PNG 3D 9router mô-đun dịch vụ, có chú thích neo vào flansch (không SVG). |
| 0:20–0:24 (s108) | nhẹ | Vế „seit Gordon Cooper, 61 Jahre zuvor“ rơi vào cảnh lắp tầng Atlas V 2024. Không sai, vì câu nói về Atlas V, nhưng bỏ lỡ hình lịch sử. | Tùy chọn: chèn 2–2,5 s tư liệu NASA phóng Mercury-Atlas 9 (Faith 7, 1963), đen trắng hoặc màu cũ, đúng lúc „Gordon Cooper“. Không gắn nhãn thời điểm riêng. |
| 0:15–1:03 | nhẹ (nhịp) | Gần 50 s phần lớn là Atlas V đứng trên bệ ở nhiều góc (0:15–0:19, 0:29–0:37, 0:40–0:53, 1:01). Đoạn giải thích rò heli thiếu hình mang thông tin, dễ chùng và dễ bị tua. | Rút bớt cảnh bệ. Thay một hoặc hai cảnh bằng hình liên quan heli, mô-đun dịch vụ hoặc phòng điều khiển ULA khi dừng đếm ngược (câu „Bodencomputer stoppt den Countdown“). |
| 0:42, 0:53, 1:19 | nhẹ (?) | Whisper ghi „Helium-Leg“, „mit dem Leg“, „Helium-Lacks“, trong khi các chỗ „das Leck“ khác (0:59, 1:03, 1:31) ghi đúng. Nghi chữ „Leck“ trong từ ghép bị nhẹ âm cuối hoặc nghe như „Leg“. Đây là từ khóa của tên chương. Không nghe được để xác nhận. | Nghe lại ba chỗ. Nếu âm cuối mềm thì thêm „Heliumleck“ vào lexicon (nhấn rõ -ck) hoặc tạo lại đoạn giọng ch03 tương ứng. |
| 1:54.1 | ghi chú | Whisper ghi „Vielen? Dank.“ (0,2 s) ở đuôi chương, không có trong kịch bản. Nhiều khả năng Whisper ảo trên đuôi nhạc. | Nghe lại 1:53.5–1:54.4. Nếu có tiếng thật thì cắt (khi đó là lỗi nặng: lời thừa kiểu câu chào). |
**Cách đọc tên trong lexicon_ok:** Wilmore, Williams, US Navy, Atlas V, Gordon Cooper, Cape Canaveral, Calypso đều xuất hiện đúng chữ trên Whisper. Không có dấu hiệu sai từ hay mất âm tiết. Không chê lại cách đọc đã duyệt.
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


## Cảnh ch00+ch03 (edl theo chương)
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

{"id": "s172", "ch": "ch03", "at": "ch03_1", "kind": "still", "img": "I32", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.2}}
{"id": "s002_ch03", "ch": "ch03", "at": "ch03_1:Beide", "kind": "clip", "year": 2024, "src": "F06", "in": 30.8}
{"id": "s003_ch03", "ch": "ch03", "at": "ch03_1:dritte", "kind": "clip", "year": 2024, "src": "F06", "in": 46.0}
{"id": "s004_ch03", "ch": "ch03", "at": "ch03_1:Wilmore#2", "kind": "clip", "year": 2024, "src": "F07", "in": 134.4}
{"id": "s005_ch03", "ch": "ch03", "at": "ch03_2", "kind": "clip", "year": 2024, "src": "F05", "in": 119.8}
{"id": "s108", "ch": "ch03", "at": "ch03_2:Gordon", "kind": "still", "img": "I107", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.3}}
{"id": "s007_ch03", "ch": "ch03", "at": "ch03_2:Zwei", "kind": "clip", "year": 2024, "src": "F03", "in": 190.8}
{"id": "s008_ch03", "ch": "ch03", "at": "ch03_3", "kind": "clip", "src": "F05", "in": 179.5, "year": 2024}
{"id": "s040", "ch": "ch03", "at": "ch03_3:Beim#2", "kind": "clip", "src": "F05", "in": 131.19, "year": 2024}
{"id": "s173", "ch": "ch03", "at": "ch03_3:knapp", "kind": "still", "img": "I49", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.25}}
{"id": "s011_ch03", "ch": "ch03", "at": "ch03_4", "kind": "clip", "year": 2024, "src": "F04", "in": 21.7}
{"id": "s011_ch03_r2", "ch": "ch03", "at": 309.0, "kind": "clip", "year": 2024, "src": "F04", "in": 23.9}
{"id": "s004", "ch": "ch03", "at": "ch03_4:Heliumleck", "kind": "clip", "year": 2024, "src": "F03", "in": 41.4}
{"id": "s013_ch03", "ch": "ch03", "at": "ch03_4:NASA", "kind": "clip", "year": 2024, "src": "F05", "in": 25.3}
{"id": "s018_ch01", "ch": "ch03", "at": "ch03_4:Nach#2", "kind": "still", "year": 2023, "img": "I14", "motion": "out"}
{"id": "s015_ch03", "ch": "ch03", "at": "ch03_4:Die#2", "kind": "clip", "year": 2024, "src": "F05", "in": 31.56}
{"id": "s016_ch03", "ch": "ch03", "at": "ch03_5", "kind": "clip", "year": 2024, "src": "F03", "in": 600.7, "infocard": {"type": "time", "text": "5. Juni 2024 · 10:52 Uhr EDT · SLC-41", "at": 0.5}}
{"id": "s017_ch03", "ch": "ch03", "at": "o02", "kind": "clip", "year": 2024, "src": "F03", "in": 133.87}
{"id": "s018_ch03", "ch": "ch03", "at": "ch03_6", "kind": "clip", "year": 2024, "src": "F01", "in": 74.0}
{"id": "s005", "ch": "ch03", "at": "ch03_6:Während", "kind": "clip", "year": 2024, "src": "F07", "in": 124.9, "stand_in": "Buổi huấn luyện tổ bay/đội mặt đất CFT 2024 bên dãy màn hình, thay đêm đầu tiên trên quỹ đạo; lời không gọi tên ai"}
{"id": "s218", "ch": "ch03", "at": "ch03_7", "kind": "still", "img": "I142", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s006", "ch": "ch03", "at": "ch03_7:An#2", "kind": "clip", "year": 2024, "src": "F01", "in": 500.0}
{"id": "s223", "ch": "ch03", "at": "ch03_7:Calypso", "kind": "still", "img": "I147", "motion": "in", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}
{"id": "s220", "ch": "ch03", "at": "ch03_7:vier#2", "kind": "still", "img": "I148", "motion": "out", "year": 2024, "anchor": {"x": 0.5, "y": 0.35}}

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
