# Sửa nội dung Pha 2 — Batch ch06 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch06.json`.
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

### s001_ch06 (`ch06`, `584.53-592.60`, dur=`8.07s`)
- **JSON hiện tại:** `{"id": "s001_ch06", "ch": "ch06", "at": "ch06_1", "kind": "clip", "year": 2024, "src": "F14b", "in": 30.0}`
- **Lời đọc (ch06_1):** In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen. Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt. Wilmore und Williams bleiben an der ISS. NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.
- **Lỗi GPT:** [major] Cả bốn khung cho thấy buổi họp báo NASA, không phải phiên rà soát sẵn sàng bay mà lời mở chương đang kể.
- **Gợi ý GPT:** Dùng tư liệu đúng phiên rà soát ở Houston ngày 24/8/2024; nếu giữ hình họp báo, sửa lời Đức để nói NASA công bố quyết định sau phiên rà soát.

### s003_ch06 (`ch06`, `597.07-601.10`, dur=`4.03s`)
- **JSON hiện tại:** `{"id": "s003_ch06", "ch": "ch06", "at": "ch06_1:Wilmore", "kind": "clip", "year": 2024, "src": "F02", "in": 8.03}`
- **Lời đọc (ch06_1):** In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen. Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt. Wilmore und Williams bleiben an der ISS. NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.
- **Lỗi GPT:** [major] Cả ba khung cho thấy Wilmore và Williams trên mặt đất trước chuyến phóng, trong khi lời khẳng định họ tiếp tục ở lại ISS. Sai bối cảnh và trạng thái của sự kiện.
- **Gợi ý GPT:** Thay bằng tư liệu NASA quay Wilmore và Williams sinh hoạt hoặc làm việc bên trong ISS vào tháng 8/2024. Ghi thời điểm thực tế nếu khác ngày đang kể.

### s004_ch06 (`ch06`, `601.10-608.93`, dur=`7.83s`)
- **JSON hiện tại:** `{"id": "s004_ch06", "ch": "ch06", "at": "ch06_1:Bill", "kind": "clip", "year": 2024, "src": "F15", "in": 600.0}`
- **Lời đọc (ch06_1):** In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen. Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt. Wilmore und Williams bleiben an der ISS. NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.
- **Lỗi GPT:** [major] Cả bốn khung là phòng điều khiển trong sự kiện Starliner rời ISS ngày 06/09/2024, không phải cuộc họp báo ngày 24/08 khi Bill Nelson nhắc tới Challenger và Columbia. Không có nhãn thời điểm thực tế.
- **Gợi ý GPT:** Dùng đoạn Bill Nelson phát biểu tại cuộc họp báo ngày 24/08/2024, có thể xen tư liệu lịch sử đúng về Challenger và Columbia mà không phô cận cảnh thảm họa.

### s005_ch06 (`ch06`, `608.93-624.70`, dur=`15.77s`)
- **JSON hiện tại:** `{"id": "s005_ch06", "ch": "ch06", "at": "o03", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Cảnh tiếng gốc dài 15,8 giây chỉ có nền tối, logo R và thanh chương. Không thấy Bill Nelson hoặc nội dung trích dẫn.
- **Gợi ý GPT:** Chèn video Bill Nelson phát biểu đúng câu trích tại cuộc họp báo NASA ngày 24/08/2024, đồng bộ hình với tiếng gốc.

### s006_ch06 (`ch06`, `624.70-629.77`, dur=`5.07s`)
- **JSON hiện tại:** `{"id": "s006_ch06", "ch": "ch06", "at": "ch06_2", "kind": "clip", "year": 2024, "src": "F14", "in": 120.0}`
- **Lời đọc (ch06_2):** Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung. Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing. Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord. Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.
- **Lỗi GPT:** [major] Cả ba khung cho thấy một quan chức tại cuộc họp báo NASA trong khi lời trình bày lập trường của Boeing. Cách ghép dễ khiến người xem hiểu nhầm đây là đại diện Boeing, dù Boeing không có người trên bục hôm đó.
- **Gợi ý GPT:** Thay bằng thông cáo chính thức của Boeing về quyết định ngày 24/08/2024, có chuyển động camera trên tài liệu, hoặc tư liệu đúng về Starliner của Boeing.

### s007_ch06 (`ch06`, `629.77-635.17`, dur=`5.40s`)
- **JSON hiện tại:** `{"id": "s007_ch06", "ch": "ch06", "at": "ch06_2:Auf", "kind": "clip", "year": 2019, "src": "F08", "in": 122.37}`
- **Lời đọc (ch06_2):** Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung. Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing. Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord. Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.
- **Lỗi GPT:** [major] Cả ba khung là phòng điều khiển thử nghiệm động cơ Starliner năm 2019, không phải bục họp báo NASA ngày 24/08/2024. Năm sự kiện trong metadata cũng bị khai sai thành 2019.
- **Gợi ý GPT:** Đổi năm sự kiện thành 2024 và sử dụng toàn cảnh bục họp báo NASA ngày 24/08/2024, cho thấy thành phần tham dự và việc không có đại diện Boeing.

### s008_ch06 (`ch06`, `635.17-642.83`, dur=`7.67s`)
- **JSON hiện tại:** `{"id": "s008_ch06", "ch": "ch06", "at": "ch06_2:Für#2", "kind": "clip", "year": 2025, "src": "F23", "in": 30.0}`
- **Lời đọc (ch06_2):** Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung. Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing. Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord. Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Chữ đo xa góc phải dưới chồng thanh chương. Cả bốn khung là Crew-9 tái nhập tháng 3/2025, không phải Starliner trong phương án hồi hương có người mà lời đang cân nhắc.
- **Gợi ý GPT:** Đổi sang tư liệu Starliner CFT trên quỹ đạo. Chọn bản sạch chữ đo xa để vùng thanh chương và góc logo R không bị chồng chữ.

### s019 (`ch06`, `650.03-659.53`, dur=`9.50s`)
- **JSON hiện tại:** `{"id": "s019", "ch": "ch06", "at": "ch06_3", "kind": "clip", "year": 2024, "src": "F01", "in": 320.0}`
- **Lời đọc (ch06_3):** Für den Notfall hat die Station längst einen Plan. Müsste sie geräumt werden, stiegen Wilmore und Williams in die angedockte Crew Dragon Endeavour von Crew-8. Für sie gibt es dort nur provisorische Plätze am Kabinenboden, unter den regulären Sitzen. Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX, weder für Sauerstoff noch für Kühlung.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Mốc bên phải của thanh chương đè lên cụm ghép nối. Cả bốn khung lấy từ cảnh ghép nối Starliner CFT, trong khi lời chỉ đích danh Crew Dragon Endeavour của Crew-8.
- **Gợi ý GPT:** Dùng tư liệu Endeavour của Crew-8 đang ghép với ISS. Chọn góc để tàu nằm phía trên thanh chương và góc dưới phải không vướng thân tàu.

### s043 (`ch06`, `659.53-665.27`, dur=`5.73s`)
- **JSON hiện tại:** `{"id": "s043", "ch": "ch06", "at": "ch06_3:Für#2", "kind": "clip", "year": 2024, "src": "F20", "in": 26.07}`
- **Lời đọc (ch06_3):** Für den Notfall hat die Station längst einen Plan. Müsste sie geräumt werden, stiegen Wilmore und Williams in die angedockte Crew Dragon Endeavour von Crew-8. Für sie gibt es dort nur provisorische Plätze am Kabinenboden, unter den regulären Sitzen. Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX, weder für Sauerstoff noch für Kühlung.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Mốc ngày ở góc dưới trái chạm bộ đồ người tiền cảnh. Cả ba khung là Crew-9 ngoài mặt đất, không cho thấy chỗ tạm dưới ghế trong khoang Crew-8.
- **Gợi ý GPT:** Dùng hình khoang Endeavour có bố trí chỗ tạm đã được xác minh, hoặc dựng sa bàn kỹ thuật theo tài liệu NASA. Giữ toàn bộ bố trí phía trên thanh chương.

### s044 (`ch06`, `665.27-673.03`, dur=`7.77s`)
- **JSON hiện tại:** `{"id": "s044", "ch": "ch06", "at": "ch06_3:Ihre", "kind": "still", "year": 2022, "img": "I27", "motion": "in"}`
- **Lời đọc (ch06_3):** Für den Notfall hat die Station längst einen Plan. Müsste sie geräumt werden, stiegen Wilmore und Williams in die angedockte Crew Dragon Endeavour von Crew-8. Für sie gibt es dort nur provisorische Plätze am Kabinenboden, unter den regulären Sitzen. Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX, weder für Sauerstoff noch für Kühlung.
- **Lỗi GPT:** [major] Ảnh tĩnh năm 2022 có Williams trong bối cảnh huấn luyện, nhưng không cho thấy bộ đồ Boeing màu xanh hay các đầu nối mà lời đang mô tả.
- **Gợi ý GPT:** Đổi sang ảnh NASA của bộ đồ Boeing dùng cho Starliner CFT, ưu tiên góc thấy đầu nối. Nếu cần đối chiếu, cắt sang ảnh đầu nối SpaceX đã xác minh và ghi đúng thời điểm nếu khác ngày đang kể.

### s020 (`ch06`, `673.03-680.20`, dur=`7.17s`)
- **JSON hiện tại:** `{"id": "s020", "ch": "ch06", "at": "ch06_4", "kind": "clip", "year": 2024, "src": "F03", "in": 219.21, "caption": "Crew-9 vor dem Start, September 2024"}`
- **Lời đọc (ch06_4):** Eine leere Dragon als Rettungsboot hinaufzuschicken, hält die NASA nicht für nötig, weil an Bord kein Notfall herrscht. Stattdessen werden Wilmore und Williams Teil der Stammbesatzung und fliegen mit der nächsten regulären Mission heim, Crew-9.
- **Lỗi GPT:** [major] Cả bốn khung lấy từ cảnh phóng Starliner CFT nhưng thẻ lại ghi Crew-9 trước giờ phóng tháng 9/2024. Hình và thẻ cùng làm người xem hiểu sai đoạn nói NASA không cần phóng một Dragon rỗng.
- **Gợi ý GPT:** Bỏ thẻ Crew-9 và thay bằng tư liệu Endeavour đang đậu tại ISS hoặc cảnh NASA công bố quyết định ngày 24/8/2024.

### s015_ch06 (`ch06`, `688.23-695.30`, dur=`7.07s`)
- **JSON hiện tại:** `{"id": "s015_ch06", "ch": "ch06", "at": "ch06_5", "kind": "clip", "year": 2022, "src": "F13", "in": 60.0}`
- **Lời đọc (ch06_5):** Steve Stich, der das Commercial-Crew-Programm der NASA leitet, fasst die Abwägung in einem Satz zusammen.
- **Lỗi GPT:** [major] Cả 4 khung không có Steve Stich dù lời đang giới thiệu tên và chức vụ của ông. Tư liệu OFT-2 năm 2022 không khớp bối cảnh quyết định năm 2024. Bảng chữ tiếng Anh của phim nguồn cũng chiếm khoảng 40% khung hình.
- **Gợi ý GPT:** Thay bằng tư liệu Steve Stich (P04) tại cuộc họp báo NASA ngày 24.08.2024 về quyết định đưa Starliner trở về không người lái.

### s021 (`ch06`, `695.30-709.70`, dur=`14.40s`)
- **JSON hiện tại:** `{"id": "s021", "ch": "ch06", "at": "o04", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Khối tiếng gốc dài 14,4 giây chỉ có nền tối, logo R và thanh chương; không thấy Steve Stich hoặc nội dung hình ảnh của phát biểu.
- **Gợi ý GPT:** Chèn video gốc Steve Stich phát biểu tại họp báo NASA năm 2024, đồng bộ với tiếng gốc.
