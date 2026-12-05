# Nhật ký tập E002: Starfish Prime 1962: Atomtest im All
Ghi theo thứ tự thời gian: quyết định, kết quả máy kiểm, ngoại lệ Opus cho, lý do dùng model dự phòng.

- 2026-12-05T15:13:03 mở tập E002 (Starfish Prime 1962: Atomtest im All); Sếp chọn đề
- 2026-12-05 Sếp duyệt đề #1 (research/e002-topic-scan-2026-12-05.md) và tiêu đề „Atomwaffe im All: Was uns Starfish Prime schon 1962 gezeigt hat“ (khuôn tiêu đề K8, vidIQ 88/100). Nghĩa: Vũ khí hạt nhân trong vũ trụ: điều Starfish Prime đã cho ta thấy từ năm 1962.
- 2026-12-05 MrBeast chốt kênh đích Raumzeugen (bộ áo raumzeugen). Nhóm độ dài 15-20 phút, lý do: kịp sóng tin "Nga và vũ khí hạt nhân trên quỹ đạo" (từ 23/11, tin mới 03-04/12) và sóng đề tài tiếng Đức (KosmoWissen VPH 848); la bàn: sóng nóng hợp nhóm ngắn. Chất liệu đủ cho 22-26 nhưng ưu tiên tốc độ.
- 2026-12-05 can_sep: MrBeast thay Sếp ở mọi cổng trừ chủ đề và tiêu đề; không dừng chờ Sếp ở cổng khác.
- 2026-12-05 Bước 2a (xác nhận nguồn, chưa tải): Neon Low quét (qa/footage-scout_v1.md); Opus kiểm metadata archive.org và Commons → footage-plan.md. KẾT LUẬN: ĐỦ cho 15-20 phút. 11 phim PD (AEC/DOE, USAF, DoD/JTF-8, Universal Newsreel), khoảng 4 giờ 40 phút thô, khoảng 95 phút đúng lõi Fishbowl/Starfish. Loại bản archive.org NC-ND (OperationDOMINICNuclearTests1962). Rủi ro: chỉ có bản SD (phim chính F01 1104×589); API NARA cần khóa nên chưa kiểm được bản nét hơn.
- 2026-12-05 Cổng promise vòng 1: ĐẠT 86 (Neon Med), 0 lỗi nặng. Sửa 2 góp ý nhỏ (múi giờ nhãn thumbnail, gọi đúng biến thể bố cục).
- 2026-12-05 Cổng facts vòng 1: KHÔNG ĐẠT 85 (Neon Med), 1 lỗi nặng: F26 công suất phát Telstar (14 W là sai, NASA 2,25 W) → bỏ số watt khỏi kịch bản; F22 số electron 10^29 mâu thuẫn Hess/NASA → bỏ con số; sửa brief 'ba lần hỏng' → hai lần trước Starfish Prime; gắn nguồn gốc (DNA, LA-6405, Nhà Trắng, EMP Commission, JFK Library) thay Wikipedia.
- 2026-12-05 Cổng facts vòng 2: KHÔNG ĐẠT 88, 1 lỗi nặng: F53 số phiếu Thượng viện (80-19, không phải 80-14) → bỏ số phiếu khỏi kịch bản. Sửa thêm: Karaganda 'bốc cháy' thay 'bị phá hủy', tên thành phố 1962, múi giờ F32, chính tả Cummack.
- 2026-12-05 Cổng facts vòng 3: ĐẠT 94 (Neon Med), 0 lỗi nặng. script_check (A.9): ĐẠT.
- 2026-12-05 Cổng script vòng 1: KHÔNG ĐẠT 87 (Neon High), 2 lỗi nặng: (1) ch03 đặt 09:00 UTC là giờ phóng thay vì giờ nổ → sửa "kurz vor neun Uhr" và "um neun Uhr Weltzeit zündet"; (2) mốc "nach einer Minute", "über eine Stunde", "kurz nach Mitternacht" chưa có trong facts → bổ sung F11, F20 từ nguồn. Sửa gộp 12 lỗi nhẹ (tiếng Đức, chi tiết thiếu dòng facts: F12, F18, F32, F34, F38-F40). Danh sách đề xuất cho core/lexicon.yaml ghi ở HANDOFF.md (chưa sửa core/ theo luật khóa code).
- 2026-12-05 Cổng script vòng 2: ĐẠT 94 (Neon High), 0 lỗi nặng, 14 góp ý nhẹ chưa áp (giữ khớp mã băm cổng; áp trước bước giọng thì phải chạy lại script_check và qc-script vòng 3).
- 2026-12-05 Chấm lại do file đổi sau lượt ĐẠT: promise vòng 2 ĐẠT 91; facts vòng 4 ĐẠT 92. Dừng theo lệnh MrBeast: chưa làm giọng, chưa dựng. Chi phí: 8+2 lượt Gemini, 0 vidIQ, 0 TTS, 0 ảnh AI.
- 2026-12-05T15:59:34 dọn media bị loại [tu-lieu-loai] media/raw/F06-Operation-Fishbowl-High-Altitude-Weapons-Effects-USAF.ogv (123.5 MB): F06: Bản sao kém của F01 (cùng phim AEC/USAF "High Altitude Weapons Effects", 480x300 màu bạc so với F01 1104x589); bản thay: F01 | nguồn https://archive.org/download/DeclassifiedUSNuclearTestFilm631/Declassified%20US%20Nuclear%20Test%20Film%20%2363%20-%201.ogv
- 2026-12-05T15:59:34 prune.py: đã dọn 1 file, giải phóng 0.12 GB
- 2026-12-05 Bước 2a (tải): 12 nguồn trong footage.yaml (F01, F02, F04, F05, F07, F08, F09, F10, F11, F12, F13, A01), tổng video thô 236 phút trước dọn.
  - Wikimedia chặn urllib (403): F01 và F02 tải trước bằng curl có User-Agent vào đúng tên file, rồi `footage.py add` khai báo.
  - JFK Library chặn truy cập tự động (Cloudflare), không vượt chặn: A01 lấy bản archive.org jfks19630726 (nguồn JFK Library, bản ghi Nhà Trắng, tác phẩm của chính phủ Mỹ).
  - Thêm 2 video giải thích của NASA GSFC (F11, F13).
  - Loại F06 (bản sao kém của F01), dọn bằng prune.py --apply, đã ghi nhật ký trước khi xóa.
  - Ghi chú năm làm phim: F02 in năm 1965; F08 và F12 có dấu DNA (sau 1971), chỉ dùng như đồ họa.
- 2026-12-05 oton.yaml: o01 in 91,6 dur 15,6; o02 in 1486,9 dur 9,0 (mlx-whisper định vị, lời theo American Presidency Project). Cổng script và facts vẫn ĐẠT (mã băm không đổi).
- 2026-12-05 Opus xem ảnh ghép (qa/preview, ffmpeg tự làm vì footage.py preview lỗi drawtext) → footage-coverage.md: 35/45 đoạn có video đúng chủ đề, 3 đoạn Symbolbild, 7 đoạn thiếu video (Tsar Bomba, hiệp ước 1963, Hiệp ước Không gian 1967, tin 2024-2026; khoảng 136 giây lời) → ảnh tĩnh hoặc đồ họa. Ước khoảng 85% video. Dung lượng tập 1,4 GB.
