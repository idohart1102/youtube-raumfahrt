Báo cáo qc-chapter, chương ch03 "Ein akzeptiertes Leck" của tập E012 (dài 114,4 s).

**Cách em chấm:** em đã đọc hết 10 tờ khung hình (mỗi ô 1 giây) và bản chép lời có mốc. Âm thanh chỉ chấm được qua số đo: -14,4 LUFS, LRA 3,4 LU, đỉnh thật -1,7 dBFS, không có chỗ im quá 0,8 s. Em không tự nghe được tiếng nên có ba thứ không kiểm được:
- nhạc có lấn giọng không, có tắt dưới tiếng gốc không;
- độ to của SFX;
- âm sắc giọng.

Lời kể trong bản chép khớp đủ từng câu với kịch bản đoạn ch03.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 1:49–1:54 (cảnh mô hình 3D cuối chương) | **nặng** | Đây là câu kết chương: „an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann“. Nhưng hình chỉ là khoang tổ bay (Crew Module, nhìn rõ đáy tấm chắn nhiệt), **không có Servicemodul và không có "doghouse" nào**. Câu then chốt nói một vật, hình là vật khác. Thêm hai điều: (1) ước trên tờ khung, đáy vật chỉ cách đáy khung khoảng 150–165 px, dưới mức 180 px của luật v5.9, cần máy đo lại; (2) tấm chắn nhiệt màu xanh lưới chưa chắc đúng màu vật liệu thật, cần soi "đúng chi tiết" với ảnh tham chiếu. | Thay bằng PNG 3D 9router của **cả** Starliner (CM + Servicemodul), nhìn rõ 4 doghouse, kèm `refs` và bảng màu vật liệu thật. Có thể dùng `callouts` hoặc khung 4 góc để chỉ vào các hộp, không dùng vòng nét đứt. Đặt vật cách đáy ≥ 180 px. |
| 1:45–1:49 | nhẹ | Lúc lời bắt đầu câu kết, hình là cảnh Williams vui vẻ bay qua cửa trạm lúc mới tới. Sắc thái này lệch với câu nói về phần không ai nhìn vào được. | Rút ngắn cảnh này, cho cảnh Servicemodul (hàng trên) vào sớm hơn, khoảng 1:45,5. |
| 1:19–1:26 (ảnh Starliner dưới cực quang) | nhẹ | Lời: „In der ersten Nacht im Orbit…“, tức lúc tàu còn bay một mình. Ảnh chụp từ trên xuống mũi tàu, gần như chắc là chụp từ ISS khi tàu đã ghép trạm, nên sai thời điểm. Người xem thường không nhận ra, và lời không chỉ thẳng vào hình, nên em xếp nhẹ. Vì không có kế hoạch cảnh nên em không chắc đây là s218 hay là ảnh khác. | Đổi sang hình ngoài tàu chụp từ camera của chính Starliner trong ngày 5–6/6/2024. Không có thì dùng PNG 3D Starliner bay tự do (đúng chi tiết), không dùng ảnh đã ghép trạm. |
| 1:26–1:31 (s157, Williams trong khoang) | nhẹ | Lời: „Während der Schlafphase bleiben die Heliumventile geschlossen“. Ảnh Williams đang cười trong cabin, nhiều khả năng chụp sau khi ghép trạm. Sai thời điểm (không phải giờ ngủ trong đêm đầu) và không thể hiện chuyện van. Câu này không phải câu then chốt, nên nhẹ. | Dùng tư liệu cabin Starliner ngày 5/6/2024, hoặc PNG 3D cụm van helium đúng cấu tạo, không dùng SVG. |
| 0:16–0:24 (s108) | nhẹ (gợi ý) | Chủ ngữ của câu là „Die Atlas V“, nên hình Atlas V trên bệ năm 2024 **khớp lời và không sai thời đại**. Em không xếp lỗi nặng như phiếu ảnh ghép. Chỉ là cụm „seit Gordon Cooper, 61 Jahre zuvor“ bị bỏ trống hình. | Tùy chọn: chèn 2–3 s tư liệu Mercury-Atlas 9 (Faith 7, 1963) ngay lúc lời nói tên Cooper, rồi quay lại Atlas V. |
| 0:49–0:54 và 1:00–1:04 | nhẹ | Cùng một cú máy flycam quay bệ phóng được dùng lại hai lần, chỉ cách nhau 6 s. | Đổi cảnh 1:00–1:04 sang tư liệu khác, ví dụ cận cảnh Servicemodul hoặc đội kỹ thuật ở bệ. |
| 1:04–1:10 rồi 1:10–1:18 | nhẹ | Cảnh phóng hiện ở 1:04–1:10 (kèm thẻ thời điểm). Sau đó tiếng gốc o02 („Drei, zwei, eins, Zündung…“) lại nằm trên cảnh tên lửa còn đứng trên bệ, tới khoảng 1:16–1:17 mới cất cánh. Người xem thấy phóng trước rồi mới nghe đếm ngược, tức cú phóng bị chiếu hai lần, ngược thứ tự. | Đặt o02 lên chính cảnh cất cánh, rồi để câu „Einen Tag vor dem Anflug hebt… ab“ lên hình bệ phóng trước khi phóng. Hoặc đảo hai cảnh. |
| 0:24–0:29 („4182“), 0:41–0:49 („4101“) | nhẹ | Số in sẵn của tư liệu gốc (mã camera hay mã cảnh) nằm góc dưới trái, đúng vùng dành cho thẻ chữ. | Phóng cắt hoặc dùng `anchor` để bỏ dải chữ số. |
| 1:11–1:18 (phụ đề o02) | nhẹ | (1) Phụ đề ghi „Atlas fünf“. Đó là cách viết để máy đọc đúng, còn chữ trên hình phải là „Atlas V“. (2) Hộp phụ đề che phần thân dưới tên lửa và khói lúc cất cánh (1:16–1:17). | Sửa chữ thành „Atlas V“. Ở cảnh này, dời hộp phụ đề sang vùng trời bên trái hoặc thu hẹp hộp. |
| 0:32–0:37 | nhẹ | Lời: „ein Bodencomputer stoppt den Countdown“. Hình chỉ là bệ phóng quay chung chung. | Nếu có, dùng tư liệu phòng điều khiển hoặc màn hình đếm ngược ngày 1/6/2024. |

## Những gì đạt
- **Tên chương:** „Ein akzeptiertes Leck“ hiện 0:00–0:03, chỉ có tên, đọc được trên nền sáng.
- **Logo R:** có ở mọi khung em xem.
- **Thanh dòng thời gian:** „Mai 2024 → Juni 2024“ mảnh, gọn, mốc đúng (lần thử đầu tháng 5, phóng 5/6).
- **Thẻ s016_ch03:** „5. Juni 2024 · 10:52 Uhr EDT · SLC-41“ hiện khoảng 1:05–1:09, đúng lúc phóng. Nội dung khớp mốc công khai, có thêm thông tin mới (giờ, bệ phóng), một dòng nhỏ góc dưới trái, không đè phụ đề. Em không có facts.md trong tài liệu nên không đối chiếu được trực tiếp với file đó.
- **Hình khớp lời ở các câu mở chương:** Wilmore lúc nói tuổi (0:00–0:04), Williams (0:05–0:09), cả hai (0:10–0:16).
- **Cảnh:** không có cảnh dưới 1 s, không có cảnh nào trên 12 s. Không có khung đen hay nhiễu băng. Không có SVG.
- **Tỉ lệ tư liệu thật:** em ước trên 80%, đạt sàn riêng của tập (khoảng 75%).

## Không kiểm được bằng tờ khung và bản chép
- Đoạn tiếng gốc o02 (khoảng 1:10–1:19) không có trong bản chép, có thể vì Whisper bỏ qua tiếng Anh. Em không xác nhận được tiếng gốc có rõ không, nhạc có tắt không.
- Whisper chép „Helium-Leg“ (0:38 và 0:49) và „Helium-Lacks“ (1:19). Em không phán được đây là Whisper nghe sai hay giọng đọc sai chữ „Leck“. Cần người nghe lại ba chỗ đó.
- Chữ „Vielen Dank“ ở 1:54,1 nhiều khả năng là Whisper bịa ra khi gặp chỗ lặng hoặc nhạc, vì kịch bản không có câu này. Cần nghe lại xem cuối chương có tiếng lạ không.

## Điểm
| Mục | Điểm |
|---|---|
| Hình khớp lời | 17/25 |
| Âm thanh (chỉ qua số đo) | 16/20 |
| Chữ trên hình | 12/15 |
| Chuyển động, điểm cắt | 12/15 |
| Đúng thời đại, đúng vật | 11/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **77/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 1
