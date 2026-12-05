---
name: giong
description: Bước 4a của Raumzeugen - tạo giọng Konrad theo đoạn, mốc từng từ bằng Whisper, máy so với kịch bản, Neon High nghe duyệt; sửa bằng từ điển phát âm và chỉ tạo lại đoạn lỗi. Dùng sau khi cổng kịch bản ĐẠT.
---

# Giọng Konrad
Thông số: `core/config.yaml` mục voice, căn cứ ở `docs/voice-konrad.md`. Gọi qua `platform/tts`, không có API key trong dự án. Mỗi lần tạo tốn credit.

1. `voice.py <mã>`:
   - Tạo các đoạn mới hoặc đã đổi chữ (có cache), căn chữ bằng Whisper, so với chữ gốc.
   - Kết quả ở `qa/voice_check.md`, có danh sách nghi.
   - Đoạn khớp dưới 85% thì máy tự tạo lại 1 lần.
   - Trạng thái "uncertain" của TTS: báo MrBeast, không tự gửi lại.
2. **Cổng giọng (Neon High, tối đa 2 vòng)**: `gemini_run.py --role qc-voice <mã>`. Nghe toàn bộ, soi danh sách nghi, ghi lỗi theo đoạn.
3. **Sửa**:
   - Lỗi đọc tên hoặc viết tắt: thêm vào `core/lexicon.yaml`, rồi `voice.py <mã> --redo <đoạn>`.
   - Lỗi ngẫu nhiên (lặp, nuốt chữ): `--redo <đoạn>`.
   - Không tạo lại cả tập.
4. Ghi lỗi đọc mới vào `docs/error-log.md`.
5. **Dọn** (AGENTS.md luật cứng 13): khi cổng giọng ĐẠT, `prune.py <mã>` rồi `--apply` để xóa đoạn giọng thừa không còn trong kịch bản. Đoạn tạo lại ghi đè tại chỗ nên không để lại bản cũ. Từ 2026-12-05 máy tự chạy `prune.auto` ở cuối `footage.py add/probe`, `voice.py`, `prep_assets.py`, `render.py` (ghi log.md trước khi xóa); vẫn chạy tay khi cần.
