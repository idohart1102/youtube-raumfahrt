# Bộ áo theo kênh
Sếp chốt 2026-12-05: **mỗi kênh trong ngách một bộ áo riêng**, để các kênh không trông như cùng một nơi làm.

## Bộ áo là gì
- **Phần đổi theo kênh**: bảng màu, font, xử lý màu phim tư liệu, kiểu tên chương, độ hạt phim, **logo góc** (ô `logo`: ảnh, cỡ, lề, độ đậm; bộ áo không có ô này thì video không có logo). Sau này có thể đổi thêm kiểu thẻ và kiểu chuyển cảnh.
- **Phần giữ chung**: code dựng (`core/remotion/`) và mọi luật nội dung (hiến pháp, sổ tay, luật thẻ).
- **Cách khai báo**: mỗi bộ áo là một mục trong `core/remotion/src/skins.ts`. Tập chọn bộ áo qua ô `skin` trong `status.yaml`.

## Nhóm luật áp lên mọi bộ áo
- Nhãn "Symbolbild" và "KI-Illustration" chỉ còn ở E001; từ E002 không có hai nhãn này. Nhãn thời điểm giữ đúng vị trí, cỡ chữ và độ mờ theo hiến pháp Điều 3 mục 3 và `card-rules.md`.
- Tên chương trên hình chỉ ghi tên chương, không chữ "KAPITEL" và không số chương (Sếp chốt 2026-12-06, hiệu lực ngay); bộ áo không thêm dòng chữ nhỏ (kicker) trên tên chương.
- Nhãn trên hình kiểu phim tài liệu (Sếp chốt 2026-12-06, hiệu lực ngay; `card-rules.md` mục 6): nhãn Mono chỉ ghi người/nơi/thời điểm, chỉ ở lần đầu, không giải thích loại hình, không đặt trên hình đứng thay; dấu FALSCH / X đỏ tối đa 1 mỗi tập. Bộ áo chỉ đổi kiểu chữ, màu của nhãn, không đổi các luật này.
- Chữ trên thẻ từ 58 px, nhãn từ 24 px. Font phải có giấy phép OFL hoặc tương đương, đủ ä ö ü ß và ngoặc kép „…“.
- Không dùng màu cam, vàng hổ phách hay khuôn đồ họa của Sternenakte và Tiefe & Ferne. **Áp cho hình trong video**; thumbnail từ E009 được chữ vàng ở dòng nhấn (`title-thumbnail-rules.md` mục 3.8, Sếp chốt 2026-12-11).

## Thumbnail theo bộ áo
- Thumbnail dùng font và màu nhấn của bộ áo; luật bố cục chung theo `title-thumbnail-rules.md`.
- Bộ áo raumzeugen, **từ E009** (`title-thumbnail-rules.md` mục 3.8, Sếp chốt 2026-12-11): Barlow Condensed ExtraBold IN HOA, dòng 1 trắng `#FFFFFF`, dòng 2 vàng rực `#FFD400` / `#FFC800`, viền đen + đổ bóng; mũi tên trắng dày. Dựng bằng `core/scripts/thumb_layers.py`.
- E001-E008: Barlow Condensed ExtraBold, trắng cộng xanh băng, đỏ cho nguy hiểm (`render_thumb.py` của skill `dong-goi` và `thumb_layers.py`).
- Thêm bộ áo mới thì thêm thông số thumbnail vào `render_thumb.py`, cùng lúc với `skins.ts`.

## Danh sách
| Bộ áo | Kênh | Màu | Font | Trạng thái |
|---|---|---|---|---|
| `raumzeugen` | Raumzeugen | nền #05080f, xanh băng #8fd3ff, đỏ #ff5a4f; logo R 3 màu góc phải trên, 88 px, đậm 0,80 (từ E002; Sếp đổi từ 0,85 ngày 2026-12-06) | Barlow Condensed, IBM Plex Sans/Mono/Serif | đang dùng |
| (kênh 2) | chưa đặt tên | | | chờ Sếp đặt tên kênh |
| (kênh 3) | chưa đặt tên | | | chờ Sếp đặt tên kênh |

## Nhận diện kênh Raumzeugen (Raumfahrt Archiv)
- Sếp chốt 2026-12-12: **logo phương án 1**, **banner phương án 2**.
- Mô tả kênh tiếng Đức (`docs/channel-page.md`): **không hứa hẹn lịch đăng video**; chứa từ khoá hot chuẩn SEO, lấy từ vidIQ.

## Quy trình
1. **Khi chọn đề**, Sếp chọn luôn kênh đích. Kênh đích quyết định bộ áo: `new_episode.py --skin <bộ áo>`.
2. **Video trong kho** đã mang bộ áo của kênh đích. Muốn đổi kênh thì chỉ được đổi sang kênh cùng bộ áo, hoặc render lại hình với bộ áo khác. Render lại thì làm lại lớp chặn 3 và 4.
3. **Thêm bộ áo mới**:
   - Thêm một mục vào `skins.ts`, kèm font mới nếu có (file vào `core/remotion/public/fonts/`, khai trong `fonts.ts`).
   - Render một tập giả dưới 60 giây.
   - GPT 6.2 sol soi ảnh ghép xem nhãn có đúng luật không.
   - Ghi dòng mới vào bảng trên.
   - Chỉ sửa giữa hai tập (khóa code trong tập).
