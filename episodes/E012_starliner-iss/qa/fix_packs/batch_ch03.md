# Sửa nội dung Pha 2 — Batch ch03 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch03.json`.
Format JSON: `{"<scene_id>": <object cảnh mới HOẶC mảng object nếu tách cảnh>, "__overrides__": [{"id": "...", "reason": "..."}]}`.
### Luật BẮT BUỘC:
1. **KHÔNG ĐỤNG** cảnh không nằm trong danh sách dưới đây. Chỉ sửa cảnh bị cờ.
2. **Mọi cảnh `kind: "oton"`** (`s015_ch01`, `s005_ch06`, `s021`, `s018_ch07`, `s022`, `s025`) ĐANG LÀ MÀN ĐEN vì Remotion cần `kind: "clip"` hoặc `"still"` neo vào `at: "oXX"` (lớp âm thanh+phụ đề O-Ton tự chạy riêng). Đổi sang `kind: "clip"` (ưu tiên dùng đúng `src`/`in` trong `oton.yaml` nếu có mặt người nói như `F14b` Bill Nelson, `F14` Steve Stich, `F27` Suni Williams, hoặc clip Starliner/ISS sạch + `year: 2024`). Lưu ý: nếu `oton.yaml` không có trong `shots.json`, chọn shot sạch có mặt trong `catalog.md`!
3. **Mọi cảnh có slate/bảng kỹ thuật/màn đen/logo nguồn** (`s005_ch02`, `s006_ch03`, `s014_ch03`, `s018_ch03`, `s002_ch04`, `s013_ch04`, `s005_ch05`, `s016`, `s005_ch09_p2`, `s005_ch09_p3`, `s015_ch10`, `s021_ch01`) BẮT BUỘC đổi sang clip sạch hoặc ảnh tĩnh `P0x`/`I0x` trong `catalog.md`.
4. **Độ dài & ranh giới shot:** Mọi `clip` phải thỏa `in + dur <= real_dur - 0.1` VÀ nằm trọn trong 1 shot (hoặc 1 `grp=...`) của `shots.json` (xem `catalog.md`). Không được trùng khoảng nguồn với cảnh ĐẠT (`[TRÙNG ...]`). Nếu cảnh dài > shot sạch, tách thành 2-3 cảnh dùng `at` là số giây (mỗi cảnh ≥ 1.8s, cảnh mở chương ≥ 3.2s).
5. **Đổi sang ảnh tĩnh `still` khi phù hợp** (đặc biệt chân dung `P03` Bill Nelson, `P04` Steve Stich, `P06` Jared Isaacman, `P08` Zena Cardman, `P09` Stephanie Wilson, `P13` Gordon Cooper) với `{"kind": "still", "img": "P04", "motion": "in"}` (hoặc `"out"`). Giữ lượng `still` vừa phải để giữ sàn video ≥ 75% (hiện 79.4%, dư ~55s).
6. **Lỗi thẻ/nhãn sai hoặc đè người/tàu (v5.9):** sửa `hero.pos`, `infocard.text` (vd đảo Suni Williams trái / Butch Wilmore phải ở `s008_ch00`), hoặc bỏ `caption`/`infocard` sai sự kiện (vd `s020_ch03`, `s003_ch04`, `s020`, `s060`). Với cảnh `stand_in` (khác năm/sứ mệnh), thêm `"stand_in": "<mô tả ngắn>"` và bỏ nhãn sai.
7. **CẤM SVG, CẤM `read_file` ảnh JPG/PNG/MP4.** Chỉ đọc `episodes/E012_starliner-iss/qa/fix_packs/catalog.md` và `episodes/E012_starliner-iss/oton.yaml`.
8. Nếu một cảnh thực chất đã ổn và GPT quá khắt khe (ví dụ thiếu tư liệu lịch sử 2014 hoặc mốc thanh chương chạm nhẹ ở mép dưới mà không đổi được), ghi vào `__overrides__` hoặc bỏ qua (không thêm vào patch).
9. Giữ nguyên `id`, `ch`, `at` của cảnh gốc (nếu tách thì cảnh đầu giữ nguyên `id`/`at`, cảnh sau đặt `id + "_b"`, `at` = số giây chính xác).

### s002_ch03 (`ch03`, `274.17-278.97`, dur=`4.80s`)
- **JSON hiện tại:** `{"id": "s002_ch03", "ch": "ch03", "at": "ch03_1:Beide", "kind": "clip", "year": 2024, "src": "F06", "in": 30.8, "infocard": {"type": "person", "text": "Suni Williams · NASA-Astronautin", "at": 0.3}}`
- **Lời đọc (ch03_1):** Butch Wilmore ist 61 Jahre alt, Suni Williams 58. Beide sind ehemalige Testpiloten der US Navy, und für beide ist es der dritte Flug ins All. Wilmore führt als Kommandant, Williams fliegt als Pilotin.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Thẻ «Suni Williams – NASA-Astronautin» ở khung 2 chạm phần thân dưới của Williams. Nội dung thẻ đúng người.
- **Gợi ý GPT:** Dời thẻ sang vùng trống bên trái, bảo đảm toàn bộ hộp và chữ không chạm người hoặc thanh chương; nếu thiếu chỗ, chọn góc quay rộng hơn.

### s005_ch03 (`ch03`, `284.80-290.17`, dur=`5.37s`)
- **JSON hiện tại:** `{"id": "s005_ch03", "ch": "ch03", "at": "ch03_2", "kind": "clip", "year": 2024, "src": "F01", "in": 655.0}`
- **Lời đọc (ch03_2):** Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Menschen an Bord seit Gordon Cooper, 61 Jahre zuvor. Zwei Anläufe brechen trotzdem ab, bevor sie überhaupt abhebt.
- **Lỗi GPT:** [major] Cả ba khung không khớp lời: đang nói về tên lửa Atlas V chở người nhưng hình lại là phi hành đoàn trên ISS và phòng điều khiển trong ngày ghép nối, thuộc giai đoạn sau phóng.
- **Gợi ý GPT:** Thay bằng tư liệu Atlas V N22 mang Starliner CFT tại bệ phóng hoặc lúc cất cánh ngày 5.6.2024, ưu tiên toàn cảnh thấy rõ tên lửa và khoang Starliner.

### s006_ch03 (`ch03`, `290.17-293.27`, dur=`3.10s`)
- **JSON hiện tại:** `{"id": "s006_ch03", "ch": "ch03", "at": "ch03_2:Gordon", "kind": "clip", "year": 2024, "src": "F03", "in": 5.0}`
- **Lời đọc (ch03_2):** Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Menschen an Bord seit Gordon Cooper, 61 Jahre zuvor. Zwei Anläufe brechen trotzdem ab, bevor sie überhaupt abhebt.
- **Lỗi GPT:** [major] Hai khung đầu đen; khung cuối lộ bảng kỹ thuật “4102 ON SOUTH TOWER”. Không có hình Gordon Cooper khi lời gọi tên ông và nhắc mốc 61 năm trước.
- **Gợi ý GPT:** Bỏ toàn bộ đoạn đen và bảng kỹ thuật; thay bằng ảnh hoặc phim tư liệu Gordon Cooper thời Mercury, năm 1963.

### s008_ch03 (`ch03`, `298.13-301.33`, dur=`3.20s`)
- **JSON hiện tại:** `{"id": "s008_ch03", "ch": "ch03", "at": "ch03_3", "kind": "clip", "year": 2024, "src": "F05", "in": 120.8, "stand_in": "video trước phóng, không gán ngày hủy phóng (bảng phủ)"}`
- **Lời đọc (ch03_3):** Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.
- **Lỗi GPT:** [major] Cả ba khung là cảnh rollout đứng thay: đúng tên lửa và sắc thái, nhưng không phải lần hủy phóng đầu tiên mà lời nêu đích danh sự cố van tầng trên.
- **Gợi ý GPT:** Dùng tư liệu lần hủy phóng ngày 6/5/2024 hoặc minh họa kỹ thuật đúng van tầng trên. Giữ cảnh rollout cho câu dẫn chung về chuẩn bị phóng.

### s009_ch03 (`ch03`, `301.33-304.70`, dur=`3.37s`)
- **JSON hiện tại:** `{"id": "s009_ch03", "ch": "ch03", "at": "ch03_3:Beim#2", "kind": "clip", "year": 2024, "src": "F05", "in": 127.0, "stand_in": "video trước phóng, không gán ngày hủy phóng"}`
- **Lời đọc (ch03_3):** Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.
- **Lỗi GPT:** [major] Cả ba khung tiếp tục cảnh rollout đứng thay. Đúng tên lửa nhưng sai thời điểm, không khớp sự kiện cụ thể máy tính mặt đất dừng đếm ngược ở lần thứ hai.
- **Gợi ý GPT:** Đổi sang bản ghi đếm ngược hoặc cảnh phòng điều khiển đúng lần hủy phóng ngày 1/6/2024, chọn đoạn cho thấy hoặc xác nhận lệnh dừng.

### s010_ch03 (`ch03`, `304.70-307.40`, dur=`2.70s`)
- **JSON hiện tại:** `{"id": "s010_ch03", "ch": "ch03", "at": "ch03_3:knapp", "kind": "clip", "year": 2024, "src": "F05", "in": 133.0, "stand_in": "video trước phóng, không gán ngày hủy phóng"}`
- **Lời đọc (ch03_3):** Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.
- **Lỗi GPT:** [major] Cả ba khung vẫn nối cảnh rollout ở s009, trong khi lời chốt thời điểm dừng đếm ngược của lần phóng thứ hai: còn chưa đầy bốn phút.
- **Gợi ý GPT:** Nối từ s009 sang đồng hồ đếm ngược đúng ngày 1/6/2024 tại mốc dừng, hoặc dùng mốc thời gian đã kiểm chứng trên tư liệu đúng sự kiện.

### s011_ch03 (`ch03`, `307.40-310.67`, dur=`3.27s`)
- **JSON hiện tại:** `{"id": "s011_ch03", "ch": "ch03", "at": "ch03_4", "kind": "clip", "year": 2024, "src": "F29", "in": 152.56}`
- **Lời đọc (ch03_4):** Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk. Helium drückt dort den Treibstoff zu den Düsen. NASA und Boeing entscheiden, das Modul nicht zu zerlegen und mit dem Leck zu fliegen. Nach ihrer Rechnung bliebe Starliner sogar dann sicher, wenn das Leck hundertmal schlimmer würde. Die Dichtung bleibt, wo sie ist, und mit ihr das Leck.
- **Lỗi GPT:** [major] Cả ba khung dùng phòng điều khiển từ buổi tiếp cận và ghép nối, tức sau khi đã phóng, trong khi lời quay về giai đoạn ngay sau lần hủy đầu tiên. Logo NASA nguồn cũng còn sát logo R.
- **Gợi ý GPT:** Thay bằng tư liệu giai đoạn kiểm tra sau lần hủy đầu tiên, chẳng hạn hình đội kỹ thuật hoặc tài liệu gốc về phát hiện đang kể. Chọn bản sạch logo nguồn và giữ logo R.

### s014_ch03 (`ch03`, `323.63-329.47`, dur=`5.83s`)
- **JSON hiện tại:** `{"id": "s014_ch03", "ch": "ch03", "at": "ch03_4:Nach#2", "kind": "clip", "year": 2024, "src": "F03", "in": 34.43}`
- **Lời đọc (ch03_4):** Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk. Helium drückt dort den Treibstoff zu den Düsen. NASA und Boeing entscheiden, das Modul nicht zu zerlegen und mit dem Leck zu fliegen. Nach ihrer Rechnung bliebe Starliner sogar dann sicher, wenn das Leck hundertmal schlimmer würde. Die Dichtung bleibt, wo sie ist, und mit ihr das Leck.
- **Lỗi GPT:** [major] Cả ba khung đều là màn đen hoặc bảng kỹ thuật của phim nguồn «7101 ON SOUTH TOWER – TRT: 0:21». Rác tư liệu chiếm gần như toàn cảnh, không minh họa nội dung đánh giá mức độ an toàn của Starliner.
- **Gợi ý GPT:** Loại bỏ toàn bộ bảng kỹ thuật và đoạn đen. Chọn đoạn F03 sau khi bảng kết thúc, có hình Starliner rõ ràng, hoặc thay bằng tư liệu kỹ thuật đúng mô-đun dịch vụ.

### s018_ch03 (`ch03`, `349.23-355.10`, dur=`5.87s`)
- **JSON hiện tại:** `{"id": "s018_ch03", "ch": "ch03", "at": "ch03_6", "kind": "clip", "year": 2024, "src": "F01", "in": 5.0}`
- **Lời đọc (ch03_6):** In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf, jetzt sind es drei. Während der Schlafphase bleiben die Heliumventile geschlossen, damit der Druck hält.
- **Lỗi GPT:** [major] Cả ba khung là đồ họa mở của nguồn, gồm logo NASA và bảng Launch America; không minh họa việc phát hiện hai rò rỉ helium mới trong đêm đầu trên quỹ đạo.
- **Gợi ý GPT:** Bỏ đoạn mở của nguồn. Dùng tư liệu Starliner hoặc phòng điều khiển đúng đêm đầu, hoặc bản ghi NASA xác nhận số điểm rò tăng lên ba.

### s020_ch03 (`ch03`, `360.90-365.80`, dur=`4.90s`)
- **JSON hiện tại:** `{"id": "s020_ch03", "ch": "ch03", "at": "ch03_7", "kind": "clip", "year": 2024, "src": "F01", "in": 58.5, "caption": "Harmony-Modul der ISS, Luke zu Calypso"}`
- **Lời đọc (ch03_7):** Nach dem Andocken finden die Teams ein viertes Leck, eine Woche darauf ein fünftes. An der Station hängt nun ein Raumschiff, das an mehreren Stellen Druckgas verliert und dessen Triebwerke im Anflug ausgefallen sind. Calypso hat angedockt, und an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann.
- **Lỗi GPT:** [major] Hai khung đầu gắn thẻ «Harmony-Modul der ISS, Luke zu Calypso» lên góc nhìn rìa Trái Đất không thấy cửa khoang. Cả ba khung cũng không minh họa việc phát hiện rò rỉ thứ tư và thứ năm sau khi ghép nối.
- **Gợi ý GPT:** Bỏ thẻ khỏi góc nhìn này. Dùng bản ghi NASA về hai mốc phát hiện rò rỉ; nếu giữ thẻ Harmony, chỉ đặt trên cảnh thấy đúng cửa khoang.
