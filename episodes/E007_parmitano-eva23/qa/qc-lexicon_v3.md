Đã nghe toàn bộ bản thử [thu.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-lexicon_20261208-141759/thu.mp3) (vòng 3, 4 câu thử đối chứng giữa mục trong `core/lexicon.yaml` và chữ gốc).

### Bảng chấm từng câu

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
| --- | --- | --- | --- | --- |
| 1 | David Korth | ĐÚNG | „Deewid Kort“ (`/ˈdeːvɪt kɔʁt/`) — rõ, tự nhiên theo cách phát thanh viên phim tài liệu Đức đọc tên người Mỹ, không bị vỡ âm hay thành „Deschwid“ | — |
| 2 | David Korth (chữ gốc) | SAI | „Dahwid Kort“ (`/ˈdaːvɪt kɔʁt/`) — Đức hóa tên Mỹ thành cách đọc tiếng Đức „Dah-wit“ | Dehwid Kort (giữ mục từ điển như câu #1) |
| 3 | ISS-Programms | ĐÚNG | „I-Es-Es-Programms“ (`/iː ɛs ɛs pʁoˈɡʁams/`) — đúng chuẩn viết tắt tiếng Đức, trôi chảy, không bị „Ai-Es-Es“ hay „I-Ace-Ace“ | — |
| 4 | ISS-Programms (chữ gốc) | SAI | „Ai-Es-Es-Programms“ (`/aɪ ɛs ɛs pʁoˈɡʁams/`) — đọc theo tiếng Anh, lệch thói quen người xem Đức | Ih-Äss-Äss-Programms (giữ mục từ điển như câu #3) |

### Nhận xét ngắn
- Cả 2 mục đang áp trong `core/lexicon.yaml` (`David Korth: Dehwid Kort` ở câu #1 và `ISS-Programms: Ih-Äss-Äss-Programms` ở câu #3) đều đọc **ĐÚNG**, tự nhiên, không có lỗi phát âm hay khựng nhịp.
- Hai câu đối chứng `(chữ gốc)` (#2 và #4) đều **SAI** do Konrad tự Đức hóa „David“ thành „Dahwid“ và Anh hóa „ISS“ thành „Ai-Es-Es“, xác nhận bắt buộc giữ cả 2 mục trong `core/lexicon.yaml`. Không có lỗi nặng nào ở cấu hình từ điển đang áp dụng.

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
