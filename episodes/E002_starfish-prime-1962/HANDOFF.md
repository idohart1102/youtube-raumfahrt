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

## Sửa trong core/ sau khi E001 signoff, bổ sung (Sếp chốt 2026-12-05: không câu, không nhãn báo AI trong video từ E002)
- `core/remotion/src/components/Labels.tsx` (KiLabel), `core/remotion/src/Episode.tsx` dòng 62, `core/remotion/src/types.ts` (LabelKind 'ki'), `core/remotion/README.md`: không render nhãn "KI-Illustration" cho tập từ E002 (giữ cho E001, ví dụ cờ theo tập hoặc bộ áo).
- `core/scripts/timeline.py` dòng 253: không gán `label = 'ki'` cho ảnh photoreal (từ E002).
- `core/scripts/plan_lint.py` dòng 70-71: bỏ lỗi "ảnh AI trông như thật phải có nhãn KI-Illustration"; đổi thành lỗi nếu cảnh có `label: ki` (từ E002). Giữ yêu cầu refs ảnh tham chiếu thật. Dòng 169-200: thống kê ảnh AI vẫn giữ, chỉ bỏ ý "nhãn".
- `core/scripts/script_check.py` dòng 34, 96-97 (DISCLOSE_AI): bỏ lỗi "tập có ảnh AI nhưng 90 giây đầu chưa nói rõ"; đổi thành lỗi chặn nếu lời đọc có câu báo AI (DISCLOSE_VOICE hoặc DISCLOSE_AI) với tập từ E002.
- `core/scripts/gpt_review.py` dòng 192-198 và `core/scripts/contact_sheet.py` dòng 118: bỏ nhắc nhãn "KI-Illustration" trong lời nhắc và nhãn ảnh ghép; người soi bắt lỗi nếu còn nhãn báo AI.
- `core/scripts/gen_images.py` dòng 8, `core/templates/episode/images.yaml` dòng 2: bỏ "photoreal → khung dựng tự gắn nhãn KI-Illustration"; vẫn giữ phân loại photoreal/illustration (để quyết ô nhãn YouTube).
- `core/templates/briefs/qc-chapter.md` dòng 8: bỏ "nhãn KI-Illustration" khỏi mục chữ trên hình, thêm "không có nhãn hay chữ báo AI".
- `core/templates/briefs/qc-script.md` tiêu chí 7, `qc-final.md` dòng 6, mẫu `episode/script.de.md` dòng 12: thành "không có câu nào báo AI (giọng, ảnh)".
- `core/lexicon.yaml` dòng 48 (KI-Illustrationen): giữ, vô hại.
- Giữ nguyên: `meta_check.py` (mô tả phải nói rõ giọng tổng hợp và ảnh AI nếu có), `qc-package.md`.

## Kế hoạch cảnh Pha 1 (Opus, 2026-12-05)
- `edl.json`: 257 cảnh, 17:28 tổng (lời hết 17:03), video tư liệu 98,4%, **không ảnh AI**, 3 ảnh tĩnh (I01, I02 Kennedy ký phê chuẩn hiệp ước 07/10/1963, Knudsen, phạm vi công cộng; I03 Ariel 1, NASA). Lớp chặn 1 ĐẠT (2 cảnh báo cảnh ngắn: "Und Telstar?" 1,2 s và cảnh đen cuối).
- Không nhãn Symbolbild hay nhãn AI. Hình đứng thay khai `stand_in`: hoạt hình DNA (F08, F12), NASA hiện đại (F11, F13) cho tin 2024-2026, cực quang Samoa/Tongatapu cho Christchurch, cảnh Mỹ cho thử nghiệm Liên Xô K-3, Thor 1957-58 (F07), cực quang Starfish dưới lời trích Kennedy 1963 (o01: lời Kennedy "a shaft of light" gọi lại đêm Starfish, lời không nói đó là cảnh bài phát biểu).
- Cảnh khó: ch03_2 dùng đúng F05 "STAR FISH MAUNA LOA" (bầu trời nhìn từ Hawaii); ch06_1 cháy bệ F04 612 (Bluegill Prime); ch06_4 F05 "KING FISH"; ch07_1 F05 "TIGHT ROPE" (vụ thử cuối 11/1962).
- Thẻ: 1 (ch07_5, nguyên văn Điều IV tiếng Anh). Tiếng nền "static" dưới đoạn đứt liên lạc Kauai (ch03_4).
- Nhạc đổi ở cú rẽ: empty-moons (mở) → laniakea (ch01) → event-horizon (ch02_3 Bluegill) → aether (ch03_4 EMP) → beyond (ch04_5, Telstar) → pulsar (ch05_4 Telstar hỏng) → false-vacuum (ch06_5 Kazakhstan) → beyond (sau Kennedy) → empty-moons (ch07_6 câu hỏi quay lại) → natural-light (kết). false-vacuum là lần dùng thứ 3 trong 5 tập (E001 dùng 2): chấp nhận vì cần nhạc căng cho đoạn K-3.
- Kế hoạch sinh bằng script ở scratchpad (neo theo đầu câu); sửa tay `edl.json` từ giờ.
