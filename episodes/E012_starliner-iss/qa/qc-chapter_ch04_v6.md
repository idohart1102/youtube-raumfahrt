Báo cáo qc-chapter ch04, tập E012 "Beweise, die verglühen". Em chưa xem video hay nghe audio trực tiếp. Em chấm theo 8 tờ khung (mỗi ô 1 giây), bản chép lời Whisper và số đo tiếng.

## Bảng cảnh theo tờ khung

| Giây | Hình | Lời |
|---|---|---|
| 0–6 | Atlas V và Starliner trên bệ phóng (ULA). Tên chương hiện ở giây 0–2 | 0,0–5,6: kỹ thuật viên tháo động cơ máy bay hỏng, đưa lên bệ thử |
| 6–11 | Vành Trái Đất nhìn từ cửa sổ tàu | 6,0–10,5: Servicemodul không có tấm chắn nhiệt |
| 11–22 | Camera bám theo một vật sáng rơi qua mây, có chữ giao diện (HUD) | 10,8–22,5: verglüht … am Boden nachstellen |
| 22–28 | Starliner cận cảnh, đang neo ở ISS | 23,0–29,0: Calypso bleibt angedockt |
| 28–32 | Starliner rất nhỏ, xa, trên nền đen | 30,0–35,2: 28 Steuertriebwerke |
| 32–41 | Nhà xưởng, cẩu khoang tàu | 35,9–40,3: zwölf an der Kapsel |
| 41–47 | Thử nghiệm thoát hiểm trên bệ (pad abort) ở sa mạc | 41,1–47,6: 20 große Triebwerke |
| 47–53 | Khoang Starliner trong xưởng, có công nhân | 47,9–52,8: Kästen, die außen hervorstehen |
| 53–58 | Cận cảnh cụm động cơ trong hộp (doghouse) | 53,2–56,7: Doghouses ✔ |
| 58–61 | Bệ thử ngoài trời ở sa mạc | 56,7–65,1: White Sands, Prüfstand ✔ |
| 61–68, 72–74, 79–86 | Mặt dưới bệ thử, động cơ phụt lửa | Lời về Impulsfolge, Schub bricht ein ✔ |
| 68–72 | Lóe sáng xanh, đốm sáng, không nhận ra vật gì | Hunderte Zündimpulse |
| 74–79 | Suni Williams và hai người đàn ông trong một mô-đun ISS | 74,4–78,3: Wilmore und Williams warten |
| 86–93,8 | Cận khoang Starliner trong xưởng | 86,7–92,1: Ursache … in der Hundehütte |

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0,0–6,0 (s001_ch04) | **nặng** | Câu mở chương nói kỹ thuật viên tháo động cơ máy bay hỏng để đưa lên bệ thử. Hình suốt 6 s là tên lửa Atlas V trên bệ phóng: sai loại vật và sai thao tác. Câu then chốt mở chương mà hình không khớp lời (luật Soi hình 13). Ảnh ghép đã chạm trần 2/2 lượt mà chưa sửa. Cảnh bệ phóng này nhiều khả năng còn trùng tư liệu phóng ở ch03 (chưa kiểm được vì không có ch03). | Đổi sang tư liệu thật cảnh thợ tháo động cơ phản lực ở xưởng bảo dưỡng, hoặc động cơ máy bay trên bệ thử. Khai `stand_in` nội bộ, không thêm nhãn trên hình. |
| 6,0–11,0 | nhẹ | Lời nói Servicemodul không có tấm chắn nhiệt, hình chỉ là vành Trái Đất chung chung. | Thay bằng Starliner nhìn rõ phần Servicemodul phía sau, ví dụ cảnh tàu neo ở ISS hoặc cảnh tách module. |
| 11,0–22,0 | nhẹ | Chữ HUD của camera bám (giờ, độ cao, FOCUS, FOV) nằm dưới và chạm logo R. Đây là lỗi chữ tư liệu nằm dưới logo, chữ giao diện ở mép phải được phóng cắt. Vật sáng trong khung nhiều khả năng là khoang tàu đang hạ xuống (HUD ghi 03:55, gần giờ Calypso đáp tháng 9/2024), không phải Servicemodul đang cháy, nên dễ gây hiểu nhầm với lời "verglüht". Em không chắc vật trong khung là gì. Cảnh dài 11 s, sát ngưỡng chùng. | Phóng cắt khoảng 15–20 % để bỏ HUD phải trên và trái trên. Rút cảnh còn khoảng 6 s, đến 17,0 s. Từ 17,2 s ("Was dort versagt …") đổi sang tư liệu kỹ sư hoặc bệ thử. |
| 28,0–32,0 | nhẹ | Lời nói 28 động cơ điều hướng nhỏ, hình là Starliner chỉ còn một chấm nhỏ, không thấy động cơ nào. | Thay bằng cận cảnh Servicemodul hoặc cụm động cơ. Cũng có thể dời cảnh doghouse (53–58) lên một phần. |
| 47,0–53,0 | nhẹ | Lời tả các hộp nhô ra ngoài module (doghouse), hình là phần trên của khoang tàu, không thấy hộp nào. | Dùng cảnh Servicemodul nhìn từ ngoài, thấy rõ các doghouse. |
| 68,0–72,0 | nhẹ | Lóe sáng xanh trên nền đen, không nhận ra chủ thể. Kéo 4 s, chạm trần cảnh nhòe (luật 10c). | Bỏ cảnh này, kéo dài cảnh bệ thử đang phụt lửa. |
| 61–68 / 72–74 / 79–86 | nhẹ | Cùng một đoạn bệ thử phụt lửa dùng ba lần trong khoảng 25 s, cắt xen nhau. Lặp tư liệu, nhịp chùng. | Giữ một lần dài nhất. Thay hai lần còn lại bằng tư liệu White Sands khác, hoặc cảnh kỹ sư xem số liệu. |
| 74,0–79,0 | nhẹ | Lời gọi tên Wilmore và Williams. Em nhận ra Williams, còn hai người đàn ông thì em không nhận ra ai, không chắc Wilmore có trong khung. | Kiểm lại nguồn clip. Nếu không có Wilmore thì đổi sang clip có cả hai người. |
| 86,0–93,8 | nhẹ | Câu kết chương nói nguyên nhân nằm trong doghouse, hình là phần trên khoang tàu, không có doghouse. Cảnh này cũng trông như bản phóng gần của chính cảnh xưởng ở 47–53 (cùng cờ Mỹ, cùng lan can vàng), tức lặp nguồn. | Kết chương bằng cận cảnh doghouse (dùng phần còn lại của clip 53–58) hoặc bệ thử White Sands. |
| Cả chương | không kiểm được | Không đo được nhạc so với giọng, nhạc có tắt trước cú lật [RẼ] ở 56,7 s không, SFX ra sao. Chương không có tiếng gốc. Số đo tổng: −14,4 LUFS, LRA 2,7 LU, đỉnh thật −1,6 dBFS, đều bình thường. Đoạn im 92,5–93,6 s ở cuối chương là bình thường. | Cần người nghe trực tiếp xác nhận mức nhạc quanh 56,7 s. |

## Những mục đạt

- **Tên chương:** chỉ có tên, không có "KAPITEL" hay số chương, đọc được.
- **Thanh dòng thời gian:** „Juni 2024 ——— Juli 2024“ khớp danh sách, mảnh, không giống slide.
- **Logo R:** có ở mọi khung.
- **Nhãn và cảnh cấm:** không có nhãn Symbolbild, nhãn AI, chữ nguồn, không có SVG hay đồ họa phẳng.
- **Tư liệu thật:** gần như 100 %, trên sàn riêng của tập.
- **Độ dài cảnh:** không thấy cảnh nào dưới 1 s ở mức lấy mẫu 1 giây.
- **Thời đại:** cảnh pad abort 2019 nằm dưới câu tả chung, không khẳng định sự kiện cụ thể, nên chấp nhận được.
- **Lời đọc:** bản chép khớp kịch bản từng câu, không nuốt hay lặp chữ. "Kalypso" chỉ là cách Whisper ghi. Tên đã duyệt (Starliner, Doghouses, White Sands, New Mexico, 18-mal, Wilmore, Williams) không nghe khác hẳn. Âm sắc và trọng âm thì không kiểm được bằng bản chép.

## Điểm (docs/qc-checklist.md, mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời | 14/25 |
| Âm thanh | 17/20 (chưa kiểm được hết) |
| Chữ trên hình | 13/15 |
| Chuyển động, điểm cắt | 11/15 |
| Đúng thời đại, đúng vật | 14/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **78** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 1
