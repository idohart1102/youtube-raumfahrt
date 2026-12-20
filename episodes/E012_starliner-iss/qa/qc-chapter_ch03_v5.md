# Báo cáo qc-chapter: E012 chương ch03 „Ein akzeptiertes Leck“ (114,4 s)

**Cách chấm:** em xem hết 10 tờ khung (mỗi giây 1 khung) và đọc bản chép lời có mốc. Điểm cắt lấy bằng ffprobe (lọc đổi cảnh), có 22 điểm. Em không nghe trực tiếp được audio.mp3, nên phần trộn âm chỉ chấm qua số đo: −14,4 LUFS, LRA 3,4 LU, đỉnh −1,7 dBFS. Lời đọc khớp đủ đoạn ch03 trong script.de.md, không thiếu hay thừa câu.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 38,2–41,5 s | **nặng** | Hình không khớp lời ở câu then chốt của chương. Lời nói „Nach dem ersten Abbruch entdecken die Teams … ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk“ (38,0–45,5 s). Hình lại là buổi tập trên mô hình cửa ISS („ISS EV Hatch“, „ZVEZDA“) dài 1,6 s, rồi phòng mô phỏng có màn hình 1,7 s. Không cảnh nào nói về rò helium hay mô-đun dịch vụ. Đây là câu đặt tên cho chương. | Thay cả 3,3 s bằng tư liệu thật mô-đun dịch vụ Starliner hoặc vùng cụm động cơ (doghouse) của tàu CFT, ví dụ ảnh xưởng hoặc bệ phóng tháng 5/2024 có máy đẩy. Không có thì cho cảnh cận Starliner trên tên lửa (41,5 s) bắt đầu sớm hơn, từ 38,0 s. |
| 105,5–114,4 s | **nặng** | Câu kết chương không khớp hình. Lời: „Calypso hat angedockt, und an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann.“ Hình: khoang Starliner có hiệu ứng vệt sao và nhòe phóng tâm, trông như đang lao vút (105,5–109 s). Sau đó là ảnh Starliner nền đèn thành phố bị nhòe mạnh (109–114,4 s). Người xem thấy tàu đang bay chứ không thấy tàu đã ghép, và không thấy „vier Kästen“, là vật chốt kết chương kiểu (a). Nền nhòe kéo dài khoảng 9 s, quá mức 4 s cho cảnh nhòe. Nếu cảnh 105,5 s là ảnh dựng (render) thì càng không hợp chữ „angedockt“. | Thay bằng ảnh thật Starliner đang ghép ở Harmony, chụp từ ISS, có thấy mô-đun dịch vụ. Cho máy đẩy chậm vào vùng doghouse. Bỏ hiệu ứng vệt sao và nhòe phóng tâm. |
| 65–68,4 s | **nặng** (LỖI NẶNG v5.9) | Thẻ mốc „5. Juni 2024 · 10:52 Uhr EDT · SLC-41“ đúng nội dung. Nhưng mép phải của thẻ (đoạn „SLC-41“) chạm rồi đè lên cột lửa và thân dưới tên lửa đang lên, rõ nhất ở giây 66–68. Tên lửa nằm giữa-trái khung, đúng chỗ thẻ góc dưới trái. | Lật hoặc dời khung cảnh phóng để tên lửa sang phải khoảng 1/3 khung. Hoặc cho thẻ hiện ở 64,3–65 s, khi cột lửa còn thấp và nằm ngoài vùng thẻ. Hoặc rút gọn thẻ còn „5. Juni 2024 · SLC-41“ để mép phải dừng trước x ≈ 180 px. |
| 70,5–80 s | nhẹ | Thứ tự hình bị ngược. Cảnh phóng đã chiếu ở 64–70 s, sau đó tiếng gốc o02 đếm ngược „Drei, zwei, eins, Zündung – und Start“ lại phát trên cảnh tên lửa còn đứng trên bệ (9,6 s). Thời gian như quay lùi. Thêm nữa, khối phụ đề che đúng chân tên lửa lúc khói đánh lửa bùng lên (76–77 s). | Đặt o02 trước cảnh phóng, rồi cắt sang cảnh rời bệ đúng chữ „Start“. Hoặc cho o02 phát ngay trên cảnh phóng. Dời khối phụ đề lên cao, hoặc chọn góc máy có chân tên lửa nằm trên vùng phụ đề. |
| 71–78 s | nhẹ | Phụ đề ghi „Atlas fünf“ bằng chữ, trong khi chữ viết đúng là „Atlas V“ (cách đọc thì đúng, nhưng phụ đề là văn viết). Dòng người nói „Lauren Brennecke · 2024“ thiếu vai trò, người xem Đức không biết người này là ai. | Sửa phụ đề thành „… und Start von Starliner und Atlas V!“. Dòng tên đổi thành „Lauren Brennecke, NASA-Kommentatorin · 5. Juni 2024“. |
| 49,1–54,4 s và 60,3–64,3 s | nhẹ | Cùng một cú máy từ trên cao nhìn xuống tên lửa và bãi xe dùng hai lần, cách nhau khoảng 6 s. | Thay lần thứ hai (60,3–64,3 s) bằng cú máy khác, ví dụ cảnh bệ phóng sáng 5/6 hoặc tổ bay đi ra. |
| 24,1–28,9 s; 41,5–49,1 s | nhẹ | Có số in sẵn trong tư liệu ở góc dưới trái („◢4182“, „◢4101“), giống mã camera hay bộ đếm của băng phát trực tiếp. Đây là rác tư liệu. | Phóng cắt khoảng 110%, hoặc neo khung (anchor) lệch lên phải để mất dòng số. |
| 80–85,9 s | nhẹ | (s218) Ảnh Starliner có cực quang, đặt dưới câu „In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf“. Nhiều khả năng ảnh chụp lúc tàu đã ghép ISS. Trong khung chỉ thấy mũi khoang và cực quang, không thấy ISS, nên người xem không bị dẫn sai rõ. Vì vậy em xếp nhẹ. Nếu kế hoạch không khai stand_in thì phải khai. | Khai `stand_in` (không gắn nhãn). Tốt hơn là dùng tư liệu đêm 5–6/6/2024 trước khi ghép. |
| 85,9–91,7 s | nhẹ | (s157) Ảnh Suni Williams cười trong khoang Starliner, chụp lúc đã ghép, đặt dưới câu „Während der Schlafphase bleiben die Heliumventile geschlossen“. Câu này không phải câu then chốt. Đúng người và đúng tàu, nhưng sai thời điểm, và sắc thái tươi cười chưa hợp với câu kỹ thuật đáng lo. | Khai `stand_in`, hoặc thay bằng tư liệu đúng giai đoạn bay 5–6/6, hoặc minh họa van helium bằng PNG 3D có màu vật liệu. |
| 28,1–35,5 s | nhẹ | Câu „Beim ersten Versuch summt ein Ventil an der Oberstufe“ (28,1–32 s) rơi vào cảnh tên lửa trên bệ chụp từ xa. Cảnh cận động cơ tầng trên (24,1–28,9 s) lại hiện trước đó, dưới câu „Zwei Anläufe brechen ab“. Hình lệch lời khoảng 4 s. | Dời cảnh động cơ tầng trên sang 28,1–32 s. Để cảnh bệ phóng dưới câu „Zwei Anläufe…“. |
| 0:38–0:54 và 1:19 (giọng) | nhẹ, cần nghe lại | Whisper chép „Leck“ thành „Leg“ ở 38–45 s và 49–54 s, thành „Lacks“ ở 79–84 s. Những lần khác vẫn ra „Leck“. Có thể âm cuối „-ck“ bị đọc mềm, không đều giữa các lần. Em không nghe trực tiếp được nên chưa kết luận. | Nghe lại 3 chỗ này. Nếu âm cuối mềm thì thêm „Leck“ và „Heliumleck“ vào lexicon, hoặc tạo lại các đoạn giọng đó. |
| 69,7–79,1 s | ghi chú (không kiểm được) | Whisper không chép được chữ nào của o02 (tiếng Anh, khoảng 9,4 s). Không biết là tiếng gốc nhỏ hay chỉ do Whisper đang ở chế độ tiếng Đức. Bằng số đo, em không kiểm được nhạc có tắt dưới tiếng gốc (mute_music: true) hay có lấn giọng không. | Người có tai nghe kiểm: o02 nghe rõ, nhạc tắt hẳn ở 69,7–79,1 s. |
| 114,1 s | ghi chú | Whisper chép „Vielen Dank.“ ở cuối (114,1–114,3 s), không có trong kịch bản. Nhiều khả năng Whisper bịa ra trên nền nhạc. Nếu là tiếng thật thì là lỗi. | Nghe lại 0,5 s cuối. |

## Đã soi, không lỗi
- **Tên chương** „Ein akzeptiertes Leck“: chỉ có tên, không „KAPITEL“, không số chương, đọc rõ, không đè chủ thể.
- **Thanh dòng thời gian** „Mai 2024 —— Juni 2024“: mảnh, chạy từ sau tên chương, đúng hai mốc được giao.
- **Logo R:** có ở mọi khung.
- **Đồ họa:** không thấy SVG hay hình phẳng, không vòng nét đứt, không nhãn Symbolbild hay nhãn AI.
- **Thẻ mốc:** nội dung khớp sự thật (phóng CFT ngày 5/6/2024, 10:52 EDT, SLC-41) và mang thông tin mới. Lỗi duy nhất là vị trí, đã ghi ở bảng trên.
- **Độ dài cảnh:** không cảnh nào dưới 1 s. Có 2 cảnh dưới 2 s liền nhau (38,2–41,5 s), chưa vượt giới hạn 3.
- **s108 (Atlas V và Gordon Cooper, 15,6–21 s):** em không coi là lỗi. Chủ ngữ của câu là „Die Atlas V unter ihnen“, nên hình Atlas V năm 2024 là đúng vật, đúng thời đại. Gordon Cooper chỉ là mốc so sánh. Nếu muốn hình phong phú hơn, có thể chèn 2 s tư liệu Mercury-Atlas 9 năm 1963 ngay lúc nói „seit Gordon Cooper“.
- **Tỉ lệ tư liệu thật:** gần như toàn bộ chương là video hoặc ảnh thật, vượt sàn riêng của tập.

## Điểm theo docs/qc-checklist.md mục Chương

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 11/25 |
| Âm thanh (phần lớn không kiểm được bằng tai, phụ đề có lỗi nhẹ) | 16/20 |
| Chữ trên hình (thẻ đè cột lửa, phụ đề) | 8/15 |
| Chuyển động, điểm cắt, rác tư liệu | 9/15 |
| Đúng thời đại, đúng vật | 11/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **64/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 64; LỖI NẶNG: 3
