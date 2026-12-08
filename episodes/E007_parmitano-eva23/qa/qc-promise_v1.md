Báo cáo chấm phiếu lời hứa tập **E007 (`parmitano-eva23`)** (đóng gói giai đoạn 1), đối chiếu trực tiếp với `docs/title-thumbnail-rules.md`, [so-dong-goi.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/research/so-dong-goi.md) và [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md).

### Bảng kiểm tra
| Mục | Mức | Lỗi | Sửa thành |
|---|---|---|---|
| Góc kể (mục 0) | Đạt | Không. Đạt đồng thời điều kiện 1 (tên neo lớn „ISS“) và điều kiện 2 (móc DACH gắn biến cố: EAC Köln, Gerst EVA-27, Maurer EVA-80); không trùng đề Sternenakte. | – |
| Tiêu đề – Luật cứng 2.1 | Đạt | Không. „An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser“ dài 63 ký tự (45–70), „ISS“ ở vị trí 8–10 (trong 40 ký tự đầu), không dấu „\|“, không từ cấm, chỉ viết tắt „ISS“ in hoa, gạch ngang „ – “ và chính tả Đức tự nhiên, không người chết/Quốc xã. Ngoại lệ thiếu tên riêng „Luca Parmitano“ đã được Sếp duyệt 2026-12-08 và có đủ 4 biện pháp bù. | – |
| Khuôn tiêu đề & xoay vòng (2.2, 2.5) | Đạt | Không. Khuôn „ngoài bảng (Sếp duyệt)“ đã ghi sổ đóng gói (2026-12-08), không lặp 2 tập gần nhất cùng kênh `raumzeugen` (E004 = K3, E005 = K3), không lặp dấu „\|“, không dùng „wirklich“. | – |
| Con số trong tiêu đề (2.1 điểm 3) | Đạt | Không. „1,5 Litern“ khớp `facts.md` F36 (MIB 2014, ICES 2015), đã cam kết trả trong 60 giây đầu và dùng dạng „rund anderthalb Liter“ / „bis zu 1,5 Liter“. | – |
| Ý thumbnail – Xoay vòng & bố cục (3.4, 3.6) | Nhẹ | Hiện sổ đóng gói mới tới E005 (bố cục A) nên PA1 (B) và PA2 (C) hợp lệ; tuy nhiên E006 chưa có dòng trong `so-dong-goi.md` ở nhánh này. Ngoài ra, ghi chú cho phép dùng ảnh EVA-22 (I05/I07) ở PA1 có rủi ro cấn luật 3.6 điểm 5.3 (đúng lúc/đúng sự kiện). | Trước khi dựng gđ 2, kiểm lại dòng E006 trên sổ đóng gói để tránh trùng bố cục; giữ cứng chủ thể PA1 là ảnh thật EVA-23 (I01–I04), bỏ phương án dùng ảnh EVA-22. |
| Ý thumbnail – Chữ & tiếng Đức (2.3, 3.1) | Nhẹ | Hai phương án chính („WASSER IM HELM. BLIND.“ và „RAUMANZUG: 8 LÖCHER VERSTOPFT“) đều ≤ 6 từ, tiếng Đức tự nhiên, đúng phép thử 1 giây, không mã kỹ thuật trơ, „8“ khớp F39. Tuy nhiên: (1) phương án dự phòng PA2 dùng từ „RAUMHELM“ ít tự nhiên trong tiếng Đức phổ thông hơn „HELM“ / „ASTRONAUTENHELM“ (lại lặp số „1,5 Liter“ của tiêu đề); (2) câu lệnh gợi ý `check_title.py` ở mục 3 viết `--topic "Wasser im Helm"` thay vì danh sách phân tách bằng dấu phẩy theo mục 2.3. | Nếu phải dùng dự phòng PA2, đổi „RAUMHELM“ thành „HELM“ hoặc „ASTRONAUTENHELM“ (hoặc đổi góc chữ để không lặp „1,5 Liter“); dùng cú pháp `--topic "Wasser,Helm"` khi chạy `check_title.py` ở gđ 2. |

### Ghi nhận thêm
- Mọi mục cốt lõi của đóng gói giai đoạn 1 (góc kể, tiêu đề, nguồn con số, xoay vòng khuôn/bố cục, 2 phương án thumbnail khác hướng rõ theo luật v5.7, đánh giá sàn tư liệu ≥ 75%) đều đạt và nhất quán giữa `promise.md`, `brief.md` và `facts.md`.
- Chỉ có 2 lưu ý nhẹ để người chạy máy xử lý khi sang giai đoạn 2, không chặn bước viết kịch bản.

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0.
