---
name: dung-tap
description: Bước 4b-4e của Raumzeugen - kế hoạch cảnh (edl.json), đường ống máy cắt clip và chuẩn bị ảnh, ảnh ghép cho GPT 6.2 sol soi, sửa gộp Pha 2, trộn âm liền, render theo cảnh có cache và kiểm từng chương với Neon High. Dùng sau khi cổng giọng ĐẠT.
---

# Dựng tập
Bộ mẫu: `core/remotion/` (bộ áo theo kênh, `docs/bo-ao.md`). Hợp đồng dữ liệu: `core/remotion/src/types.ts`. Cú pháp mốc thời gian: đầu file `core/scripts/timeline.py`.

## Pha 1 (Opus, rồi đóng phiên)
1. Viết `edl.json`: mỗi cảnh `{id, at, kind, src|img, in, year, caption?, motion?, anchor?, focus?, sabaan?, stand_in?, montage_ok?, reuse_ok?}`.
   - `at` neo vào từ trong lời, ví dụ `"ch03_2:Knall"`. Neo vào đầu tiếng gốc thì dùng `"o02"`.
   - `year` là năm của sự kiện lời đang kể. Máy so với năm của tư liệu để đòi nhãn.
   - Thẻ theo `card-rules.md`: mặc định không có thẻ; có thẻ thì mỗi chương tối đa 2, cách nhau ít nhất 30 giây.
   - Nhạc đổi bài ở cú rẽ (2,5-3 phút một bài), `mute` khoảng 1 giây trước cú lật lớn. SFX tiết chế, tiếng nền dưới đoạn lặng.
   - Cảnh 3-6 giây ở đoạn kịch tính, 6-10 giây ở đoạn giải thích. Mở mỗi chương bằng cảnh tư liệu đủ dài cho tên chương (3,2 giây).
   - Tư liệu đứng thay (đúng loại, khác vật hoặc ngày): từ E002 **không nhãn** trên hình; khai `"stand_in": "<năm/vật thật>"` (plan_lint đòi khi năm khác) và giữ lời không khẳng định đó là chính sự kiện. `caption` chỉ cho nhãn thời điểm đúng của chính hình.
   - **Chú thích hình khó hiểu** (Sếp chốt 2026-12-06, từ E003; `card-rules.md` mục 6.7): `caption` một dòng ≤ 6 chữ mô tả sự thật của hình (cái gì, ở đâu, khi nào), chỉ khi người xem khó tự hiểu (vật lạ, sơ đồ kỹ thuật, nơi không rõ, người không quen mặt, quang kế, radome…), ví dụ „Radarstation Andover, Maine“. Không nhãn loại hình, không credit, không dấu hai chấm/gạch đầu dòng. Tối đa 3 trong mỗi 60 s, cách nhau từ 10 s, không trong 8 s đầu, cảnh từ 2,5 s. Hình đứng thay được chú thích nếu chỉ mô tả đúng cái trong hình (năm thật của tư liệu). Bộ dựng tự cho chú thích mờ vào/ra ~3,5 s đầu cảnh.
   - **Người nói không rõ tên** (từ E003): `oton.yaml` `who` ghi `Vai trò, nguồn · năm`, ví dụ „Sprecher, US-Militärfilm · 1962“; không để trống (plan_lint M1b).
   - **6 phút đầu** (bài học E001, sổ lỗi 41, 43): tiếng gốc sớm; mỗi ảnh tĩnh hoặc sa bàn dùng 1 lần cả tập, không dồn ảnh tĩnh ở đoạn mở (tỉ lệ video tính theo từng đoạn 6 phút, không chỉ cả tập).
   - **Sa bàn / minh họa** (luật dựng sa bàn, Sếp chốt 2026-12-06, `craft-playbook.md` B.5; E003 chỉ cảnh phải sửa mới, E004 cảnh còn soi/sửa, E005 trở đi từ đầu): chủ thể là asset PNG nền trong, Remotion chỉ lo camera đẩy/lia, mũi tên, quỹ đạo, nhãn; không để code tự vẽ khối/đường/mặt phẳng làm chủ thể. Lấy asset theo thứ tự: tìm kho asset chung (`config.yaml paths.asset_library`, `index.yaml`) → ảnh thật cắt nền → mô hình 3D NASA chụp ra PNG → 9router chỉ cho vật chung chung (địa hình, bầu trời, Trái Đất, mây); tàu/thiết bị có tên không 9router (buộc phải thì `refs` ảnh gốc). Ảnh thật/3D khai `footage.yaml` (`cutout: true` / `nasa3d: true`, `url`, `license`), 9router khai `images.yaml`. Lớp nền khai `"role": "bg"` (vẽ dưới nhãn, mũi tên, đường bay), chủ thể `"role": "subject"` (mặc định). Lớp phủ đồng bộ màu + hạt bật mặc định từ E005 (`unify`; cảnh ghi đè bằng `"unify": {...}` hoặc `false`); E003-E004 muốn bật cho cảnh sửa thì khai `unify` ở cảnh đó.
2. `HANDOFF.md`: chỗ dùng ảnh AI và lý do, cảnh khó, nhạc theo cú rẽ.
   - Nhịp cảnh (Sếp chốt 2026-12-06, từ E002 bản dựng lại): cảnh dưới 1 giây là lỗi máy, không ngoại lệ; hơn 3 cảnh dưới 2 giây liền nhau là lỗi, trừ đoạn dựng nhanh có chủ ý: mọi cảnh trong chuỗi ghi `montage_ok: "<lý do>"`. Cảnh mở là hình ấn tượng nhất (hạng 1 `qa/hook_rank.json`), lần chuyển cảnh đầu trong giây 5-8. Sa bàn/minh họa có chiều sâu 6-15 giây trước 2:00. Clip trên 12 giây, ảnh tĩnh trên 10 giây: cảnh báo.
   - Ảnh tĩnh có người: `plan_lint` dò mặt (Vision của macOS) và báo khi khung Ken Burns cắt mặt; sửa bằng `anchor: {"x": .., "y": ..}` (0..1, phần ảnh giữ lại) theo gợi ý, `motion: "none"` hoặc ảnh cắt rộng hơn.
3. `timeline.py <mã>` rồi `plan_lint.py <mã>` (**lớp chặn 1**). Sửa tới khi ĐẠT. Từ bộ máy bản 5 lint còn bắt: hai cảnh từ hai bản sao của cùng cuộn phim (dHash, ghi `reuse_ok` nếu cố ý), thẻ hiện khi tên chương còn trên hình, mặt bị cắt. Lần đầu chạy lâu hơn (tính mã băm hình, có cache trong `media/`).

## Đường ống máy (0 token Claude)
4. Ảnh AI (nếu có): `gen_images.py <mã>`, rồi `gpt_review.py asset <mã>`.
5. `prep_assets.py <mã>`: cắt clip, chép ảnh, nối font, gắn cờ khung đen và đứng hình (`qa/asset_flags.md`).
   - Máy kiểm mép cắt mọi PNG lớp/vật sa bàn, minh họa (`check_cutout.py`, `qa/cutout.json`: viền trắng/tối, răng cưa, chạm biên khung); chặn từ E005, E003-E004 cảnh báo. Sửa: `check_cutout.py ep <mã> --soften` (ghi `log.md`), vẫn trượt thì đổi ảnh. Asset đạt dùng lại được: `check_cutout.py lib-add <png> --id ... --subject ... --method a|b|c --source ... --license ... [--edit "bearbeitet: freigestellt"]` (kho ghi `origin`). **Mỗi mục `images.yaml` khai `origin: real_cutout | nasa3d | ai`** (`ai` kèm `tool: 9router/<model>`; sổ tay B.5 mục 7, sổ lỗi 80); thiếu thì máy coi như ảnh AI. Tập có sẵn: `images_origin.py <mã>` rồi `--apply`. Asset bị loại đã có bản thay đạt: ghi `log.md` rồi xóa (`prune.py`, luật cứng 13).
   - Máy soi 0,6 giây đầu và cuối mỗi clip (khung trắng, mối nối, khung đen, out nét): mục "Hai đầu clip" trong `qa/asset_flags.md`. `prep_assets.py <mã> --fix-edges` tự dời điểm vào trong `edl.json` (ghi log.md), rồi chạy lại `timeline.py`, `plan_lint.py`, `prep_assets.py`. Làm trước khi gửi ảnh ghép cho GPT.
6. `contact_sheet.py <mã>`, rồi `gpt_review.py sheet <mã>` (**lớp chặn 2**, GPT 6.2 sol). Cảnh ĐẠT tự vào `qa/sheet_ok.json`. Cảnh sa bàn được soi thêm "đúng chi tiết" và "đồng bộ" (`review-brief.md` Soi hình mục 11-12).
   - **Mỗi bước một lệnh** (sổ lỗi 79): không nối `prep_assets` → `contact_sheet` → `gpt_review` trong cùng lệnh. Hai script ảnh ghép tự từ chối (mã thoát khác 0) khi `build/` không phải của `edl.json` hiện tại (hoặc là nháp), `plan_lint.py` hay `prep_assets.py` chưa ĐẠT đúng bản hiện tại (`qa/gates.jsonl`, cổng `plan-lint`, `prep-assets`), cảnh thiếu media, hoặc có ô khung trống/lỗi. Bị từ chối thì sửa theo lời báo, không ép chạy.
   - Lượt soi đã cộng oan (GPT chấm khung trống/thiếu media): `gpt_review.py void-round <mã> <id> ... --page page_NN[,page_MM] --reason "..."` (`--dry-run` để thử): giảm đúng 1 lượt mỗi cảnh, ghi `log.md`; không gỡ `can_sep` (MrBeast quyết).

## Pha 2 (Opus, tối đa 2 vòng ảnh ghép)
7. Opus đọc `qa/sheet_review.md` (phiếu gốc của GPT) và sửa gộp `edl.json` một lượt cho mọi cảnh trượt, rồi chạy lại `timeline.py`, `plan_lint.py`, `prep_assets.py`. (Vai `builder-p2` của Neon Med còn trong máy nhưng luồng v4 không dùng: E001-E002 có 0 lượt, thực tế Opus sửa.)
   - Dựng lại ảnh ghép cho mọi cảnh chưa duyệt ở bản hiện tại (gồm cả cảnh kề bị đổi độ dài): `contact_sheet.py <mã> --stale`, rồi `gpt_review.py sheet <mã>`. Script tự chấm đúng các trang mới; trang đã chấm đủ thì không chấm lại.
   - Trần tính theo từng cảnh: một cảnh trượt 2 lượt thì máy đặt `can_sep`.
   - Ảnh nghi bị chấm nhầm: Opus ghi `qa/asset_override.md` (cảnh, h0, lý do).

## Âm thanh và nháp theo chương
8. `mix_audio.py <mã>`: trộn liền cả tập, master -14 LUFS. Nhạc lấy từ thư viện nhạc (`docs/music-library.md`) hoặc `media/music/`.
9. `render.py <mã> --chapter chNN` (hoặc `--chapters`): render cảnh còn thiếu hoặc đã đổi, ra `qa/chapters/chNN.mp4`. Render tự xếp vào hàng đợi việc nặng toàn máy (luồng v4; tập trên `core_ver` cũ: chỉ khi MrBeast cho, bọc bằng `heavy.py run --what render --ep <mã> -- <lệnh>`).
   - **Vòng chương do Sonnet 5.5 chạy** (luồng v4, phiên 7): render chương, gửi chấm, ghi `qa/fixlist_chNN.md` là **mục lục trỏ tới dòng của phiếu chấm gốc** (`qa/qc-chapter_chNN_vN.md`), không chép lại, không tóm tắt mức lỗi. Sonnet không sửa cảnh, không ghi ngoại lệ, không gỡ cờ. Opus sửa cảnh theo phiếu gốc.
   - **Chấm song song**: chương nào render xong thì gửi chấm ngay, tối đa 3 lượt Neon High cùng lúc (mỗi lượt một tiến trình `gemini_run.py`). Chỉ tập có khóa ghi theo tập (`core_ver` từ luồng v4); tập cũ chấm tuần tự.
9b. **Cổng frame-check (từ E004, bắt buộc, sổ lỗi 83)**: ngay sau render chương, TRƯỚC khi gửi chấm: `.venv/bin/python core/scripts/frame_check.py <mã> --chapter chNN`. Máy trích khung đầu/giữa/cuối đã render của mọi cảnh có chuyển động (sa bàn, minh họa, doc focus, ảnh motion, push, unify) và bắt: khung đen/trống do chuyển động đẩy trang lệch, chủ thể PNG bị cắt mép hoặc lệch tâm (hộp alpha thật), chữ tràn khung. Mở `qa/frame_check/chNN.jpg` xem khung thật. KHÔNG ĐẠT thì sửa cảnh được chỉ ra (sửa lại camera/focus/vị trí asset theo ảnh ghép), render lại chương, chạy lại; cảnh không đổi giữ kết quả. `gemini_run.py --role qc-chapter` từ chối chấm khi cổng chưa ĐẠT. Ngoại lệ chỉ Opus (`status.py override --gate frame-check:chNN`).
10. **Lớp chặn 3**: `gemini_run.py --role qc-chapter <mã> --chapter chNN` (Neon High; lượt đầu ≥ 85 điểm, 0 lỗi nặng; tối đa 2 vòng sửa mỗi chương).
    - Sửa cảnh (cảnh thay mới qua lại ảnh ghép GPT trước khi render), render lại riêng chương đó, chấm lại.
    - **Chấm lại có phạm vi** (bộ máy bản 5, tự động khi chương đã có lượt KHÔNG ĐẠT): người chấm nhận báo cáo lượt trước, danh sách cảnh đã đổi theo mã băm và `qa/lexicon_ok.md`; báo lỗi cũ còn hay hết, lỗi ở cảnh đổi và mọi lỗi nặng mới; lỗi nhẹ mới ở cảnh không đổi ghi "nhẹ-hoãn". ĐẠT khi 0 lỗi nặng, điểm ≥ sàn 80 (máy siết về 85 khi tập luồng mới gần nhất có bản cuối lượt 1 dưới 85) và nhẹ-hoãn ≤ 3. `--full` để ép chấm toàn chương. Ghi lỗi nhẹ-hoãn vào `docs/error-log.md` nếu lặp lại.
    - Quá trần: `status.py policy <mã>` xem bảng soạn sẵn (`core/policy.yaml`); áp được thì `status.py resume <mã> --policy <mục> --reason "đã sửa gì"`; không áp được thì báo MrBeast.
    - Kiểm chương nào ngay khi chương đó xong, không đợi cả tập.
11. 3 tập đầu: Opus chốt mắt đủ ảnh ghép của mọi chương.
12. **Dọn** (AGENTS.md luật cứng 13): sau khi ảnh ghép ĐẠT, sau mỗi lượt render lại chương và sau khi chương ĐẠT: `prune.py <mã>` rồi `--apply`. Xóa clip của cảnh đã bỏ, đoạn render cũ khi cảnh đã có bản mới, ảnh AI có `rejected:`, bản sao gửi chấm trong `qa/runs/`. Không đụng cache cảnh đang dùng. Từ 2026-12-05 máy tự chạy `prune.auto` ở cuối `footage.py add/probe`, `voice.py`, `prep_assets.py`, `render.py` (ghi log.md trước khi xóa); vẫn chạy tay khi cần.
