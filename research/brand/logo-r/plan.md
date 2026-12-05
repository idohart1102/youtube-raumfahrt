# Logo chữ R cho Raumzeugen: phương án
Ngày 2026-12-06. Người giao: MrBeast (thay Sếp). Người làm: Opus 5.5.

## Căn cứ
- Bộ áo raumzeugen (`docs/bo-ao.md`, `craft-playbook.md` B): nền `#05080f`, xanh băng `#8fd3ff`, trắng `#e9eef5`, đỏ `#ff5a4f` chỉ cho điểm nhấn "đang ghi" hoặc nguy hiểm. Font Barlow Condensed (tên chương), IBM Plex.
- Cấm: cam, vàng hổ phách (màu Sternenakte, Tiefe & Ferne); không gợi logo NASA (vòng tròn xanh có quỹ đạo và vệt đỏ "meatball"), ESA, SpaceX (chữ X có vệt cong), Rocket Lab, Blue Origin (lông vũ), DLR.
- Logo cũ (Drive): Trái Đất Blue Marble trong khung ngắm 4 góc xanh băng, chấm đỏ "REC". Ý "nhân chứng, ghi hình lại" là gốc của tên kênh (Zeugen = nhân chứng), nên giữ mạch nối.
- Khán giả DACH: thích tư liệu nghiêm túc, chính xác. Logo cần giống dấu hiệu của một kênh tài liệu (kiểu đài truyền hình, bảo tàng), không giống logo game hay đồ chơi.
- Ràng buộc kỹ thuật: đọc ra "R" ở 98 px tròn (avatar) và 150 px (watermark). Nghĩa là nét dày, tối đa 2 màu, không chi tiết nhỏ hơn khoảng 1/20 chiều rộng, không gradient, không chữ phụ.

## 6 hướng
| Mã | Tên | Ý tưởng và hình khối | Màu | Vì sao hợp kênh | Rủi ro |
|---|---|---|---|---|---|
| A | Quỹ đạo (Orbit) | Chữ R hình học nét dày; phần bụng của R là một cung quỹ đạo elip hở, đầu cung có chấm vệ tinh nhỏ. | R trắng, quỹ đạo xanh băng | Quỹ đạo là ngôn ngữ chung của mọi sứ mệnh; hình học gọn, kiểu kỹ thuật. | Elip quanh chữ dễ gần logo NASA; phải giữ elip nằm trong thân chữ, không vòng ra ngoài. |
| B | Vệt phóng (Launch arc) | Chân chéo của R kéo dài thành đường bay phóng cong lên phải, đầu nhọn như tên lửa nhìn từ xa. | R trắng, vệt xanh băng | Cảnh phóng là khoảnh khắc trung tâm của nhiều tập; chuyển động đi lên. | Gần chữ X có vệt cong của SpaceX nếu vệt quá dài và mảnh. |
| C | Khung ngắm (Viewfinder R) | R đậm nằm trong 4 góc khung ngắm, chấm đỏ REC góc trên trái. | R trắng, khung xanh băng, chấm đỏ | Nối thẳng logo cũ và ý "nhân chứng ghi hình"; nhận diện liên tục. | Ở 98 px tròn, 4 góc khung có thể bị cắt hoặc rối. |
| D | Chân trời (Horizon R) | R đứng trên một cung chân trời hành tinh, cung cắt ngang chân chữ, viền sáng mỏng như khí quyển. | R trắng, cung xanh băng | Gợi Earthrise và banner hiện có (chân trời Trái Đất). | Cung mảnh mất ở cỡ nhỏ; phải làm cung dày. |
| E | Tên lửa âm bản (Negative rocket) | Thân dọc của R chứa hình tên lửa thời Apollo/Saturn bằng khoảng trống âm bản. | R xanh băng hoặc trắng | Tên lửa rõ chủ đề, kiểu thiết kế âm bản trông trưởng thành. | Chi tiết âm bản biến mất ở 98 px; dễ thành clip-art nếu tên lửa quá chi tiết. |
| F | Ống kính nhân chứng (Aperture R) | Bụng R là một vòng ống kính có lá chắn sáng (iris) hoặc vòng ngắm, giữa có chấm đỏ. | R trắng, iris xanh băng, chấm đỏ | "Zeugen" = nhân chứng nhìn tận mắt; ống kính nối với tư liệu gốc. | Lá iris nhiều chi tiết; phải giảm còn 5-6 lá to. |

## Cách tạo
- 9router, model ảnh `cx/gpt-image-2.6-sunburst` (model ảnh duy nhất dự án dùng, `core/config.yaml` models.image), nền trong suốt (`background: transparent`).
- Mỗi hướng 2-3 bản. Prompt bắt buộc: logo phẳng, vector, nét dày, không gradient, không bóng, không chữ khác, nền trong.
- Hậu kỳ (máy, `research/brand/logo-r/tools/post.py`): cắt sát, làm sạch kênh alpha (ngưỡng), lượng tử màu về đúng bảng màu bộ áo, phóng lên 2048 px, cạnh nét.
- QC 3 vòng, mỗi vòng một model khác chấm (người làm không tự chấm), ghi ở `qc.md`.
