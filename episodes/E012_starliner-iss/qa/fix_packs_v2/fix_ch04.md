# Sửa nội dung vòng 2 theo phiếu QC — ch04 (E012)

## Nhiệm vụ
Đọc phiếu QC bên dưới và `catalog_v2.md` (CHỈ chứa tư liệu sạch chưa dùng).
Xuất DUY NHẤT một khối ` ```json ... ``` ` dạng `{"<scene_id>": <object cảnh mới HOẶC mảng object nếu tách>}` cho các cảnh bị **lỗi nặng** (và lỗi nhẹ dễ sửa như bỏ thẻ sai, thêm `EDT`, chỉnh `anchor`/`y`).
### Luật BẮT BUỘC:
1. **CHỈ chọn clip/ảnh từ `catalog_v2.md`** (hoặc giữ nguyên clip/ảnh cũ và chỉ sửa `anchor`/`hero`/`infocard`/`in`). Đảm bảo `in + dur <= end` của shot/group và `in + dur <= thật - 0.12`.
2. **KHÔNG thêm `stand_in` vào cảnh có tên riêng trong câu lời** (F4 v5.2 chặn: NASA, ISS, Boeing, SpaceX, Starliner, Calypso, Wilmore, Williams, Crew-9, Artemis, CNN, Teflon, Oberpfaffenhofen...). Đặt `year` bằng đúng năm của nguồn trong `catalog_v2.md`.
3. **KHÔNG dùng `reuse_ok`**, **KHÔNG dùng `kind: "oton"`**, **KHÔNG dùng SVG**, **KHÔNG dùng `P11-P17`**.
4. **Cảnh bị lỗi `v5.9` chữ đè chủ thể:** nếu là `hero` trên `s002_ch00` đổi `pos` sang `"bl"` (chỉ hỗ trợ `"bl"` hoặc `"tl"`). Nếu là `s011_ch01` cutout Starliner đáy < 180px, nâng `y` của layer chủ thể lên (giảm `y`, vd `0.38`) hoặc giảm `w`/`scale`. Nếu là `infocard` đè người/tàu (`s010_ch02`, `s108`, ...), bỏ `infocard` hoặc sửa text (`20. Mai 2022`).
5. **Cảnh mở chương** phải dài ≥ 3.2s. Cảnh tách mới đặt `at` = số giây chính xác (nằm trong khoảng `[start+1.6, end-1.6]`), `id = orig_id + "_r2"`.
6. **KHÔNG ghi file, KHÔNG chạy Bash, KHÔNG read_file ảnh/video.**

## Các cảnh hiện tại của chương ch04
- `s001_ch04` (`383.63-389.60`, dur=`5.97s`): `{"id": "s001_ch04", "ch": "ch04", "at": "ch04_1", "kind": "clip", "year": 2024, "src": "F05", "in": 199.55, "stand_in": "Starliner OFT-2 2022"}`
- `s002_ch04` (`389.60-394.57`, dur=`4.97s`): `{"id": "s002_ch04", "ch": "ch04", "at": "ch04_1:Bei#2", "kind": "clip", "year": 2024, "src": "F01", "in": 57.55}`
- `s003_ch04` (`394.57-400.80`, dur=`6.23s`): `{"id": "s003_ch04", "ch": "ch04", "at": "ch04_1:Vor", "kind": "clip", "year": 2022, "src": "F12", "in": 46.85, "stand_in": "Starliner OFT-2 2022, không nhãn tái nhập"}`
- `s004_ch04` (`400.80-406.67`, dur=`5.87s`): `{"id": "s004_ch04", "ch": "ch04", "at": "ch04_1:Was", "kind": "clip", "year": 2024, "src": "F16", "in": 262.0}`
- `s005_ch04` (`406.67-413.53`, dur=`6.87s`): `{"id": "s005_ch04", "ch": "ch04", "at": "ch04_1:Calypso", "kind": "still", "year": 2024, "img": "I07", "anchor": {"x": 0.45, "y": 0.72}, "motion": "in"}`
- `s042` (`413.53-417.70`, dur=`4.17s`): `{"id": "s042", "ch": "ch04", "at": "ch04_2", "kind": "clip", "year": 2022, "src": "F13", "in": 79.3, "stand_in": "OFT-2 trên quỹ đạo 2022"}`
- `s042_b` (`417.70-421.60`, dur=`3.90s`): `{"id": "s042_b", "ch": "ch04", "at": 417.7, "kind": "clip", "year": 2019, "src": "F09", "in": 36.81}`
- `s042_c` (`421.60-424.83`, dur=`3.23s`): `{"id": "s042_c", "ch": "ch04", "at": 421.6, "kind": "clip", "year": 2019, "src": "F09", "in": 25.2}`
- `s007_ch04` (`424.83-428.10`, dur=`3.27s`): `{"id": "s007_ch04", "ch": "ch04", "at": "ch04_3", "kind": "clip", "year": 2019, "src": "F09", "in": 31.6}`
- `s007_ch04_b` (`428.10-431.40`, dur=`3.30s`): `{"id": "s007_ch04_b", "ch": "ch04", "at": 428.1, "kind": "clip", "year": 2024, "src": "F01", "in": 23.05}`
- `s008_ch04` (`431.40-433.90`, dur=`2.50s`): `{"id": "s008_ch04", "ch": "ch04", "at": "ch04_3:Die", "kind": "clip", "year": 2019, "src": "F09", "in": 9.55}`
- `s008_ch04_b` (`433.90-436.67`, dur=`2.77s`): `{"id": "s008_ch04_b", "ch": "ch04", "at": 433.9, "kind": "clip", "year": 2022, "src": "F12", "in": 30.1}`
- `s009_ch04` (`436.67-441.20`, dur=`4.53s`): `{"id": "s009_ch04", "ch": "ch04", "at": "ch04_3:Die#3", "kind": "still", "year": 2022, "img": "I26", "anchor": {"x": 0.35, "y": 0.8}, "motion": "in"}`
- `s055` (`441.20-449.03`, dur=`7.83s`): `{"id": "s055", "ch": "ch04", "at": "ch04_4", "kind": "clip", "year": 2024, "src": "F15", "in": 913.0}`
- `s055_p2` (`449.03-458.07`, dur=`9.04s`): `{"id": "s055_p2", "ch": "ch04", "at": 449.03, "kind": "clip", "year": 2025, "src": "F24", "in": 21.77}`
- `s015` (`458.07-463.03`, dur=`4.97s`): `{"id": "s015", "ch": "ch04", "at": "ch04_4:Wilmore", "kind": "clip", "year": 2024, "src": "F07", "in": 145.08}`
- `s012_ch04` (`463.03-470.17`, dur=`7.14s`): `{"id": "s012_ch04", "ch": "ch04", "at": "ch04_5", "kind": "clip", "year": 2019, "src": "F08", "in": 91.1, "stand_in": "Lần đốt thử mô-đun dịch vụ Starliner ở White Sands ngày 22/5/2019, không phải lần thử năm 2024; lời không khẳng định đây là lần thử 2024."}`
- `s013_ch04` (`470.17-474.40`, dur=`4.23s`): `{"id": "s013_ch04", "ch": "ch04", "at": 470.17, "kind": "clip", "year": 2024, "src": "F21", "in": 118.05, "stand_in": "mây khói thử/phóng tên lửa"}`
- `s131_b` (`474.40-477.43`, dur=`3.03s`): `{"id": "s131_b", "ch": "ch04", "at": 474.4, "kind": "clip", "year": 2025, "src": "F18", "in": 57.75, "stand_in": "cận thiết bị ống/tấm trắng"}`

## Phiếu QC gốc (`qc-chapter_ch04_v1.md`)

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch04_20261219-002654/video.mp4) (1280×720, 30 fps, 93,8 s) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch04_20261219-002654/audio.mp3) (93,8 s) của chương **ch04 — „Beweise, die verglühen“** (*Bằng chứng bốc cháy*).

Toàn bộ **9/9 cảnh** trong danh sách chuyển từ ảnh ghép v5.3 vẫn còn nguyên lỗi ở bản nháp này (trong đó **8 lỗi nặng**), khiến hơn một nửa thời lượng chương bị lệch hình nặng so với lời kể. Ngược lại, **âm thanh và giọng đọc rất sạch** (không lỗi phát âm, không lấn giọng); chương không có O-Ton, không có thẻ thông tin/chú thích hình, và không có cảnh SVG.

---

### Bảng lỗi chi tiết (theo mốc giây trong chương)

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:05` | nhẹ | **Hình lệch phép so sánh (`s001_ch04`):** Lời ví von kỹ thuật viên tháo động cơ máy bay bị lỗi đưa lên bệ thử (*„Bei einem Flugzeug…“*), nhưng hình là tên lửa Atlas V + Starliner đứng trên bệ phóng. (Xếp nhẹ vì 3 s đầu làm nền tên chương và câu chỉ là giả định, không khẳng định tên lửa là máy bay.) | Giữ 2 s đầu cho tên chương hoặc thay trọn cảnh bằng tư liệu thật kỹ thuật viên kiểm tra/tháo động cơ máy bay trên bệ thử (khai `stand_in` nội bộ, không gắn nhãn trên hình). |
| `00:06–00:10` | nhẹ | **Hình quá tối, khó nhận ra chủ thể:** Cảnh Trái Đất nhìn từ quỹ đạo rất tối, tàu chỉ là một chấm đen nhỏ, không thấy rõ mô-đun dịch vụ hay việc thiếu lá chắn nhiệt (*„Servicemodul hat keinen Hitzeschild“*). | Thay bằng góc cận/trung mô-đun dịch vụ Starliner rõ sáng, hoặc gộp vào sa bàn kỹ thuật 3D ở cảnh kế tiếp. |
| `00:11–00:16` | **nặng** | **Sai pha/trạng thái sự kiện (`s003_ch04`):** Lời kể mô-đun dịch vụ tách khỏi khoang trước khi hạ cánh và bốc cháy trong khí quyển (*„trennt es sich von der Kapsel und verglüht“*), nhưng hình lại là Starliner (OFT-2) đang dựng trên tên lửa bên trong nhà lắp ráp trước khi phóng. | Đổi sang tư liệu thật Starliner pha tách mô-đun / tái nhập (có thể kéo đoạn camera hồng ngoại ở `00:17–00:22` về đây nếu cắt sạch chữ góc), hoặc dựng sa bàn kỹ thuật 3D bằng PNG nền trong (9router / ảnh NASA xóa nền, **cấm SVG**). |
| `00:17–00:22` | nhẹ | **Rác HUD nguồn đè logo R & thanh chương + trễ nhịp:** (1) Chữ đo đạc góc phải trên của phim hồng ngoại (`03:56:17.6`, `NARR`, `FOCUS 43.`) nằm trực tiếp **dưới logo R** của kênh; (2) vòng tròn định vị góc dưới trái bị thanh dòng thời gian `Juni 2024` cắt ngang; (3) hình tái nhập/bốc cháy đang xuất hiện trễ (lúc lời đã chuyển sang ý kỹ sư phải tái hiện lỗi trên mặt đất). | Nếu giữ clip này cho `00:11–00:16`, phóng/cắt mạnh (`scale`/crop) để loại hoàn toàn chữ HUD hai góc trên và vòng tròn góc dưới trái. Tại `00:17–00:22`, thay bằng cảnh kỹ sư/bệ thử nghiệm động cơ trên mặt đất. |
| `00:30–00:33` | nhẹ | **Hình rất tối, chưa rõ vật thể:** Nền gần như đen hoàn toàn, chỉ thấy Starliner nhỏ xíu với 3 đèn dẫn đường ở xa khi lời nhắc tới 28 động cơ đẩy nhỏ (*„achtundzwanzig kleine Steuertriebwerke“*). | Thay bằng góc cận cụm vòi đẩy RCS trên mô-đun dịch vụ Starliner (ảnh thật có chuyển động camera hoặc clip lắp ráp rõ nét). |
| `00:34–00:56` | nhẹ | **Lặp chuỗi cảnh cùng góc lắp ráp:** Trong 22 giây dùng tới 4 lát cắt cùng chuỗi cẩu khoang Starliner trong nhà xưởng C3PF (`00:34–00:37`, `00:38–00:43`, `00:48–00:49`, `00:53–00:56`), hơi lặp về thị giác. | Sau khi thay `s007_ch04_b` và `s008_ch04_b`, xen thêm ít nhất 1 góc cận mô-đun dịch vụ / sơ đồ PNG 3D để đổi nhịp. |
| `00:44–00:47` | **nặng** | **LỖI NẶNG v5.9 — Rác chữ đài truyền hình & sai nội dung (`s007_ch04_b`):** Cảnh hai bình luận viên NASA TV cười nói có dải tên/bảng chữ cực lớn (`LEAH CHESHIER / LAUNCH AMERICA / JIM MAY`) chiếm >15% khung, đè trực tiếp lên thân hai người và sát thanh chương. Nội dung hoàn toàn không liên quan tới câu so sánh lực đẩy 20 động cơ lớn mạnh gấp 18 lần động cơ nhỏ. | Loại bỏ hoàn toàn clip này. Thay bằng cảnh cận động cơ/vòi đẩy Starliner sạch chữ nguồn, hoặc sa bàn 3D PNG nền trong so sánh hai nhóm động cơ (chú thích đặt vùng trống phía trên, cách đáy ≥ 180 px, không SVG). |
| `00:50–00:52` | **nặng** | **Sai vật thể (`s008_ch04_b`):** Lời mô tả các hộp chứa vòi đẩy nhô ra ngoài mô-đun dịch vụ (*„Kästen, die außen am Modul hervorstehen“*), nhưng hình là thân tầng đẩy tên lửa **Atlas V** (có chữ `ULA`) và giàn phóng. | Thay bằng cảnh cận mô-đun dịch vụ Starliner nhìn rõ các cụm vỏ hộp vòi đẩy nhô ra ngoài. |
| `00:57–01:04` | **nặng** | **Sai sự kiện, địa điểm, thời điểm (`s055`, ngay điểm `[RẼ]`):** Lời kể cụ thể kỹ thuật viên lắp động cơ lên bệ thử tại bãi thử **White Sands, New Mexico**, nhưng hình (kéo dài 8 s) là cảnh quỹ đạo tối om, lóe sáng ống kính khi Starliner rời ISS ngày 6/9/2024. | Thay bằng tư liệu thử nghiệm động cơ Starliner tại White Sands (tháng 7/2024) hoặc sa bàn kỹ thuật 3D PNG nền trong mô tả động cơ gắn trên bệ thử. |
| `01:05–01:13` | **nặng** | **Sai sự kiện và thời điểm (`s055_p2`):** Lời giải thích chuỗi hàng trăm xung đánh lửa liên tiếp tại White Sands năm 2024 (*„Hunderte Zündimpulse hintereinander“*), nhưng hình (kéo dài 9 s) là một phóng viên mặc vest cầm micro hỏi trong buổi họp báo năm 2025. | Loại bỏ hoàn toàn. Thay bằng tư liệu động cơ trên bệ thử đang đánh lửa theo xung (có thể cắt thêm góc từ chuỗi bệ thử giống `01:19–01:26`) hoặc minh họa kỹ thuật 3D PNG nền trong. |
| `01:14–01:18` | **nặng** | **Ngược sự thật trực tiếp với lời (`s015`):** Lời khẳng định Wilmore và Williams đang chờ kết quả **trên trạm ISS** (*„warten derweil an Bord der Station“*), nhưng hình lại cho thấy cả hai đang ngồi ghế văn phòng mặc áo thun, cầm giấy trong phòng họp/huấn luyện **dưới mặt đất**. | Thay bằng tư liệu Wilmore và Williams sinh hoạt/làm việc thật **bên trong ISS** (tháng 6–7/2024). |
| `01:27–01:30` | **nặng** | **Sai tàu và sai sự kiện (`s013_ch04`):** Lời nói lỗi có thể lặp lại trên mặt đất (*„am Boden wiederholen“*), nhưng hình lại là cảnh phóng tên lửa **SpaceX Falcon 9 / Crew-9** (cầu dẫn trắng LC-39A mù khói). | Thay bằng tư liệu thử động cơ Starliner trên mặt đất tại White Sands (hoặc kéo dài/cắt góc khác của cảnh thử tĩnh ở `01:19–01:26`). |
| `01:31–01:33` | **nặng** | **Sai vật thể & logo nguồn đè logo R (`s131_b`):** (1) Lời chỉ cụ thể nguyên nhân vẫn nằm đâu đó trong cụm „Hundehütte“ (hộp vòi đẩy Starliner), nhưng hình là tay phi hành gia mặc găng EVA đang thao tác trên tấm vỏ/ống ngoài trạm ISS (`S/N 4012`) — gây hiểu nhầm nghiêm trọng (không thể đi bộ ngoài không gian mở „Hundehütte“); (2) góc phải trên còn nguyên **logo NASA** nằm chồng trực tiếp dưới **logo R** của kênh. | Loại bỏ clip EVA này. Thay bằng ảnh/tư liệu kỹ thuật thật chụp đúng cụm „Hundehütte“ trên mô-đun dịch vụ Starliner (cắt sạch logo NASA nếu có), hoặc khung 4 góc HTML/CSS chỉ vào cụm „Hundehütte“ trên ảnh/mô hình 3D PNG. |

*(Lưu ý về sàn tư liệu thật: Tập E012 có ngoại lệ sàn cửa sổ 6 phút là **≥ 65%** cho ch04–ch05, nên ê-kíp có thể dùng 1–2 cảnh sa bàn/minh họa 3D PNG nền trong để vá các lỗ hổng tư liệu như `s003_ch04`, `s055`, `s055_p2` mà vẫn an toàn sàn, miễn **không dùng SVG**.)*

---

### Nhận xét ngắn các mục đạt
- **Chữ trên hình & Logo R:** Tên chương „Beweise, die verglühen“ (`00:00–00:02`) sạch, gọn, không ghi `KAPITEL` hay số chương. Thanh dòng thời gian `Juni 2024 ——— Juli 2024` (`00:04–01:33`) khớp mốc, mảnh và đúng kiểu phim tài liệu. Không có nhãn `Symbolbild`, `KI-Illustration` hay chữ credit/nguồn tự thêm. Logo R hiện liên tục từ `00:00` đến `01:33` (chỉ bị lỗi chồng lên rác chữ/logo nguồn ở `00:17–00:22` và `01:31–01:33` như đã nêu).
- **Âm thanh:** Nhạc nền giữ tốt dưới giọng đọc, không lấn. SFX tiết chế. (Có một tiếng hít nhẹ rất nhỏ ở `~00:29.5` trước *„Das Servicemodul“* và nhạc ở điểm `[RẼ]` `00:57` chuyển nhịp êm thay vì tắt hẳn, không gây khó chịu nên không trừ nặng.)
- **Giọng đọc:** Konrad đọc rõ, tự nhiên, khớp `script.de.md`. Mọi tên riêng/số đã duyệt (`Starliner`, `Calypso`, `18-mal`, `Doghouses`, `White Sands`, `New Mexico`, `Wilmore`, `Williams`) đều đúng, không lặp hay nuốt chữ.

---

### Chấm điểm (thang 100 — `docs/qc-checklist.md`)
| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 7 / 25 | 8/18 cảnh (hơn nửa chương) lệch hình nghiêm trọng |
| Âm thanh | 18 / 20 | Trộn sạch, cân bằng; trừ nhẹ nhịp chuyển `[RẼ]` và hơi hít `00:29.5` |
| Chữ trên hình | 9 / 15 | Tên chương & thanh mốc đạt; trừ rác dải chữ `00:44–00:47`, HUD/logo đè logo R |
| Chuyển động, điểm cắt, không rác tư liệu | 9 / 15 | Không cảnh <1 s, không khung đen; trừ rác đồ họa đài/HUD/logo và lặp cảnh xưởng |
| Đúng thời đại, đúng vật | 3 / 15 | Nhiều cảnh sai hẳn tàu/địa điểm/thời điểm (SpaceX, Atlas V, ISS EVA, họp báo 2025, dưới đất thay vì ISS) |
| Giọng đọc đúng | 10 / 10 | Chuẩn, không lỗi đọc tên/số/năm |
| **Tổng** | **56 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 56; LỖI NẶNG: 8
