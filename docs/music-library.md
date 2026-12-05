# Thư viện nhạc
Nguồn đã chốt: **YouTube Audio Library**, loại "Attribution not required" (Sếp chốt 2026-12-04). Đây là nguồn nhạc duy nhất YouTube cam kết không bị Content ID; chỉ dùng trên YouTube. Cách đặt nhạc trong tập: sổ tay B.2.

## Thư viện trên máy
- **Thư mục**: `00. Dữ liệu - Nghiên cứu chung/cache/raumfahrt-music/` (`core/config.yaml` mục `paths.music_library`). Không vào Git; sao lưu một bản lên Drive ở `Youtube/10 Raumfahrt (Raumzeugen)/Nhạc`.
- **Cách dùng trong `edl.json`**: `music[].file` ghi đường dẫn tương đối trong thư mục này, ví dụ `"tension/slow-pulse-01.mp3"`. `mix_audio.py` tự tìm file.
- **Sổ bài** `index.md`, đặt cùng thư mục: tên file, tên bài gốc, nghệ sĩ, cảm xúc (căng, buồn, hùng, bí ẩn, nền trung tính), nhịp (BPM), độ dài, ngày tải, loại giấy phép.
  - Opus chọn bài theo cảm xúc của từng đoạn.
  - Không dùng violin bi lụy kéo dài.
  - Một bài không dùng quá 2 lần trong 5 tập liền nhau của cùng một kênh.
- **Quy mô ban đầu**: khoảng 40-60 bài, phủ 5 cảm xúc, ưu tiên nhạc ambient, điện tử nhẹ, piano, synth tối; dài từ 2 phút.

## Lấy nhạc thế nào
- **Không có API.** YouTube Data API không có phần nào cho Audio Library (đã kiểm 2026-12-05). Chỉ tải được bằng tay trong YouTube Studio.
- **Không cần đúng kênh Raumzeugen.** Bài loại "Attribution not required" dùng được cho mọi video YouTube, bất kể tải từ tài khoản nào. Nhưng Studio chỉ mở với tài khoản Google **đã có một kênh YouTube** (kênh nào cũng được).
- **Chrome trên máy** đang đăng nhập YouTube bằng một tài khoản **chưa có kênh**, nên vào studio.youtube.com bị chuyển về trang chủ (kiểm 2026-12-05).
- **Cách làm**: dùng một tài khoản đã có kênh (chuyển tài khoản trong Chrome), hoặc tạo kênh trên tài khoản hiện tại (miễn phí, khoảng 1 phút; Sếp tự bấm hoặc cho Claude làm).
  - Sau đó Claude mở Studio, vào "Audio Library", lọc "Attribution not required", nghe thử, tải 40-60 bài.
  - Ghi `index.md` (tên bài, cảm xúc, nhịp, độ dài, loại giấy phép) và sao lưu một bản lên Drive.
- **Phương án bổ sung** (chỉ khi thư viện thiếu đúng cảm xúc cần, và Sếp duyệt điều khoản):
  - ElevenLabs Music, có API.
  - Lệnh tạo nhạc của vidIQ, tốn credit.
  - Không dùng Pixabay cho tập thật vì rủi ro Content ID.

## Trạng thái
- 2026-12-05: bộ đầu tiên **9 bài** đã tải từ YouTube Audio Library (loại "Attribution not required") bằng tài khoản Google của Sếp có kênh (không phải kênh Raumzeugen). Sổ bài kèm giấy phép từng bài ở `index.md` trong thư mục thư viện. E001 đã trộn bằng bộ này.
- Còn thiếu so với quy mô 40-60 bài: tải thêm dần khi tập sau cần cảm xúc chưa có. Chưa sao lưu lên Drive `Nhạc`.
