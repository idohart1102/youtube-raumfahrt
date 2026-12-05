---
name: dung-tap
description: Bước 4b-4e của Raumzeugen - kế hoạch cảnh (edl.json), đường ống máy cắt clip và chuẩn bị ảnh, ảnh ghép cho GPT 6.2 sol soi, sửa gộp Pha 2, trộn âm liền, render theo cảnh có cache và kiểm từng chương với Neon High. Dùng sau khi cổng giọng ĐẠT.
---

# Dựng tập
Bộ mẫu: `core/remotion/` (bộ áo theo kênh, `docs/bo-ao.md`). Hợp đồng dữ liệu: `core/remotion/src/types.ts`. Cú pháp mốc thời gian: đầu file `core/scripts/timeline.py`.

## Pha 1 (Opus, rồi đóng phiên)
1. Viết `edl.json`: mỗi cảnh `{id, at, kind, src|img, in, year, label?, caption?, motion?, focus?, sabaan?}`.
   - `at` neo vào từ trong lời, ví dụ `"ch03_2:Knall"`. Neo vào đầu tiếng gốc thì dùng `"o02"`.
   - `year` là năm của sự kiện lời đang kể. Máy so với năm của tư liệu để đòi nhãn.
   - Thẻ theo `card-rules.md`: mặc định không có thẻ; có thẻ thì mỗi chương tối đa 2, cách nhau ít nhất 30 giây.
   - Nhạc đổi bài ở cú rẽ (2,5-3 phút một bài), `mute` khoảng 1 giây trước cú lật lớn. SFX tiết chế, tiếng nền dưới đoạn lặng.
   - Cảnh 3-6 giây ở đoạn kịch tính, 6-10 giây ở đoạn giải thích. Mở mỗi chương bằng cảnh tư liệu đủ dài cho tên chương (3,2 giây).
   - Tư liệu đứng thay (đúng loại, khác vật hoặc ngày): từ E002 **không nhãn** trên hình; khai `"stand_in": "<năm/vật thật>"` (plan_lint đòi khi năm khác) và giữ lời không khẳng định đó là chính sự kiện. `caption` chỉ cho nhãn thời điểm đúng của chính hình.
   - **6 phút đầu** (bài học E001, sổ lỗi 41, 43): tiếng gốc sớm; mỗi ảnh tĩnh hoặc sa bàn dùng 1 lần cả tập, không dồn ảnh tĩnh ở đoạn mở (tỉ lệ video tính theo từng đoạn 6 phút, không chỉ cả tập).
2. `HANDOFF.md`: chỗ dùng ảnh AI và lý do, cảnh khó, nhạc theo cú rẽ.
3. `timeline.py <mã>` rồi `plan_lint.py <mã>` (**lớp chặn 1**). Sửa tới khi ĐẠT.

## Đường ống máy (0 token Claude)
4. Ảnh AI (nếu có): `gen_images.py <mã>`, rồi `gpt_review.py asset <mã>`.
5. `prep_assets.py <mã>`: cắt clip, chép ảnh, nối font, gắn cờ khung đen và đứng hình (`qa/asset_flags.md`).
6. `contact_sheet.py <mã>`, rồi `gpt_review.py sheet <mã>` (**lớp chặn 2**, GPT 6.2 sol). Cảnh ĐẠT tự vào `qa/sheet_ok.json`.

## Pha 2 (Neon Med, tối đa 2 vòng ảnh ghép)
7. `gemini_run.py --role builder-p2 <mã>`: ra `qa/edl_p2.json`. Điều phối xem, chép đè `edl.json`, rồi chạy lại `timeline.py`, `plan_lint.py`, `prep_assets.py`.
   - Dựng lại ảnh ghép cho mọi cảnh chưa duyệt ở bản hiện tại (gồm cả cảnh kề bị đổi độ dài): `contact_sheet.py <mã> --stale`, rồi `gpt_review.py sheet <mã>`. Script tự chấm đúng các trang mới; trang đã chấm đủ thì không chấm lại.
   - Trần tính theo từng cảnh: một cảnh trượt 2 lượt thì máy đặt `can_sep`.
   - Sửa code chung hoặc thiết kế lại cảnh thì leo thang lên Opus.
   - Ảnh nghi bị chấm nhầm: Opus ghi `qa/asset_override.md` (cảnh, h0, lý do).

## Âm thanh và nháp theo chương
8. `mix_audio.py <mã>`: trộn liền cả tập, master -14 LUFS. Nhạc lấy từ thư viện nhạc (`docs/music-library.md`) hoặc `media/music/`.
9. `render.py <mã> --chapter chNN` (hoặc `--chapters`): render cảnh còn thiếu hoặc đã đổi, ra `qa/chapters/chNN.mp4`.
10. **Lớp chặn 3**: `gemini_run.py --role qc-chapter <mã> --chapter chNN` (Neon High, ≥ 85 điểm, 0 lỗi nặng, tối đa 2 vòng sửa mỗi chương).
    - Sửa cảnh, render lại riêng chương đó, chấm lại.
    - Kiểm chương nào ngay khi chương đó xong, không đợi cả tập.
11. 3 tập đầu: Opus chốt mắt đủ ảnh ghép của mọi chương.
12. **Dọn** (AGENTS.md luật cứng 13): sau khi ảnh ghép ĐẠT, sau mỗi lượt render lại chương và sau khi chương ĐẠT: `prune.py <mã>` rồi `--apply`. Xóa clip của cảnh đã bỏ, đoạn render cũ khi cảnh đã có bản mới, ảnh AI có `rejected:`, bản sao gửi chấm trong `qa/runs/`. Không đụng cache cảnh đang dùng. Từ 2026-12-05 máy tự chạy `prune.auto` ở cuối `footage.py add/probe`, `voice.py`, `prep_assets.py`, `render.py` (ghi log.md trước khi xóa); vẫn chạy tay khi cần.
