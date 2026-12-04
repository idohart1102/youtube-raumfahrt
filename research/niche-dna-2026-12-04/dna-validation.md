# Kiểm chứng DNA kịch bản bằng chấm mù (2026-12-04)

Câu hỏi: bộ tiêu chí kịch bản trong `docs/channel-dna.md` mục 6 (khuôn 10 nhịp, thiết bị bắt buộc, điều cấm) và mục 7 (văn phong) có dự đoán được video dài nào chạy tốt không?

Cách làm:
1. Viết bảng tiêu chí trước khi tải bất kỳ transcript nào.
2. Tải 10 transcript qua vidIQ và chấm từng video theo C1-C16. Lưu điểm vào file tạm trước khi xem số liệu.
3. Sau đó gọi `vidiq_get_videos_by_ids` một lần. Lần gọi này trả cả tiêu đề lẫn số view, nên C17 (tiêu đề có trả lời đúng lời hứa không) được chấm khi đã thấy số view. Đây là điểm yếu của C17, xem phần lưu ý.
4. Tính Spearman và so các cặp.

Số lần gọi vidIQ: 11, gồm 10 transcript và 1 metadata, tổng 55 credit. Cả 10 transcript đều tải được.

## 1. Bảng tiêu chí (17 tiêu chí, tối đa 25 điểm)

| # | Tiêu chí (rút từ DNA mục 6-7) | Thang |
|---|---|---|
| C1 | Câu đầu là con số, ngày tháng hoặc sự thật cụ thể | 0/1 |
| C2 | Hook dài 30-80 giây (1 điểm) và kết bằng câu hỏi hoặc lời hứa (1 điểm) | 0-2 |
| C3 | Trước 2:30 có từ 3 câu hỏi trở lên hoặc lộ trình rõ = 2; có 1-2 câu hỏi = 1 | 0-2 |
| C4 | Mật độ câu móc cuối chương: ≥ thời lượng/3,5 phút = 2; ≥ một nửa mức đó = 1. Chỉ đếm câu móc cụ thể, không đếm kiểu "rồi chuyện khó tin xảy ra" | 0-2 |
| C5 | Số cặp cài trước, trả sau (tính tối đa 2) | 0-2 |
| C6 | Số lần gỡ huyền thoại (tính tối đa 2) | 0-2 |
| C7 | So sánh đời thường trong phần kỹ thuật: 1 lần = 1; từ 2 lần trở lên hoặc chương kỹ thuật nào cũng có = 2 | 0-2 |
| C8 | Câu trả lời hoặc cú lật chính ở 60-78% = 2; có nhưng lệch vị trí = 1 | 0-2 |
| C9 | Có chương hoặc mạch DACH (Đức, Áo, Thụy Sĩ) thật, không chỉ nhắc qua | 0/1 |
| C10 | 1-3 nhân vật trung tâm, có chi tiết đời thường | 0/1 |
| C11 | Hậu chuyện, cái giá hoặc "đến hôm nay" (1 điểm) và quay về hình ảnh mở đầu (1 điểm) | 0-2 |
| C12 | Kết bằng câu hỏi mời bình luận | 0/1 |
| C13 | Không xin đăng ký trong hook (khoảng 2 phút đầu) | 0/1 |
| C14 | Không xưng "Sie" (ngài), xưng hô nhất quán | 0/1 |
| C15 | Không lặp chương, tập trung một chuyện (không dàn trải kiểu tổng hợp) | 0/1 |
| C16 | Lời trích có ghi người nói | 0/1 |
| C17 | Lời hứa trên tiêu đề được trả trước mốc 75% (chấm sau khi có tiêu đề) | 0/1 |

## 2. Ma trận điểm

| Video (kênh) | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 | C13 | C14 | C15 | C16 | C17 | **Tổng/25** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5QpGaMpSXiU (Kosmos Archiv) | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | **22** |
| Y-vd0QA0a5Y (Kosmos Archiv) | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 0 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | **22** |
| Qd2BHBN286E (Akte Ernstfall) | 1 | 2 | 0 | 2 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | **21** |
| xfv6-1STix0 (Kosmos Archiv) | 0 | 1 | 2 | 0 | 2 | 0 | 2 | 1 | 0 | 0 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | **16** |
| yxhGcych3SI (Tim Gabel Podcast) | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | **7** |
| SFh9yk0QFYM (Kosmos Archiv) | 1 | 1 | 2 | 2 | 2 | 1 | 2 | 2 | 0 | 1 | 2 | 0 | 1 | 1 | 1 | 1 | 0 | **20** |
| O0-UaIb-o70 (Kosmos Archiv) | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | **22** |
| EGX0ioImp6I (Unbekannte Chronik) | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 0 | 1 | 2 | 1 | 0 | 0 | 0 | 1 | 1 | **19** |
| jrUUidr6NOU (Oh Großartig) | 1 | 2 | 0 | 0 | 1 | 0 | 2 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | **11** |
| gTkMkNAQeyg (Kosmos Archiv) | 1 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | **24** |

Ghi chú cho các ô phải cân nhắc:
- **5Qp và EGX**: C15 = 0 vì cả hai là dạng tổng hợp nhiều giai thoại, không theo một sự cố.
- **Y-vd**: C15 = 1 vì cả video xoay quanh một câu hỏi, dù trải từ 1957 đến 2026.
- **SFh**: C9 = 0 vì phần Bremen chỉ là một đoạn nhắc qua. C17 = 0 vì cú lật ("vợ ông bất hạnh, ông không nhận ra") đến ở khoảng 76-78%.
- **jrUU**: C15 = 0 vì chuyện sự cố bộ nhớ được kể hai lần (0:33-3:35 và 17:44-20:50). C17 = 0 vì vế "NASA schockiert" (NASA bị sốc) trên tiêu đề không được trả.
- **EGX**: xin đăng ký ở 1:21, xưng "Sie" rồi đổi sang "du" ở cuối. Bản này cũng không có phần Đức.
- **C4**: em đếm cả câu nhử cụ thể dạng khẳng định (ví dụ "Bleibt noch das Wort"), không chỉ câu hỏi. Nếu chỉ đếm câu hỏi thì gần như chỉ Challenger đạt 2.
- **yxhG**: đây là đoạn podcast hàng không (vụ va chạm Überlingen, vụ Germanwings), không phải phim tài liệu vũ trụ. Video được giữ lại làm đối chứng ngoài khuôn.

## 3. Số liệu (vidIQ, ngày 2026-12-04)

| Video | Tiêu đề (rút gọn) | Điểm | View | Outlier | Tuổi (ngày) | View/ngày | Thời lượng |
|---|---|---|---|---|---|---|---|
| 5QpGaMpSXiU | Was die Apollo-Astronauten wirklich sahen – und warum Deutschland mitflog | 22 | 71.629 | **240,5** | 17 | 4.213 | 40:37 |
| Qd2BHBN286E | Wie Boisjoly die NASA vor dem Gummiring warnte | 21 | 51.446 | 1,9 | 42 | 1.225 | 31:42 |
| Y-vd0QA0a5Y | Warum die NASA nach 1972 nie wieder Astronauten zum Mond schickte | 22 | 49.845 | 18,8 | 11 | 4.531 | 40:33 |
| yxhGcych3SI | Schweizer Lotse, deutscher Himmel, 71 Tote | 7 | 41.565 | 6,4 | 14 | 2.969 | 21:10 |
| SFh9yk0QFYM | Mit 91 verrät Apollo-Astronaut Duke… | 20 | 23.435 | 41,8 | 15 | 1.562 | 24:19 |
| xfv6-1STix0 | Was Apollo-Astronauten nachts auf dem Mond erlebten | 16 | 22.453 | 8,3 | 8 | 2.807 | 26:33 |
| jrUUidr6NOU | Was Voyager am Rande des Sonnensystems entdeckte und die NASA schockiert | 11 | 9.933 | 4,2 | 112 | 89 | 25:27 |
| EGX0ioImp6I | Was die Apollo-Astronauten auf dem Mond wirklich gesehen haben – und es ist unglaublich | 19 | 3.030 | 13,3 | 32 | 95 | 41:21 |
| O0-UaIb-o70 | Was die Apollo-10-Astronauten auf der Rückseite des Mondes hörten – Die NASA schwieg 40 Jahre | 22 | 1.405 | 1,2 | 13 | 108 | 35:42 |
| gTkMkNAQeyg | Was passiert, wenn eine Spinne im Weltall ein Netz baut? | 24 | 604 | (trống) | 9 | 67 | 15:37 |

## 4. Tương quan (Spearman ρ)

| Tập mẫu | n | ρ (điểm, view) | ρ (điểm, view/ngày) | ρ (điểm, outlier) |
|---|---|---|---|---|
| Cả 10 video | 10 | **-0,08** | -0,04 | +0,20 (n=9) |
| Bỏ đoạn podcast | 9 | -0,05 | +0,08 | +0,17 (n=8) |
| Riêng Kosmos Archiv | 6 | -0,27 | -0,33 | +0,11 (n=5) |

Kết luận: **điểm checklist gần như không dự đoán được view hay outlier.** Với n = 10, khoảng tin cậy của ρ rộng gần hết từ -0,6 đến +0,6, nên không bác được "không có quan hệ". Nhưng cũng không có dấu hiệu checklist dự đoán tốt.

### So trong cùng kênh: Kosmos Archiv
- Sáu video cùng giọng, cùng khuôn, cùng giai đoạn đăng (8-17 ngày tuổi). Điểm chỉ dao động 16-24, mà view dao động từ 604 đến 71,6k, tức gấp khoảng 120 lần.
- Video điểm cao nhất (Spinne, 24) có ít view nhất. Video điểm 22 về Apollo 10 chỉ có 1,4k.
- Video điểm thấp nhất kênh (xfv6, 16, dạng đếm ngược 12 mục) có 22k view chỉ sau 8 ngày.
- **Checklist bị hiệu ứng trần**: kênh này đã làm đúng gần hết khuôn, nên phần chênh lệch đến từ chỗ khác (đề tài, gói tiêu đề và thumbnail), không từ kịch bản.

### Cặp cùng kịch bản: 5QpGaMpSXiU và EGX0ioImp6I
- Hai bản gần như cùng lời. Bản 5Qp được 22 điểm, 71,6k view, outlier 240. Bản EGX được 19 điểm, 3,0k view, outlier 13.
- Đây là chỗ duy nhất checklist phân biệt đúng. Ba tiêu chí khác nhau:
  - C9: 5Qp có lớp chuyện Đức (von Braun có phê phán, Zeiss Oberkochen, Nördlinger Ries, mô-đun Bremen), EGX không có.
  - C13: EGX xin đăng ký ở 1:21.
  - C14: EGX xưng "Sie".
- Ngoài checklist, EGX còn lỗi bản địa hóa nặng: °F, dặm, pound, tên đọc sai ("Bass Aldrin", "Gott" thay cho Scott, "Gane Can"). Tiêu đề 5Qp cũng đưa thẳng "Deutschland" vào.
- Biến nhiễu: hai kênh khác nhau, khác thumbnail, khác thời điểm. Không tách được phần nào do kịch bản.

### Cặp Kosmos: 5Qp, Y-vd, SFh, xfv6 so với O0, gTk
- Nhóm thắng đều xoay quanh lõi Apollo đổ bộ và những con người còn sống: "wirklich sahen" (thật sự đã thấy), "nie wieder" (không bao giờ quay lại), "mit 91" (ở tuổi 91), "nachts auf dem Mond" (ban đêm trên Mặt Trăng).
- Nhóm thua là đề ngách tò mò (tiếng nhạc sau Mặt Trăng, nhện) dù điểm kịch bản bằng hoặc cao hơn.

## 5. Tiêu chí nào phân biệt, tiêu chí nào không

Chia nhóm thắng và nhóm thua theo view, top 5 so với bottom 5:

| Tiêu chí | TB nhóm thắng | TB nhóm thua | ρ với view | Nhận định |
|---|---|---|---|---|
| C9 DACH | 0,8 | 0,4 | **+0,28** | Phân biệt yếu nhưng đúng hướng. Được cặp 5Qp/EGX ủng hộ. **Giữ, nâng lên.** |
| C13 không xin sub trong hook | 1,0 | 0,8 | +0,29 | Chỉ EGX vi phạm. Có ích ở dạng luật cấm. **Giữ.** |
| C14 không "Sie" | 1,0 | 0,8 | +0,29 | Như C13. **Giữ.** |
| C8 cú lật ở 60-78% | 1,6 | 1,4 | +0,21 | Yếu. Giữ làm hướng dẫn, không làm cổng chặn. |
| C6 gỡ huyền thoại | 1,4 | 1,0 | +0,13 | Yếu. Giữ, giảm từ "2 lần bắt buộc" xuống "khuyến khích". |
| C4 câu móc mỗi 2,5-3 phút | 1,2 | 0,8 | 0,00 | Không phân biệt. Challenger (2 điểm) thắng, nhưng Spinne (2 điểm) thua. Giảm xuống hướng dẫn. |
| C2 hook 30-80 giây | 1,0 | 1,4 | **-0,23** | **Ngược hướng.** Cả ba video thắng của Kosmos có hook 95-135 giây kèm danh sách 4-5 câu hỏi. **Bỏ trần 80 giây.** |
| C3 ≥3 câu hỏi hoặc lộ trình | 1,2 | 1,6 | -0,27 | Ngược hoặc bão hòa. Challenger không có danh sách câu hỏi mà vẫn thắng. **Giảm xuống tùy chọn.** |
| C12 câu hỏi mời bình luận | 0,4 | 0,8 | -0,28 | Không liên quan đến view. Giữ vì lợi cho tương tác, nhưng không tính vào cổng chất lượng. |
| C5, C7, C11, C16 | ~như nhau | ~như nhau | ≈0 | **Bão hòa**: video nào làm tử tế cũng đạt. Thành điều kiện vệ sinh (đạt hoặc trượt), không cộng điểm. |
| C10 nhân vật, C15 tập trung | 0,6 | 0,6 | -0,14 | Không phân biệt. Hai video tổng hợp (5Qp, xfv6) vẫn thắng. Luật "một sự cố, đào sâu" **chưa được chứng minh**. |
| C1 câu đầu cụ thể, C17 trả lời hứa tiêu đề | 0,8 | 0,8 | ≈0 | Bão hòa. Giữ làm điều kiện vệ sinh. |

## 6. Mẫu thắng mà DNA đang bỏ sót (đề xuất thêm)

1. **Đề tài lõi có sẵn nhu cầu lớn quyết định nhiều hơn kịch bản.**
   - Apollo đổ bộ, lý do không quay lại Mặt Trăng, những phi hành gia còn sống, Challenger: đều thắng.
   - Đề ngách tò mò (Apollo 10 nghe tiếng nhạc, nhện trên quỹ đạo) thua dù kịch bản tốt hơn.
   - Đề xuất: thêm cổng "nhu cầu đề tài" trước khi viết, ví dụ đề phải gắn với một thực thể nổi tiếng mà khán giả DACH đã biết tên. Đây là việc của bộ lọc đề, không phải của khuôn kịch bản.
2. **Đồng hồ đếm ngược bằng người còn sống**: "chỉ còn 4 người", "91 tuổi", "thời gian sắp hết". Có ở 3 trong 4 video lớn nhất của Kosmos, kể cả SFh (outlier 42). DNA chưa có thiết bị này.
3. **Đưa "Deutschland" (nước Đức) lên tiêu đề và cài nhiều lớp DACH xuyên suốt**, không gói trong một chương 9%. Ví dụ 5Qp có 4 lớp: Peenemünde có phê phán, Zeiss, Ries, Bremen. Đây là khác biệt rõ nhất của video có outlier 240.
4. **Bản địa hóa như một cổng cứng**: hệ mét, °C, tên đọc đúng, không có dấu vết dịch máy. DNA mục 7 đã có ý này nhưng checklist chưa kiểm. Cặp 5Qp/EGX cho thấy đây có thể là yếu tố lớn.
5. **Hook dài 90-140 giây là chấp nhận được** khi nó gồm một chuỗi hình ảnh lạ kèm 4-5 câu hỏi. Nên đổi thành "hook ≤ 140 giây, mỗi câu phải mang thông tin mới".
6. **Dạng tổng hợp hoặc đếm ngược cũng thắng được** khi đề lõi đủ lớn (5Qp, xfv6). Nên đổi luật "cấm dàn trải" thành "cấm lặp chương" (lỗi của jrUU) và "cấm tiêu đề hứa điều không trả" (jrUU với "NASA schockiert").

## 7. Đề xuất sửa DNA (cần Sếp duyệt theo luật 10)

1. **Tách checklist thành 2 tầng.**
   - Tầng A là điều kiện vệ sinh, đạt hoặc trượt: C1, C5, C7, C11, C13, C14, C16, C17, không lặp chương, bản địa hóa sạch.
   - Tầng B là yếu tố tăng trưởng, gồm C9 nhiều lớp DACH, đồng hồ người còn sống, cú lật ở 60-78%.
   - Bỏ tổng điểm cộng dồn, vì tổng điểm không dự đoán được gì.
2. Bỏ trần hook 80 giây, thay bằng "≤140 giây, không câu thừa".
3. Hạ "8-10 câu móc", "3 câu hỏi", "2 lần gỡ huyền thoại" từ bắt buộc xuống hướng dẫn.
4. Thêm cổng nhu cầu đề tài và gói tiêu đề vào quy trình trước khi viết. Kết quả lần này cho thấy phần lớn chênh lệch nằm ở đây.
5. Thêm "đồng hồ người còn sống" và "DACH trên tiêu đề" vào danh sách thiết bị.

## 8. Lưu ý trung thực

- **n = 10** từ 6 kênh có độ lớn rất khác nhau. Mọi ρ ở đây đều không có ý nghĩa thống kê, chỉ nên xem là tín hiệu hướng.
- **Outlier score** phụ thuộc nền của kênh. Kosmos Archiv là kênh mới, nền thấp, nên ra con số 240. So outlier giữa các kênh là khập khiễng.
- **Tuổi video lệch nhau**: 8-112 ngày, và các video Kosmos mới 1-2 tuần nên view còn biến động. View/ngày chỉ bù được một phần.
- **Chưa xét thumbnail, CTR, giữ chân người xem.** Đây gần như chắc chắn là biến lớn nhất mà phép thử này không đo được.
- **Người chấm là em**, cũng là người biết DNA. Không có người chấm thứ hai, nên chưa đo được độ tin cậy giữa hai người chấm. Các ô cần cân nhắc đã ghi ở mục 2.
- **C17 không mù**: tiêu đề và số view về trong cùng một lần gọi API. C1-C16 thì được chấm và lưu trước khi có số liệu.
- **yxhG lệch ngách** (podcast hàng không, 41,6k view nhờ kênh podcast có sẵn khán giả). Bỏ video này đi thì ρ vẫn gần 0.
- **Kosmos Archiv và EGX dùng giọng và hình AI** (có ghi trong mô tả). Kết quả có thể không chuyển nguyên sang kênh dùng tư liệu thật như Raumzeugen.
- Muốn kết luận chắc hơn: chấm thêm 20-30 video, có người chấm thứ hai độc lập, và so trong từng kênh bằng view chuẩn hóa theo trung vị của kênh.
