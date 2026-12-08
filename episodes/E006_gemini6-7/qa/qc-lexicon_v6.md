Đã nghe toàn bộ file [thu.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-lexicon_20261208-165833/thu.mp3) (4 câu thử nối liền, đủ âm thanh rõ ràng từ đầu đến cuối).

| # | Từ | ĐÚNG/SAI | Nghe thành | Đề xuất cách viết cho TTS nếu SAI |
|---|---|---|---|---|
| 1 | China Lake | ĐÚNG | „Tschai-na Leik“ (`/ˈtʃaɪ̯na leɪ̯k/`), rõ âm tắc-xát `/tʃ/`, nguyên âm `/aɪ̯/` chuẩn, nối mượt không khựng ở dấu gạch nối, „Lake“ đọc tự nhiên kiểu Anh | — |
| 2 | China Lake (chữ gốc) | SAI | „Schai-na Leik“ (`/ˈʃaɪ̯na leɪ̯k/`), mất âm `/t/` ở đầu (nghe như „Shaina Lake“ thay vì „Tschaina Lake“) | `Tschai-na Lake` |
| 3 | Gemini-Raketen | ĐÚNG | „Gem-mi-ni-Raketen“ (`/ˈɡɛmini-ʁaˌkeːtn̩/`), âm `/ɡ/` cứng kiểu Đức, nguyên âm `/ɛ/` ngắn gọn, nối tự nhiên vào „-Raketen“, không khựng ở `mm` | — |
| 4 | Gemini-Raketen (chữ gốc) | ĐÚNG | „Ge-mi-ni-Raketen“ (`/ˈɡeːmini-ʁaˌkeːtn̩/`), âm `/ɡ/` cứng kiểu Đức, nguyên âm `/eː/` hơi dài hơn câu 3 một chút nhưng hoàn toàn tự nhiên theo chuẩn phát âm tiếng Đức | — |

### Nhận xét ngắn
- Cả hai mục đang đặt trong `core/lexicon.yaml` (**#1 `Tschai-na Lake`** và **#3 `Gemmini-Raketen`**) đều đọc **ĐÚNG**, tự nhiên theo tai người xem phim tài liệu Đức.
- Lỗi duy nhất rơi vào câu đối chứng chữ gốc **#2 `China Lake (chữ gốc)`** (thiếu âm `/t/` thành „Schai-na Lake“), khẳng định cần giữ mục `China Lake: Tschai-na Lake`.
- Ở **#4 `Gemini-Raketen (chữ gốc)`**, lượt đọc này cho ra `/ˈɡeːmini/` đúng chuẩn Đức (không bị trượt sang `/dʒ/`), nhưng giữ mục `Gemini-Raketen: Gemmini-Raketen` (#3) giúp đồng nhất nguyên âm ngắn `/ɛ/` với mục `Gemini: Gemmini` của toàn tập và tránh dao động TTS.
- Do quy tắc chấm chỉ **ĐẠT** khi mọi dòng đều **ĐÚNG** (câu #2 SAI), kết luận chung của lượt kiểm này là **KHÔNG ĐẠT**.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 75; LỖI NẶNG: 1.
