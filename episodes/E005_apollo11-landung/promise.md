# E005 – Phiếu lời hứa (dong-goi gđ 1)
Đề: Apollo 11 – 12 phút hạ cánh cuối, báo động 1202/1201, Steve Bales, Jack Garman. Sếp duyệt chủ đề 2026-12-06 (phiếu #1, `research/phieu-de-2026-12-06.md` trên nhánh `idohart1102/raumfahrt-lo-de-tap`). Nhóm độ dài 22-26 phút. Bộ áo `raumzeugen`.

## 1. Góc kể
Ca xử lý sự cố thời gian thực: 12 phút hạ cánh (PDI → chạm đất), 5 báo động chương trình (1202 ×4, 1201 ×1), quyết định GO của Steve Bales (GUIDO, 26 tuổi) dựa trên tờ danh sách viết tay của Jack Garman (24 tuổi), nguyên nhân radar hẹn gặp, Armstrong lái tay qua bãi đá West Crater, gọi 60/30 giây nhiên liệu. Lời hứa: người xem hiểu vì sao bước chân đầu tiên suýt không có và ai đã quyết trong vài giây.

## 2. Tiêu đề (skill dat-tieu-de)
- **Nhánh A**. Credit lúc kiểm: 794 (add-on). Ước cần ≈ 60-90; đã dùng 85 (2 outliers + 2 search + 13 score_title).
- Tham số: LANG de, REGION DE, MIN_VIEWS 100000. Keyword: `Apollo 11 Mondlandung` (outliers, viewCount), `Mondlandung NASA Raumfahrt Doku` (outliers, breakout — kết quả lạc ngách, bỏ), search `Apollo 11 Mondlandung Doku` (viewCount, long), search `Apollo 11 Landung Alarm 1202 Computer Armstrong`.
- Nhận xét: outliers tiếng Đức (6 tháng) toàn tin tức/thời tiết → dùng search toàn thời gian. Video tiếng Đức đúng góc 1202 đều dưới 5k view (Ingenieurswerk 3,1k; Alex Pavlenko 1,5k): góc còn trống ở tiếng Đức.

### Bảng video mẫu (≥ 100k, tiếng Đức, dài)
| Tiêu đề | Nghĩa | Kênh | Theo dõi | View | Breakout | Link |
|---|---|---|---|---|---|---|
| Das Apollo 13 Desaster | Thảm họa Apollo 13 | vince | 332K | 750K | 1,9x | https://www.youtube.com/watch?v=c2tlgRikIjs |
| Neil Armstrong und Co.: Sie kamen niemals zurück - Das Leben der Mondgänger nach dem Ruhm | Armstrong và đồng đội: họ không bao giờ trở lại | Killroy McKnallski | 3,8K | 715K | ước 188x | https://www.youtube.com/watch?v=ujVlOuiHx4g |
| Die letzte Mondlandung: Apollo 17 | Lần đổ bộ Mặt Trăng cuối cùng: Apollo 17 | Timeline Deutschland | 189K | 231K | ước 1,2x | https://www.youtube.com/watch?v=EPqyy8Ctn7s |
| Als keiner schlafen wollte – Die Mondlandung von Apollo 11 1969 | Khi không ai muốn đi ngủ – cuộc đổ bộ của Apollo 11 | Peter Stolz (bản 3sat) | 628 | 185K | ước 295x | https://www.youtube.com/watch?v=sGznJUSjd9w |
| Mond-Missionen: Darum kehren wir nicht zurück | Sứ mệnh Mặt Trăng: vì sao ta không quay lại | Real Stories Deutschland | 342K | 179K | 14,2x | https://www.youtube.com/watch?v=N3a-siegs6E |
| (EN, tham khảo đề) Before She Died, This Apollo 11 Engineer Confirmed What Really Happened During the Landing | Kỹ sư Apollo 11 xác nhận điều xảy ra lúc hạ cánh | New Discovery | 69K | 240K | 64,8x | https://www.youtube.com/watch?v=OsI3Vzl7vgM |
Thương hiệu lớn (WELT Spacetime 2,6M; Terra X; SWR Duke 212K; ARTE) chỉ tham khảo.

### Khung rút ra
1. Người cụ thể + điều lạ có thật về họ (Killroy; EN New Discovery) → K3.
2. Số phút/giây quyết định (EN „30 seconds from Death“) → K1.
3. So sánh nhất „Die erste/letzte Mondlandung“ + chi tiết (Timeline) → khung tự do.
4. Cảnh con người + gạch ngang (3sat) → K10/K4.

### Nháp và điểm (check_title ĐẠT trừ chỗ ghi)
| # | Tiêu đề | Nghĩa | Khuôn | vidIQ |
|---|---|---|---|---|
| 1 | Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte | Apollo 11: chàng trai 26 tuổi đã nói „Go“ dù có báo động | K3 | **83** |
| 2 | Apollo 11: Wie ein 26-Jähriger die erste Mondlandung rettete | Apollo 11: một người 26 tuổi đã cứu lần đổ bộ đầu tiên như thế nào | K3 | **83** |
| 3 | Apollo 11: 12 Minuten, die über die erste Mondlandung entschieden | 12 phút quyết định lần đổ bộ đầu tiên | K1 | **82** |
| 4 | Neil Armstrong landete trotz Alarm – dank eines 26-Jährigen in Houston | Armstrong hạ cánh dù có báo động – nhờ một người 26 tuổi ở Houston | K3 | 82 |
| 5 | Die erste Mondlandung – und plötzlich schlug der Computer Alarm | Lần đổ bộ đầu tiên – và đột nhiên máy tính báo động | K10 | 82 |
| 6 | Apollo 11: Die letzten 12 Minuten vor der ersten Mondlandung | 12 phút cuối trước lần đổ bộ đầu tiên | K2 | 81 |
| 7 | Die erste Mondlandung: 5 Computer-Alarme in 12 Minuten | 5 báo động máy tính trong 12 phút | K1 biến thể | 81 |
| 8 | Apollo 11: Die Mondlandung hing an einem 26-Jährigen | Cuộc đổ bộ phụ thuộc vào một người 26 tuổi | K3 | 81 |
| 9 | Apollo 11: Der Computer schlug Alarm – und ein 26-Jähriger sagte „Go“ | Máy tính báo động – và một người 26 tuổi nói „Go“ | K3/K10 | 80 |
| 10 | Apollo 11: Der Alarm, den an Bord niemand verstand | Báo động mà trên tàu không ai hiểu | K3 | 80 |
| 11 | Die erste Mondlandung hing an einem Zettel mit Fehlercodes | Lần đổ bộ đầu tiên treo trên một tờ giấy ghi mã lỗi | K3 | 79 |
| 12 | Mondlandung 1969: Der Alarm, den keiner an Bord verstand | | K3 | 79 |
| 13 | Apollo 11 1969: Anflug auf den Mond – dann meldete der Computer 1202 | | K10 | 77 |
| 14 | Apollo 11: Alarm im Landeanflug – gerettet durch einen Zettel | | K4 | 76 |
Đã chạy 2 vòng viết thêm theo skill; không nháp nào đạt 85 → trình top 3 hiện có.

### Độ chính xác
- Steve Bales sinh 07/10/1942 (Wikipedia „Steve Bales“) → 26 tuổi ngày 20/07/1969: **đúng**. Ghi vào `facts.md`.
- Jack Garman sinh 11/09/1944 (Wikipedia „Jack Garman“) → 24 tuổi; NASA có chỗ ghi 25. Không dùng tuổi Garman trong tiêu đề.
- „rettete“ (đã cứu) ở #2 là cách nói mạnh: quyết định GO là của Bales với sự hỗ trợ của Garman và quy trình của cả đội; NASA viết Garman „ngăn một lần hủy“. Ít chính xác hơn #1.
- Bales không nhận Huân chương Tự do riêng: ông thay mặt đội điều khiển nhận giải thưởng nhóm (cần kiểm thêm trong facts).

### Đề xuất
**#1 K3 „Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“ (83)** — đúng sự thật đã kiểm, khung người cụ thể thắng ở mẫu, ngắn 53 ký tự, „Apollo 11“ ở đầu.

Trạng thái: **Sếp chọn A** (2026-12-06, qua MrBeast): „Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“. vidIQ 83 (dưới mục tiêu 85, đã ghi rõ khi trình).

## 3. Ý thumbnail (skill tao-thumbnail, luật v5.2-v5.4)
- Tập ngay trước cùng kênh (E002) dùng biến thể C; E005 dùng A và B, khác C.
- **PA1, biến thể A (vật thể)**: bàn phím DSKY thật của máy tính Apollo (I13, NASA PD), chữ „MONDLANDUNG / ALARM / 1202“ (Cuộc đổ bộ Mặt Trăng / Báo động / 1202), 3 từ, có từ khóa chủ đề Mondlandung, đạt phép thử 1 giây; không ô nhãn thời điểm. vidIQ 83.
- **PA2, biến thể B (con người)**: cận mặt Gene Kranz ở Houston 1969 (F05, NASA JSC PD), chữ „HOUSTON: ABBRUCH ODER WEITER?“ (Houston: hủy bỏ hay tiếp tục?), 4 từ, có từ khóa Houston; người trong ảnh đặt ở phòng điều khiển, không gợi là người 26 tuổi. vidIQ 86.
- Ngoài từ khóa chủ đề, chữ thumbnail không lặp chữ tiêu đề; không logo, không chữ nguồn, không nhãn AI.
- Cả 2 qua GPT và Carbon (qc-thumbnail v5 ĐẠT 89); thumb-offer đã ghi; giao kho cả 2, Sếp chọn khi đăng (v5.4).
- Con số tiêu đề trong 60 giây đầu: „Er ist 26 Jahre alt“ ở giây 49 của bản dựng.
