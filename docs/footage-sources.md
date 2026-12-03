# Kho tư liệu hợp pháp và cách lấy
Cập nhật: 2026-12-03, từ video thử Laika. Thứ tự ưu tiên: video > ảnh > đồ họa > ảnh AI (9router, ghi "KI-Illustration").

## Nguồn đã dùng được
| Nguồn | Giấy phép | Cách lấy | Ghi chú |
|---|---|---|---|
| NASA Image and Video Library | Phạm vi công cộng (NASA). Tránh logo NASA dùng như quảng cáo | API `https://images-api.nasa.gov/search?q=<từ>&media_type=video`, file ở `/asset/<nasa_id>` (chọn bản `~large.mp4`) | Video Trái Đất 4K (jsc2021m000138) phải chọn đoạn không lộ thiết bị ISS |
| "Soviets in Space" I-IV (1968), US-Nationalarchiv ARC 617154-617157 | CC0 theo archive.org | Bản YouTube của PublicResourceOrg tải bằng yt-dlp: nhanh. archive.org rất chậm (khoảng 100 KB/s) | Cảnh quay màu thập niên 1960 chưa dựng, có cả bảng clapper. Cẩn thận lệch thời đại khi kể chuyện thập niên 1950 |
| Universal Newsreel (collection `universal_newsreels` trên archive.org) | archive.org ghi phạm vi công cộng. NARA ghi "có thể có hạn chế bản quyền". Rủi ro thấp, ghi rõ trong bảng nguồn | Tải `https://archive.org/download/<id>/<id>.mp4` | Bản tin 1957-1967. Ví dụ `1957-10-07_New_Moon` (hoạt hình phóng Sputnik) |
| Wikimedia Commons (ảnh) | Kiểm từng file bằng API `prop=imageinfo&iiprop=extmetadata` (LicenseShortName) | Có ảnh tem bưu chính Laika (PD), Sputnik 2 trên trời Florida 1958 (PD), mô hình Sputnik 2 (CC BY 4.0, Stolbovsky) | Video trên Commons về chủ đề này rất ít |

## Nguồn nên thử cho các tập sau
- NASA History và các kho phim Apollo, Skylab, tàu con thoi (phạm vi công cộng): dày nhất. Nên mở kênh bằng đề NASA.
- ESA: nhiều video và ảnh theo CC BY-SA 3.0 IGO, ghi "ESA". Kiểm giấy phép từng file, vì một số dùng "ESA Standard Licence" (hạn chế).
- DLR: kiểm điều khoản từng file.
- JAXA: có điều khoản dùng tự do kèm ghi nguồn cho một phần tư liệu. Phải kiểm.

## Không dùng
- British Pathé, Getty, AP, Reuters: có bản quyền.
- Phim Liên Xô và Roscosmos chưa rõ giấy phép.
- Tranh vẽ của nghệ sĩ trong phim tư liệu (ví dụ tranh vũ trụ của Leonov).
- Kênh YouTube re-upload không rõ nguồn.
- Bất kỳ đoạn có watermark.

## Quy trình chọn cảnh
1. Tải nguồn vào `footage-raw/` (gitignored). Ghi giấy phép vào bảng nguồn của tập ngay khi tải.
2. Lập ảnh ghép khung hình mỗi 15-20 giây để biết nội dung. Dò điểm cắt bằng `ffmpeg -vf "select='gt(scene,0.3)',showinfo"`.
3. Chọn đoạn theo câu kịch bản, cắt thành `clips/cNN.mp4` theo `edl.json` (nguồn, mốc vào, độ dài, mô tả).
4. Kiểm mỗi đoạn bằng 3 khung (đầu, giữa, cuối): không có bảng clapper, không dính chỗ chuyển cảnh, đúng nội dung.
5. Gemini 4 quét phim dài 50 phút thường lỗi (bị chặn quyền chạy lệnh, lỗi 503). Dùng Gemini cho bản dựng ngắn, còn chọn cảnh thì tự xem ảnh ghép.
