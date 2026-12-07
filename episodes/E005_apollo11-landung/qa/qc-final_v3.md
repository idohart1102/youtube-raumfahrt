### Báo cáo duyệt bản cuối (qc-final) — Tập E005, đoạn 1/3 (00:00 – 07:14)

**Tóm tắt phạm vi kiểm tra:** Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_1/video.mp4) (854×480, 30 fps, dài 07:14.39 — từ mở đầu đến giữa chương 3 *Die falsche Entscheidung*) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_1/audio.mp3).

- **Nhịp mở & luật khung hình:** Cảnh mở 16mm qua cửa sổ Eagle ấn tượng, câu mở đặt thẳng người xem vào bối cảnh tối 20/07/1969 (có móc Tây Đức); lần chuyển cảnh đầu ở **00:07** (đúng khung 5–8 giây); không cảnh nào dưới 1 giây, không quá 3 cảnh dưới 2 giây liền nhau; có sa bàn quỹ đạo hạ cánh có chiều sâu trước 2:00 (**01:11–01:22**, 12 giây).
- **Tỉ lệ tư liệu thật (áp sàn riêng E005: 6 phút đầu ≥ ~55%, cả tập ≥ ~55%):** Ước tính đạt **~60%** trong 6 phút đầu (~216/360 s) và **~59%** trên toàn đoạn 1/3 (~255/434 s), các khối đồ họa/minh họa liền mạch đều ≤ 23 giây (dưới trần 30 giây). **Đạt sàn.**
- **Chú thích trên hình & nhãn:** Chú thích duy nhất trong đoạn 1/3 (`05:32–05:35`: `Armstrong im LM-Simulator · Juni 1969`) đúng sự thật, cần thiết để tránh nhầm với cảnh bay thật, kiểu phim tài liệu một dòng nhỏ góc dưới trái, mờ vào/ra gọn, đọc rõ ở 480p. Tên chương (`Der Graben` 01:28, `Abstieg` 03:11, `Die falsche Entscheidung` 05:23) khớp metadata, không có chữ "KAPITEL" hay số chương. Logo R góc phải trên hiện liên tục từ 00:00 tới 07:14. Không có chữ nguồn/credit/giấy phép hay nhãn/câu báo AI.
- **Giọng đọc & tiếng gốc:** Giọng Konrad khớp hoàn toàn kịch bản, toàn bộ tên riêng khớp `qa/lexicon_ok.md`, ngữ điệu câu hỏi và số/ngày tiếng Đức tự nhiên, không nuốt chữ hay vỡ tiếng. Nhạc nền nén dưới giọng tốt, tắt sạch ở cả hai đoạn O-Ton (`00:36–00:40` và `04:06–04:08`).

---

### Bảng lỗi chi tiết

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 00:57–01:04 (và lặp ở 01:57, 06:15, 06:23) | Nhẹ | Ảnh cắt nền Steve Bales còn dính mảng trắng bệt trước ngực (phần tấm bảng/bằng khen ở ảnh gốc) khiến chủ thể bị khuyết mảng sáng thiếu gọn trên nền lưới tối. | Chỉnh lại lớp cắt nền PNG của Steve Bales (tô đồng màu vest tối hoặc cắt ngang vai/ngực trên mảng trắng) rồi render lại các cảnh dùng asset này. |
| 01:47–01:56, 02:19–02:28, 05:47–06:04 | Nhẹ | Lặp cùng một đoạn clip bàn điều khiển Houston (2 màn hình xanh, bìa cam, cờ Mỹ góc phải trên) tới **3 lần** trong 6 phút đầu (toàn màn hình ở 01:47, lồng ô `KONTROLLRAUM` ở 02:19 và lặp lại 18 giây ở 05:47). Ngoài ra cảnh Trái Đất mọc ở 03:53–03:57 bị dùng lại tương tự ở 04:52–04:55. | Thay clip trong khung `KONTROLLRAUM` tại 02:19–02:28 và 05:47–06:04 bằng 2 góc máy phòng điều khiển khác trong kho tư liệu của tập; đổi một trong hai cảnh Trái Đất (03:53 hoặc 04:52) sang lát cắt/góc khác. |
| 04:06–04:08 | Nhẹ | Đoạn tiếng gốc `o10` của Charlie Duke ("Eagle, Houston, we read you now...") chỉ giữ hình cửa sổ tàu Eagle nhìn xuống Mặt Trăng, không hiện hình người nói hay phòng điều khiển Houston (luật `visual-policy.md`: tiếng gốc người có tên nên thấy người đó trong 3 giây đầu, trừ khi khai lý do). | Cắt sang ảnh/clip Charlie Duke hoặc bàn Capcom Houston ở 04:06–04:08 (hoặc ghi rõ lý do giữ góc nhìn tàu trong nhật ký nếu giữ nguyên). |
| 04:14–04:35 | Nhẹ | 4 lát cắt liên tiếp (04:14, 04:19, 04:24, 04:31 — tổng 22 giây) cùng góc máy cố định cửa sổ 16mm tạo cảm giác nhảy hình (jump cut) rõ do độ sáng bề mặt Mặt Trăng thay đổi đột ngột giữa các lát cắt. | Chèn một cảnh cắt ngang phòng điều khiển hoặc đồ họa ngắn minh họa độ lệch đường bay (`+6,5 km`) vào khoảng 04:20–04:30 để ngắt chuỗi nhảy hình và tăng trực quan cho chi tiết bay vượt vùng đích. |
| 04:56–05:08 | Nhẹ | Lỗi hiển thị đồ họa DSKY: ở 04:56 bảng hiển thị bên phải còn nguyên nhãn `CMPTR ACTY`, `PROG`, `VERB`, `NOUN`, nhưng từ 04:57 một khối chữ nhật xám phẳng đột ngột đè che toàn bộ cột phải (đến 05:06 hơi mờ trong suốt lộ chữ phía sau), khiến `05 09` và `01202` nổi trơ trên nền xám, kém đồng bộ so với cảnh DSKY rất sạch ở 00:17–00:31. | Sửa lớp overlay của cảnh DSKY tại 04:56–05:08 để giữ nguyên khung nhãn `VERB`/`NOUN`/`PROG` như bản ở 00:27 và chỉ bật số trong đúng ô hiển thị. |
| 06:23–06:37 | Nhẹ | Nhịp chùng 15 giây liền chỉ để nguyên ảnh cắt nền Steve Bales đang cười tươi trên nền lưới tối, gần như đứng yên và không có chữ/đồ họa bổ trợ trong lúc lời kể đoạn kiểm điểm căng thẳng của Richard Koos (*"Du hattest zwei Hinweise... Beide Computer an Bord zeigten normale Werte"*). | Chia nhỏ đoạn 06:23–06:37 thành 2–3 cảnh: giữ Bales 4–5 giây ở câu đầu, sau đó cắt sang tư liệu phòng điều khiển hoặc đồ họa 2 chỉ số máy tính bình thường (*"2 Hinweise"*) đúng câu dẫn của Koos. |
| 06:48–06:51 | Nhẹ | Cảnh cận một chi tiết cơ khí/vòng kim loại dịch chuyển trong khe tối rất khó hiểu đặt ngay trên câu *"Vor allem den Flugdirektor"*, không ăn nhập với ngữ cảnh trước khi cắt sang Gene Kranz (06:52). | Thay 06:48–06:51 bằng một cú máy toàn cảnh phòng điều khiển hoặc cảnh bàn điều hành của Giám đốc bay trước khi vào cận mặt Gene Kranz ở 06:52. |

*(Lưu ý nhỏ thêm: định dạng ngày ở đồ họa lệch nhẹ giữa `ÜBUNG · 5. JULI 1969` tại 01:02 và `ÜBUNG · 5.7.1969` tại 06:19; nên đồng nhất nếu có vòng sửa).*

---

### 3 điểm mạnh & 3 điểm yếu

**3 điểm mạnh:**
1. **Mở đầu cuốn hút và trả lời hứa gọn trong 60 giây đầu:** Vào thẳng cảnh hạ cánh 16mm, có móc giờ Tây Đức, đẩy lên báo động `1202` + tiếng gốc Armstrong ở 00:36, giới thiệu chàng trai 26 tuổi Steve Bales ở 00:49 và chốt bằng sa bàn quỹ đạo hạ cánh cực rõ ở 01:11–01:22.
2. **Chất lượng giọng đọc và trộn âm xuất sắc:** Konrad đọc tự nhiên, tròn trịa mọi tên riêng/số liệu tiếng Đức và tiếng Anh theo đúng từ điển đã duyệt; nhạc nền giữ không khí căng thẳng vừa đủ, cắt sạch cho O-Ton, hiệu ứng âm thanh tiết chế.
3. **Đồ họa giải thích trực quan, tuân thủ tốt luật kênh:** Chuỗi ra quyết định 4 người (`GARMAN — BALES — KRANZ — DUKE` ở 03:00 và luồng hỏi ngược về sau ở 05:15), sa bàn `LANDERADAR ≈ 900 M` (04:41) và chú thích `Armstrong im LM-Simulator · Juni 1969` (05:32) đều dễ hiểu trên cỡ 480p, không lộ chữ nguồn hay nhãn AI.

**3 điểm yếu:**
1. **Lặp tư liệu và nhảy hình cục bộ:** Clip bàn điều khiển Houston lặp 3 lần trong 6 phút đầu; 4 lát cắt liên tiếp cùng góc cửa sổ 16mm ở 04:14–04:35 gây nhảy sáng.
2. **Đoạn chùng nhịp ở cuối chương 3:** 15 giây tĩnh trên ảnh cắt nền Steve Bales cười (06:23–06:37) cộng với đoạn tách đôi `SIMULATOR / KONTROLLRAUM` dài 18 giây (05:47–06:04) làm nhịp kể hơi chậm lại so với đầu tập.
3. **Vài lỗi hoàn thiện đồ họa/cắt dựng nhỏ:** Khối xám đè mất nhãn cột phải DSKY ở 04:57–05:08, mảng trắng dư trên ngực ảnh cắt nền Bales, và 4 giây cận cảnh cơ khí khó hiểu ở 06:48–06:51.

---

### Bảng điểm bản cuối (đoạn 1/3)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16/20 | Mở đầu và 3 phút đầu rất tốt; trừ nhịp chùng ở 06:23–06:37 và đoạn kéo dài 05:47–06:04 |
| Hình khớp lời, không lặp cảnh | 13/20 | Trừ lặp clip bàn điều khiển 3 lần, nhảy hình 04:14–04:35, lỗi overlay DSKY 04:57, cảnh khó hiểu 06:48, ảnh cắt nền Bales và hình ở O-Ton Duke |
| Âm thanh tổng thể | 15/15 | Mix sạch, nhạc/SFX/O-Ton cân bằng tốt |
| Đúng thời đại, nhãn và chú thích đúng | 14/15 | Đúng thời đại, chú thích simulator chuẩn, phụ đề O-Ton và logo R đạt; trừ rất nhẹ lỗi không đồng nhất định dạng ngày `5. JULI 1969` / `5.7.1969` |
| Lời hứa của tiêu đề và thumbnail được trả | 14/15 | Thiết lập và giữ lời hứa rất chặt trong phạm vi đoạn 1/3 (phần giải quyết "Go" tiếp ở đoạn 2/3) |
| Giọng đọc đúng | 10/10 | Đọc chuẩn, tự nhiên, khớp `lexicon_ok.md` |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5/5 | Không có chữ nguồn/credit/giấy phép (vùng 15–20 s cuối kiểm ở đoạn 3/3) |
| **Tổng** | **87/100** | **0 lỗi nặng, 7 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0

---

Đã xem và nghe trọn vẹn [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_2/video.mp4) (480p, 07:14,3) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_2/audio.mp3) của đoạn 2/3 tập E005 (tương ứng khoảng 07:14–14:28 cả tập: cuối chương 3 *Die falsche Entscheidung*, chương 4 *Zwölfhundertzwei* tại 00:21, chương 5 *Same Type* tại 02:29, chương 6 *Das Geröllfeld* tại 04:25 và đầu chương 7 *Sechzig Sekunden* tại 06:20; các mốc chương khớp `goi-dang/metadata.md`).

### Kiểm tra nhanh các hạng mục bắt buộc (đoạn 2/3)
- **Tỉ lệ tư liệu thật**: ước ~67–70% thời lượng đoạn (~305/434 s là phim 16mm NASA, phim phòng điều khiển, ảnh tư liệu/ảnh LRO có chuyển động), vượt sàn riêng của tập E005 (≥ 50% cho mỗi đoạn 6 phút sau / ≥ 55% cả tập). Khối minh họa liền dài nhất 27 s (00:57–01:23, đạt mức ≤ 30 s).
- **Chú thích hình khó hiểu**: xuất hiện `West Crater von oben · 2009` tại 04:34–04:38 (mốc tập 11:48,6 s273) — đúng sự thật, cần thiết vì là ảnh chụp năm 2009 cho sự kiện 1969, kiểu phim tài liệu một dòng Mono góc dưới trái mờ vào/ra, không giống slide.
- **Logo R, nhãn cấm, chữ nguồn**: Logo R góc phải trên hiện liên tục toàn bộ đoạn; không có nhãn báo AI, không nhãn `Symbolbild`, không chữ `KAPITEL`/số chương, không chữ nguồn/credit/giấy phép trên hình.
- **Giọng đọc & O-Ton**: Konrad đọc rõ, đúng số/năm/tên theo `qa/lexicon_ok.md` (câu *"Nun hat Armstrong einen Platz gefunden"* tại 06:49 nằm trong danh sách đã duyệt). Cả 5 đoạn tiếng gốc (o02–o06) tắt nhạc sạch, phụ đề ≤ 2 dòng, không ngoặc kép, tên người nói + năm dễ đọc ở 480p.

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 01:46–01:50 | Nhẹ | Ảnh tư liệu đen trắng 5 nhân sự NASA tạo dáng cười tươi nhìn thẳng ống kính không khớp không khí căng thẳng lúc kiểm tra thông số ngay trước lệnh "Go". | Chương *Zwölfhundertzwei* (câu *"Die übrigen Daten sehen gut aus. Die Fähre fliegt stabil."*): thay bằng ảnh/clip nhân sự phòng điều khiển Houston năm 1969 đang tập trung nhìn màn hình thông số. |
| 02:58–03:02 & 03:34–03:46 | Nhẹ | Lặp lại đoạn phim 16mm góc nghiêng chân trời Mặt Trăng tối đen (02:58–03:02 lặp lại ở 03:34–03:38); đồng thời cú máy 03:34–03:46 kéo dài ~13 giây (>12 s) với ~70% khung hình đen đặc, gây chùng nhịp đúng lúc Garman hô *"Same type!"*. | Chương *Same Type* (đoạn *"Zwölfhunderteins bedeutet fast dasselbe… Garman ruft über die Sprechleitung: Same type!"*): cắt ngắn cú 16mm tối đen xuống ≤ 6–8 s, tách phần còn lại sang cận Garman/phòng sau hoặc sơ đồ bộ nhớ để tránh lặp cảnh 02:58 và không vượt 12 s. |
| 02:10–02:14 & 05:26–05:33 | Nhẹ | Lặp cùng một đoạn phim 16mm bay qua hố thiên thạch bầu dục tối đặc trưng ở giữa-trái kèm gờ sáng cong bên phải (đã dùng ở 02:10–02:14, lặp lại ở 05:30–05:33). | Đổi đoạn cắt 16mm ở cuối chương *Zwölfhundertzwei* (02:10–02:14, câu *"Doch nur Sekunden später meldet Aldrin..."*) hoặc ở chương *Das Geröllfeld* (05:26–05:33, câu *"lässt sie über den Krater hinwegfliegen"*) sang phân đoạn 16mm khác chưa dùng / sa bàn bay vượt miệng hố. |
| 04:34–04:42 & 05:44–05:47 | Nhẹ | Ảnh vệ tinh LRO 2009 để lộ vết bôi/làm mờ mảng chữ nhật nơi xóa chú thích gốc (rõ nhất là dải nhòe ngang ở góc trên-trái phía trên nhãn `EAGLE` tại 05:44–05:47 và hai ô mờ góc dưới-phải tại 04:34–04:42). | Chương *Das Geröllfeld* (cảnh s273 và cảnh sơ đồ 60 m): xử lý lại nền ảnh LRO bằng clone/inpaint mịn theo vân bề mặt Mặt Trăng hoặc cắt khung tránh vùng bị tẩy chữ. |
| 04:58–05:15 | Nhẹ | Một cảnh phim 16mm bị chói trắng, mất chi tiết bề mặt Mặt Trăng kéo dài liên tục 18 giây (vượt ngưỡng 12 s), gây chùng nhịp đúng đoạn kể máy tính lao tàu vào bãi đá West Crater. | Chương *Das Geröllfeld* (từ *"Später schätzt er..."* đến *"Augen hat er keine."*): tách thành 2–3 cảnh (≤ 8 s/cảnh), chèn thêm 1 cảnh sa bàn đường bay tự động hướng vào rìa đá West Crater hoặc cảnh 16mm sắc nét hơn. |
| 05:48–06:04 | Nhẹ | Đồ họa DSKY kéo dài 17 giây nhưng sau khi hiện 3 nhãn `HÖHE`, `SINKRATE`, `VORWÄRTS` (05:54–05:56), khung hình đứng yên gần như tĩnh suốt 8 giây cuối (05:57–06:04), ô số trên DSKY trống. | Chương *Das Geröllfeld* (đoạn *"Aldrin schaut kaum nach draußen… Lass sie sanft runter."*): thêm số liệu độ cao/tốc độ hạ cánh chạy nhịp nhàng trên 3 ô hiển thị DSKY, hoặc cắt sớm sang cảnh cửa sổ/phòng điều khiển từ 05:59. |
| 06:05–06:09 | Nhẹ | Cảnh phim màu phòng điều khiển Houston (màn hình CRT) giữ khung 4:3 đặt trên nền lưới tối, còn 2 dải tối dọc khá rộng hai bên mép trái/phải (~12–14% mỗi bên). | Chương *Das Geröllfeld* (câu *"Auf den Bildschirmen am Boden sieht man nur Zahlen..."*): phóng/cắt khung (scale/crop to fill) để phủ kín tỉ lệ 16:9, loại bỏ 2 dải viền dọc hai bên. |
| 06:42–06:45 | Nhẹ | Nhảy ngược độ cao đột ngột: sau 20 s phim 16mm bay rất sát bề mặt (06:20–06:41), cảnh 06:42–06:45 lại cắt về một cú 16mm ở độ cao lớn hơn nhiều trong khi lời đang nói về phòng điều khiển Houston. | Chương *Sechzig Sekunden* (câu *"In Houston wird es still. Duke zählt mit."*): thay bằng 1 cảnh tư liệu phòng điều khiển Houston yên lặng theo dõi, nối mượt vào O-Ton Charlie Duke ở 06:46. |

### 3 điểm mạnh
1. **Đồ họa giải thích kỹ thuật xuất sắc, mạch lạc**: chuỗi minh họa ô nhớ AGC + `NEUSTART` (00:57–01:23), sơ đồ chuỗi quyết định `GARMAN–BALES–KRANZ–DUKE`, màn hình DSKY hiện mã `16/68` và `01201`, nhịp xung `1,0 s / 1,5 s`, và tín hiệu `HOUSTON -> EAGLE` giúp người xem phổ thông hiểu ngay cơ chế báo động 1202/1201 mà không bị rối chữ.
2. **Âm thanh, giọng đọc và tiếng gốc xử lý rất sạch**: Konrad giữ nhịp kể và ngữ điệu tự nhiên suốt 7 phút; nhạc nền đẩy kịch tính đúng chỗ, không lấn giọng và ngắt gọn trước toàn bộ 5 đoạn O-Ton (`o02`–`o06`), phụ đề gọn 1–2 dòng rất dễ đọc trên màn hình nhỏ.
3. **Bám sát lời hứa nội dung và giữ cao trào hạ cánh tốt**: chuyển mạch từ sự cố phần mềm sang bãi đá West Crater, nhiên liệu 60 giây và khoảnh khắc bụi Mặt Trăng bốc lên cùng tiếng gốc Aldrin (07:03–07:14) rất giàu cảm xúc, trả trọn lời hứa của tiêu đề và cả 2 phương án thumbnail.

### 3 điểm yếu
1. **Vài cảnh kéo quá dài gây chùng nhịp cục bộ**: cú 16mm chói trắng 18 s (04:58–05:15), cú 16mm tối đen 13 s (03:34–03:46) và sơ đồ DSKY tĩnh 17 s (05:48–06:04) làm giảm độ căng ở giữa cao trào.
2. **Tái sử dụng 2 phân đoạn 16mm và chưa đồng nhất cắt khung**: lặp góc chân trời 02:58/03:34, lặp hố thiên thạch 02:10/05:30, cùng cảnh phòng điều khiển 06:05–06:09 còn sót viền 4:3 hai bên.
3. **Một vài chi tiết xử lý hình chưa tinh**: vết làm mờ xóa chữ gốc lộ rõ trên ảnh LRO (đặc biệt ở 05:44), ảnh nhóm cười tạo dáng ở 01:46 lệch tông căng thẳng, và cảnh 06:42 nhảy ngược độ cao trước O-Ton "60 Sekunden".

### Bảng điểm (thang 100, `docs/qc-checklist.md` mục Bản cuối)

| Mục | Tối đa | Điểm |
|---|---:|---:|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 15 |
| Hình khớp lời, không lặp cảnh | 20 | 14 |
| Âm thanh tổng thể | 15 | 15 |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 14 |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 |
| Giọng đọc đúng | 10 | 10 |
| 15-20 giây cuối trống (thuộc đoạn 3/3); không chữ nguồn, credit, giấy phép trên hình | 5 | 5 |
| **Tổng** | **100** | **88** |

KẾT LUẬN: ĐẠT; ĐIỂM: 88; LỖI NẶNG: 0

---

Báo cáo duyệt bản cuối (lớp chặn 4, vai `qc-final`) cho tập **E005**, **đoạn 3/3** ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_3/video.mp4), thời lượng `07:14.39`; [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-215310/part_3/audio.mp3)).

### Kiểm nhanh các hạng mục bắt buộc đoạn 3/3
- **Tư liệu thật**: Ước tính ~60,6% toàn đoạn 3/3 (~56% trong khung 6 phút đầu của đoạn), đạt sàn riêng của tập E005 (≥ 55% cả tập / ≥ 50% mỗi đoạn 6 phút); khối đồ họa/minh họa liền dài nhất ~24 giây (`01:14–01:37`, trong mức ≤ 30 giây).
- **15–20 giây cuối & chữ nguồn/AI/logo R**: ~20 giây cuối (`06:54–07:14`) không lời, không chữ/nhãn, không màn hình nguồn, không chữ credit/giấy phép/báo AI ở bất kỳ khung nào. Logo R góc phải trên hiện liên tục suốt đoạn.
- **Mốc chương & tiếng gốc**: 3 tên chương (`Der Schalter` ở `01:38`, `Der Nebenraum` ở `04:04`, `Stop, Wait, Go` ở `05:23`) không có chữ "KAPITEL"/số chương và khớp khoảng cách mốc trong `metadata.md`. Cả 3 đoạn tiếng gốc (`o07` `00:11`, `o08` `00:30`, `o09` `00:42`) đều tắt nhạc gọn, phụ đề tối đa 2 dòng, tên người nói + năm đúng luật (không lặp ở khối 2 của `o09`).
- **3 chú thích trên hình trong đoạn**: đều đúng sự thật, kiểu phim tài liệu; tuy nhiên `s069` (`03:17`) có lỗi tương phản chữ và `s239` (`05:46`) đặt ở lần lặp ảnh (chi tiết trong bảng).

---

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `00:16–00:24` | Nhẹ | Thẻ chữ `20:17 UTC · 21:17 MEZ` đứng tĩnh 9 giây chỉ với 1 dòng chữ nhỏ trên lưới tối, nhịp hình hơi chùng ngay sau khoảnh khắc hạ cánh. | Rút thẻ giờ xuống ~4–5 giây rồi cắt sớm sang ảnh bề mặt Mặt Trăng hoặc cảnh phòng điều khiển ở câu `"In Deutschland ist es 21:17..."`. |
| `01:09–01:13` và `03:38–03:41` | Nhẹ | Lặp ảnh đen trắng Charlie Duke tại bàn CAPCOM: đã dùng toàn khung ở `00:38–00:48`, lặp y nguyên toàn khung ở `01:09–01:13` (chỉ cách 21 giây) và lặp lần 3 dạng cắt viền tối ở `03:38–03:41`. | Thay cảnh `01:09–01:13` bằng một góc máy/ảnh khác của phòng điều khiển Houston (khớp câu `"Houston prüft die Daten"`), giữ ảnh Duke cho `o09` và `03:38`. |
| `03:17–03:20` | Nhẹ | Chú thích `Training der Apollo-11-Crew · Juni 1969` (cảnh `s069`) dùng chữ màu tối trực tiếp lên nền bộ đồ phi hành gia trắng xen khe bóng đen giữa Collins và Armstrong, làm chữ `"Juni"` gần như chìm vào bóng tối, khó đọc ở 480p. | Đổi chú thích `s069` sang chữ trắng có dải nền mờ tối phía sau (giống kiểu đang hiển thị rất rõ ở `s379` lúc `06:25`). |
| `03:41` | Nhẹ | Cách đọc tên `"Duke"` trong cụm `"die Duke ansagt"` bị rút ngắn nguyên âm (nghe gần như `"Djuck"`), hơi lệch so với cách đọc tròn âm `"Djuk"` ở `00:03` và `00:38`. | Nếu chỉnh vòng sau, tạo lại riêng câu `"Die dreißig Sekunden, die Duke ansagt..."` để nguyên âm `"Djuk"` nhất quán với `lexicon_ok.md`. |
| `04:30–04:34` | Nhẹ | Lặp cú máy lia trong phòng điều khiển (ba nhân viên áo len nâu, áo khoác đen đeo kính, áo sơ mi caro quay lưng) vốn đã xuất hiện ở `01:46–01:50` (dùng tiếp phần đuôi cùng cú máy). | Thay `04:30–04:34` bằng tư liệu khác về phòng điều khiển hoặc phòng mô phỏng chưa dùng trong tập. |
| `04:35–04:40` | Nhẹ | Lặp đoạn phim 16mm cửa sổ Eagle sát mặt Trăng (bóng động cơ/ăng-ten ở góc phải dưới và bụi bay) trùng trực diện với cảnh `o07` ở `00:11–00:15`. | Thay `04:35–04:40` bằng một đoạn cắt khác chưa dùng trong cuộn phim 16mm lúc tàu còn đang bay lướt phía trên bề mặt Mặt Trăng (khớp ý `"Armstrong wäre auch so weitergeflogen"`). |
| `05:23–05:36` | Nhẹ | Nền mở chương `Stop, Wait, Go` kéo dài 14 giây dùng hình bàn tiệc vẽ thuần bằng nét thẳng và vòng tròn hình học (lộ đồ họa máy theo mục 7 tờ luật, đồng thời khó nhận ra chủ thể ngay lúc hiện tên chương theo mục 10c). | Thay nền chương `Stop, Wait, Go` bằng tư liệu thật hợp pháp (cảnh phòng điều khiển ăn mừng hoặc tư liệu hậu hạ cánh) hoặc dựng sa bàn có asset PNG rõ chủ thể thay cho hình khối vẽ bằng đường nét. |
| `05:37–05:41` và `05:45–05:50` | Nhẹ | Lặp cùng một ảnh chân dung Steve Bales 3 lần (`04:20`, `05:37`, `05:45`), đặc biệt `05:37–05:41` (bản phóng to cháy sáng, lốm đốm đen hai bên đầu, chất lượng thấp) chỉ cách bản cắt `05:45–05:50` (`s239`) đúng 3 giây; chú thích `Steve Bales · August 1969` lại xuất hiện muộn ở lần lặp này. | Bỏ cảnh phóng to cháy sáng ở `05:37–05:41` (thay bằng cảnh phòng điều khiển/hậu trường khác) và chỉ hiện chân dung Bales cắt nền sạch một lần kèm chú thích `Steve Bales · August 1969`. |
| `06:12–06:20` | Nhẹ | Bảng đồ họa `1201 GO / 1202 GO` đứng tĩnh 9 giây chỉ phóng nhẹ, hơi chùng nhịp ở phần vĩ thanh. | Rút xuống ~4–5 giây hoặc bổ sung lớp minh họa tờ giấy/màng nhựa khớp câu `"unter einer Plastikfolie"` rồi chuyển sớm sang tư liệu hoặc chân dung Garman. |
| `06:44–06:48` | Nhẹ | Lặp nguyên đoạn phim quỹ đạo Mặt Trăng (cùng đường gờ miệng hố bên trái và vệt lóa nhẹ trên bầu trời đen) đã dùng ở `04:59–05:03`. | Thay `06:44–06:48` bằng một đoạn cắt khác chưa dùng (phòng điều khiển hoặc cảnh Mặt Trăng khác) trong chuỗi hình kết. |

---

### 3 điểm mạnh
1. **Giải thích kỹ thuật và gỡ huyền thoại sắc nét, dễ hiểu**: Các đồ họa minh họa 800 Hz lệch pha (`02:22–02:36`), mũi tên xoay trên ăng-ten Rendezvous-Radar (`02:42–02:47`), thanh `13 %` (`02:48–02:57`), thanh nhiên liệu `≈ 45 SEKUNDEN ÜBRIG` kèm vùng `RESERVE ABBRUCH` (`03:53–03:58`) và DSKY `01202` (`05:56–06:01`) cực kỳ trực quan, bám sát từng câu lời đọc.
2. **Trộn âm sạch, xử lý tiếng gốc và cảm xúc đoạn kết rất tốt**: Nhạc nền dịu, nâng giọng Konrad mà không bao giờ lấn; cả 3 đoạn tiếng gốc (`Contact light`, `The Eagle has landed`, câu nói lỡ lời đầy nhẹ nhõm của Charlie Duke) đều tắt nhạc sạch sẽ, phụ đề chuẩn xác; nhạc vĩ thanh và 20 giây kết trống mượt mà.
3. **Trả trọn vẹn lời hứa tiêu đề và móc cài kịch bản**: Mạch truyện từ chạm đất → tìm ra nguyên nhân cái công tắc → gỡ 2 huyền thoại → bài phát biểu `"Stop, Wait, Go"` của Nixon → lời kết nhắc lại 12 phút, 5 báo động, chàng trai 26 tuổi và tờ giấy viết tay tạo cảm giác khép vòng tròn trọn vẹn, giàu chiều sâu tài liệu.

### 3 điểm yếu
1. **Lặp tư liệu khá nhiều trong cùng đoạn 3/3**: Ảnh Charlie Duke (3 lần), ảnh Steve Bales (3 lần, có hai lần cách nhau 3 giây), đoạn 16mm lúc chạm đất (`00:11` và `04:35`), cảnh quỹ đạo Mặt Trăng (`04:59` và `06:44`), và cú máy phòng điều khiển (`01:46` và `04:30`).
2. **Đồ họa mở chương `Stop, Wait, Go` (`05:23–05:36`) yếu và lộ nét máy vẽ**: Hình bàn tiệc bằng vài đường thẳng và vòng tròn vừa trừu tượng ở nền tên chương vừa kéo dài 14 giây.
3. **Một vài chi tiết trình bày nhỏ chưa đồng đều**: Chú thích `s069` (`03:17`) dùng chữ tối đè lên khe bóng đen khiến từ `"Juni"` khó đọc; ảnh Bales toàn khung ở `05:37` bị cháy sáng/nhiễu nặng; hai thẻ đồ họa (`00:16`, `06:12`) giữ tĩnh 9 giây hơi lâu.

---

### Chấm điểm (theo `docs/qc-checklist.md` mục Bản cuối)
| Mục | Điểm | Ghi chú |
|---|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 17/20 | Nhịp kể cuối tập cuốn và giàu cảm xúc; trừ 3 điểm do vài thẻ/đồ họa giữ tĩnh lâu (`00:16`, `05:23`, `06:12`). |
| Hình khớp lời, không lặp cảnh | 14/20 | Hình khớp lời và đồ họa kỹ thuật tốt, vượt sàn tư liệu thật riêng của tập; trừ 6 điểm vì lặp nhiều tư liệu/ảnh và cảnh `05:23` lộ đồ họa đường nét máy vẽ. |
| Âm thanh tổng thể | 14/15 | Mix sạch, nhạc không lấn giọng, tắt nhạc chuẩn dưới cả 3 tiếng gốc, không SFX thừa. |
| Đúng thời đại, nhãn và chú thích đúng | 13/15 | Đúng thời đại, không nhãn AI, phụ đề chuẩn; trừ 2 điểm do tương phản chú thích `s069` (`03:17`) khó đọc phần `"Juni"` và đặt chú thích `s239` ở lần lặp ảnh `05:46`. |
| Lời hứa của tiêu đề và thumbnail được trả | 15/15 | Trả đầy đủ, thuyết phục cả câu chuyện kỹ thuật lẫn con người phía sau quyết định `"Go"`. |
| Giọng đọc đúng | 9/10 | Giọng tự nhiên, chuẩn `lexicon_ok.md`; trừ 1 điểm do từ `"Duke"` ở `03:41` hơi ngắn nguyên âm so với các lần trước. |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5/5 | ~20 giây cuối trống hoàn toàn cho end screen, sạch chữ nguồn/credit/giấy phép, logo R liên tục. |
| **Tổng** | **87/100** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
