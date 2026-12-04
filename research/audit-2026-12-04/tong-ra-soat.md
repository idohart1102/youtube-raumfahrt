# Rà soát tổng thể bộ quy định trước khi sản xuất hàng loạt (2026-12-04)
Nguồn rà soát:
- (1) Claude tự rà theo danh mục thành phần của kênh.
- (2) Một subagent đọc độc lập toàn bộ tài liệu, có dẫn file:dòng.
- (3) Gemini 4 đọc toàn bộ tài liệu (`agy`, nội dung đưa thẳng vào lời nhắc).

Gemini chấm mức sẵn sàng sản xuất hàng loạt **5,5/10**. Phần nội dung, kiểm dữ kiện, đóng gói tốt (khoảng 8,5). Các phần còn hở: pháp lý Đức, đồng bộ tài liệu, công cụ làm theo lô, tài chính và YPP.

## Nhóm 1. Mâu thuẫn và chỗ cũ sót lại (dọn một lượt)
| # | Vấn đề | Vị trí |
|---|---|---|
| 1 | Luật tiêu đề đã là v4.4, nhưng nhiều nơi vẫn ghi v4.2 hoặc v4.3 | AGENTS.md:81; craft-playbook.md:302; topic-compass.md:90; skill dong-goi:3,8,77 |
| 2 | Mục Trạng thái ghi "hiến pháp 4.2, sổ tay 1.4, la bàn 1.4", trong khi bản hiện hành là 4.4 / 1.8 / 1.5. Nhạc nền vẫn ghi "chưa chốt", dù đã chốt YouTube Audio Library | AGENTS.md:82,87; decisions.md:90 |
| 3 | `decisions.md` còn các mốc cũ (mỗi hồi 1 thẻ, 25-30 phút, 12-15 phút, "KI-Illustration" luôn có). Câu "thay ở các mục trên" có ghi nhưng chưa thay thật | decisions.md:7,38,50,58-66 |
| 4 | `footage-sources.md` bị xếp vào 2 tầng khác nhau | decisions.md:48 (tầng 1) với channel-dna.md:52, AGENTS.md:73 (tầng 2) |
| 5 | Ngân sách thẻ: sổ tay ghi "18 thẻ" cho mọi tập, card-rules ghi nhóm 15-20 phút là 13 thẻ; còn giữ nhóm 2-3 phút và 10-12 phút, bỏ trống khoảng 20-22 phút | craft-playbook.md:238; card-rules.md:19-26 |
| 6 | Mật độ tiếng gốc ghi 3 kiểu: "3-5 đoạn mỗi tập", "tối đa 100 giây", "2-3 phút một lần" | craft-playbook.md:135,179,278 |
| 7 | Cách soát clip và độ dài đoạn gửi Gemini lệch giữa 2 file: ảnh ghép mỗi 15-20 giây với 1-3 giây quanh mốc cắt; đoạn 16 phút với 9-10 phút | footage-sources.md:67,70 với craft-playbook.md:250,485, AGENTS.md:41 |
| 8 | Hiến pháp chỉ cho dùng ảnh AI "khi không tìm được tư liệu", trong khi sa bàn ở B.3 mặc định dùng vật thể AI | channel-dna.md:26 với craft-playbook.md:284-288 |
| 9 | `AGENTS.md` gọi NARA là "CC0", còn `footage-sources.md` nói NARA không bảo đảm bản quyền | AGENTS.md:49 với footage-sources.md:11 |
| 10 | Tham chiếu chết: skill trỏ "channel-dna.md mục 6.5" (nay là sổ tay A.6); luật tiêu đề nói font "theo channel-dna.md" (nay là sổ tay B.1); la bàn còn "ảnh AI có nhãn" | SKILL.md:10; title-thumbnail-rules.md:236; topic-compass.md:72 |
| 11 | Mẫu dựng Apollo 13 vẫn có chữ "KI-Illustration" và "Erzählstimme" trên hình, ghi "tập 12 phút"; `reference-dna.md` còn khuôn 10-12 phút | pilot/apollo13-test/README.md:7,29; research/apollo13-test/sources.md:14-15; reference-dna.md:257,340 |
| 12 | Câu về ảnh AI: chỗ ghi "luôn nói", chỗ ghi "nói khi tập có dùng". Mẫu mô tả vẫn có nhánh nhạc CC BY dù chỉ dùng nhạc không cần ghi công | AGENTS.md:62; channel-dna.md:33; craft-playbook.md:343,368 |
| 13 | Cổng duyệt của Sếp lệch: skill dong-goi bắt duyệt phiếu đóng gói, nhưng vai trò và lịch sản xuất không có bước này | SKILL.md:21; channel-dna.md:78; craft-playbook.md:476-481 |
| 14 | **Nhịp đăng (1 tập/tuần, 18:00, 2 tập dự trữ) bị rơi mất khi tách 3 tầng**; sổ tay còn cấm hứa lịch đăng | craft-playbook.md:371 |

## Nhóm 2. Quyết định Sếp cần chốt
| # | Việc | Đề xuất |
|---|---|---|
| Q1 | **Impressum** (bắt buộc ở Đức, §5 DDG; nội dung báo chí có thể thêm §18 MStV) | Chọn người hoặc pháp nhân đứng tên, địa chỉ nhận thư pháp lý (hoặc dịch vụ Impressum ở Đức). Dựng một trang tĩnh có Impressum và Datenschutz (chính sách dữ liệu). Link ở phần giới thiệu kênh và mọi mô tả |
| Q2 | **Ảnh AI** | (a) Sa bàn bằng vật thể AI là ngoại lệ được phép. (b) **Cấm ảnh AI kiểu ảnh chụp như thật về sự kiện hoặc người thật, kể cả trên thumbnail**: theo EU AI Act Điều 50(4), áp dụng từ 02/08/2026, ảnh như thật (deepfake) phải báo ngay lúc người xem thấy, trong khi mình đã bỏ chữ AI trên hình. Chỉ dùng phong cách minh họa. Như vậy vẫn giữ quyết định không ghi chữ AI trên hình |
| Q3 | **Giấy phép CC BY-SA** (ESA, Bundesarchiv) | 10 tập đầu chỉ dùng phạm vi công cộng, CC0, CC BY. CC BY-SA chỉ dùng ảnh tĩnh ngắn cho tới khi hỏi được luật sư |
| Q4 | **Font trong video** (Avenir Next, Menlo, Georgia là font hệ điều hành, giấy phép thương mại chưa rõ) | Đổi sang font giấy phép OFL trước khi dựng bộ mẫu Remotion (ví dụ Inter, JetBrains Mono, Source Serif). Thumbnail đã dùng Barlow (OFL) |
| Q5 | **Cổng duyệt của Sếp** (hiện 3 cổng nối tiếp mỗi tập: chọn đề, phiếu đóng gói, bản lược tiếng Việt) | Duyệt theo lô mỗi tuần: một bảng 4-6 đề kèm phiếu đóng gói và dàn ý. Riêng sóng nóng gộp còn 1 cổng. Đặt thời hạn phản hồi |
| Q6 | **Nhịp đăng và kho đệm** | Ví dụ 1-2 tập/tuần, giờ cố định theo giờ Đức, luôn có 2-3 tập đệm. Hai làn: làn chính (đề lâu dài, sóng đoán trước, làm theo lô) và làn nóng (nhóm 15-20 phút) |
| Q7 | **Tài sản kênh** | Chọn banner và logo A/B, chọn mô tả kênh bản 1 hay 2, tên 4-5 danh sách phát, có làm trailer hay không |
| Q8 | **Shorts và tab Cộng đồng** | Shorts: làm (2-3 Shorts/tập dẫn về video dài) hay chưa. Lưu ý nhạc Audio Library chỉ dùng được trên YouTube, không đăng lại sang TikTok hay Instagram |
| Q9 | **Khi hết credit vidIQ** (đang hết tới 19/12, mà luật thumbnail bắt điểm vidIQ từ 80) | Có nhánh dự phòng: kiểm thumbnail ở cỡ 168×94 px và cho Gemini chấm |
| Q10 | **Người duyệt tiếng Đức** | Hiện chỉ có Gemini soát lời Đức. Có thuê người bản ngữ duyệt định kỳ (ví dụ mỗi 5 tập) không |
| Q11 | Giọng đọc | Vẫn đang chờ từ trước |

## Nhóm 3. Hệ thống và công cụ còn thiếu (Claude làm được)
1. **Bộ khung cho mỗi tập** `templates/episode/`: `log.md`, `facts.md`, `sources.md`, `demand.md`, schema `edl.json`, bản lược tiếng Việt, bảng kiểm Điều 9. Có quy ước mã tập (ví dụ `E001-apollo13`) và một lệnh tạo khung tập.
2. **Cấu trúc thư mục và sao lưu**: một nơi chứa media duy nhất, cách đồng bộ lên Drive, giữ bằng chứng giấy phép lâu dài (cần khi kháng nghị bản quyền).
3. **Ba script**: kiểm kịch bản (A.9), kiểm metadata (C.3), đo tỉ lệ video thật và ngân sách thẻ từ `edl.json`. Thêm script sinh mốc thời gian theo độ dài đích.
4. **Bộ mẫu Remotion dùng chung**, nhận `edl.json` làm dữ liệu. Bỏ phần viết tay trong `prep.py` và `Test.tsx`, vì mỗi tập có tới 200-400 cảnh.
5. **Kho nhạc dựng sẵn**: 30-50 bài Audio Library loại không cần ghi công, gắn nhãn sắc thái. Mỗi tập cần khoảng 8-10 bài, mà thư viện không có API.
6. **Quy trình xử lý khủng hoảng**: Content ID, gậy bản quyền, thông báo phản đối, gậy cộng đồng, bị từ chối YPP vì nội dung không chân thực, lỗi dữ kiện, bão bình luận, kênh bị hack. Ghi rõ ai quyết định và trong bao lâu.
7. **Bảng chi phí mỗi tập** (ElevenLabs, 9router, vidIQ, Gemini) so với RPM khoảng 1,35-2,2 USD, cộng lộ trình vào YPP (1.000 sub, 4.000 giờ xem).
8. **Lịch xem số liệu**: tổng kết sau mỗi 4-5 tập (nguồn traffic, giữ chân ở 60 giây đầu, so theo nhóm độ dài).
9. **Bằng chứng "giá trị riêng" cho mỗi tập** (góc mới, nghiên cứu, đồ họa riêng), để giảm rủi ro bị coi là nội dung không chân thực khi xét YPP.

## Nhóm 4. Thí điểm trọn quy trình trước khi làm hàng loạt
Phong cách B mới được kiểm trên một bản 58 giây, tỉ lệ video thật mới đạt 62%. Chưa có tập 15-30 phút nào được làm từ đầu đến cuối. Đề xuất làm **1 tập thí điểm 15-20 phút** (đề do Sếp chọn từ la bàn) trọn quy trình. Đo giờ công từng bước, chi phí, tỉ lệ video thật, tốc độ đọc của Konrad. Sau đó mới chốt mục tiêu "2-4 ngày một tập" và mở rộng.
