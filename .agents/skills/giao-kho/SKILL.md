---
name: giao-kho
description: Bước 6d của Raumzeugen - đưa tập đã được Opus chốt lên kho Drive (Youtube/10 Raumfahrt (Raumzeugen)/Kho), đối chiếu dung lượng, ghi docs/kho.md và chỉ mục tư liệu đã dùng, hẹn xóa media trên máy sau 12 giờ. Dùng ngay sau status.py signoff; chạy bằng GPT 6.2 sol Low hoặc máy.
---

# Giao kho
1. `deliver.py <mã> --dry-run`: xem danh sách file và đích trên Drive.
2. `deliver.py <mã>`. Script tự làm các việc sau:
   - Từ chối nếu file đã đổi sau khi Opus chốt (so mã băm).
   - Tải lên Drive, đối chiếu dung lượng từng file.
   - Ghi dòng `docs/kho.md` ("trong kho", link Drive) và `docs/footage-used.tsv`.
   - Xóa file dựng tạm, hẹn `purge_at` sau 12 giờ.
3. Sau 12 giờ: `deliver.py --purge-due` (skill `san-xuat-tap` chạy đầu mỗi phiên). Script xóa mọi media trên máy của tập, chỉ giữ file chữ.
4. **Báo MrBeast**: mã tập, tiêu đề chính, thời lượng, điểm bản cuối, kênh đích (bộ áo), link Drive, bản lược tiếng Việt (`script.vi.md`).
5. Commit file chữ của tập (`episodes/<mã>/` không gồm media, `docs/kho.md`, `docs/footage-used.tsv`) (MrBeast cho commit và push, 2026-12-05).
