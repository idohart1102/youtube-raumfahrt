Đã nghe toàn bộ file [thu.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-lexicon_20261210-130029/thu.mp3) (vòng 3, 4 câu thử đối chứng giữa mục trong `core/lexicon.yaml` và chữ gốc).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | PAM | ĐÚNG | Pe-A-Em (`/peː aː ɛm/`), đánh vần từng chữ viết tắt rõ ràng, tự nhiên theo chuẩn tiếng Đức | — |
| 2 | PAM (chữ gốc) | SAI | Pahm (`/paːm/`), đọc gộp thành một từ với âm `a` kéo dài, không đánh vần chữ viết tắt và nghe gượng trong ngữ cảnh phim tài liệu Đức | Peh-A-Em |
| 3 | Beta Carinae | ĐÚNG | Beta Ka-ri-nä (`/ˈbeːta kaˈʁiːnɛ/`), trọng âm đúng vào `-ri-`, đuôi Latinh `-ae` đọc gọn thành `-ä`, chuẩn cách đọc tên sao thiên văn của người Đức | — |
| 4 | Beta Carinae (chữ gốc) | SAI | Beta Ka-ri-na-e (`/ˈbeːta kaˈʁiːna.e/`), tách đuôi Latinh `-ae` thành hai âm tiết rời `a-e`, sai chuẩn đọc tên sao trong tiếng Đức | Beta Karihnä |

### Nhận xét ngắn
- **Hai mục đang khai trong `core/lexicon.yaml`** (`PAM: Peh-A-Em` ở câu #1 và `Beta Carinae: Beta Karihnä` ở câu #3) đều đọc **ĐÚNG** (2/2), rõ ràng và tự nhiên; nên **giữ nguyên** hai mục này, không cần sửa thêm.
- **Hai câu đối chứng chữ gốc** (#2 `PAM (chữ gốc)` và #4 `Beta Carinae (chữ gốc)`) đều **SAI**, xác nhận không thể bỏ mục từ điển. Vì bảng thử `mau.json` có 2/4 dòng SAI và quy tắc chỉ tính ĐẠT khi mọi dòng đều ĐÚNG, kết luận của vòng thử này ghi theo đúng tỷ lệ chấm bảng.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 50; LỖI NẶNG: 2
