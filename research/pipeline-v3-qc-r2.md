# QC vòng 2 phương án v3 (Fable 5.2, `claude -p --model claude-fable-5-2`, 2026-12-06)
Bản được chấm: research/pipeline-v3-proposal.md tại commit 454d652. Nguyên văn đầu ra:

**Kết luận vòng 2:** 25 mục vòng 1 đã xử lý gần hết và không còn lỗi nặng, nhưng các sửa đổi và mục 2.7 sinh ra 9 lỗi vừa, 7 lỗi nhẹ. Em không sửa file nào.

Chỗ em không kiểm được: trang trợ giúp YouTube (WebFetch bị từ chối quyền lần thứ hai), nên bảng 2.6.4 vẫn chưa ai đối chiếu với trang gốc.

**Số em tự đếm lại:**
- **Khớp:** sổ cổng 208 và 189 dòng; `cap_bonus` cộng ra 28 (E001) và 14 (E002); thời lượng 1.068,8 s và 1.038,2 s; E002 có 20 lượt ảnh ghép, lượt cuối KHÔNG ĐẠT; `asset_override.md` 109 và 17 dòng file (E001 khớp con số 106 dòng ngoại lệ của vòng 1, trừ phần đầu file).
- **Khớp phép cộng mục 3.1:** tầng B 3,6–4,25 giờ, tầng C 5,5–7,5 giờ, nhân 1,3 ra 7,2–9,75 giờ.
- **Lệch:** Gemini E002 là 58 dòng, đề xuất vẫn ghi 62 (dòng 301). Vòng làm lại ghi "~2,8 giờ" nhưng ba khoản liệt kê (50 phút + 1,6 giờ + 10 phút) cộng ra 2,6 giờ (dòng 21).

## 1. Kiểm các mục vòng 1

| Mã | Kết quả | Ghi chú |
|---|---|---|
| N1 | đã xong | H7 viết lại đúng gốc; trần đặt trước khi đo, xem L11 |
| N2 | chưa xong hẳn | bốn ý (a)–(d) đã sửa trên giấy, nhưng cách sửa sinh lỗi mới V20, V21 |
| N3 | đã xong | còn sót một dòng ghi 80% (L8) |
| N4 | đã xong về số | phép cộng khớp; C6 chưa tính hệ quả của V4 (V22) |
| V1 | chưa xong hẳn | từ điển đã tách khỏi `core_ver`, nhưng cơ chế đọc và ghi main chưa có (V20); ý "không lúc nào `core/` rảnh" chưa được trả lời |
| V2 | đã xong | "trần cứng" thực chất là cờ hỏi MrBeast (L12) |
| V3, V5, V6, V8, V10, V14 | đã xong | |
| V4 | đã xong | chi phí của cách sửa chưa vào ước giờ (V22) |
| V7 | chưa xong hẳn | mô tả hiện trạng đã đúng; cách đối chiếu `facts.md` không chạy được như viết (V19) |
| V9 | chưa xong | B4 ghi trần 20% là cảnh báo, nhưng dòng 162 và 316 vẫn ghi LỖI |
| V11 | đã xong | dòng 369 vẫn ghi `card-rules.md` không đổi (L8) |
| V12 | đã xong | E002 xóa lúc 12:57 hôm nay (`status.yaml:37`); muốn hoãn xóa thì MrBeast phải quyết ngay |
| V13 | đã xong | phụ thuộc tài khoản chưa nêu (V23) |
| L1 | chưa xong | hai điều kiện đã sửa; trang gốc vẫn chưa ai mở được (L14) |
| L2 | chưa xong hẳn | còn hai số lệch nêu ở trên |
| L3–L7 | đã xong | |

## 2. Lỗi mới

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V15 | vừa | Máy quét từ khóa của 2.7 coi `NASA`, `ESA`, `NARA` đứng riêng là LỖI, nên chặn cả chú thích nơi chốn và tên người nói hợp lệ. Ngược lại, credit của tổ chức ngoài danh sách (Bundesarchiv, U.S. Air Force, Roskosmos) thì lọt. | đề xuất dòng 269; `E001/edl.json:176` ("NASA-Pressekonferenz, 1968"); `E001/oton.yaml:53` ("Startkommentator, NASA Public Affairs…") | Bắt theo mẫu credit: tiền tố `Foto:`, `Quelle:`, `©`, `Courtesy` kèm tổ chức, hoặc dòng chỉ gồm tên tổ chức. Chạy thử trên chữ của E001, E002 và đếm báo giả trước khi bật. |
| V16 | vừa | 2.7 liệt kê thiếu chỗ phải đổi. Tờ luật cho người chấm vẫn đòi màn hình nguồn, nên Neon High sẽ chê tập làm đúng luật mới. | `review-brief.md:59`; skill `tu-lieu` dòng 12; `footage.py:113`; `types.ts:51`, `:74`; `Episode.tsx:101–106`; `render.py:68`; `craft-playbook.md:248` (mẫu "Foto: …") | Thêm các file này vào bảng 2.7 và việc 0.17; chia lại 5 điểm của `qc-checklist.md:52`. |
| V17 | vừa | Người viết tự đề xuất miễn E001, E002 khỏi luật không chữ nguồn, trong khi lệnh của Sếp không nêu mốc. Hai tập này nằm trong kho chưa đăng, có màn hình QUELLEN và chú thích kiểu credit. Mục này và việc bỏ "Foto:" không có trong danh sách "MrBeast cần quyết". | đề xuất dòng 53, 264, 268; `E001/edl.json:267` ("Simulation: NASA SVS, 2013"), `:730` ("Foto: AS08-16-2593…") | Thêm mục quyết thứ 9: luật áp từ tập nào và xử lý hai tập trong kho ra sao trước khi đăng. |
| V18 | vừa | "Máy kiểm giấy phép đòi ghi công trên hình" chỉ là ô `credit_on_screen` do người khai nguồn tự điền; máy không đọc điều khoản. | đề xuất dòng 267; `footage.py:52`, `:113` | Đặt bảng giấy phép đóng trong `config.yaml` (PD-USGov, CC0, CC BY kèm phiên bản…); giấy phép ngoài bảng là LỖI cho tới khi Opus đọc điều khoản và ghi link. |
| V19 | vừa | B4 và B6 dựa vào khớp tên riêng giữa kịch bản và `facts.md`, nhưng `facts.md` viết tiếng Việt còn kịch bản tiếng Đức. Hai trong bốn ca nghiệm thu của chính đề xuất sẽ lọt nếu khớp chuỗi. | `E002/facts.md:43–44` "New Zealand" so với `script.de.md:178`, `:190` "Neuseeland"; `facts.md:58` "Kazakhstan" so với `script.de.md:285` "Kasachstan"; "Liên Xô" so với "Sowjet…"; đề xuất dòng 144, 146, 336 | `facts.md` thêm khối thực thể (tên đúng như trong kịch bản Đức, loại) do Opus khai và một model soát; máy chỉ khớp trên khối này. |
| V20 | vừa | Cách sửa N2 và V1 bắt `render.py` tự commit và push thẳng lên main từ nhánh tập. Việc này ngược luật Q3 của chính đề xuất và nằm trong quyền commit, push của MrBeast. Đề xuất chưa nêu cách làm khi worktree đang ở nhánh khác, cũng chưa tính hai phiên ghi cùng lúc. Với từ điển, máy đọc file trong worktree, nên nhánh không gộp main sẽ không thấy bản mới. Sổ ghi ngay khi render, nên cảnh bị loại vẫn nằm trong sổ và chặn bản làm lại của chính tập đó. | đề xuất dòng 108, 109, 244; `rz.py:328`; AGENTS.md (MrBeast quyết commit, push) | Để dữ liệu dùng chung ở thư mục hub ngoài nhánh (đã có `RZ_HUB`, commit a2ea8f1) hoặc một nhánh dữ liệu riêng; sổ có cột mã tập và trạng thái (đã ĐẠT hay bị loại); MrBeast cấp quyền ghi cho máy. |
| V21 | vừa | Lớp 2 và 3 của kiểm trùng cần hình của các tập cũ, nhưng media bị xóa sau 12 giờ và git không chứa media. Đề xuất không nói ảnh thu nhỏ và ảnh ghép minh họa lưu ở đâu, nên từ E004 chỉ còn lớp thông số chạy được. | đề xuất dòng 246–247, 373–381; luật cứng 9 và 13; `status.yaml` (`purge_at`) | Lưu dãy màu 32×18 dạng chữ trong sổ; ảnh ghép minh họa đưa lên Drive hoặc hub và ghi vào danh sách không xóa ở mục 6. |
| V22 | vừa | Ước giờ C6 (1,5–2,5 giờ) chưa cộng hệ quả của chính cách sửa V4. Lượt ĐẠT cuối phải chấm toàn chương theo sàn 85, không phải sàn 80 của lượt có phạm vi; ch03, ch04 của E002 qua ở 84 nên sẽ trượt. Trần chương 3 lượt sẽ bị đụng nhiều hơn, kéo theo trần 6 lần gỡ cờ. Mục tiêu Gemini 35–45 lượt cũng chưa tính các lượt này. | đề xuất dòng 153, 283, 301; `config.yaml:54`, `:64–65` | Tính lại C6 và mục 3.3; nói rõ lượt chấm toàn chương có tính vào trần chương hay không. |
| V23 | vừa | Việc 0.15 (tải 40–60 bài nhạc) nằm trong đợt 0A "chặn mở E003", nhưng cần một tài khoản Google có kênh; bộ 9 bài hiện có tải bằng tài khoản của Sếp. Dòng 53 lại ghi "không có việc nào cần Sếp". | `decisions.md:129`, `:201`; `music-library.md:26`; đề xuất dòng 53, 328 | Ghi rõ đây là việc cần Sếp (hoặc MrBeast có tài khoản) và tách khỏi điều kiện mở E003. |
| L8 | nhẹ | Chữ chưa đồng bộ sau khi sửa. | dòng 202 (brief `qc-final` vẫn "6 phút đầu ≥ 80%"); 326 ("dHash giữa tập", ngược 2.6.5); 321 (việc 0.7 đã có sẵn); 369 (`card-rules.md` "không đổi"); 162 và 316 (V9) | Rà một lượt. |
| L9 | nhẹ | Việc 0.17 không thuộc 0A hay 0B. Sa bàn có sẵn không có thuộc tính chiều sâu nào, nên cảnh bắt buộc trước 2:00 của E003 phụ thuộc hoàn toàn vào 0B. Đợt 0A nay có 16 việc trong 2–3 ngày. | đề xuất dòng 310–311; `Sabaan.tsx` (grep `parallax`, `tilt`, `depth` không ra gì) | Xếp 0.17 vào 0A; ghi rõ phụ thuộc 0B. |
| L10 | nhẹ | 2.7 đóng nhầm sổ lỗi 44. Lỗi 44 nói về dòng tên người nói dưới tiếng gốc, thứ mà 2.7 giữ lại, không phải màn hình nguồn. | `error-log.md:50`; đề xuất dòng 266 | Bỏ 44 khỏi dòng này. |
| L11 | nhẹ | Trần `reuse_ok` 3 cảnh và ngoại lệ ảnh ghép 5 dòng đặt trước khi đo, trong khi E002 là 12 và 17, và dHash mở rộng sang cùng nguồn sẽ tăng số báo. | đề xuất dòng 70, 78, 334 | Chốt hai trần sau nghiệm thu trên E002. |
| L12 | nhẹ | Dòng 293 vẫn ghi MrBeast trả lời ≤ 1–2 lần mỗi tập, trong khi v3 thêm nhiều điểm hỏi: quá 6 lần gỡ cờ, `upgrade-core`, duyệt mẫu nhìn, chốt ngưỡng, B4 trả đề. | đề xuất dòng 115, 242, 246, 293 | Ước lại số lần hỏi, hoặc soạn sẵn thêm vào `policy.yaml`. |
| L13 | nhẹ | Luật "trùng ≥ 3/4 trục là LỖI" chưa rõ dữ liệu (vùng, tuyến, xe) có tính là một trục không. Nếu không tính, em ước mỗi khối chỉ còn khoảng trăm tổ hợp hợp lệ, và khối bản đồ sẽ cạn sau vài tuần ở nhịp 1 tập/ngày. | đề xuất dòng 245 | Tính dữ liệu là một trục; đặt cửa sổ so (ví dụ 20 tập gần nhất). |
| L14 | nhẹ | Bảng nhãn YouTube 2.6.4 vẫn chưa được ai đối chiếu với trang gốc. | đề xuất dòng 230 | Một phiên có quyền mở web kiểm trước khi đưa vào `visual-policy.md`. |

TỔNG: nặng 0, vừa 9, nhẹ 7
