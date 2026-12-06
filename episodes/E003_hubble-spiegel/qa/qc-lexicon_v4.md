Đã nghe toàn bộ [thu.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-lexicon_20261206-120015/thu.mp3) (vòng 4, 3 câu thử, tổng khoảng 27 giây) và đối chiếu từng tên theo `mau.json`.

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | Endeavour | SAI | "In-de-wär" (nghe như cụm Đức "in de Wehr", trọng âm dồn sai sang âm tiết cuối `-wär` thay vì âm tiết giữa `-dew-`) | `Endéwwer` (đổi `In-` sang `En-` để tránh bị tách như giới từ Đức "in", gắn dấu sắc `é` ép trọng âm vào âm tiết 2 và giữ nguyên âm ngắn nhờ `ww`) |
| 2 | Story Musgrave | SAI | "Story Mass-greif" / "Story Maß-greif" (`Story` đọc đúng `/ˈstɔri/`, nhưng `Massgrejf` bị Đức hóa vần `-ejf` thành `-greif` `/aɪ/`, giống từ Đức *Greif*) | `Story Mass-grehw` (chỉ cần sửa mục `Musgrave` thành `Mass-grehw` để giữ nguyên âm `/eː/` giống cách đọc Đức chuẩn, tránh tuyệt đối vần `/aɪ/`) |
| 3 | Musgrave | SAI | "Mass-greif" / "Maß-greif" (âm tiết thứ hai đọc rõ nguyên âm đôi Đức `/aɪ/` như *Greif* thay vì `/eɪ/` hay `/eː/`) | `Mass-grehw` (gạch nối tách âm tiết và dùng `eh` theo chuẩn chính tả Đức như `Gehnesis`, `Rohmen` trong `lexicon.yaml` để chặn hẳn lỗi đọc thành "greif") |

**Nhận xét ngắn:**
- Các tên khác xuất hiện cùng câu 2 và 3 (`Ritscherd Kavvi`, `Kenneth Bauerssox`, `Jeffrey Hoffman`, `Kathryn Thornton`, `Tom Ejkers`) đều nghe rõ và tự nhiên.
- Riêng 2 tên đang thử lại ở vòng 4 (`Endeavour` và `Musgrave`, xuất hiện ở cả 3 câu) đều chưa đạt chuẩn phát âm phim tài liệu Đức: `Indewwer` bị lệch trọng âm thành "in de Wehr", còn `Massgrejf` bị TTS kéo về từ gần mặt chữ tiếng Đức là *Greif*. Cần sửa `core/lexicon.yaml` và chạy thử lại vòng 5.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 20; LỖI NẶNG: 3.
