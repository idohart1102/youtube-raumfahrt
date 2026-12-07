# Bảng giá Claude dùng cho ước tính v5 (chép 2026-12-07)
Nguồn: tài liệu skill `claude-api` đi kèm Claude Code 2.1.333 (bảng "Current Models (cached: 2026-11-03)" trong SKILL.md, và `shared/prompt-caching.md` dòng 144). Đây là giá API công khai; kênh dùng gói thuê bao nên chỉ dùng để quy đổi so sánh.

| Model | Vào $/triệu | Ra $/triệu | Đọc bộ nhớ đệm | Ghi 5 phút (1,25×) | Ghi 1 giờ (2×) |
|---|---|---|---|---|---|
| Claude Opus 5.5 | 4,00 | 20,00 | 0,20 (0,05×) | 5,00 | 8,00 |
| Claude Sonnet 5.5 | 2,00 | 10,00 | 0,10 (0,05×) | 2,50 | 4,00 |
| Claude Haiku 5.5 | 0,10 | 0,50 | — | — | — |
| Claude Fable 5.2 | 8,00 | 40,00 | 0,20 (0,025×) | — | — |

Nguyên văn `shared/prompt-caching.md:144`:
> **Economics:** Cache reads cost ~0.1× base input price - **0.025× on Claude Fable 5.2 / Claude Mythos 5.2** ($0.20/MTok) **and Claude Fable 5.1 / Claude Mythos 5.1** ($0.25/MTok) and 0.05× on Claude Opus 5.5 ($0.20/MTok) and Claude Sonnet 5.5 ($0.10/MTok), which moves every break-even below proportionally. Cache writes cost **1.25× for 5-minute TTL, 2× for 1-hour TTL**. Break-even depends on TTL: with 5-minute TTL, t

**Thời hạn bộ nhớ đệm Claude Code dùng thật**: nhật ký phiên E003 (`~/.claude/projects/-Users-admin-orca-workspaces-8--niche-Raumfahrt-wahoo/fb22ebed-….jsonl`, trường `usage.cache_creation`): ghi 1 giờ 4.398.448 token, ghi 5 phút 0. Vậy giá ghi Opus là **$8/triệu**, Sonnet **$4/triệu**.
