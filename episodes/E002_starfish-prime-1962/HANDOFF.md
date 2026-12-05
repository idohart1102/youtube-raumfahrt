# Bàn giao Pha 1 → máy và Pha 2 (E002)
- Kế hoạch cảnh: edl.json (Opus viết, lint ĐẠT lúc ...).
- Chỗ cần ảnh AI và lý do không có tư liệu:
- Cảnh khó, cần người sửa Pha 2 để ý:
- Nhạc theo cú rẽ:

## Cho bước giọng (chưa làm): đề xuất core/lexicon.yaml (Neon High, qc-script v1)
Không sửa core/ ở bước này (luật khóa code khi E001 chưa signoff). Thêm trước khi chạy TTS:
- Rủi ro cao: Starfish Prime, Bluegill, AT&T, TRAAC, Transit 4B, Kwajalein, Maine, Conrad Longmire, Christchurch.
- Rủi ro vừa: Fishbowl, Kingfish, Dominic, Johnston, Urraca, Telstar, Ariel 1, Kauai, Oahu, Hawaiis, Cape Canaveral, Andover, Los Alamos, Van-Allen-Gürtel, Nowaja Semlja, Karaganda, Astana, Almaty, live.

## Sửa trong core/ sau khi E001 signoff (Sếp chốt 2026-12-05: bỏ câu nói rõ giọng tổng hợp trong video từ E002)
- `core/scripts/script_check.py`: bỏ lỗi chặn "thiếu câu nói rõ giọng tổng hợp" (DISCLOSE_VOICE, dòng 94-95). Đổi thành **lỗi chặn khi lời đọc CÓ câu đó** (với tập từ E002). Giữ kiểm câu ảnh AI khi images.yaml có ảnh. Sửa chuỗi cảnh báo "ihr/euch … tính cả câu nói rõ giọng tổng hợp" (dòng 104) và docstring dòng 6.
- `core/templates/episode/script.de.md` dòng 12: bỏ yêu cầu câu nói rõ giọng tổng hợp.
- `core/templates/briefs/qc-script.md` tiêu chí 7: đổi thành "lời đọc không nhắc giọng tổng hợp; tập có ảnh AI thì câu nói rõ ảnh AI tự nhiên".
- `core/templates/briefs/qc-final.md` dòng 6: bỏ kiểm câu nói rõ giọng tổng hợp ở đoạn 1/3.
- Giữ nguyên: `meta_check.py` (mô tả vẫn phải ghi "synthetisch"), `qc-package.md` (Transparenz trong mô tả), mẫu `goi-dang/metadata.md`.
- Tạm thời cho E002: cổng `script-machine` dùng ngoại lệ của Opus (`status.py override`), `qc-script` chấm kèm `--note`.
