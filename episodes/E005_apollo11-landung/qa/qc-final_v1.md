Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_1/video.mp4) (480p, 07:14.39) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_1/audio.mp3) của tập **E005 – đoạn 1/3** (00:00–07:14, hết nửa đầu chương *Die falsche Entscheidung*).

### Tóm tắt kiểm tra nhanh các luật bắt buộc (đoạn 1/3)
- **Mở đầu & nhịp cắt**: Mở trực tiếp giữa cảnh hạ cánh từ cửa sổ tàu Eagle (00:00), lần chuyển cảnh đầu ở giây 6–7 (đúng khung 5–8 s), không cảnh dưới 1 s, không quá 3 cảnh dưới 2 s liền nhau; có sa bàn quỹ đạo hạ cánh có chiều sâu ở 01:11–01:22 (trước 2:00). Câu mở đặt vào giữa cảnh và có góc DACH (*„In Deutschland ist es kurz nach neun Uhr abends“*).
- **Sàn tư liệu thật (sàn riêng E005: ≥ 55% cho 6 phút đầu và cả tập)**: Ước tính đạt **~60%** trong 6 phút đầu (~216/360 s) và **~59%** trong cả đoạn 1/3 (~255/434 s); khối minh họa liền dài nhất ~26 s (00:57–01:22), dưới trần 30 s. **ĐẠT.**
- **Chú thích hình khó hiểu**: Duy nhất 1 chú thích trong đoạn 1/3 ở **05:32–05:35** (*„Armstrong im LM-Simulator · Juni 1969“*, khớp mốc `05:31.8 s072`): đúng sự thật, cần thiết, 1 dòng nhỏ góc dưới trái mờ vào/ra ~3,5 s kiểu phim tài liệu, đọc rõ ở 480p. **ĐẠT.**
- **Logo R, nguồn/credit, AI, mốc chương**: Logo R hiện liên tục từ 00:00 đến 07:14; không có chữ nguồn, credit, giấy phép, watermark bên khác hay nhãn/câu báo AI; 4 mốc chương trong `metadata.md` (`0:00`, `1:28`, `3:11`, `5:23`) khớp chính xác bản dựng. (Phần 15–20 giây cuối trống thuộc đoạn 3/3.)

---

### Bảng lỗi phát hiện

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 04:57–05:02, 05:06–05:08 | Nhẹ | **Lỗi hiển thị đồ họa DSKY**: Ở 04:56 bảng DSKY vẫn hiện đủ nhãn `COMP ACTY / PROG / VERB / NOUN`, nhưng sang 04:57 một khối chữ nhật xám phẳng đè kín toàn bộ góc phải trên, che mất các nhãn này rồi mới hiện `05 09` / `01202` (khác hẳn bản DSKY sạch đẹp ở 00:17–00:31). | Sửa lớp phủ chữ số trong cảnh DSKY chương *Abstieg* (04:56–05:08) dùng đúng cấu trúc hiển thị theo từng ô số như cảnh 00:17–00:31 để không che nhãn `COMP ACTY / PROG / VERB / NOUN`. |
| 01:47–01:56, 02:19–02:28, 05:47–06:04 | Nhẹ | **Lặp cảnh bàn điều khiển Houston 3 lần** (cùng khung có 2 màn hình CRT xanh, cờ Mỹ góc phải trên, số cam `17`, đầu nhân viên mờ góc phải dưới); riêng lần 3 (05:47–06:04) giữ đồ họa chia đôi khá tĩnh tới 18 giây. | Thay ảnh/clip bên phải của cảnh đồ họa *NEBENRÄUME / KONTROLLRAUM* (02:19–02:28) hoặc *SIMULATOR / KONTROLLRAUM* (05:47–06:04) bằng góc quay phòng điều khiển Houston khác trong kho tập. |
| 06:23–06:37 | Nhẹ | **Nhịp chùng 15 giây + lặp cutout Steve Bales + mép cắt hơi gắt**: Chân dung cắt nền Steve Bales cười cầm bằng khen được dùng tới 6 lần trong 7 phút; riêng đoạn 06:23–06:37 giữ tĩnh 15 giây không có chữ hay đồ họa bổ trợ trong lúc lời kể buổi rút kinh nghiệm căng thẳng với Koos. Viền cắt quanh hàm/cổ và vai trái Bales còn vệt xám răng cưa nhẹ. | Chia đoạn 06:23–06:37 bằng đồ họa gọn minh họa „2 gợi ý / 2 máy tính báo thông số bình thường“ hoặc chèn tư liệu phòng điều khiển; chạy làm mềm mép cắt cho asset cutout Steve Bales (`check_cutout.py --soften`). |
| 05:23–05:25 | Nhẹ | **Nền tên chương *Die falsche Entscheidung* không có chủ thể nhận ra được**: Chữ tên chương đặt trên nền lưới tối trơn trước khi đường thời gian hiện ra (theo `visual-policy.md`, nền tên chương cần có chủ thể nhận ra được như ở 01:28 và 03:11). | Cho cảnh tư liệu máy tính/phòng điều khiển (hoặc ảnh phòng mô phỏng) làm nền tối nhẹ dưới tên chương *Die falsche Entscheidung* ở 05:23 rồi mới chuyển sang đường thời gian `5. JULI · SIMULATION`. |
| 04:14–04:35 | Nhẹ | **Nhịp hình hơi đơn điệu (22 giây liên tiếp cùng góc quay cửa sổ Eagle)**: 5 lát cắt nối nhau đều cùng khung nhìn cửa sổ phải hướng xuống các hố Mặt Trăng xám (nối tiếp 04:03–04:08). | Cân nhắc chèn 1 đồ họa ngắn 4–5 giây minh họa quỹ đạo vượt mục tiêu ~6,5 km ở khoảng 04:22–04:30 để đổi nhịp thị giác (vẫn đảm bảo trên sàn tư liệu 55%). |
| 07:08–07:09 | Nhẹ | **Hộp đồ họa `ALARMCODES` trông bỏ trống trước khi cắt cảnh**: Khung chữ nhật tối lớn mang tiêu đề `ALARMCODES` hiện lên ở 07:08 với phần ruột hoàn toàn trống, rồi cắt ngay sang bản vẽ DSKY ở 07:10. | Thêm vài dòng mã lỗi mờ gọn trong hộp hoặc thu gọn thành thẻ chữ ngắn thay vì khung hộp lớn để trống. |

---

### 3 điểm mạnh
1. **Mở đầu cuốn hút và trả lời hứa rất nhanh**: Vào thẳng góc nhìn 16mm hạ cánh của Eagle, bật báo động 1202 trên DSKY, thả O-Ton thật của Armstrong (00:36), chốt ngay nhân vật 26 tuổi Steve Bales (00:49) và sa bàn quỹ đạo toàn cảnh có thanh nhiên liệu ở 01:11 — giữ nhịp xem rất tốt trong 2 phút đầu.
2. **Âm thanh và giọng đọc chuẩn mực**: Giọng Konrad đọc mượt, giàu sắc thái tài liệu; 100% tên riêng, số và ngày tháng khớp `qa/lexicon_ok.md` (kể cả các tên khó như *Ottumwa*, *Iowa*, *GUIDO*, *Charlie Duke*, *Richard Koos*). Nhạc nền giữ căng thẳng đều, hạ/ngắt sạch dưới 2 đoạn O-Ton (`o01`, `o10`); phụ đề 2 dòng gọn, đúng luật người nói.
3. **Đồ họa giải thích trực quan, đúng thời đại và sạch luật**: Chuỗi quyết định *Garman → Bales → Kranz → Duke* (03:00, 05:09), sa bàn `LANDERADAR` (04:41) và sa bàn quỹ đạo (01:11) giúp người xem hiểu ngay cơ chế vận hành phức tạp; hoàn toàn sạch chữ nguồn/credit và nhãn AI, chú thích `Armstrong im LM-Simulator · Juni 1969` chuẩn mẫu phim tài liệu.

### 3 điểm yếu
1. **Tái sử dụng nhiều lần cùng một vài tư liệu/cutout**: Cảnh bàn điều khiển Houston lặp 3 lần (01:47, 02:19, 05:47) và cùng một ảnh cutout Steve Bales cười xuất hiện 6 lần, gây cảm giác lặp và hơi chùng ở đoạn 06:23–06:37 (15 s tĩnh).
2. **Chi tiết đồ họa chưa đồng nhất ở hai chỗ**: Lỗi khung xám che mất nhãn bảng DSKY ở 04:57–05:08 và hộp `ALARMCODES` để trống ở 07:08–07:09.
3. **Một đoạn góc quay đơn điệu và nền tên chương thiếu chủ thể**: 22 giây liên tiếp cùng góc cửa sổ Eagle (04:14–04:35) và nền tên chương *Die falsche Entscheidung* (05:23) chỉ là nền lưới tối.

---

### Bảng điểm (thang 100, `docs/qc-checklist.md` mục Bản cuối)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 17 | 20 | Mở đầu & sa bàn trước 2:00 xuất sắc; trừ nhẹ chỗ chùng 06:23–06:37 (15 s), 05:47–06:04 (18 s) và 04:14–04:35. |
| Hình khớp lời, không lặp cảnh | 16 | 20 | Hình khớp lời chặt; trừ lặp bàn điều khiển 3 lần, lặp cutout Bales + viền cắt, lỗi ô xám DSKY (04:57), nền chương 05:23 và hộp 07:08. |
| Âm thanh tổng thể | 15 | 15 | Mix sạch, nhạc không lấn giọng, duck mượt dưới O-Ton, SFX tiết chế, phụ đề chuẩn. |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 15 | Đúng thời đại 1969; chú thích `Armstrong im LM-Simulator · Juni 1969` đúng luật phim tài liệu, dễ đọc ở 480p. |
| Lời hứa của tiêu đề và thumbnail được trả | 14 | 15 | Thiết lập và trả lời hứa tiêu đề + cả 2 phương án thumbnail rất rõ; mốc 4 chương khớp tuyệt đối. Trừ 1 điểm nhỏ do lặp ảnh Bales cười ở đoạn rút kinh nghiệm. |
| Giọng đọc đúng | 10 | 10 | Không lỗi phát âm, không nuốt chữ, chuẩn 100% theo `qa/lexicon_ok.md`. |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 | 5 | Sạch hoàn toàn credit/nguồn/AI, logo R liên tục toàn đoạn (phần cuối tập thuộc đoạn 3/3). |
| **Tổng** | **92** | **100** | **0 lỗi nặng, 6 lỗi nhẹ.** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0

---

Đã xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_2/video.mp4) (854×480, 30 fps, 07:14.39) và nghe trực tiếp [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_2/audio.mp3) của **đoạn 2/3** (tương ứng khoảng 07:15–14:29 của cả tập: cuối *Die falsche Entscheidung* → *Zwölfhundertzwei* → *Same Type* → *Das Geröllfeld* → nửa đầu *Sechzig Sekunden*).

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 07:03–07:10 | **Nặng** | **Hình không khớp lời ở chỗ then chốt**: trong tiếng gốc o06 (*„Zwölf Meter, knapp ein Meter pro Sekunde runter. Wirbeln etwas Staub auf.“*) và câu dẫn tiếp theo (*„Das Triebwerk wirbelt Mondstaub auf.“*), hình lại chiếu phim quay từ **quỹ đạo cao** thấy rõ đường chân trời Mặt Trăng rộng lớn với nhiều hố lớn và cụm vòi phun RCS ở mép dưới (07:08–07:10), hoàn toàn không ở độ cao 12 m và không có bụi — càng lộ khi ngay 07:11 mới cắt sang đúng khung 16mm sát đất mù bụi. | Thay cảnh 07:03–07:10 bằng đúng đoạn phim 16mm cửa sổ Eagle đang hạ sát mặt đất và bắt đầu thổi bụi (có thể kéo lùi đoạn 16mm bụi mù ở 07:11 lên phủ từ 07:03). |
| 06:05–06:09 | Nhẹ | **Viền đen dọc 4:3 (pillarbox) chưa cắt**: clip màu phòng điều khiển Houston (*„Auf den Bildschirmen am Boden sieht man nur Zahlen…“*) còn nguyên 2 dải đen dọc hai bên trái/phải. | Phóng/crop clip 06:05–06:09 lấp đầy khung 16:9 (không để lộ dải đen hai bên). |
| 04:58–05:15 | Nhẹ | **Cảnh tư liệu đơn lẻ quá dài (~18 s > 12 s) gây chùng**: một cú máy 16mm cửa sổ LM sáng lóa giữ nguyên suốt 18 s giữa chuỗi 60 s liên tục (04:43–05:43) toàn cùng một góc cửa sổ, trong lúc lời kể về sườn ngoài West Crater và máy tính không có mắt. | Chia đôi đoạn 04:58–05:15: xen 1 cảnh minh họa/sa bàn ngắn đường bay hướng vào sườn West Crater hoặc góc ảnh/tư liệu khác để không quá 12 s mỗi cảnh. |
| 03:34–03:46 | Nhẹ | **Cảnh tư liệu tối kéo dài ~13 s (> 12 s) gây chùng**: khung 16mm có hơn 60% bên trái đen kịt (thân LM che) giữ liền 13 s trong khi lời giải thích 1201 là vùng nhớ khác bị đầy và Garman gọi *„Same type!“*. | Cắt ngắn cảnh 16mm còn ≤ 8 s; xen lại minh họa ngăn bộ nhớ hoặc cắt sớm sang khung chuỗi liên lạc / chân dung Garman khi lời tới *„Garman ruft über die Sprechleitung“*. |
| 05:44–05:47 (và 04:34–04:42) | Nhẹ | **Vết tẩy nhãn chữ trên ảnh LRO 2009 lộ rõ ở 480p**: góc trên trái (ngay trên chữ `EAGLE` lúc 05:44–05:47) và góc dưới phải (04:34) có mảng mờ xám hình chữ nhật do xóa chữ gốc của NASA LRO. | Xử lý lại vùng tẩy nhãn bằng clone texture bề mặt Mặt Trăng thay vì bôi mờ thành khối chữ nhật xám. |
| 01:46–01:50 | Nhẹ | **Ảnh đứng thay lệch tông cảm xúc**: giữa giây phút căng thẳng của báo động 1202 (*„Die übrigen Daten sehen gut aus. Die Fähre fliegt stabil.“*), hình lại dùng ảnh 5 nhân viên NASA tạo dáng cười tươi nhìn thẳng ống kính chụp lưu niệm. | Thay bằng cảnh kỹ sư/bảng điều khiển đang làm việc nghiêm túc trong phòng điều khiển 1969 (tránh ảnh tạo dáng nhìn máy ảnh). |
| 05:48–06:04 | Nhẹ | **Cảnh minh họa DSKY hơi tĩnh (~16 s)**: 6 s đầu (05:48–05:53) chưa có biến đổi, 7 s cuối (05:57–06:04) 3 chữ `HÖHE / SINKRATE / VORWÄRTS` đứng yên kể cả ở câu *„Lass sie sanft runter.“*. | Thêm nhịp sáng nhẹ/nhảy số mô phỏng theo câu *„wie ein Metronom“* hoặc cắt sang cảnh cửa sổ LM ở câu *„Lass sie sanft runter.“* (06:01–06:04). |

### Kiểm tra nhanh các tiêu chí bắt buộc (đoạn 2/3)
- **Tỉ lệ tư liệu thật (sàn riêng E005: ≥ 55% cả tập, ≥ 50% mỗi đoạn 6 phút sau)**: đạt tốt (~67–69% thời lượng đoạn 2/3 là phim/ảnh tư liệu thật có chuyển động máy; không có khối minh họa liền nào vượt quá 30 s, dài nhất là 00:57–01:23 khoảng 27 s).
- **Chú thích hình khó hiểu**: `West Crater von oben · 2009` xuất hiện ở **04:34–04:40** đúng sự thật, rất cần thiết để tách mốc 2009 với câu chuyện 1969, trình bày đúng kiểu phim tài liệu (1 dòng Mono nhỏ góc dưới trái, mờ vào/ra), không giống slide.
- **Giọng đọc & từ điển (`qa/lexicon_ok.md`)**: sạch, không có lỗi đọc tên riêng, số hay đơn vị tiếng Đức; tất cả tên đã duyệt (*Garman, Bales, Kranz, Duke, Aldrin, Armstrong, Eagle, Houston, MIT, Margaret Hamilton, West Crater, Same Type*) và câu *„Nun hat Armstrong einen Platz gefunden“* (06:49) đọc nhất quán, tự nhiên.
- **Tiếng gốc & phụ đề (o02–o06)**: nhạc tắt sạch dưới cả 5 đoạn tiếng gốc; phụ đề ≤ 2 dòng, không ngoặc kép, dịch tự nhiên, tên người nói + năm đúng luật lặp/quay lại và đọc rõ ở 480p.
- **Logo R, tên chương, chữ nguồn, nhãn AI**: logo R có mặt liên tục suốt đoạn; 4 tên chương (*Zwölfhundertzwei* 00:20, *Same Type* 02:29, *Das Geröllfeld* 04:25, *Sechzig Sekunden* 06:20) không chứa „KAPITEL“/số chương, rõ ở 480p và khớp `goi-dang/metadata.md`; không có chữ nguồn/credit/giấy phép hay câu/nhãn báo AI. (Mở đầu cả tập thuộc đoạn 1/3 và 15–20 s trống cuối tập thuộc đoạn 3/3 nên không nằm trong đoạn này).

### 3 điểm mạnh
1. **Minh họa kỹ thuật rất sáng và bám sát lời**: cụm 8 ngăn bộ nhớ *KEIN FACH FREI / NEUSTART* (00:57–01:23), chuỗi quyết định 4 người *Garman → Bales → Kranz → Duke* (01:35, 01:54, 03:47), nhịp `1,0 s / 1,5 s` (02:45), DSKY `16/68` & `01201` và đường truyền *Houston → Eagle* (04:05) biến khái niệm kỹ thuật khó thành hình ảnh dễ hiểu ngay lập tức.
2. **Trộn âm thanh chuẩn mực và đẩy kịch tính tốt**: giọng Konrad sạch, không lỗi đọc; nhạc nền nâng nhịp rất mượt ở *Das Geröllfeld* và *Sechzig Sekunden*, tắt dứt khoát trước mọi đoạn tiếng gốc o02–o06.
3. **Trả lời hứa tiêu đề rõ ràng, tuân thủ chặt luật kênh**: làm nổi bật trọn vẹn báo động 1202/1201, tờ giấy của Garman và chuỗi quyết định „Go“ quanh Steve Bales; chú thích `West Crater von oben · 2009`, tên chương và phụ đề O-TON chuẩn xác.

### 3 điểm yếu
1. **Cắt nhầm clip quỹ đạo cao vào cao trào 12 m thổi bụi (07:03–07:10)**: đối lập trực tiếp với lời thoại Aldrin và lời dẫn về bụi Mặt Trăng ngay trước khi chạm đất.
2. **Mạch phim 16mm cửa sổ LM có chỗ dài đơn điệu (03:34–03:46; 04:58–05:15 trong chuỗi 60 s liền 04:43–05:43)**: hai cảnh đơn vượt ngưỡng 12 s làm giảm nhịp thị giác.
3. **Sót chi tiết hoàn thiện khung hình**: viền đen dọc 4:3 chưa cắt ở 06:05–06:09, vết tẩy chữ bệt xám trên ảnh LRO ở 05:44–05:47 và ảnh tập thể cười tạo dáng lệch tông ở 01:46–01:50.

### Bảng điểm (thang *Bản cuối*, 100 điểm — chấm trong phạm vi đoạn 2/3)

| Mục | Điểm |
|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16 / 20 |
| Hình khớp lời, không lặp cảnh | 13 / 20 |
| Âm thanh tổng thể | 15 / 15 |
| Đúng thời đại, nhãn và chú thích đúng | 15 / 15 |
| Lời hứa của tiêu đề và thumbnail được trả | 15 / 15 |
| Giọng đọc đúng | 10 / 10 |
| 15-20 giây cuối trống (đoạn 3/3); không chữ nguồn, credit, giấy phép trên hình | 5 / 5 |
| **Tổng** | **89 / 100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 89; LỖI NẶNG: 1

---

Báo cáo duyệt bản cuối (**qc-final**, đoạn 3/3) cho tập **E005** sau khi xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_3/video.mp4) (`00:00–07:14`, 480p, tương ứng mốc `14:29–21:43` của cả tập) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-final_20261207-143642/part_3/audio.mp3).

### Bảng lỗi

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| `01:09–01:13` (và `03:38–03:41`) | Nhẹ | Lặp ảnh Charlie Duke: ảnh đen trắng Charlie Duke (ngồi cạnh Lovell) vừa dùng trọn khung ở `00:38–00:48` lại lặp nguyên cỡ khung sau 21 giây ở `01:09–01:13`, rồi cắt tròn dùng tiếp lần 3 ở `03:38–03:41`. | Thay cảnh `01:09–01:13` (đoạn „Houston prüft die Daten…“) bằng clip màu 16mm khác của phòng điều khiển Houston hoặc góc máy khác. |
| `01:18–01:37` | Nhẹ | Nhịp hơi chùng: dùng lại cùng sa bàn mô-đun Mặt Trăng vừa hiện ở `00:59–01:08` và giữ tĩnh 19 giây liên tục chỉ với 2 nhãn nhỏ (`GEFRORENER TREIBSTOFF`, `DRUCK ↑`). | Cắt ngang khoảng `01:30–01:34` (câu „Fast eine Stunde lang sorgen sich die Leute am Boden“) bằng 1 cảnh tư liệu phòng điều khiển để giữ nhịp. |
| `01:40–01:41` | Nhẹ | Chữ tên chương `Der Schalter` (trắng, góc dưới trái) giảm tương phản khi nền chuyển sang áo sơ mi trắng của Gene Kranz ở cuối nhịp hiện. | Thêm dải bóng mờ tối mỏng phía sau tên chương hoặc chỉnh vùng tối ở góc dưới trái trong 3 giây đầu cảnh mở chương `Der Schalter`. |
| `03:17–03:20` | Nhẹ | Chú thích `Training der Apollo-11-Crew · Juni 1969` (`s069`) dùng chữ tối không có nền đệm, khi vắt ngang logo NASA và khoảng bóng tối giữa Collins với Armstrong bị giảm độ nét ở 480p. | Đổi sang chữ trắng kèm bóng đổ/nền mờ tối nhẹ (như chú thích `Margaret Hamilton · MIT, 1969` ở `06:25`) để đọc rõ đều cả dòng. |
| `04:30–04:34` | Nhẹ | Lặp bối cảnh/góc máy phòng điều khiển (3 kỹ sư áo len nâu họa tiết, vest đen kính cận, sơ mi kẻ caro) vốn đã dùng ở `01:46–01:50`. | Thay cảnh `04:30–04:34` (đoạn nhắc Richard Koos) bằng một đoạn phim tư liệu phòng điều khiển/mô phỏng khác chưa xuất hiện. |
| `04:35–04:40` | Nhẹ | Dùng lại nguyên đoạn phim tư liệu cửa sổ LM sau khi chạm đất đã phát ở `00:11–00:15` (cùng góc bóng cụm động cơ và bề mặt tĩnh), trong khi lời đang nói „Armstrong wäre auch so weitergeflogen“. | Thay bằng đoạn phim 16mm chưa dùng ghi cảnh tàu vẫn đang bay trên bề mặt Mặt Trăng. |
| `05:23–05:36` | Nhẹ | Cảnh mở chương `Stop, Wait, Go` dùng đồ họa nét vẽ hình học máy đơn thuần (hình chữ nhật + 6 vòng tròn gạch đứng + 3 chấm đỏ) để tả bàn tiệc trao huân chương, khó nhận ra chủ thể trên nền tên chương (trái luật dựng sa bàn từ E005 và mục 10c) và kéo dài 14 giây. | Rút gọn đoạn đồ họa và thay nền tên chương `Stop, Wait, Go` bằng tư liệu thật của đội ngũ/chuyến bay hoặc minh họa có asset rõ chủ thể. |
| `05:37–05:41` | Nhẹ | Ảnh scan đen trắng Steve Bales có tương phản quá gắt (vùng mắt đen bệt) và còn sót các mảng đen mép ảnh/chân dung kế bên ở hai cạnh nền trắng. | Cắt sạch hoàn toàn các mảng thừa ở hai mép ảnh hoặc thay bằng bản ảnh sạch hơn. |
| `05:45–05:50` | Nhẹ | Lặp chân dung Steve Bales chỉ 4 giây sau `05:37–05:41` (và là lần 3 sau `04:20–04:24`); chú thích `Steve Bales · August 1969` (`s239`) đặt ở phút 20:14 ngay sau khi vừa thấy mặt và vừa nêu tên là thừa/muộn so với luật nhãn lần đầu & hình khó hiểu. | Bỏ chú thích lặp ở `s239` (chỉ giữ ở lần đầu Steve Bales xuất hiện trong tập), đồng thời thay ảnh ở `05:45–05:50` để tránh hai cảnh Steve Bales đứng sát nhau. |
| `06:44–06:48` | Nhẹ | Lặp nguyên đoạn phim đen trắng đường chân trời Mặt Trăng (cùng hố thiên thạch và đốm lóa trên nền trời) đã phát ở `04:59–05:03`. | Thay bằng một đoạn phim 16mm chưa dùng (ưu tiên cảnh phòng điều khiển/huấn luyện để ăn khớp câu nhắc „26-Jährigen, der in einer Übung kurz vorher falsch entschieden hatte“). |

### Kiểm tra các mục bắt buộc khác (đều ĐẠT)
- **Đoạn kết 15–20 giây cuối (`06:54–07:14`, ~20 giây):** Hoàn toàn không có chữ, nhãn, màn hình nguồn hay credit/giấy phép; chỉ có tư liệu bề mặt Mặt Trăng êm dịu, logo R góc phải trên và nhạc kết hạ dần mượt mà.
- **Tư liệu thật & khối minh họa:** Ước khoảng ~60% thời lượng đoạn 3/3 là tư liệu thật (phim 16mm NASA + ảnh chụp gốc có chuyển động camera), đạt tốt so với sàn riêng của E005 (≥ 50%/55%); không có khối minh họa nào vượt 30 giây.
- **Logo R, nhãn AI & nguồn:** Logo R hiện liên tục từ `00:00` tới `07:14` trên mọi khung hình, không chữ nào đè lên logo; không có câu/nhãn báo AI, không chữ `Symbolbild`, không chữ nguồn/credit/giấy phép.
- **Mốc chương `metadata.md`:** Khớp chính xác bản dựng (`Der Schalter` ở `01:38` ≈ `16:07`, `Der Nebenraum` ở `04:03` ≈ `18:32`, `Stop, Wait, Go` ở `05:22` ≈ `19:51`).

### 3 điểm mạnh
1. **Âm thanh và giọng đọc rất chuẩn:** Giọng Konrad đọc tự nhiên toàn bộ số, giờ kiểu Đức (`20:17`, `21:17`, `6400`, `13 %`, `350 kg`, `30. September 2026`) và khớp sổ `lexicon_ok.md` cho mọi tên riêng (`Duke`, `Bales`, `Garman`, `Koos`, `Dunseith`, `Nixon`, `Hamilton`); nhạc nền cân bằng tốt, ngắt sạch gọn ở cả 3 đoạn tiếng gốc (`00:11`, `00:30`, `00:41`).
2. **Đồ họa kỹ thuật giải thích dễ hiểu và chính xác:** Các đoạn minh họa pha xung `800 Hertz` (`02:22–02:36`), mũi tên xoay đúng đĩa ăng-ten `RENDEZVOUS-RADAR` trên đỉnh LM (`02:42–02:47`), thanh `13 %` thời gian máy (`02:48–02:57`), thanh `≈ 45 SEKUNDEN` (`03:53–03:58`) và bảng `DSKY 01202` (`05:56–06:01`) làm sáng rõ nguyên nhân sự cố mà không chép lời đọc.
3. **Trả lời hứa và kết tập trọn vẹn:** Giữ được cảm xúc ở khoảnh khắc chạm đất (`Kontaktlicht` → `Eagle has landed` → Charlie Duke thở phào), giải oan hợp lý cho tổ bay và Steve Bales, khép lại bằng câu chuyện „Stop, Wait, Go“ của Nixon và lời kết đọng lại, cùng 20 giây cuối sạch cho màn hình kết.

### 3 điểm yếu
1. **Lặp tư liệu và chân dung nhiều lần trong đoạn 3/3:** Có 2 đoạn phim 16mm lặp y nguyên (`00:11` lặp ở `04:35`; `04:59` lặp ở `06:44`), 1 cảnh phòng điều khiển lặp góc máy (`01:46` và `04:30`), cùng ảnh Charlie Duke và Steve Bales mỗi người lặp lại 3 lần (riêng Bales có 2 cảnh cách nhau 4 giây).
2. **Chất lượng xử lý một vài khung hình chưa gọn:** Ảnh scan Steve Bales ở `05:37–05:41` còn dính mảng rác viền ảnh kế bên; đồ họa bàn tiệc ở `05:23–05:36` còn lộ hình khối vẽ máy sơ sài và làm nền tên chương `Stop, Wait, Go` chưa rõ chủ thể.
3. **Chú thích và tương phản chữ còn vài chi tiết nhỏ cần chỉnh:** Chú thích `Steve Bales · August 1969` (`05:45`) đặt thừa ở lần xuất hiện thứ 3; tương phản chữ của chú thích `s069` (`03:17`) và tên chương `Der Schalter` (`01:40–01:41`) hơi yếu khi đè lên mảng màu tương đồng.

### Bảng điểm (Thang Bản cuối – 100 điểm)

| Mục | Điểm |
|---|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 16 / 20 |
| Hình khớp lời, không lặp cảnh | 14 / 20 |
| Âm thanh tổng thể | 15 / 15 |
| Đúng thời đại, nhãn và chú thích đúng | 12 / 15 |
| Lời hứa của tiêu đề và thumbnail được trả | 14 / 15 |
| Giọng đọc đúng | 10 / 10 |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 / 5 |
| **Tổng** | **86 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 86; LỖI NẶNG: 0
