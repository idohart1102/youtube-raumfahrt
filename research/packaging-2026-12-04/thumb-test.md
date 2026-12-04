# Thử thumbnail và tiêu đề theo nguyên tắc v3.1, chấm bằng vidIQ (2026-12-04)

## Cách làm
- **Ba tập giả định**, mỗi tập một kiểu bố cục (mục 2.3 của nguyên tắc):
  - Apollo 12, kiểu A (vật thể).
  - Sigmund Jähn, kiểu B (con người).
  - Cassini, kiểu C (dữ liệu).
- **Nguồn ảnh**, tất cả đều thật và có giấy phép:
  - NASA 6903391: Apollo 12 lúc phóng, phạm vi công cộng.
  - Bundesarchiv Bild 183-T0709-148: Sigmund Jähn năm 1978, CC BY-SA 3.0 DE, ảnh ADN.
  - NASA/JPL PIA21343 "Top of the World": Cassini chụp tháng 8/2017, phạm vi công cộng.
- **Dựng**: Python và Pillow, font Barlow Condensed ExtraBold, nhãn thời điểm font Menlo. File ở `media/thumb-test/` (đã gitignore), script nằm trong thư mục scratchpad của phiên.
- **Chấm**:
  - `vidiq_score_thumbnail`: thang 0-100, chấm khả năng được bấm. Mỗi lần chấm cần một videoId cùng chủ đề làm chỗ gắn ảnh.
  - `vidiq_score_title`.
- **Đối chứng**: chấm luôn thumbnail và tiêu đề thật của 3 video trên 100k view và 1 video thất bại.

## Kết quả thumbnail
| Thumbnail | Điểm | vidIQ nhận xét |
|---|---|---|
| **Của mình** | | |
| A1 Apollo 12, bản đầu | 63 | Quá tối, bố cục rối, mắt không biết nhìn vào đâu |
| **A2 Apollo 12**: tên lửa sáng bên phải, chữ trên nền tối bên trái | **82** | "Đi theo khuôn của nội dung hiệu quả cao" |
| B1 Jähn, bản đầu | 77 | Mặt bị làm nét quá tay, thừa khoảng trống |
| **B2 Jähn**: chân dung to hơn, làm mềm, chữ lớn | **90** | "Thumbnail mạnh": mặt rõ, cảm xúc tốt |
| **C Cassini**: ảnh Sao Thổ thật, số 22, thanh 22 vạch | **83** | "Đi theo khuôn của nội dung hiệu quả cao" |
| **Đối chứng** | | |
| Tiefe & Ferne, Venera 13 (152k) | 86 | |
| Sternenakte, Spinne (678k) | 80 | |
| vince, Apollo 13 (749k) | 78 | |
| Kosmos Archiv, Laika (498 view) | 56 | Khó đọc ở cỡ nhỏ, rối |

## Kết quả tiêu đề
| Tiêu đề | Điểm |
|---|---|
| **Của mình** | |
| Cassini: Das letzte Signal aus der Saturn-Atmosphäre | 78 |
| Apollo 12: Zweimal vom Blitz getroffen – gerettet durch einen Schalter | 77 |
| Der erste Deutsche im All kam aus der DDR: Sigmund Jähn | 73 |
| **Đối chứng** | |
| Sternenakte, Spinne (678k) | 81 |
| Tiefe & Ferne, Venera (152k) | 76 |
| vince, Das Apollo 13 Desaster (749k) | 69 |
| Kosmos Archiv, Laika (thất bại) | 68 |

Lưu ý: điểm tiêu đề phân biệt kém. Video 749k chỉ hơn video thất bại 1 điểm. Vì vậy tiêu đề chỉ nên dùng điểm này để loại câu quá yếu, không dùng để chọn câu thắng.

## Kết luận
- Ba thumbnail bản cuối được 82-90 điểm, bằng hoặc cao hơn nhóm video trên 100k (78-86). Phong cách đạt.
- Cập nhật đợt 2: điểm thumbnail không dự báo view (`dataset-2.md` mục C). Ngưỡng áp dụng (v4.2): dưới 80 bắt buộc sửa; 80-84 xem nhanh các cảnh báo; từ 85 thì dừng. Bản Apollo 12 (82) và Cassini (83) đạt, nếu qua bài thử cỡ nhỏ.
- Ba tiêu đề được 73-78 điểm, nằm trong khoảng của nhóm trên 100k (69-81).
- Điểm vidIQ chỉ đo hình thức. Muốn biết thật phải đăng và xem CTR, hoặc dùng Test & Compare.

## Bài học, đã thêm vào nguyên tắc mục 3.1
1. Chủ thể phải sáng. Chỉ làm tối phần nền phía sau chữ, không làm tối cả khung. Bản đầu Apollo 12 bị trừ 20 điểm vì quá tối.
2. Chủ thể chiếm 45-55% khung. Không để khoảng tối trống lớn.
3. Chân dung không làm nét quá tay. Ảnh lưu trữ độ phân giải thấp thì làm mềm nhẹ thay vì làm nét.
4. Số lớn cộng danh từ (36,5 SEKUNDEN, 124 ERDUMRUNDUNGEN, 22 TAUCHGÄNGE) được vidIQ đánh giá là "lời hứa giá trị rõ".
