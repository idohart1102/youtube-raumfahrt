Báo cáo chấm chương ch04 của Sếp ở dưới.

# QC chương ch04 „Beweise, die verglühen“ (E012), lượt chấm qc-chapter

**Đã kiểm gì:** em đọc hết 8 tờ khung hình (0–93,8 s, mỗi giây 1 khung) và bản chép lời Whisper, rồi xem số đo tiếng. Em không nghe trực tiếp được nên các mục sau **không kiểm được bằng tờ khung/bản chép**: nhạc có lấn giọng không, nhạc có tắt trước cú lật không, mức SFX, âm sắc giọng. Cảnh hay chớp ngắn dưới 1 s cũng có thể lọt giữa hai khung lấy mẫu.

**Bảng cảnh dựng lại từ tờ khung:**

| Mốc | Hình |
|---|---|
| 0–6 | Starliner cập ISS, ống kính mắt cá, tên chương ở 0–3 s |
| 6–11 | Khoang Starliner treo trong xưởng, thấy đáy tấm chắn nhiệt |
| 11–17 | Ghép khoang với Servicemodul, có công nhân |
| 17–22 | Camera hồng ngoại bám quả cầu lửa khi vào khí quyển, có chữ HUD |
| 23–30 | Starliner đang cập trạm, Trái Đất bên dưới |
| 30–36 | Nền gần như đen, một chấm vật thể nhỏ có đèn đỏ/xanh |
| 36–41 | Toàn cảnh xưởng, khoang treo trên Servicemodul |
| 41–47 | Sa mạc, tên lửa thoát hiểm phụt lửa (giống vụ thử thoát hiểm trên bệ ở White Sands, 2019) |
| 47–53 | Cận Servicemodul, thấy hộp Doghouse |
| 53–58 | Cụm động cơ trên giá thử |
| 58–61 | White Sands lúc chạng vạng: khoang đã đáp, có xe thu hồi |
| 61–68 | Buồng thử, động cơ phụt lửa |
| 68–72 | Khung xanh, lóa sáng |
| 72–74 | Buồng thử (lần 2) |
| 74–78 | Phi hành đoàn trong ISS |
| 79–86 | Buồng thử (lần 3) |
| 86–93 | Khoang trên Servicemodul trong xưởng, có cờ Mỹ |

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 58–61 | **nặng** | Ở câu RẼ „Auf dem NASA-Testgelände White Sands … spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand“, hình là khoang Starliner **đã đáp** ở White Sands, có xe thu hồi. Đó là sự kiện tháng 9/2024, chương ch06 mới kể tới. Lời nói giá thử động cơ, hình lại là khoang đã về. Cảnh này sai thời điểm (ngoài thanh Juni → Juli 2024), làm lộ đoạn sau và có thể khiến người xem tưởng Calypso đã về. Trả lời 3 câu hỏi bắt buộc: đúng vật? không; đúng thời điểm? không. | Thay bằng cảnh khu thử WSTF hoặc giá thử động cơ (có thể kéo dài đoạn buồng thử từ 61 s lên sớm), hoặc ảnh WSTF không có khoang. Bỏ cảnh khoang đã đáp khỏi ch04. |
| 74–78 | **nặng (chờ xác minh)** | Câu gọi tên „Wilmore und Williams warten derweil an Bord der Station“, nhưng em **không nhận ra người** trong khung. Người phụ nữ tóc xoăn dày không giống Suni Williams (tóc thẳng). Hai người đàn ông đều quay lưng hoặc nghiêng mặt, không nhận ra ai là Wilmore. Theo luật 13, không được cho ĐẠT im lặng. | Đối chiếu mã nguồn clip. Nếu không phải Wilmore và Williams thì thay bằng cảnh xác thực hai người này trên ISS mùa hè 2024 (NASA có nhiều cảnh CFT trong trạm). |
| 6–11 | nhẹ | Lời nói „das Servicemodul hat keinen Hitzeschild“, nhưng hình cận **đáy tấm chắn nhiệt của khoang**. Người xem thấy đúng một tấm chắn nhiệt ngay lúc nghe „không có tấm chắn nhiệt“, dễ hiểu ngược. | Đổi sang cảnh Servicemodul (ví dụ đoạn cận 47–53 hoặc 86–93), hoặc dời cảnh đáy khoang sang câu kế „trennt es sich von der Kapsel“. |
| 10,8–22 | nhẹ | „verglüht in der Atmosphäre“ bắt đầu ở 10,8 s nhưng quả cầu lửa đến 17 s mới hiện, trễ khoảng 6 s. Theo giờ trên HUD (03:56 UTC), đây gần như chắc là **khoang Calypso** lúc về tháng 9/2024, tức vật sống sót chứ không phải Servicemodul cháy. | Dời cảnh hồng ngoại lên khoảng 11 s cho khớp chữ „verglüht“. Nếu có thì dùng cảnh Servicemodul tách ra hoặc cháy. Không có thì giữ, nhưng cắt sao cho không đọc được giờ trên HUD. |
| 17–22 | nhẹ | Chữ HUD của phim nguồn („ARR4,271 MSL“, „FOCUS“, „CI“, „HDR“) nằm ngay dưới logo R, vi phạm luật chữ tư liệu dưới logo. Thêm khối chữ HUD và ô ngắm ở góc trái dưới. | Phóng to và cắt, hoặc `anchor` lệch xuống-trái để bỏ khối HUD góc phải trên. |
| 30–36 | nhẹ | 6 s gần như nền đen, chỉ có một chấm vật thể nhỏ, dưới câu „28 kleine Steuertriebwerke“. Không thấy động cơ nào. Cảnh nhòe hoặc không rõ chủ thể này vượt trần 4 s. | Thay bằng cận Servicemodul hoặc Doghouse thấy rõ các đầu phun (RCS), hoặc rút còn ≤ 3 s. |
| 41–47 | nhẹ | Câu „zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines“ đi với cảnh động cơ thoát hiểm phụt lửa (vụ thử thoát hiểm 2019). Đó là loại động cơ khác và mạnh hơn nhiều, làm sai cảm nhận về con số. Cảnh này còn quay ở White Sands, dễ lẫn với câu RẼ ngay sau. | Đổi sang cảnh động cơ OMAC hoặc Servicemodul. Nếu giữ thì khai `stand_in` và cắt ngắn. |
| 6–11 / 36–41 | nhẹ | Hai cảnh cùng một sự kiện cẩu khoang trong xưởng, cùng cờ Mỹ, cùng cần cẩu vàng. Có thể là cùng một đoạn tư liệu dùng lại. | Thay một trong hai cảnh, ví dụ 36–41 bằng cảnh khác về khoang hoặc động cơ của khoang. |
| 61–86 | nhẹ | Cùng một đoạn phim buồng thử dùng 3 lần (61–68, 72–74, 79–86). Cắt xen có chủ ý nhưng lặp hình. Cú chèn 72–74 chỉ khoảng 2 s và trùng hình với 61–68. | Bỏ cú chèn 72–74 (cho cảnh lóa 68–72 nối thẳng sang cảnh phi hành đoàn), hoặc dùng góc máy khác của vụ thử WSTF. |
| 68–72 | nhẹ | Khung xanh lóa sáng, khó nhận ra chủ thể. Nếu là camera của Starliner lúc tiếp cận thì người xem không hiểu. | Thay bằng cảnh ngoài trạm lúc Starliner tiếp cận (6/6/2024), hoặc rút ngắn. |
| 56,7 (RẼ) | nhẹ (chưa kiểm được) | Theo mốc Whisper, giữa „Hundehütten“ và câu RẼ không có quãng nghỉ (56,7 → 56,7). Em không nghe được nên không biết nhạc có hạ hoặc tắt trước cú lật không. | Nghe lại. Nếu liền thì chèn khoảng 0,5 s nghỉ và hạ nhạc trước câu RẼ. |

**Các phần đã đạt:**
- **Chữ trên hình:**
  - Tên chương chỉ có tên, không có „KAPITEL“ hay số chương, đọc được, không nằm trong dải 40 px đáy.
  - Thanh dòng thời gian „Juni 2024 ——— Juli 2024“ mảnh, đúng mốc, không giống slide.
  - Không có thẻ hay chú thích nào (đúng kế hoạch).
- **Logo R:** có ở mọi khung.
- **Luật hình:** không có SVG hay sa bàn, không có nhãn Symbolbild hay nhãn AI.
- **Nhịp cắt:** không cảnh nào dưới 2 s theo tờ khung, không cảnh nào trên 12 s.
- **Tư liệu thật:** khoảng 100%, trên sàn 65%.
- **Khớp lời tốt:** Doghouse/Hundehütten (47,9 s và 53,2 s), Calypso vẫn cập trạm (23 s), „Sie feuern es“ (65,5 s), đoạn kết về Doghouse (86 s).
- **Giọng (qua bản chép):** đủ chữ, khớp kịch bản, không lặp hay nuốt chữ. „18-mal“, „Doghouses“, „White Sands“, „New Mexico“, „Calypso“ khớp danh sách đã duyệt.
- **Số đo tiếng:** -14,4 LUFS, LRA 2,7 LU, đỉnh thật -1,6 dBFS, đều ổn. Đoạn im 92,5–93,6 s là đuôi chương.

**Điểm (docs/qc-checklist.md, mục Chương):**

| Mục | Điểm |
|---|---|
| Hình khớp lời | 13/25 |
| Âm thanh (phần lớn chưa kiểm được) | 17/20 |
| Chữ trên hình | 14/15 |
| Chuyển động, điểm cắt | 12/15 |
| Đúng thời đại, đúng vật | 11/15 |
| Giọng | 9/10 |
| **Tổng** | **76/100** |

Lỗi ở 74–78 em đã tính vào số lỗi nặng; nếu đối chiếu nguồn ra đúng Wilmore và Williams thì gỡ lỗi này. Chương vẫn KHÔNG ĐẠT vì còn lỗi nặng ở 58–61.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 76; LỖI NẶNG: 2
