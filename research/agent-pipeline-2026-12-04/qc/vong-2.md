**(1) Điểm đề xuất v2**
- Trung thành cách làm AI Story: **9,0/10** | Tuân thủ luật Raumfahrt: **8,5/10** | Khả thi ~1 tập/ngày: **8,0/10** | Độ đầy đủ: **8,5/10** → **Tổng: 8,5/10** (tăng từ 7,0).
**(2) Kết quả 8 sửa đổi vòng 1**
- **1 (D11/6a về Điều 8): Một phần** — đã trả về Neon High, 480p 3 đoạn + `mix_part*.mp3`, nhưng thiếu luật nhúng nội dung file thẳng vào prompt khi chạy không tương tác (`AGENTS.md`/sổ tay D) và chưa gửi kèm thumbnail thật vào 6a.
- **2 (Thứ tự mục D): Đạt** — đã đẩy 2a/2b lên trước 3b/3c và bước 5 lên trước 6a.
- **3 (`facts.md` & luật cứng): Một phần** — đã vá luồng `raw.md` → `brief.md` + `facts.md` → `fact-check`, nhưng dồn hết Điều 3.5/3.6/3.10 vào script máy A.9 (máy không thẩm định được sắc thái phê phán/tôn trọng hay lọc âm thanh tử nạn ở 2a/4b/6a).
- **4 (Ảnh AI & `Symbolbild`): Đạt** — đúng 3 loại nhãn Điều 3.3/3.4/3.9 và đã kèm câu lời vào `gpt_review sheet`.
- **5 (Dự phòng độc lập): Đạt** — đã cấm Claude tự chấm sản phẩm của Claude (xem lưu ý riêng cho 6a ở mục 3).
- **6 (Chốt AI Story): Đạt** — đủ `gpt_review.jsonl`, `asset_override.md`, chốt mắt `preview.png`, `vs_reference`, giữ bản cuối 12 giờ (nhưng `asset_override.md` bị đặt sai thời điểm).
- **7 (Bước 7 theo Điều 6): Đạt** — đúng Neon Med (`analyst`), ghi số đo vào `log.md` và bài học vào sổ tay, bỏ `docs/learnings.md`.
- **8 (Nút thắt 1 tập/ngày): Một phần** — đã có tải proxy từ 2a, gối đầu 3 tập và KPI trong `status.yaml`, nhưng thiếu bộ component Remotion dùng chung (`AGENTS.md`) và Opus vẫn gánh 8 điểm chạm/tập.
**(3) Lỗi MỚI hoặc còn vi phạm luật Raumfahrt**
- **Kẹt luồng `asset_override.md` (mới)**: đặt ở 6c (sau render 4e và QC 6a), trong khi ngoại lệ ảnh bị GPT bắt nhầm phải xử lý giữa 4c/4d và 4e mới mở được cổng render.
- **Dự phòng 6a trái Điều 8 (mới)**: mục 3 #8 cho 6a tự đổi sang "model khác họ Claude" khi Neon High lỗi, trái Hiến pháp Điều 8 (*Neon High là người duyệt tiếng Đức duy nhất*, Sếp chốt); riêng 6a hỏng sau thử lại phải dừng `can_sep: true` báo Sếp.
- **Đóng `metadata.md` sớm & thiếu đồng bộ (mới)**: bước 5 tạo luôn `metadata.md` (chương, tag) trước 6a; nếu 6a sửa cảnh sẽ lệch mốc chương/bảng nguồn (sổ tay D chỉ đặt **thumbnail thật** ở bước 5, đóng **gói đăng** đầy đủ sau bước 6, kèm `.srt` và bản sao `research/<mã>/log.md`).
- **Thiếu chốt kỹ thuật cứng của `AGENTS.md` (sót)**: 6a chưa ghi nhúng nội dung file vào prompt khi chạy không tương tác và bỏ trống ngưỡng đậu/trần vòng ở cột Cổng; 4a chưa khóa `mlx-whisper` tại máy tắt nối ngữ cảnh (tránh `tts align` lặp ảo) và gọi thêm Neon High ở 4a gây tốn/chậm.
- **Lọt kiểm nội dung Điều 3.5/3.6/3.10 (sót)**: chưa có cổng chặn âm thanh tử nạn ở 2a/4b/6a, chưa chuyển kiểm ngữ nghĩa Điều 3.5/3.6/3.10 sang `qc-script-de`/`qc-video`, và chưa kiểm trùng cảnh/góc kể toàn kho (Điều 3.10).
**(4) 5 sửa đổi để lên ≥ 9,3/10**
1. **Đưa `asset_override.md` về giữa 4c/4d và 4e** (Opus chỉ can thiệp khi có ảnh nghi bắt nhầm, trước khi render); tách bước 5 chỉ chốt **thumbnail thật**, còn khóa `metadata.md` (mốc chương), bảng nguồn giấy phép, `.srt` và bản sao `research/<mã>/log.md` đặt sau 6a (tại 6c).
2. **Hoàn thiện 6a & mục 3 #8 đúng Điều 8 và `AGENTS.md`**: gửi thêm thumbnail thật vào 6a để đối chiếu Điều 9 câu 7; bắt buộc `gemini_run` nhúng nội dung file thẳng vào prompt khi chạy không tương tác; ghi ngưỡng đậu 6a (≥ 85, mục tiêu ≥ 90, ≤ 2 vòng sửa); riêng 6a nếu Neon High lỗi sau thử lại thì dừng `can_sep: true` báo Sếp, không tự đổi model.
3. **Khóa kỹ thuật 4a & giảm nghẽn**: ghi rõ 4a dùng `mlx-whisper` tại máy tắt nối ngữ cảnh; để Carbon Med (`qc-voice`) rà lỗi kỹ thuật/đọc sai và chỉ gọi Neon cho đoạn audio bị gắn cờ nghi (còn phán cuối tiếng Đức gom về Neon High ở 6a).
4. **Tách kiểm máy vs người cho Điều 3.5/3.6/3.10**: A.9 chỉ bắt lỗi định lượng (khuôn câu đối thủ A.1, câu khai báo AI đầu tập 3.9, cấu trúc); đưa kiểm ngữ nghĩa Điều 3.5/3.6/3.10 vào `qc-script-de` và `qc-video`, thêm chốt cấm âm thanh tử nạn ở 2a/4b/6a và kiểm trùng cảnh/góc kể toàn kho (Điều 3.10) ở bước 1 & 4b.
5. **Bổ sung bộ mẫu Remotion dùng chung vào mục 4 & giảm tải Opus**: thêm bộ component Remotion phong cách B (`pilot/apollo13-test`) vào mục 4; gom việc xem bảng tổng 2a vào chung bước 2b và để máy lọc sơ bộ trùng kho ở bước 1 nhằm giảm điểm chạm Opus còn ~5–6 lượt/tập.
