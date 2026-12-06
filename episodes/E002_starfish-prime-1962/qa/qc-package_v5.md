### Báo cáo chấm gói đăng tập E002 (`qc-package`)

Đã đối chiếu [metadata.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/goi-dang/metadata.md) với [chapters.txt](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/goi-dang/chapters.txt), [promise.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/promise.md), [meta_check.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/meta_check.md), cùng [footage.yaml](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/footage.yaml), [images.yaml](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/images.yaml), [oton.yaml](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/oton.yaml) và [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/facts.md). Không mở trang web ngoài nên không xác minh trực tiếp được tiêu đề gốc của bài SRF trên `srf.ch`.

#### Bảng lỗi

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Chương | Nhẹ | Hai tên chương `1:45 Das Ende einer Pause` và `13:54 Ein Lichtstrahl` còn trừu tượng, nhìn mục lục khó rõ nội dung (cả 8 mốc đều khớp `chapters.txt`, và nếu giữ nguyên để khớp thẻ trên hình thì vẫn chấp nhận được). | `1:45 Das Ende der Testpause` và `13:54 Der Vertrag von 1963` (chỉ áp nếu muốn làm rõ mục lục mà không bắt buộc trùng nguyên văn thẻ trên hình) |
| Quellen | Nhẹ | Thiếu nguồn văn bản cho chương `11:43 Die andere Seite` (Dự án K của Liên Xô tại Kazakhstan, EMP ở Karaganda), dù `facts.md` (F34) có dẫn báo cáo EMP Commission. | Bổ sung vào `Quellen`: `- Commission to Assess the Threat to the United States from Electromagnetic Pulse (EMP) Attack: Report (2008): https://www.empcommission.org/docs/A2473-EMP_Commission-7MB.pdf` |
| Quellen | Nhẹ | Tiêu đề bài SRF News (`„Bald Atombombe im All? Russland sorgt mit Nuklearplänen für Nervosität“`) ghép lại từ đường dẫn URL, chưa xác minh nguyên văn trên trang gốc (không truy cập được mạng để kiểm). | Kiểm tra lại tiêu đề gốc trên `srf.ch` trước khi đăng, hoặc ghi gọn: `- SRF News: Bericht zu russischen Nuklearplänen im Weltraum (November 2026): https://www.srf.ch/news/international/bald-atombombe-im-all-russland-sorgt-mit-nuklearplaenen-fuer-nervositaet` |
| Tiếng Đức / Chính tả | Nhẹ | Thiếu dấu phẩy trước `Teil 1 und 2` ở dòng `U.S. Department of Defense / AEC: „High-Altitude Nuclear Weapon Effects“ Teil 1 und 2 (gemeinfrei)`. | `- U.S. Department of Defense / AEC: „High-Altitude Nuclear Weapon Effects“, Teil 1 und 2 (gemeinfrei)` |

#### Điểm theo tiêu chí (`docs/qc-checklist.md` – Gói đăng)
- **Dòng đầu mô tả (cảnh + câu hỏi lớn, khớp lời hứa, không lộ cú lật):** 25/25 — Mở bằng cảnh và thời điểm cụ thể (`8. Juli 1962, kurz vor 23 Uhr`), đúng quy ước giờ địa phương Hawaii trong `promise.md`, đặt câu hỏi lớn rõ ràng, không làm lộ cú lật.
- **Chương cụ thể, mốc khớp bản dựng:** 13/15 — Đủ 8 mốc khớp hoàn toàn `chapters.txt`; chương 0:00 đã đổi từ `Prolog` sang `Honolulu, Juli 1962` cụ thể; còn 2 tên chương hơi trừu tượng.
- **Quellen, Bild- und Tonmaterial, Zitate đủ và đúng:** 22/25 — `Bild- und Tonmaterial` đối chiếu khớp đầy đủ `footage.yaml` và `oton.yaml`, toàn bộ ảnh CC BY / CC BY-SA có đủ tác giả, giấy phép, link giấy phép và ghi chú `bearbeitet`; `Zitate` khớp lời trích Kennedy; chỉ thiếu nguồn Dự án K và chưa xác minh nguyên văn tiêu đề SRF.
- **Transparenz đúng:** 15/15 — `images.yaml` rỗng (không có ảnh AI), dòng `Transparenz` khai báo đúng giọng tổng hợp và tư liệu gốc.
- **Hashtag và tag đúng nội dung, không nhồi:** 10/10 — 3 hashtag, 19 tag (327 ký tự) sát nội dung, không nhồi, không chứa tên kênh; có đúng vị trí `[KANAL]`.
- **Tiếng Đức đúng chính tả, lời trung tính với đề nhạy cảm:** 9/10 — Tiếng Đức tự nhiên, trung tính, khách quan với chủ đề hạt nhân và tin tức 2024–2026; chỉ có 1 lỗi dấu phẩy nhỏ.

*(Lưu ý phụ cho phần ghi chú nội bộ đầu file `metadata.md`, không đưa lên YouTube: dòng mở đầu vẫn ghi "Mốc chương là ước tính tạm" dù mốc chương đã được cập nhật khớp `chapters.txt`.)*

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
