# Phương án gắn logo R lên video Raumzeugen
Ngày 2026-12-06. Người viết: Opus 5.5. Trạng thái: **đề xuất, chưa áp vào luồng**. MrBeast quyết có đưa vào `core/remotion` và `docs/pipeline.md` không. Không đụng E002.

Bộ file: `assets/brand/logo-r/` (bản thắng Orbit-R). Component minh hoạ: `assets/brand/logo-r/remotion/LogoBug.tsx`, `LogoIdent.tsx`. Bản dựng thử: `research/brand/logo-r/remotion-demo/` (render ra `work/logo-demo.mp4`, 10 giây trên tư liệu E001, không vào Git).

> **Sếp sửa 2026-12-06 (thay mục 1 về lúc hiện/ẩn và mục 3 về end screen):** logo R bản **3 màu** (không phải trắng một màu), 88 px, đậm **0,85**, góc phải trên, quầng tối tự động ở cảnh sáng, hiện **liên tục từ giây đầu tới giây cuối**: cả hook, tên chương, lời trích, sa bàn, màn nguồn, end screen. Không ẩn ở đâu, không mờ vào/ra, không ident. Phần tử nào đụng góc phải trên thì dời phần tử đó, không dời logo. E002 bản trong kho theo luật cũ (ẩn ở tên chương, màn nguồn, end screen). Thumbnail không logo. Áp vào `core/` (`LogoBug.tsx`, `logo.py`), MrBeast duyệt thay Sếp.

## Nguyên tắc
- Kênh bán sự tin cậy của tư liệu gốc. Logo phải **lặng**: nhỏ, trắng một màu, hơi trong, không động trong lúc kể.
- Không chồng lên chữ trên hình. Thẻ, nhãn thời điểm, tên người đều nằm **góc dưới trái** (`card-rules.md`). Phụ đề tiếng gốc ở giữa dưới. Nút và thanh điều khiển YouTube ở dưới. Watermark kênh của YouTube Studio ở **góc phải dưới**. Vì vậy logo trong video đặt **góc phải trên**: góc duy nhất còn trống.
- Không thêm chữ "Raumzeugen" cạnh logo trong video. Tên kênh đã có dưới video.

## 1. Logo góc màn hình (bug) trong video
| Thông số | Giá trị đề xuất | Lý do |
|---|---|---|
| File | `raumzeugen-r-bug-256.png` (trắng một màu, bóng mềm xanh đêm sẵn) | Một màu không tranh với tư liệu màu; bóng giữ đọc được trên cảnh sáng (mặt Trăng, mây) |
| Vị trí | góc phải trên, lề phải 52 px, lề trên 44 px (ở 1080p) | Nằm trong vùng an toàn tiêu đề 5%; tránh vùng phụ đề, thẻ, nút và watermark YouTube |
| Cỡ | 88 px cạnh ảnh (chữ R cao khoảng 74 px), tức 8% chiều cao khung | Đọc được trên điện thoại, không nổi hơn tư liệu. Fable kiểm: không cản phụ đề, nút |
| Độ đậm | 0,72 | Đủ thấy ở cảnh tối, không gắt ở cảnh sáng |
| Hiện từ | **sau hook**, tức lúc vào tên chương 1 (khoảng 0:45-2:20 tùy độ dài hook) | Hook là chỗ giữ người xem; màn hình sạch, giống phim tài liệu truyền hình |
| Ẩn khi | tên chương (`ChapterTitle`), lời trích toàn màn (`Quote`), sa bàn, màn hình nguồn (`Sources`), **cả vùng end screen** (đã là vùng không lớp phủ theo `Episode.tsx`), cảnh có chữ thật ở góc phải trên của tư liệu | Không chồng lên chữ; end screen phải trống |
| Ẩn tùy chọn | cảnh tưởng niệm (đề có người chết, hiến pháp Điều 3 mục 5) | Tôn trọng, khoảnh khắc lặng |
| Chuyển | mờ vào/ra 0,5 giây, không bay, không xoay | Lặng |

**Cách làm trong Remotion** (khi MrBeast duyệt):
- Chép `LogoBug.tsx` vào `core/remotion/src/components/`, ảnh bug vào `core/remotion/public/brand/`.
- Trong `Episode.tsx`, đặt `<LogoBug />` ở lớp trên cùng, dưới lớp hạt phim, với:
  - `startAt` = mốc tên chương 1 (`ep.chapters[0].start`);
  - `endAt` = `ep.endscreen.start`;
  - `hide` = tự sinh từ dữ liệu tập: khoảng thời gian của mọi tên chương, `quotes`, `sources`, cảnh `kind: 'sabaan'`, cộng danh sách tay `logo_hide` trong `edl.json` (cảnh tư liệu có chữ góc phải trên).
- Thêm vào bộ áo (`skins.ts`) một ô `logo: {bug: 'brand/raumzeugen-r-bug-256.png', size: 88, opacity: 0.72}`. Kênh 2-3 có logo riêng thì đổi theo bộ áo; bộ áo chưa có logo thì không hiện bug.
- **Không render lại cả tập**: bug là lớp phủ theo cảnh, nên tập mới tự có. Tập đã giao kho (E001, E002) giữ nguyên, trừ khi MrBeast muốn thêm (khi đó render lại theo cảnh có cache, rồi qua lại lớp chặn 3-4).
- Ghi vào `docs/bo-ao.md` và cổng GPT soi ảnh ghép: kiểm bug không đè chữ của tư liệu.

## 2. Ident (nhận diện động ngắn)
- `LogoIdent.tsx`: 1,6 giây. Chữ R hiện, quỹ đạo vẽ một vòng, vệ tinh đỏ bật. Nền `#05080f`. Không âm thanh riêng (nếu muốn, một tiếng "tick" rất nhỏ khớp lúc chấm đỏ hiện).
- **Đề xuất: KHÔNG đặt ident ở đầu video.** Giây đầu là hook; kênh tài liệu DACH thắng nhờ vào thẳng cảnh (sổ tay A, hook 30-140 giây). Logo ở 5 giây đầu làm tụt giữ chân.
- **Dùng ident ở**: (a) chuyển từ hook sang chương 1, thay cho tên chương đầu hoặc ngay trước nó, 1,2-1,6 giây; (b) đầu màn hình nguồn ở cuối video. Không dùng ở mọi chương (lặp, làm chậm nhịp).
- Tham số: `size` 360 px ở 1080p, `durationInFrames` 48 ở 30 fps. Ident dùng 3 lớp rời `raumzeugen-r-layer-{letter,orbit,dot}-2048.png`.
- Thử nghiệm: theo hiến pháp Điều 6, có thể khai thí nghiệm ident ở chỗ (a) trên 2-3 tập, so tỉ lệ giữ chân quanh phút 1-3.

## 3. End screen
- Vùng end screen đã trống theo luật hiện hành (15-20 giây cuối). Không vẽ nút giả.
- Khi đăng, gắn trong YouTube Studio: 1 video gợi ý (video tốt nhất cho người xem) + 1 danh sách phát, cộng **phần tử "Đăng ký"**. Phần tử đăng ký của YouTube tự dùng avatar kênh, nên avatar mới tự hiện, không cần vẽ logo vào video.
- Có thể đặt logo master rất mờ (opacity 0,12, 600 px) ở giữa vùng end screen làm nền, nhưng **đề xuất không**: luật hiện hành nói vùng này không lớp phủ; đổi thì phải hỏi MrBeast.

## 4. Watermark kênh trong YouTube Studio (nút đăng ký)
- File: `raumzeugen-r-watermark-150.png` (150x150, trắng một màu, nền trong, bóng mềm). YouTube hiện ở góc phải dưới, bấm vào là đăng ký.
- Thời gian hiện: "Tùy chỉnh thời gian bắt đầu" khoảng **phút 1:00** (sau hook), hoặc "Toàn bộ video".
- **Cảnh báo hai logo**: nếu đã ghi bug góc phải trên vào video thì watermark Studio thành logo thứ hai. Hai lựa chọn:
  - **A (đề xuất)**: có bug trong video + watermark Studio **bật** (nó là nút đăng ký, có ích) — hai vị trí khác góc, logo một màu nhỏ, chấp nhận được.
  - B: không ghi bug vào video, chỉ dùng watermark Studio. Đơn giản nhất, nhưng watermark không có trên bản tải lại và Shorts.
- Việc bật watermark là việc của Sếp trên kênh thật. Agent không đổi gì trên kênh.

## 5. Thumbnail
- **Không đặt logo lên thumbnail.** Lý do: `title-thumbnail-rules.md` dành diện tích cho một chủ thể và ít chữ; logo nhỏ không tăng CTR, làm rối, và kênh đã có avatar cạnh tiêu đề trên trang chủ. Ngoại lệ: không có.
- Màu thumbnail giữ như luật hiện hành; logo mới dùng đúng bảng màu nên không xung đột.

## 6. Avatar
- File: `raumzeugen-r-avatar-800.png` (800x800, nền `#05080f`, logo chiếm 66% để không bị cắt khi YouTube cắt tròn). Đọc được ở 98 px trên giao diện sáng và tối (ảnh xem trước).
- Thay avatar Trái Đất cũ: Sếp làm trên YouTube Studio khi duyệt. Banner hiện có (chân trời Trái Đất, chữ RAUMZEUGEN) vẫn hợp màu với logo mới; nếu muốn, thêm logo trắng nhỏ trước chữ RAUMZEUGEN ở bản banner sau.

## 7. Các file khác
| File | Dùng cho |
|---|---|
| `raumzeugen-r-master-2048.png` | Bản gốc trên nền tối (trắng, xanh băng, đỏ) |
| `raumzeugen-r-master-light-bg-2048.png` | Nền sáng (xanh đêm, xanh đậm, đỏ) |
| `raumzeugen-r-mono-white-2048.png`, `-mono-navy-2048.png` | Một màu trắng / xanh đêm |
| `raumzeugen-r-layer-*-2048.png` | 3 lớp rời cho ident |
| `du-phong/` | Bản dự phòng A1c, đủ bộ |

## 8. Việc MrBeast cần quyết
1. Có ghi bug góc phải trên vào video không (đề xuất: có, từ tập mới tiếp theo sau E002).
2. Có dùng ident ở chỗ chuyển hook sang chương 1 không (đề xuất: thử 2-3 tập như một thí nghiệm).
3. Lựa chọn A hay B cho watermark Studio (đề xuất A).
4. Trình Sếp đổi avatar (Sếp làm trên kênh).
