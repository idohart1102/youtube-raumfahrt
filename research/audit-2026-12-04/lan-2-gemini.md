## (A) Xung đột còn lại giữa các tài liệu
1. **Ai soi ảnh AI & hình**: `docs/craft-playbook.md:235,501` và `docs/channel-dna.md:96` giao Gemini soi ảnh AI/sai thời đại; nhưng `research/agent-pipeline-2026-12-04/de-xuat-v4.md:41,68,89` giao **GPT 6.2 sol** soi toàn bộ hình.
2. **vidIQ bắt buộc hay tùy**: `de-xuat-v4.md:60` và `docs/decisions.md:118` buộc Bước 1 *mỗi đề* phải có số vidIQ (hết credit thì dừng), lệch với `docs/topic-compass.md:23,46,48-53` và `AGENTS.md:26` ("khi lấy được", cho dùng nguồn dự phòng khi vidIQ thiếu dữ liệu).
3. **Cổng giọng & kiểm theo chương**: `de-xuat-v4.md:37-38,42,65-66,70,120` thêm 3 cổng Neon High (kịch bản, nghe giọng, nháp từng chương) và cấm đổi model dự phòng; `AGENTS.md:43-44` và `docs/craft-playbook.md:484-486,499-502` chỉ có 1 cổng duyệt 480p cuối — trái câu "không đổi luật nào" (`de-xuat-v4.md:3`).
4. **Cổng duyệt Sếp ở đóng gói & kịch bản**: `.agents/skills/dong-goi/SKILL.md:22` buộc trình Sếp duyệt `dong-goi.md` trước khi viết; `AGENTS.md:22` và `docs/craft-playbook.md:202` làm `script.vi.md` để Sếp duyệt ý. Nhưng `de-xuat-v4.md:62,65` chỉ cho Neon Med/High chấm, bỏ qua bước Sếp duyệt.
5. **Nhãn ảnh AI & cỡ chữ**: `docs/footage-sources.md:4` vẫn ghi ảnh AI "không ghi chữ AI trên hình", xung đột Hiến pháp 4.5 (`docs/channel-dna.md:27`, `AGENTS.md:41`). Cỡ nhãn "KI-Illustration" 22-24 px (`docs/craft-playbook.md:225`) thấp hơn sàn 24 px (`docs/card-rules.md:43`).
6. **Tốc độ, màn hình kết & font thumbnail**: `docs/topic-compass.md:19` còn ghi "2-4 ngày/tập" (mâu thuẫn `docs/topic-compass.md:25`, `docs/craft-playbook.md:487`: ~1 tập/ngày); `docs/craft-playbook.md:257` giữ nút đăng ký trên màn hình kết (mâu thuẫn trung lập kênh `docs/channel-dna.md:80`); `.agents/skills/dong-goi/SKILL.md:15` chưa cập nhật font nhãn IBM Plex Mono (`docs/title-thumbnail-rules.md:242`).
7. **Đường dẫn & cấu trúc sổ**: `de-xuat-v4.md:60-75` không ghi thư mục gốc `episodes/<mã>/` hay `research/<mã>/` (dễ lẫn media bị gitignore ở `AGENTS.md:62` với `research/<mã>/facts.md` ở `AGENTS.md:32`); `de-xuat-v4.md:149` yêu cầu cột "góc kể" nhưng `docs/kho.md:14` chưa có; `SKILL.md:17` dùng `so-dong-goi.md` cho "cả kênh" thay vì toàn kho.
8. **Nhóm độ dài & phiên bản vai**: `docs/craft-playbook.md:82-84` và `docs/decisions.md:86` bỏ trống mốc 20-22 phút (khác `docs/card-rules.md:20`: "trên 20 đến 30 phút"); `AGENTS.md:29` chỉ ghi chung "Claude", chưa đồng bộ bảng phân vai model ở `de-xuat-v4.md:28-49`.

## (B) Chỗ bất hợp lý nên điều chỉnh
1. **Xoay vòng theo "kênh" nhưng sản xuất vào "kho chung"**: `docs/title-thumbnail-rules.md:128,196,201,320` và `docs/craft-playbook.md:156` xoay vòng khuôn/biến thể/cấu trúc theo tập liên tiếp của 1 kênh; khi Sếp rút từ kho chia cho 2-3 kênh (`docs/channel-dna.md:79`), hai tập cùng khuôn vẫn dễ rơi sát nhau trên cùng một kênh.
2. **Nút thắt Neon High ở nhịp 1 tập/ngày**: `de-xuat-v4.md:53,120` dồn 4 cổng nặng (~12-15 lượt/tập) vào Neon High và cấm đổi model dự phòng — dễ làm tắc toàn dây chuyền gối đầu khi lỗi/rate-limit.
3. **Duyệt trùng giữa bước 4e và 6a**: 4e (`de-xuat-v4.md:70`) Neon High đã xem-nghe từng chương nháp, 6a (`de-xuat-v4.md:72`) ghép từ cache không render lại nhưng lại duyệt toàn bộ 3 đoạn 480p. Nên thu gọn 6a vào mối nối chương, tổng nhịp, âm lượng và khớp lời hứa.
4. **Ngưỡng khớp Whisper 85% quá lỏng**: `de-xuat-v4.md:66` chấp nhận lệch tới 15% (~450 chữ/tập 3.000 chữ); nên nâng ngưỡng lên ≥95% và kiểm 100% tên riêng/số liệu.
5. **Xóa media sau 12 giờ quá sớm**: `de-xuat-v4.md:22,75` xóa sau 12 giờ vào kho, nhưng tập có thể nằm kho nhiều ngày mới đăng và kiểm Content ID; nên giữ cache tối thiểu 7-14 ngày hoặc tới khi đăng công khai xong.
6. **Quy tắc chốt thí nghiệm dễ nhiễu**: `docs/craft-playbook.md:530` lấy mốc +10% trên 3 tập gần nhất dễ bị độ lớn đề tài lấn át (`docs/title-thumbnail-rules.md:10`); nên so trên cùng kênh và ưu tiên giữ chân tại đúng đoạn thử.

## (C) Hệ thống đã đủ để chạy hàng loạt chưa — thiếu gì cụ thể
- **Đã đủ**: khung nguyên tắc biên tập, pháp lý, đóng gói và kiến trúc phân vai (Hiến pháp 4.5, Sổ tay 1.9, Luật tiêu đề/thumbnail v4.4, Bộ máy v4).
- **Chưa đủ để chạy 1 tập/ngày — đang thiếu toàn bộ tầng thực thi**:
  1. **Bộ mẫu Remotion dùng chung** phong cách B nhận `edl.json`, render từng cảnh có cache, trộn âm liền, hỗ trợ 3 loại nhãn, IBM Plex + Barlow Condensed và khung kết trung lập kênh (`AGENTS.md:93`, `de-xuat-v4.md:134-138`).
  2. **Bộ script máy**: kiểm A.9, C.3, `lint` lớp 1 (≥80% video, ngân sách thẻ, trùng clip toàn kho), so Whisper-kịch bản, ảnh ghép 1-3 giây kèm lời/năm, trộn -14 LUFS & cắt 3 đoạn, `gemini_run`, `gpt_review` (sha), `deliver`, và chỉ mục clip đã dùng toàn kho (`de-xuat-v4.md:142-149`).
  3. **Tài liệu vận hành lõi**: `docs/review-brief.md` (tờ 20 lỗi vặt), `docs/qc-checklist.md`, `docs/error-log.md`, `templates/episode/status.yaml`, khuôn prompt từng vai và prompt so kênh mẫu (`de-xuat-v4.md:139-141,150`).
  4. **Skill/runbook thực thi**: hiện mới có `dong-goi` (và `tts` ngoài repo); thiếu quy trình chuẩn cho quét sóng la bàn, tải & lưu bằng chứng giấy phép Content ID, nghiên cứu `facts.md`/viết kịch bản, lập `edl.json`, và rút kho → đăng kênh.
  5. **Hiệu chuẩn & tài sản kênh**: chưa đo tốc độ đọc thật của Konrad (`docs/craft-playbook.md:138`), chưa chốt logo/banner và tên kênh 2-3 (`AGENTS.md:91`), chưa chạy thử end-to-end 1 tập dài 22-26 phút (mới test 58s–2:13).

## (D) Câu hỏi bắt buộc phải hỏi chủ kênh trước khi triển khai
1. **Cổng duyệt của Sếp**: Sếp chỉ chọn đề (Bước 1) hay duyệt thêm `dong-goi.md` (`SKILL.md:22`) và `script.vi.md` (`AGENTS.md:22`)? Nếu không duyệt kịch bản, có bỏ luôn bước tạo `script.vi.md` không?
2. **Phạm vi xoay vòng & 10/30 tập đầu**: Luật xoay vòng khuôn tiêu đề/thumbnail/cấu trúc và lọc góc kể áp cho **toàn kho** hay theo **từng kênh** lúc phân phối?
3. **Đồng bộ vai trò & ngoại lệ**: Chốt GPT 6.2 sol soi toàn bộ hình và xóa dòng Gemini soi ảnh AI (`docs/craft-playbook.md:235`)? Khi vidIQ *thiếu dữ liệu* (không phải hết credit) có tự fallback được không? Nếu Neon High nghẽn lâu, Sếp chọn dừng dây chuyền hay cho phép hạ cổng 3c về Neon Med?
4. **Thời hạn giữ cache/media**: Có đổi mốc xóa 12 giờ (`de-xuat-v4.md:75`) sang giữ tới khi video qua kiểm Content ID (hoặc 7-14 ngày) không?
5. **Chạy rà trước khi lên 1 tập/ngày**: Dù bỏ video thí điểm (`AGENTS.md:87`), Sếp có duyệt chạy 3 tập đầu ở nhịp chậm (2-3 ngày/tập) để đo Konrad, kiểm chi phí Opus/Neon và vá script trước khi bật gối đầu không?
6. **Đường dẫn chuẩn & kênh phụ**: Chốt phân ranh `research/<mã>/` (GitHub) vs `episodes/<mã>/` (local/Drive) và tên/số lượng kênh 2-3 để khóa mẫu `[KANAL]` cùng màn hình kết?

**Điểm sẵn sàng: 5/10** *(Luật và kiến trúc đạt ~8/10, nhưng còn xung đột chưa đồng bộ sau v4 và thiếu toàn bộ tầng code, script kiểm, skill thực thi và chạy rà tập dài).*
