**(1) Chấm điểm đề xuất v1**
- Trung thành cách làm AI Story: **8/10** | Tuân thủ luật Raumfahrt: **6,5/10** | Khả thi ~1 tập/ngày: **6,5/10** | Độ đầy đủ: **7/10** → **Tổng: 7,0/10**.

**(2) Chỗ vô tình đổi hoặc vi phạm luật Raumfahrt**
- **Hạ cấp & đổi cách duyệt D11**: Bảng 2 ghi `"Gemini 4 Neon Med"` và `"nghe voice.mp3 theo chương + xem khung cắt"`, trái Hiến pháp Điều 8 (`gemini-4-neon-high`) và `AGENTS.md`/`craft-playbook.md` D (xem và nghe bản dựng **480p cắt 3 đoạn 9–10 phút**, gửi kèm toàn bộ kịch bản, đưa nội dung file thẳng vào lời nhắc khi chạy không tương tác).
- **Đảo thứ tự quy trình mục D**: `craft-playbook.md` D đặt kiểm kê tư liệu + `dong-goi` gđ 1 trước khi viết kịch bản, và `dong-goi` gđ 2 (thumbnail thật) **trước** khi Gemini duyệt; v1 đặt A1/A2 trước A2b và đặt D11 trước E13, làm hổng Bảng kiểm Điều 9 câu 7 (đối chiếu lời hứa thumbnail–video).
- **Lệch luật ảnh AI & bỏ sót `Symbolbild`**: C8 ghi `"tạo ảnh sa bàn (9router)"` và `"nhãn 'KI-Illustration'"` chung chung, hiểu hẹp vai trò 9router (ảnh minh họa AI khi thiếu tư liệu), bỏ sót phân biệt Điều 3.3/3.9 (chỉ ảnh AI *trông như ảnh thật* mới gắn nhãn 70%, ảnh kiểu minh họa/thumbnail không nhãn) và quên nhãn `"Symbolbild"` cho tư liệu minh họa (Điều 3.4).
- **Đổi nơi lưu bài học**: G16 ghi đầu ra `"docs/learnings.md"`, trái Hiến pháp Điều 6 (bài học thí nghiệm ghi vào mục *"Bài học từ thí nghiệm"* của `docs/craft-playbook.md`, số đo ngày 7/28 ghi ở `log.md`).
- **Dự phòng Sonnet phá vỡ độc lập**: Luật vận hành mục 8 (`"Gemini/GPT lỗi thì gọi Sonnet đúng vai"`) nếu áp cho D11 sẽ thành Claude tự chấm sản phẩm của Claude, trái `AGENTS.md` (*"Người duyệt không phải người dựng"*) và Hiến pháp Điều 8.

**(3) Cách làm hay của AI Story bị bỏ sót hoặc áp sai**
- **Áp máy móc `voice.mp3 + khung cắt` vào D11**: AI Story là ảnh tĩnh nên dùng cách này được; Raumfahrt có ≥80% video chuyển động + tiếng gốc (`Originalton`) + nhạc tự hạ + SFX, nên chỉ nghe `voice.mp3` thô + xem khung tĩnh sẽ lọt lỗi chuyển động, jump cut và tiếng gốc/nhạc đè lời.
- **Bỏ sót `vs_reference` (QC mục 9)**: mất chốt đối chiếu định kỳ với kênh mẫu Sternenakte (3 tập đầu, rồi mỗi 5 tập) để giữ khoảng cách với đối thủ và đo chất lượng.
- **Thiếu cơ chế thực thi chống tự duyệt & hoàn tác ở bảng 2/mục 4**: thiếu `qa/gpt_review.jsonl` (xác thực sha), `qa/asset_override.md` (quyền phủ quyết của Opus), chốt mắt `thumb/preview.png` bởi Opus, và quy tắc giữ video final **12 giờ** trước khi xóa media (`--purge-due`).
- **Hổng mắt xích `facts.md` & thiếu KPI/lọc kho**: A2 xuất `raw.md` nhưng A3 lại kiểm `facts.md` (không rõ ai lập `facts.md`); thiếu kiểm trùng cảnh/đề toàn kho (Điều 3.10) và bỏ sót các ngưỡng KPI (`render ≤ 1`, `QC v1 ≥ 90`, `trượt bảng ảnh r1 ≤ 5%`).

**(4) Chỗ phân vai model chưa hợp lý**
- **D11 dùng Neon Med** quá yếu cho người duyệt tiếng Đức duy nhất của video 22–26 phút; bắt buộc giữ **Gemini 4 Neon High** theo Điều 8.
- **B6 dùng Carbon Med duyệt phát âm tiếng Đức** chồng chéo vai "người duyệt tiếng Đức duy nhất" của Neon; nên định rõ Carbon rà lỗi kỹ thuật/âm thanh/đọc sai bước đầu, còn Neon High phán cuối tiếng Đức.
- **Opus 5.5 Med quá tải (7–9 điểm chạm/tập)**: lọc đề, viết Brief, đóng gói 2 giai đoạn, viết kịch bản Đức ~3.500–4.000 từ, lập EDL 150–250 cảnh, xử lý nghi vấn, chốt cuối → dễ kẹt quota với sản lượng 1 tập/ngày (chưa kể tải/cắt hàng GB footage và render Remotion 25 phút trên 1 máy).
- **A1 không có người chấm** (AI Story có `fact-checker` chấm Brief + `sources.md`), **G16** chỉ ghi `"Gemini (analyst)"` không rõ tier/đầu vào, và **C8** giao GPT 6.1 sol soi "sai thời đại" trên bảng ảnh không kèm câu lời tương ứng sẽ dễ lọt lỗi lịch sử.

**(5) 8 sửa đổi cụ thể để lên ≥ 9/10**
1. **Trả D11 về đúng Hiến pháp Điều 8**: dùng `Gemini 4 Neon High`, duyệt bản dựng 480p cắt **3 đoạn 9–10 phút** kèm toàn bộ kịch bản (nhúng nội dung file vào prompt khi chạy không tương tác); nếu `agy` không nghe tiếng trong MP4 thì tách thêm **âm thanh tổng đã mix** (`final_mix.mp3` gồm giọng + tiếng gốc + nhạc/SFX) theo 3 đoạn thay vì chỉ `voice.mp3`.
2. **Chỉnh thứ tự khớp `craft-playbook.md` D**: đẩy **A2b (kiểm kê tư liệu)** và **A4 (`dong-goi` gđ 1)** lên ngay sau chọn đề (trước A1/A5); đặt **E13 (`dong-goi` gđ 2, thumbnail thật)** trước hoặc song song D11 để đủ căn cứ điền Bảng kiểm Điều 9 câu 7.
3. **Vá khâu `facts.md` & đủ luật cứng**: quy định rõ **A2 → A1 lập `brief.md` + `facts.md`**, rồi **A3 chấm cả Brief + `facts.md`**; bổ sung kiểm Điều 3.5 (tử nạn), 3.6 (Quốc xã), 3.9 (câu nói AI đầu tập), 3.10 (trùng cảnh/đề toàn kho) vào A.9 và `qc-checklist.md`.
4. **Sửa đúng luật ảnh AI & `Symbolbild` ở C7/C8**: đổi `"tạo ảnh sa bàn"` thành `"tạo ảnh minh họa AI khi thiếu tư liệu (trong ≤20%)"`; truyền câu lời tương ứng vào `gpt_review sheet` để soi sai thời đại; tách rõ 3 nhãn (`KI-Illustration` 70% cho ảnh AI giống thật, không nhãn cho ảnh minh họa/thumbnail, `Symbolbild` cho tư liệu minh họa).
5. **Khóa nguyên tắc dự phòng độc lập**: cấm gọi Sonnet/Claude thay cho D11/D12; nếu Neon High lỗi thì chuyển model khác họ Claude (Carbon/GPT) cho phần đọc/nhìn hoặc bật `can_sep: true` báo Sếp.
6. **Bổ sung 4 chốt AI Story vào bảng 2 & mục 4**: `qa/gpt_review.jsonl` (xác thực sha), `qa/asset_override.md`, Opus xem mắt `thumb/preview.png` tại F14, bước **`vs_reference`** (so Sternenakte ở 3 tập đầu + mỗi 5 tập), và giữ bản final **12 giờ** trước khi dọn máy.
7. **Sửa G16 theo Hiến pháp Điều 6**: chỉ định `Gemini 4 Neon Med (analyst)` tổng hợp số đo ngày 7/28 vào `log.md` và cập nhật mục *"Bài học từ thí nghiệm"* trong `docs/craft-playbook.md` (bỏ `docs/learnings.md`).
8. **Giải nút thắt 1 tập/ngày**: cho máy tải/cắt sẵn footage proxy ngay từ bước A2b, dùng bộ component Remotion chuẩn hóa (kiểu `pilot/apollo13-test`) để giảm tải C7 cho Opus, và thêm chỉ tiêu ngân sách thời gian/token (`time_min`, `tokens_claude`, `render ≤ 1`, `QC v1 ≥ 90`) trong `status.yaml` để hiệu chỉnh sau tập 1.
