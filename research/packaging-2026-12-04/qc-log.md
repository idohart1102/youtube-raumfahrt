# Nhật ký QC: nguyên tắc tiêu đề và thumbnail

Người chấm độc lập: Gemini 4 (`agy --model gemini-4-neon-high`) và một agent Opus 5.5 mới (không thấy bản nháp của người viết từ trước). Cả hai chấm theo cùng 7 tiêu chí, mỗi tiêu chí 1-10:
1. Bám dữ liệu.
2. Áp dụng được.
3. Hợp khán giả DACH.
4. Khác biệt.
5. An toàn chính sách, pháp lý.
6. Tiếng Đức và dữ kiện.
7. Đầy đủ.

## Vòng 1 (bản v1)
| Người chấm | Điểm |
|---|---|
| Opus 5.5 | 6,1 |
| Gemini 4 | 6,3 |

Lỗi chính cả hai cùng thấy:
- 5/7 ví dụ phạm chính luật 40 ký tự.
- K2 dùng Opportunity, đề cấm.
- K1 thiếu "über". K4 sai mạo từ.
- N1 "explodierte" sai: không phải lần nào cũng nổ.
- Apollo 12 bị sét đánh 2 lần, không phải 1.
- Khoảng cách lúc nổ là 321.000 km, không phải 330.000.
- "KI-Illustration" phải nằm trên hình, không chỉ trong mô tả.
- Ký hiệu Quốc xã phải cấm tuyệt đối (§86a StGB).
- Thiếu khuôn cho góc DACH và cho móc tin tức.
- Có các khẳng định không có trong dataset.

Đã sửa hết trong v2. Thêm vào v2:
- Bảng đếm 30 thumbnail.
- Thông số file và góc trống.
- Quy tắc Test & Compare.
- Giấy phép ảnh ESA, NASA.

## Vòng 2 (bản v2)
| Người chấm | Điểm |
|---|---|
| Opus 5.5 | 7,3 |
| Gemini 4 | 7,9 |

Cả hai xác nhận đã sửa đủ 10 lỗi vòng 1.

Lỗi mới, Gemini xếp nặng:
- Bản v2 cho dùng ảnh Roscosmos, trái `footage-sources.md`.
- Thiếu luật ghi công ảnh CC trong mô tả video.

Lỗi vừa:
- Số đếm mục 1.1 không tính lại được. Đã đếm lại bằng script trên 44 tiêu đề.
- K8 so với Apollo 7 là sai, phải là Apollo 9.
- Luật viết số mâu thuẫn với các ví dụ.
- K3, K4 lệch khuôn của chính nó.
- Bản v2 vô tình chép dấu hiệu của Tiefe & Ferne ("echte Aufnahmen", "Gebaut/Geplant für" dạng X → Y) và của arte ("die dunkle Seite").
- Test & Compare mâu thuẫn với luật xoay vòng.
- Mục ảnh ESA tự mâu thuẫn.

Lỗi nhẹ:
- Chữ "SS" gây hiểu nhầm.
- Chưa có quy ước ngày theo giờ nào.
- Chưa có chỗ đặt nhãn Symbolbild.
- Chưa cấm ảnh phim truyện.
- Đặt tên dấu gạch sai.

Đã sửa hết trong v3. Thêm vào v3:
- 3 bộ mẫu tiêu đề, chữ thumbnail và nhãn cho 3 biến thể.
- Thứ tự tìm nguồn ảnh cho đề DACH và Liên Xô.
- Barlow Condensed là font duy nhất cho thumbnail.

## Vòng 3, vòng cuối (bản v3)
| Người chấm | Điểm | Kết luận |
|---|---|---|
| Opus 5.5 | 8,0 | Sát ngưỡng, sửa 3 chỗ là trình được |
| Gemini 4 | 8,7 | Đạt, sửa nhanh 2 lỗi vừa |

Cả hai xác nhận đã sửa đủ lỗi vòng 2.

Lỗi còn lại:
- Bộ mẫu Apollo 12: chữ thumbnail lặp chữ trong tiêu đề, nhãn quá dài.
- K2 Cassini:
  - Chữ "Absturz" sai sắc thái, vì đây là chủ động cho bốc cháy.
  - Khuôn "Geplant für" vẫn là khuôn tương phản của Tiefe & Ferne.
- K7: tên riêng nằm ngoài 40 ký tự đầu.
- Ghi công CC thiếu link giấy phép và ghi chú "bearbeitet".
- Test & Compare chồng với luật đổi tiêu đề.

Đã sửa thành v3.1:
- K2 đổi sang khuôn "cái cuối cùng".
- Cấm tương phản dạng "dự tính → thực tế" ở cả tiêu đề và thumbnail.
- Nhãn thời điểm dài tối đa 28 ký tự.
- Ưu tiên ảnh nền phạm vi công cộng hoặc CC BY hơn CC BY-SA.

Không mở vòng 4, vì đã đủ 3 vòng theo yêu cầu của Sếp.

# Chu kỳ QC thứ hai: bản v4, nâng cấp từ dữ liệu đợt 2

## Vòng 1 (bản v4)
| Người chấm | Điểm | Kết luận |
|---|---|---|
| Opus 5.5 | 7,6 | Chưa đạt |
| Gemini 4 | 7,9 | Chưa đạt, sát ngưỡng |

Lỗi chính cả hai cùng thấy:
- **Câu trích ví dụ K9**:
  - Câu tiếng Đức chỉ là diễn ý nhưng lại đặt trong ngoặc kép.
  - Nguyên văn tiếng Anh ghi sai "I just" (đúng là "we just").
- **Ngưỡng điểm thumbnail 85** không khớp dữ liệu và đẩy về hướng làm ảnh giống AI.
- **Số liệu không có nguồn**: 241x, "ngày 6-18".
- **Mâu thuẫn giữa các luật**:
  - Luật 40 ký tự với dạng "[móc] | [Tên]".
  - Mục 3.1 điểm 8 với luật 4 từ, in hoa, không lặp chữ.
  - Mục 2.5 với mục 2.2.
- **Mục 0 quá cứng**:
  - Loại oan đề Venera.
  - Bỏ qua phản ví dụ "Amerika in Deutschland" (798 view).
- **Kết luận vượt bằng chứng** ở mục 1 điểm 8 (câu trích của LOT 5055 là lời người tử nạn).
- **K9 thiếu**:
  - Nguồn tiếng Nga, tiếng Đức.
  - Quyền trích dẫn (§51 UrhG).
  - Cách nói thống nhất về người tử nạn.
- **Thiếu nghĩa tiếng Việt** cho câu Đức mới.

Đã sửa thành v4.1:
- **K9**: ví dụ mới „Alles auf der Welt ist ausgefallen“ | Apollo 12 (1969). Cấm đặt câu diễn ý trong ngoặc kép.
- **Ngưỡng điểm thumbnail**:
  - Dưới 80: bắt buộc sửa.
  - 80-84: xem nhanh các cảnh báo.
  - Từ 85: dừng.
- **Mục 0**:
  - Thành bộ lọc cho 30 tập đầu, có 3 cửa.
  - Móc DACH phải gắn với biến cố.
  - Thêm bảng phản ví dụ.
- **Nguồn số liệu**: đã thêm 241x vào `dataset-2.md`, bỏ "ngày 6-18".

## Vòng 2 (bản v4.1)
| Người chấm | Điểm | Kết luận |
|---|---|---|
| Opus 5.5 | 8,0 | Đạt, kèm sửa 2 lỗi vừa |
| Gemini 4 | 8,4 | Đạt, kèm sửa nhanh |

Cả hai xác nhận đã sửa đủ lỗi vòng 1.

Đã sửa thành v4.2:
- **K9**:
  - Ví dụ mới „Uns ist einfach alles ausgefallen“ | Apollo 12 (1969): dịch thành ngữ theo nghĩa, giữ chủ ngữ "we".
  - Câu trích chỉ được làm móc khi biến cố không có người chết, kể cả khi người nói sống sót.
  - Thêm nghĩa vụ ghi nguồn (Quellenangabe) theo §63 UrhG.
- **Đồng bộ**:
  - Checklist điểm 0 đủ 3 điều kiện, ghi rõ áp cho 30 tập đầu.
  - Hai file dữ liệu sửa theo ngưỡng 80/85.
- **Luật**:
  - Tên bắt đầu trước ký tự 42.
  - Cấm công thức "Die NASA schickte … ins All".
  - Bỏ Voyager khỏi danh sách tên neo.
  - Không dùng tiêu đề có dấu "|" ở 2 tập liền nhau.
- **Thêm ghi chú**:
  - Thiên lệch chọn mẫu ở mục 1 điểm 9.
  - Nghĩa tiếng Việt còn thiếu.

Không mở vòng 3, vì cả hai người chấm đều kết luận đạt và không còn lỗi nặng.
