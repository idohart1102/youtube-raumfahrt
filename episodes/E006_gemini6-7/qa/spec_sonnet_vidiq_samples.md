Nhiệm vụ ngắn gọn (tập E006 Gemini 6A & 7, nhánh ep/E006-gemini6-7):
1. Kiểm số dư vidIQ bằng `vidiq_balance`.
2. Gọi `vidiq_get_videos_by_ids` cho đúng 5 video mẫu cùng ngách từ `episodes/E006_gemini6-7/promise.md`:
   - `-0jm7V1phnk`
   - `luXAxVrI7NA`
   - `wR-l1Y3jZjQ`
   - `lRVU4vR1pPI`
   - `yixanGOSNFw`
3. Ghi kết quả thành bảng gọn vào `episodes/E006_gemini6-7/research/thumb-vidiq-samples.md` (gồm: số dư vidIQ trước & sau, id, title, channel, views, duration_seconds, lang, published_at, link).
4. Không gọi thêm lệnh vidIQ nào khác. Không commit. Xong thì gửi `worker_done` báo số dư vidIQ còn lại và đường dẫn file đã ghi.
