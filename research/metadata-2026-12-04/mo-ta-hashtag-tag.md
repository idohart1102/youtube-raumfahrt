# Nghiên cứu mô tả video, hashtag và tag trong ngách (2026-12-04)

## Dữ liệu
- 54 video tiếng Đức trong ngách vũ trụ và lịch sử vũ trụ. Danh sách lấy từ các nghiên cứu trước (`research/niche-dna-2026-12-04/`, `research/packaging-2026-12-04/`).
- Metadata (mô tả, tag, view) lấy bằng `vidiq_get_videos_by_ids`, 2 lượt gọi. Phân tích bằng Python.
- 30 video từ 50k view trở lên, 24 video dưới 50k. Gồm kênh tài liệu nhỏ (Sternenakte, Kosmos Archiv, Akte Ernstfall), kênh có người dẫn (Astro-Tim, Mars Chroniken, SENKRECHTSTARTER), kênh đài (WELT Space, tagesschau, SWR Doku) và kênh AI giật tít.

## Số đo
| Chỉ số | Giá trị |
|---|---|
| Độ dài mô tả | Trung vị khoảng 1.490 ký tự (nhóm từ 50k view: 1.620; nhóm dưới 50k: 1.410) |
| Dòng đầu mô tả | Trung vị khoảng 200 ký tự. Chỉ 8/54 lặp lại tiêu đề |
| Có hashtag | 38/54. Trung vị 3 hashtag. Nhóm từ 50k view: 3; nhóm dưới 50k: 5 |
| Vị trí hashtag | Phần lớn ở **cuối mô tả** (hashtag đầu tiên nằm sau 85% độ dài ở 29/38 video) |
| Có tag | 41/54. Trung vị 18 tag, khoảng 250 ký tự. Hai nhóm view gần như ngang nhau |
| Có chương (mốc thời gian) | Chỉ 14/54 |
| Có mục nguồn rõ ("Quellen", "Sources", "Bildnachweis") | 19/54 |
| Nhắc đến AI trong mô tả | 11/54 |
| Emoji trong 300 ký tự đầu | 10/54, chủ yếu kênh AI (Kosmos Archiv) |

**Hashtag hay gặp**: #nasa (18), #weltraum (18), #raumfahrt (13), #wissenschaft (10), #astronomie (7), #voyager1 (6), #sonnensystem (6), #apollo, #mondlandung, #mond (5).

**Tag hay gặp**: raumfahrt (24), weltraum (20), nasa (18), universum, astronomie (10), sonnensystem (9), weltall (8), dokumentation (7), tên kênh (sternenakte 6), weltraum doku, raumfahrt geschichte, weltraum doku deutsch, raumfahrtgeschichte, sowjetische raumfahrt (4-5).

## Kênh làm thế nào
- **Sternenakte** (nhiều view nhất trong nhóm kênh nhỏ):
  - Mô tả ngắn (670-1.650 ký tự). Mở bằng một cảnh có năm ("1973 öffnet ein Astronaut…", tức năm 1973 một phi hành gia mở…).
  - Đoạn 2 nhắc góc Đức (nhà nghiên cứu ở Tübingen), gợi điều bất ngờ nhưng không lộ hết.
  - Một dòng mời đăng ký, dòng "Quellen", rồi **đúng 3 hashtag** (tên sứ mệnh + #NASA + #Weltraum).
  - 13-23 tag: tên riêng, chủ đề, "Weltraum Doku deutsch", tên kênh.
- **Akte Ernstfall** (Challenger, 32 phút):
  - Đoạn mở là cả câu chuyện nén lại, có ngày, giờ, nơi chốn.
  - 14 chương có tên. "Sources / Quellen" ghi báo cáo chính thức. "Bild- und Filmmaterial" ghi từng kho lưu trữ kèm "gemeinfrei" (phạm vi công cộng). Ghi giấy phép nhạc CC BY.
  - 4 hashtag. 20 tag gồm tên kênh, thể loại ("Doku deutsch", "Archivaufnahmen"), tên riêng (Boisjoly, Spacelab D1, Furrer, Messerschmid).
- **WELT Space**: dòng đầu lặp tiêu đề, mô tả kiểu bản tin, 6-10 hashtag, 32-39 tag (gồm cả từ rất chung như "Energie", "Stern"). Đây là cách làm của kênh đài lớn, không phải mẫu cho kênh nhỏ.
- **Kosmos Archiv** (AI): emoji, gạch đầu dòng "Das erwartet dich im Video" (những gì bạn sẽ xem), 14 hashtag, không có tag.
- **Astro-Tim**: 3 hashtag cố định của kênh (#weltall #wissenschaft #weltraum), có "Quellen" kèm link, nhiều link tài trợ và cửa hàng.

## Điều rút ra
1. **[S] Metadata không quyết định view.** Video nhiều view nhất mẫu (TheSimplySpace, 980k) không có hashtag nào. SENKRECHTSTARTER không dùng hashtag. Số tag ở nhóm view cao và thấp gần như bằng nhau. Mô tả, hashtag và tag là **vệ sinh cơ bản**: giúp tìm kiếm, gợi ý chủ đề cho YouTube và tạo niềm tin. Chúng không phải đòn bẩy tăng trưởng (nhất quán với DNA 3.1 mục 0: đề tài và đóng gói mới quyết định).
2. **Hashtag**: chuẩn của ngách là **3 hashtag, ở cuối mô tả**. Kênh AI và kênh giật tít dùng 8-14. Theo YouTube, 3 hashtag đầu hiện phía trên tiêu đề; dùng quá nhiều sẽ bị bỏ qua.
3. **Tag**: khoảng 15-20 tag là mức phổ biến. Tag hữu ích nhất là tên riêng (sứ mệnh, người, tàu), biến thể tên tiếng Anh và tiếng Đức, và cụm thể loại tiếng Đức ("Weltraum Doku deutsch"). YouTube cho biết tag chỉ đóng vai trò nhỏ, chủ yếu giúp với lỗi chính tả.
4. **Mục nguồn và chương ít kênh làm** (19/54 và 14/54). Đây là chỗ Raumzeugen khác biệt rẻ nhất, đúng với lời hứa "Geprüfte Geschichte" (lịch sử đã kiểm chứng).
5. **Dòng đầu mô tả** ở kênh kể chuyện tốt là một cảnh, không lặp tiêu đề, không emoji.

## Quy định của YouTube cần biết (kiểm lại trước tập 1)
- Mô tả tối đa 5.000 ký tự. Chỉ khoảng 1-2 dòng đầu hiện trước khi người xem bấm "thêm".
- Hashtag: 3 hashtag đầu trong mô tả hiện phía trên tiêu đề, nếu tiêu đề không có hashtag. Trên 60 hashtag thì YouTube bỏ qua toàn bộ. Hashtag không liên quan bị coi là siêu dữ liệu gây hiểu lầm (vi phạm chính sách spam).
- Tag: tổng tối đa 500 ký tự. Tag không liên quan cũng bị coi là siêu dữ liệu gây hiểu lầm.
- Chương: mốc đầu tiên phải là 0:00, ít nhất 3 chương, mỗi chương dài ít nhất 10 giây.
