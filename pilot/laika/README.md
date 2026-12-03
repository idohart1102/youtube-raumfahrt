# Video thử Laika (2026-12-03)
- `src/Laika.tsx`: bản 1-3, chủ yếu ảnh và đồ họa (Gemini 6,0/10).
- `src/LaikaV4.tsx`: bản 4, khoảng 88% là video tư liệu (Gemini 7,0/10).
- `edl.json`: danh sách cắt dựng.
- `NGUON.md`: nguồn và giấy phép.
- `script-de.txt`: lời đọc.

Media (giọng, nhạc, đoạn cắt, thành phẩm) không có trong Git. Chúng nằm ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/pilot-laika/`.

Chạy lại: copy thư mục `remotion/public` từ đó vào đây, chạy `npm install`, rồi `npx remotion render src/index.ts LaikaV4 out/laika-v4.mp4`.

Việc tiếp theo: bản 5 áp `docs/card-rules.md` (5 thẻ).
