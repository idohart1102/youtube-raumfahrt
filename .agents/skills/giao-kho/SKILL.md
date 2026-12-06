---
name: giao-kho
description: Bước 6d của Raumzeugen - đưa tập đã được Opus chốt lên kho Drive (Youtube/10 Raumfahrt (Raumzeugen)/Kho), đối chiếu dung lượng, ghi docs/kho.md và chỉ mục tư liệu đã dùng, hẹn xóa media trên máy sau 12 giờ. Dùng ngay sau status.py signoff; luồng v4: Sonnet 5.5 chạy (hoặc máy).
---

# Giao kho
1. `deliver.py <mã> --dry-run`: xem danh sách file và đích trên Drive.
2. `deliver.py <mã>`. Script tự làm các việc sau:
   - Từ chối nếu file đã đổi sau khi Opus chốt (so mã băm).
   - Tải lên Drive, đối chiếu dung lượng từng file.
   - Ghi dòng `docs/kho.md` ("trong kho", link Drive) và `docs/footage-used.tsv`.
   - **Thumbnail** (luật v5.0 mục 3.5): chỉ giao bản Sếp chọn. Sếp chưa chọn thì giao video và gói chữ, **chưa giao thumbnail**, sổ kho ghi "THUMBNAIL CHỜ SẾP CHỌN", 2 phương án giữ ở máy (`--purge-due` không xóa).
   - **Tên trên kho mang điểm vidIQ và nghĩa tiếng Việt** (luật v5.3, Sếp chốt 2026-12-06): `<mã>_thumb_PA<n>-<mô tả ngắn>-vidiq<điểm>-vi-<nghĩa không dấu>.jpg`, máy đặt từ `qa/vidiq_thumb.md` và `qa/thumb_choice.json`. **Thumbnail chưa có điểm vidIQ không vào kho**: giao video và gói chữ, giữ thumbnail ở máy, sổ kho ghi "THUMBNAIL CHƯA VÀO KHO: chưa có điểm vidIQ"; chấm xong (`status.py vidiq`) thì `deliver.py thumb <mã>`.
   - Xóa file dựng tạm, hẹn `purge_at` sau 12 giờ.
2b. Sếp chọn thumbnail sau khi tập đã vào kho: `status.py thumb-choice <mã> --pick 1|2|both --note "…"` → `prune.py <mã> --apply` → `deliver.py thumb <mã>` (giao đúng bản Sếp chọn, sửa ghi chú sổ kho).
3. Sau 12 giờ: `deliver.py --purge-due` (skill `san-xuat-tap` chạy đầu mỗi phiên). Script xóa mọi media trên máy của tập, chỉ giữ file chữ.
4. **Báo MrBeast**: mã tập, tiêu đề chính, thời lượng, điểm bản cuối, kênh đích (bộ áo), link Drive, bản lược tiếng Việt (`script.vi.md`), trạng thái thumbnail (Sếp đã chọn / còn chờ Sếp chọn trên item của tập).
5. Commit file chữ của tập (`episodes/<mã>/` không gồm media, `docs/kho.md`, `docs/footage-used.tsv`) (MrBeast cho commit và push, 2026-12-05).
