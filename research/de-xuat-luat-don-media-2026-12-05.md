# Đề xuất luật "Dọn ngay đồ bị loại" (2026-12-05)
Sếp duyệt nội dung qua MrBeast ngày 2026-12-05. Bộ lọc quyền tự động của Claude Code chặn agent ghi vào các file luật, nên đoạn dưới đây chờ Sếp dán vào (hoặc cho phép agent ghi). Lệnh dọn `core/scripts/prune.py` đã có.
**Đã chèn 2026-12-05** vào AGENTS.md (luật cứng 13), docs/pipeline.md (mục 6 điều 9-10), skill tu-lieu, giong, dung-tap (thư mục thật `.agents/skills`, `.claude/skills` là liên kết).

## 1. `AGENTS.md`, mục "Luật cứng": chèn sau luật 12
```
13. **Dọn ngay đồ bị loại** (Sếp duyệt 2026-12-05), để không tràn ổ:
   - Video, ảnh, âm thanh bị cổng kiểm đánh rớt, **đã có bản thay đạt** và không còn trong `edl.json`, `footage.yaml` (đang dùng), `images.yaml` của tập thì xóa ngay ở bước đó, bằng `core/scripts/prune.py <mã>` (chạy thử trước, `--apply` mới xóa).
   - Trước khi xóa ghi vào `episodes/<mã>/log.md`: tên file, nguồn hoặc link gốc, lý do loại (máy tự ghi). Trong `footage.yaml`, `images.yaml`, nguồn bị loại **giữ dòng**, có ô `rejected:` (lý do) và `deleted:` (ngày), để không tải lại.
   - Không xóa: cache dựng của cảnh đang dùng, file tập khác đang dùng, thư viện nhạc chung, thứ ngoài thư mục tập. Luật xóa 12 giờ sau giao kho giữ nguyên.
```

## 2. `docs/pipeline.md`, mục "6. Luật vận hành": chèn sau điều 8
```
9. **Dọn ngay đồ bị loại** (AGENTS.md luật cứng 13, Sếp duyệt 2026-12-05): chạy `prune.py <mã>` (chạy thử) rồi `prune.py <mã> --apply` ngay sau các cổng có loại file, khi bản thay đã ĐẠT hoặc Opus đã chốt bản thay:
   - Bước 2a (chọn tư liệu): Opus đánh `rejected: <lý do>` cho nguồn bị loại trong `footage.yaml` (giữ dòng, link gốc), rồi dọn.
   - Bước 4a (cổng giọng ĐẠT): đoạn giọng thừa không còn trong kịch bản.
   - Bước 4c (ảnh ghép, ảnh AI): ảnh AI có `rejected:` trong `images.yaml`; clip của cảnh đã bỏ.
   - Bước 4e (chấm chương): đoạn render cũ của cảnh đã có bản render mới; bản sao gửi người chấm trong `qa/runs/`.
   - Lệnh chỉ xóa trong thư mục tập, ghi từng file vào `log.md` trước khi xóa. Gắn tự động vào cuối các script ở cửa sổ sửa code kế tiếp (khóa code trong tập, mục 5.4); tới lúc đó người chạy bước gọi tay.
```

## 3. `.claude/skills/tu-lieu/SKILL.md`, bước 5 "Opus xem bảng tổng": thêm gạch đầu dòng sau "Ghi kết luận vào `log.md`."
```
   - Nguồn bị loại (sai ngày, sai vật, hỏng, trùng): **giữ dòng** trong `footage.yaml`, thêm `rejected: <lý do>`; khi đã có nguồn thay đạt thì `prune.py <mã>` (chạy thử) rồi `--apply` để xóa file, máy ghi `deleted:` và dòng nhật ký (AGENTS.md luật cứng 13).
```

## 4. `.claude/skills/giong/SKILL.md`: thêm bước sau bước 4
```
5. **Dọn** (AGENTS.md luật cứng 13): khi cổng giọng ĐẠT, `prune.py <mã>` rồi `--apply` để xóa đoạn giọng thừa không còn trong kịch bản. Đoạn tạo lại ghi đè tại chỗ nên không để lại bản cũ.
```

## 5. `.claude/skills/dung-tap/SKILL.md`: thêm bước sau bước 11
```
12. **Dọn** (AGENTS.md luật cứng 13): sau khi ảnh ghép ĐẠT, sau mỗi lượt render lại chương và sau khi chương ĐẠT: `prune.py <mã>` rồi `--apply`. Xóa clip của cảnh đã bỏ, đoạn render cũ khi cảnh đã có bản mới, ảnh AI có `rejected:`, bản sao gửi chấm trong `qa/runs/`. Không đụng cache cảnh đang dùng.
```

## Kết quả chạy trên E001 (2026-12-05)
Xem dòng "prune.py" trong `episodes/E001_apollo8-weihnachten/log.md`.
