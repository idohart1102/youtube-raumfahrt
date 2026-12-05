Bạn là giám khảo thương hiệu độc lập. Chấm các phương án logo chữ "R" cho kênh YouTube tiếng Đức **Raumzeugen** ("nhân chứng vũ trụ"): video dài, không lộ mặt, kể chuyện có thật của các sứ mệnh vũ trụ (Apollo, tàu thăm dò, tai nạn, cuộc đua vũ trụ). Khán giả Đức, Áo, Thụy Sĩ: thích tư liệu nghiêm túc, chính xác. Bảng màu kênh: nền #05080f, xanh băng #8fd3ff, trắng #e9eef5, đỏ #ff5a4f chỉ làm điểm nhấn. Cấm cam, vàng. Logo cũ của kênh: Trái Đất trong 4 góc khung ngắm xanh băng, chấm đỏ REC.

Ảnh ghép: mỗi hàng một phương án (mã ở cột trái). Cột 1: logo lớn nền tối. Cột 2: bản cho nền sáng (trắng đổi thành xanh đêm). Cột 3-4: avatar tròn YouTube đúng cỡ 98 px trên nền tối và sáng. Cột 5-6: watermark trắng một màu 150 px trên khung hình tối và sáng.

Tiêu chí, mỗi tiêu chí 0-10:
1. doc_nho: đọc ra chữ R ở 98 px tròn và 150 px.
2. chu_de: gắn chủ đề vũ trụ rõ ràng.
3. khac_biet: khác biệt với logo các kênh vũ trụ Đức lớn và với chữ R chung chung.
4. khong_giong: không giống logo thương hiệu có sẵn (NASA, ESA, SpaceX, Rocket Lab, Blue Origin, DLR, Roscosmos...). 10 = không gợi nhớ gì.
5. nen: đẹp trên nền tối và sáng.
6. sach: không lỗi AI (nét méo, chi tiết thừa, độ dày không đều, hình bất đối xứng vô lý).
7. watermark: hợp làm watermark góc video (một màu, gọn, không rối).
8. nghiem_tuc: trông như thương hiệu tài liệu nghiêm túc, không trẻ con, không clip-art.

Trả về DUY NHẤT một khối JSON hợp lệ (không markdown), dạng:
{"items":[{"id":"A1","scores":{"doc_nho":0,"chu_de":0,"khac_biet":0,"khong_giong":0,"nen":0,"sach":0,"watermark":0,"nghiem_tuc":0},"total":0.0,"verdict":"GIỮ|SỬA|LOẠI","note":"nhận xét ngắn tiếng Việt","fix":"cần sửa gì cụ thể để tạo lại"}],"ranking":["..."],"summary":"tổng nhận xét tiếng Việt, 2-4 câu"}
total = trung bình 8 tiêu chí, 1 chữ số thập phân. Chấm khắt khe, như giám đốc sáng tạo của một đài truyền hình Đức.
