# Sửa nội dung Pha 2 — Batch ch07 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch07.json`.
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

### s018_ch07 (`ch07`, `719.77-732.63`, dur=`12.87s`)
- **JSON hiện tại:** `{"id": "s018_ch07", "ch": "ch07", "at": "o05", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Khối tiếng gốc CAPCOM dài 12,8 giây chỉ có nền tối, logo R và thanh chương, không có hình ảnh minh họa cho cuộc liên lạc ngày 31.08.2024.
- **Gợi ý GPT:** Dùng tư liệu gốc cuộc liên lạc Houston–Starliner, ảnh thật khoang Starliner hoặc phòng điều khiển đúng thời điểm, kết hợp tiếng gốc CAPCOM.

### s046 (`ch07`, `732.63-736.83`, dur=`4.20s`)
- **JSON hiện tại:** `{"id": "s046", "ch": "ch07", "at": "ch07_2", "kind": "clip", "year": 2024, "src": "F01", "in": 650.0}`
- **Lời đọc (ch07_2):** Die Aufnahme geht um die Welt, und im Netz blühen die Spekulationen. Die NASA gibt zwei Tage später Entwarnung: Es war nur eine harmlose Rückkopplung in der Sprechverbindung zwischen Station und Starliner. Für Wilmore und Williams ändert die Aufregung nichts, ihr Heimweg steht längst fest.
- **Lỗi GPT:** [major] Cả 3 khung là cảnh phi hành đoàn chào đón nhau khi Starliner cập ISS tháng 6.2024, không phải sự kiện bản ghi âm thanh lạ lan truyền trên mạng cuối tháng 8.2024. Khác sự kiện, không khai stand_in.
- **Gợi ý GPT:** Thay bằng bài đăng hoặc bản tin thật đương thời về âm thanh lạ trên Starliner, ưu tiên tư liệu có ngày đăng xác thực và chuyển động camera nhẹ trên tài liệu.

### s022_ch07 (`ch07`, `756.70-764.03`, dur=`7.33s`)
- **JSON hiện tại:** `{"id": "s022_ch07", "ch": "ch07", "at": "ch07_3:Eine", "kind": "clip", "year": 2024, "src": "F15", "in": 1218.0}`
- **Lời đọc (ch07_3):**  Calypso legt wenige Tage danach ohne Besatzung von der Station ab. Eine Folge kurzer Zündstöße bringt sie rasch auf Abstand, damit sich die Steuertriebwerke nicht wieder aufheizen. Suni Williams sieht ihr von der Station aus nach.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Ở các khung cuối, chữ «Sept. 2024» chồng lên phần vỏ sáng quanh cụm cổng ghép nối Starliner.
- **Gợi ý GPT:** Chọn đoạn hoặc góc rộng hơn trong F15 để vùng dưới trái là khoảng không tối phía sau chữ «Sept. 2024»; giữ nguyên độ cao thanh chương.

### s023_ch07 (`ch07`, `764.03-767.60`, dur=`3.57s`)
- **JSON hiện tại:** `{"id": "s023_ch07", "ch": "ch07", "at": "ch07_3:Suni", "kind": "still", "year": 2024, "img": "I16"}`
- **Lời đọc (ch07_3):**  Calypso legt wenige Tage danach ohne Besatzung von der Station ab. Eine Folge kurzer Zündstöße bringt sie rasch auf Abstand, damit sich die Steuertriebwerke nicht wieder aufheizen. Suni Williams sieht ihr von der Station aus nach.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Chữ «Sept. 2024» đè lên kết cấu ISS ở góc dưới trái. Ảnh đúng tàu, đúng lúc rời trạm và đúng sắc thái, nhưng không cho thấy Williams nhìn theo.
- **Gợi ý GPT:** Ưu tiên tư liệu đúng thời điểm cho thấy Williams nhìn theo. Nếu giữ I16, chọn bố cục có khoảng không tối dưới hai đầu thanh chương và đổi lời cho khớp góc nhìn từ ISS.

### s022 (`ch07`, `767.60-772.47`, dur=`4.87s`)
- **JSON hiện tại:** `{"id": "s022", "ch": "ch07", "at": "o06", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Đoạn tiếng gốc 767,6–772,5 giây để nền gần đen suốt 4,9 giây, chỉ có logo và thanh chương, không có hình Starliner.
- **Gợi ý GPT:** Giữ tiếng gốc, lót một góc quay khác của NASA ngày 6/9/2024 cho thấy Starliner đang rời xa ISS, và xác minh bản ghi âm gốc.

### s025_ch07 (`ch07`, `772.47-777.03`, dur=`4.57s`)
- **JSON hiện tại:** `{"id": "s025_ch07", "ch": "ch07", "at": "ch07_4", "kind": "clip", "year": 2019, "src": "F08", "in": 139.87}`
- **Lời đọc (ch07_4):** Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwartet. Dann zündet eines der zwölf Steuertriebwerke der Kapsel gar nicht, ein Fehler, den bis dahin niemand kannte. Für kurze Zeit verliert die Navigation auch das GPS-Signal. Es ist ein neuer, dritter Fehler, diesmal an der Kapsel selbst. Mit genau diesen Düsen hätte Calypso beim Wiedereintritt auch eine Crew stabil halten müssen.
- **Lỗi GPT:** [major] Cả ba khung là tư liệu thử động cơ năm 2019, không phải chuyến trở về năm 2024 mà lời đang kể. Mục năm sự kiện cũng ghi sai là 2019.
- **Gợi ý GPT:** Sửa năm sự kiện thành 2024. Thay F08 bằng tư liệu NASA đúng chuyến trở về, ưu tiên hình mô-đun dịch vụ hoặc dữ liệu chuyến bay liên quan đến động cơ nóng hơn dự kiến.

### s027_ch07 (`ch07`, `784.20-788.30`, dur=`4.10s`)
- **JSON hiện tại:** `{"id": "s027_ch07", "ch": "ch07", "at": "ch07_4:Für", "kind": "clip", "year": 2024, "src": "F21", "in": 118.0}`
- **Lời đọc (ch07_4):** Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwartet. Dann zündet eines der zwölf Steuertriebwerke der Kapsel gar nicht, ein Fehler, den bis dahin niemand kannte. Für kurze Zeit verliert die Navigation auch das GPS-Signal. Es ist ein neuer, dritter Fehler, diesmal an der Kapsel selbst. Mit genau diesen Düsen hätte Calypso beim Wiedereintritt auch eine Crew stabil halten müssen.
- **Lỗi GPT:** [major] Cả ba khung là cảnh phóng tên lửa SpaceX Crew-9, trong khi lời kể sự cố mất tín hiệu GPS của Starliner. Sai tàu, sai sự kiện và không khai stand_in.
- **Gợi ý GPT:** Thay bằng tư liệu Starliner trong chuyến trở về tháng 9/2024 hoặc phòng điều khiển NASA theo dõi chính chuyến bay đó.

### s030_ch07 (`ch07`, `798.53-803.57`, dur=`5.03s`)
- **JSON hiện tại:** `{"id": "s030_ch07", "ch": "ch07", "at": "ch07_5", "kind": "clip", "year": 2024, "src": "F16", "in": 330.0}`
- **Lời đọc (ch07_5):** Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme. Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands. Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.
- **Lỗi GPT:** [major] Cả ba khung cho thấy hai dù hãm nhỏ, trong khi lời khẳng định ba chiếc dù mở trên bầu trời New Mexico. Đây chưa phải giai đoạn triển khai ba dù chính.
- **Gợi ý GPT:** Dời điểm lấy tư liệu F16 đến đoạn ba dù chính bung ra, ưu tiên góc nhìn phân biệt rõ từng dù.

### s031_ch07 (`ch07`, `803.57-808.57`, dur=`5.00s`)
- **JSON hiện tại:** `{"id": "s031_ch07", "ch": "ch07", "at": "ch07_5:Airbags", "kind": "clip", "year": 2024, "src": "F16", "in": 355.8}`
- **Lời đọc (ch07_5):** Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme. Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands. Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.
- **Lỗi GPT:** [major] Cả ba khung vẫn cho thấy khoang tàu đang giảm độ cao bằng dù, chưa thể hiện thời điểm túi khí giảm chấn hoặc Calypso tiếp đất an toàn tại White Sands như lời kể.
- **Gợi ý GPT:** Lấy đoạn tiếp đất thực tế từ F16, ưu tiên cảnh túi khí đã triển khai, khoang tàu chạm đất và nằm ổn định sau hạ cánh.

### s032_ch07 (`ch07`, `808.57-814.43`, dur=`5.87s`)
- **JSON hiện tại:** `{"id": "s032_ch07", "ch": "ch07", "at": "ch07_5:Die", "kind": "still", "year": 2024, "img": "I05"}`
- **Lời đọc (ch07_5):** Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme. Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands. Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Ảnh đúng khoang Starliner sau khi hạ cánh ban đêm ở White Sands, sắc thái phù hợp, nhưng chữ “Sept. 2024” đè lên mép dưới vỏ khoang.
- **Gợi ý GPT:** Giữ ảnh thu hồi, thu nhỏ và nâng ảnh để hai mốc của thanh chương nằm trên dải nền trống bên dưới.

### s025 (`ch07`, `820.60-825.27`, dur=`4.67s`)
- **JSON hiện tại:** `{"id": "s025", "ch": "ch07", "at": "o07", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Khối tiếng gốc 4,7 giây chỉ có nền tối, logo R và thanh chương; không có hình cho lời trích tại buổi họp báo ngày 13/09/2024.
- **Gợi ý GPT:** Dùng đúng đoạn Williams nói câu trích trong video họp báo NASA ngày 13/09/2024, đồng bộ hình với tiếng gốc và khai nguồn cho cảnh.

### s037_ch07 (`ch07`, `831.20-837.43`, dur=`6.23s`)
- **JSON hiện tại:** `{"id": "s037_ch07", "ch": "ch07", "at": "ch07_7:Zena", "kind": "clip", "year": 2024, "src": "F21", "in": 180.0}`
- **Lời đọc (ch07_7):** Für den Rückflug muss die NASA nun zwei Plätze auf der nächsten regulären Mission freimachen. Zena Cardman und Stephanie Wilson, beide bereits für Crew-9 eingeteilt, bleiben am Boden. Die Dragon Freedom startet Ende September mit nur zwei Astronauten, Nick Hague und dem Kosmonauten Alexander Gorbunow.
- **Lỗi GPT:** [major] Lời gọi tên Zena Cardman và Stephanie Wilson và nói họ ở lại mặt đất, nhưng cả hàng chỉ cho thấy tên lửa Crew-9 đang bay, gần như lặp lại cú máy cảnh trước.
- **Gợi ý GPT:** Giữ cảnh phóng ở s036_ch07; tại đây, cắt sang ảnh NASA của Cardman rồi Wilson theo thứ tự lời đọc, ưu tiên tư liệu hai người trong giai đoạn chuẩn bị Crew-9.

### s047 (`ch07`, `845.80-858.23`, dur=`12.43s`)
- **JSON hiện tại:** `{"id": "s047", "ch": "ch07", "at": "ch07_8", "kind": "still", "year": 2024, "img": "I23", "motion": "out"}`
- **Lời đọc (ch07_8):** Freedom dockt am Tag danach an der Station an. In der Kabine warten zwei leere Sitze und zwei SpaceX-Anzüge, maßgeschneidert für Wilmore und Williams.
- **Lỗi GPT:** [major] Hình Dragon Freedom còn trên bệ phóng tại Kennedy Space Center, trong khi lời kể tàu ghép nối ISS và bên trong khoang có hai ghế trống cùng hai bộ đồ vũ trụ. Sai trạng thái và sự kiện.
- **Gợi ý GPT:** Thay bằng tư liệu Crew-9 ghép nối ISS ngày 29/9/2024, sau đó chuyển sang hình bên trong khoang Dragon Freedom thể hiện hai ghế dành cho Wilmore và Williams.
