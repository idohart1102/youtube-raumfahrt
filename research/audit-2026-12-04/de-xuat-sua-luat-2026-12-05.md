# Đề xuất sửa luật tầng 1 (Sếp duyệt 2026-12-05, đã áp dụng)
Theo luật cứng 10, sửa hiến pháp, `card-rules.md` hay `title-thumbnail-rules.md` phải hỏi Sếp.

Các thay đổi dưới đây chỉ chép lại những quyết định Sếp đã chốt ngày 2026-12-05 vào đúng file luật. Không có luật mới. Nguồn: QC vòng 1 (agent soát luật độc lập).

## A. Đã sửa trong file, cần Sếp duyệt (đầu hiến pháp ghi "Bản 4.6, Sếp chốt 2026-12-05": sẽ đúng khi Sếp duyệt bảng này)
| Chỗ | Nội dung | Căn cứ |
|---|---|---|
| Điều 3 mục 3 | Ảnh AI phải căn cứ tri thức và hình ảnh thực tế. Đã có ảnh thật của đúng cảnh thì dùng ảnh thật | Sếp trả lời câu 4 |
| Điều 7a | Mỗi kênh một bộ áo riêng; kênh đích chốt lúc chọn đề | Sếp chốt bộ áo |
| Điều 8 | Sếp chọn đề kèm kênh đích; các điểm Sếp chặn tiến độ ở `docs/pipeline.md` mục 0 | Sếp giao Opus đề xuất cổng duyệt |
| Điều 3 mục 1 | Đường dẫn `facts.md` đổi thành `episodes/<mã>/facts.md` | Khung file mới |
| `title-thumbnail-rules.md` dòng 368 | Hết credit vidIQ thì nhắn Sếp nâng gói (thay "báo Sếp xác nhận có bỏ qua được không"). File vẫn ghi v4.4, sẽ nâng v4.5 cùng mục B3-B4 | Sếp trả lời câu 6 |

## B. Chưa sửa, xin Sếp duyệt để sửa
| # | File và chỗ | Hiện tại | Đề xuất |
|---|---|---|---|
| 1 | Hiến pháp Điều 7a, dòng 1 | "Sếp lấy từ kho, chọn kênh và lịch đăng" | "Sếp lấy từ kho và chọn lịch đăng trên kênh đã định". Hết mâu thuẫn với dòng "kênh đích chốt lúc chọn đề" |
| 2 | Hiến pháp Điều 8 | Claude "ghi nhật ký và đo số liệu" | "ghi nhật ký; phân tích số liệu Sếp đưa" (Sếp tự xem Analytics) |
| 3 | `title-thumbnail-rules.md` lên v4.5: luật xoay vòng ở dòng 128-129, 223 (dấu "\|"), 320 (biến thể thumbnail), 359; mốc "10 tập đầu" (dòng 196, 201) và "30 tập đầu" (mục 0) | Tính chung, không nói theo thứ tự nào | Mọi luật xoay vòng và mốc "N tập đầu" tính **theo từng kênh (bộ áo)**, theo **thứ tự chốt tiêu đề** (giai đoạn 1; sổ ghi ngay lúc đó để tập gối đầu sau thấy được). Mốc "10 tập đầu" của việc sửa sau đăng tính theo **thứ tự đăng** của kênh đó |
| 4 | `title-thumbnail-rules.md` dòng 236-240 (font, màu thumbnail) | Ghi cứng Barlow Condensed, xanh băng, đỏ | Ghi là "bộ áo raumzeugen"; kênh khác theo bộ áo của kênh (`docs/bo-ao.md`). Giữ chung: không cam/vàng, đỏ chỉ cho nguy hiểm |
| 5 | `card-rules.md` mục 4, màu thẻ | Ghi cứng mã màu | Giữ **nghĩa** của màu (thông tin, nguy hiểm/sai/cái chết, nội dung), mã màu theo bộ áo |
| 6 | `title-thumbnail-rules.md` dòng 368 | vidIQ ≥ 80 bắt buộc | Chỉ xin Sếp xác nhận, không sửa chữ: giữ bắt buộc, không có ngoại lệ (máy có cổng `thumbnail-vidiq`) |

Sếp duyệt thì em sửa đúng như bảng B, ghi vào `docs/decisions.md`, rồi mới commit.

**Nếu Sếp bác mục nào ở bảng A**, các file sau đang viết theo mục đó và phải sửa theo: `AGENTS.md` (Bộ máy sản xuất, Trạng thái), `docs/decisions.md` (mục 2026-12-05), `docs/pipeline.md` mục 0, `docs/bo-ao.md`, `docs/craft-playbook.md` B.1, skill `san-xuat-tap`, `quet-song`, `dong-goi`, `tu-lieu`, `core/scripts/plan_lint.py` (đòi ảnh tham chiếu cho ảnh AI), `gen_images.py`, `deliver.py published` (khóa kênh theo bộ áo).
