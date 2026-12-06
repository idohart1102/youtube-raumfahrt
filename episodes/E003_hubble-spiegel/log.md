# Nhật ký tập E003: Hubble: gương mài sai và chuyến sửa STS-61 (12/1993)
Ghi theo thứ tự thời gian: quyết định, kết quả máy kiểm, ngoại lệ Opus cho, lý do dùng model dự phòng.

- 2026-12-06T10:02:16 mở tập E003 (Hubble: gương mài sai và chuyến sửa STS-61 (12/1993)); Sếp chọn đề
- 2026-12-06T10:20 MrBeast sửa: Sếp mới duyệt CHỦ ĐỀ, tiêu đề CHƯA duyệt. Tham số --title-approved lúc mở tập là nhầm; status.yaml chuyển sang title_pending (K4 "Hubble: Der Spiegel war falsch – gerettet durch eine Brille im All" chỉ là đề xuất). Làm 2a tư liệu và 3a số liệu thô; dừng trước dong-goi gđ 1 tới khi MrBeast báo tiêu đề.
- 2026-12-06T10:45 Sếp duyệt tiêu đề (qua MrBeast): „Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“ (vidIQ 88). Hubble đưa vào thumbnail, đầu mô tả, thẻ. Kiểm 2,2 µm với Allen Report. Roman nối ở cuối.
- 2026-12-06T10:55 Bỏ tải F04 (Hubble 25th Anniversary Resource Reel, archive.org, đang tải dở 7 MB): trùng nội dung với bộ NASA SVS Hubble Archive (F05-F14) chất lượng gốc hơn; xóa file dở, chưa khai footage.yaml.
- 2026-12-06T10:40 MrBeast dặn (msg_74430255b31b): tới bước thumbnail thì merge main, cân nhắc status.py upgrade-core (an toàn mới làm), dùng skill tao-thumbnail + luật v4.9, chữ thumbnail kèm nghĩa tiếng Việt.
- 2026-12-06T10:45 F14 (2,3 GB mp4 gốc) nén lại H.264 CRF 19 cùng độ phân giải để tiết kiệm ổ; nguồn gốc vẫn ở https://svs.gsfc.nasa.gov/13083.
- 2026-12-06T10:55 Loại F29 (SVS 13059, phim Lockheed Missiles & Space, ghi 'courtesy of NASA' = bên thứ ba, giấy phép không rõ). Thay bằng F06 6:40-8:40 và ảnh F23/F24. Xóa file theo luật cứng 13 bằng prune.py.
- 2026-12-06T10:48:13 dọn media bị loại [tu-lieu-loai] media/raw/F29-Hubble-footage-1989-11-01.webm (160.4 MB): F29: Phim do Lockheed Missiles & Space Company làm (logo đầu phim, cuối phim ghi "Kennedy Space Center footage courtesy of NASA"): tư liệu bên thứ ba, giấy phép không rõ dù đăng trên NASA SVS; thay bằng F06 (bệ phóng 1990) và F23/F24 | nguồn https://svs.gsfc.nasa.gov/vis/a010000/a013000/a013059/GSFC_19891101_HST_m001.webm
- 2026-12-06T10:48:13 prune.py: đã dọn 1 file, giải phóng 0.16 GB
- 2026-12-06T11:20 MrBeast (msg_9f3b17ce5dee): thumbnail làm đúng 2 phương án (1 = tốt nhất theo tao-thumbnail, 2 = khác hướng rõ), gửi kèm file, chữ + nghĩa Việt, điểm vidIQ; Sếp chọn; chưa giao kho phần thumbnail tới khi Sếp chọn.
- 2026-12-06T11:34:28 Opus cho ngoại lệ cổng coverage: Lượt 5 GPT chỉ còn 1 SAI ở ch03_1 (đoạn kể Hubble bị chế giễu 1990: biệt danh của thượng nghị sĩ, late-night show, phim Die nackte Kanone 2½). Không có hình hợp pháp cho các cảnh chế giễu (phim/TV có bản quyền, tầng C). Hình nền là chính Hubble trên quỹ đạo 1990 (F06, đúng vật đúng năm); lời không khẳng định hình là cảnh chế giễu. 67/68 mốc còn lại ĐẠT, máy kiểm bảng ĐẠT (sàn 75%).
