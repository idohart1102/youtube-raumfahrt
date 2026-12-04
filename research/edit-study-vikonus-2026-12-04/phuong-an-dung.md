# Phương án dựng video Raumzeugen, học từ Vikonus "Проксима b" (2026-12-04)
Trạng thái: **bản nháp, chờ Sếp duyệt.** Các điểm đụng tới `channel-dna.md` hoặc `card-rules.md` được đánh dấu **[cần Sếp]** và chưa sửa vào file gốc.

## 0. Nguồn và cách làm
- **Video mổ:** "Почему Невозможно Отправиться к Проксиме В" (Vì sao không thể bay tới Proxima b), kênh Nga Vikonus. https://www.youtube.com/watch?v=C4UJOnjc4eY. Dài 65:57, đăng 16/11/2026, khoảng 759k view lúc đo.
- **Gemini 4 Neon** (`agy --model gemini-4-neon-high`) xem và nghe đủ 4 phần, mỗi phần khoảng 16,5 phút, bản 360p kèm file mp3 riêng. Báo cáo gốc: `gemini-part1..4.md`, prompt: `gemini-prompt.txt`.
- **Claude tự đo** để đối chiếu:
  - Dò điểm cắt bằng ffmpeg: 280 cảnh, trung bình 14,1 giây/cảnh, trung vị 10 giây. Đoạn nhanh nhất khoảng 10,6 giây/cảnh, đoạn chậm nhất khoảng 30 giây/cảnh. Ngưỡng dò 0,3 bỏ sót cảnh hòa tan, nên số thật có thể ngắn hơn chút. Gemini ước 8,5-9,5 giây/cảnh.
  - Âm lượng: -15,7 LUFS, dải âm lượng (LRA) 5,2 LU, tức nén khá chặt.
  - Xem 4 ảnh ghép khung hình (mỗi khung cách 41 giây).
- **Cách xử lý kỹ thuật:** agy không nghe được tiếng trong mp4, nên phải tách mp3 riêng. Chạy headless thì Gemini hay đòi chạy shell và bị chặn. Cách chạy được: cấp riêng quyền `ffprobe` qua `--settings`, và dặn trong prompt là "không cần chạy lệnh shell". Đặt `-p` ở cuối lệnh.

## 1. Video này được dựng thế nào (tóm tắt)
| Hạng mục | Vikonus làm gì | Bằng chứng |
|---|---|---|
| Nguồn hình | Khoảng 75-85% là **video AI**, khoảng 10-50% là CGI/3D stock tùy phần, chỉ khoảng 3% là tư liệu thật (Saturn V, F-1, tàu con thoi ở phần 2). Gần như không có ảnh tĩnh. | Gemini phần 1-4, ảnh ghép khung hình |
| Phong cách chủ đạo | **"Sa bàn blueprint"**: vật thể trắng hoặc bạc như đất sét, đặt trên lưới tọa độ xanh navy, có vignette. Điểm nhấn màu cam/đỏ và cyan. | phần 1 02:20, 02:44, 04:39, 14:52 |
| Ẩn dụ đời thường | Xe tải chở thùng xăng (bài toán nhiên liệu), thuyền bị vòi rồng đẩy (áp suất ánh sáng), bóng bàn trên tia nước (mất ổn định), bàn tay ra cửa xe (lực cản), 5 so với 20 nhà máy điện (100 so với 500 GW) | phần 1 02:37, 06:14, 10:06, 13:11, 14:52 |
| Người trong cảnh | **Ma-nơ-canh trắng không mặt** để tái dựng sự kiện (họp báo Hawking 2016, phòng tin tức), nhờ vậy không lộ lỗi mặt AI | phần 1 00:59, 01:29, 05:28 |
| Người dẫn | Xuất hiện khoảng 4-6 giây mỗi lần, cách nhau khoảng 3-5 phút, đúng ở các cú rẽ. Dùng làm điểm ngắt nhịp. | phần 1 01:22, 03:00, 04:58, 09:56, 15:02 |
| Chuyển cảnh | Khoảng 95-98% là cắt thẳng. Chỉ có fade đen ở hết intro. Máy quay chậm: dolly-in, orbit, flyover, kéo lùi để lộ quy mô. | phần 1 16:02 (1 buồm kéo lùi thành cả bầy) |
| Chữ và số | **Gần như không có.** Đọc hàng chục con số đắt (60.000 km/s, 99,999%, 100 GW) mà màn hình bỏ trống. | phần 1 mục 3, phần 2 05:28 |
| Giọng | Người thật (chủ kênh), nam trẻ, khoảng 120-145 chữ/phút, điềm đạm. Nhấn chậm ở con số, ngắt 1-2 giây sau câu hỏi treo. | phần 1 01:21, 09:46, 16:18 |
| Nhạc | Hybrid cinematic (synth pulse + dàn dây + trống điện tử), nhạc thư viện. **Đổi bài ở mỗi cú rẽ của kịch bản**, khoảng 2,5-3 phút một bài. Nhạc kín từ đầu tới cuối, to (chỉ thấp hơn giọng khoảng 8-12 dB), gần như không có ducking. | phần 1 01:22, 05:00, 07:25, 10:47, 14:05, 16:20 |
| SFX | **Gần như không có.** Chỉ vài cú sub-boom/riser ở điểm chuyển chương. Cảnh nổ, phóng tên lửa, va chạm đều không có tiếng. | phần 1-4 mục 6 |
| Khoảng lặng | Rất hiếm: một đoạn chỉ còn drone 8 giây (phần 1 14:05), một cú tắt nhạc (phần 4 05:29). Phần 2 và 3 không có. | |
| Giữ chân | Kịch bản mạnh: vòng lặp "hy vọng → cái giá → câu hỏi treo → rào cản lớn hơn", câu hỏi treo khoảng 2-3 phút một lần. Có một "thí nghiệm tưởng tượng" ở giữa phim để đẩy hưng phấn rồi bẻ ngược. | phần 1 10:47-12:25 |

**Kết luận:** video này thắng nhờ **kịch bản và ý tưởng hình ẩn dụ**, không nhờ kỹ thuật dựng. Âm thanh và chữ số trên màn hình là hai chỗ yếu rõ nhất. Đây cũng là chỗ mình làm tốt hơn được bằng Remotion.

**Lưu ý khi áp dụng:** Vikonus làm khoa học suy đoán (tương lai, giả thuyết), nên dựng AI 80% là hợp. Raumzeugen kể chuyện có thật, nên lời hứa "Originalaufnahmen" (tư liệu gốc) và luật 1 (từ 80% là video tư liệu) **giữ nguyên**. Mình chỉ lấy của họ cách **giải thích** và cách **dùng âm thanh**, không lấy tỉ lệ AI.

## 2. Lấy gì, bỏ gì
| Kỹ thuật Vikonus | Quyết định cho Raumzeugen |
|---|---|
| Sa bàn blueprint cho phần giải thích | **Lấy, làm bằng Remotion** (code hoặc `@remotion/three`) thay cho video AI. Ưu điểm: đúng khoa học, không bị lỗi kiểu Sao Thổ mang dải mây Sao Mộc (phần 1 12:01), có chữ và số chính xác. Màu theo bảng của mình: nền `#05080f`, lưới xanh băng `#8fd3ff` mờ, đỏ `#ff5a4f` cho sự cố. Không dùng cam. |
| Ẩn dụ đời thường bằng vật thể trắng | **Lấy, có giới hạn.** Vật thể tạo bằng 9router (đất sét trắng, nền trong), tách nền rồi diễn hoạt trên sa bàn Remotion. Ghi "KI-Illustration". Mỗi tập tối đa 2-3 ẩn dụ, chỉ ở chỗ lời khó hình dung. |
| Kéo lùi để lộ quy mô, nhân bản vật thể để so sánh | **Lấy.** Làm bằng code thì rẻ và chính xác. Ví dụ: 1 viên gạch chịu nhiệt nhân thành 24.000 viên (tàu con thoi); 1 phi hành gia so với khoang Soyuz. |
| Ma-nơ-canh không mặt tái dựng sự kiện | **[cần Sếp]** Đề xuất **không dùng cho sự kiện có tư liệu**. Chỉ cân nhắc cho cảnh không thể có ảnh (bên trong khoang lúc không có camera), kèm nhãn "KI-Illustration · Symbolbild". DNA mục 8 hiện cấm "dựng như thật khoảnh khắc lịch sử". Ma-nơ-canh không phải dựng như thật, nhưng vẫn là vùng xám. |
| Người dẫn làm điểm ngắt nhịp | **Thay bằng "nhân chứng"** (đúng bản sắc Raumzeugen): đoạn tiếng gốc NASA 5-20 giây có phụ đề, hoặc ảnh chân dung người thật kèm câu trích nguyên văn. Đặt ở các cú rẽ, khoảng 2-3 phút một lần. |
| Đổi nhạc theo cú rẽ | **Lấy.** 3-4 bài cho 12 phút. |
| Nhạc to, kín, không ducking | **Bỏ.** Làm ngược lại (mục 4). |
| Không SFX, không lặng | **Bỏ.** Đây là chỗ khác biệt rõ nhất mình có thể tạo ra. |
| Nhịp 10-14 giây/cảnh | **Bỏ cho phần tư liệu.** Video 10-12 phút không trụ được nhịp này. Giữ 3-6 giây/cảnh như DNA mục 5. Phần sa bàn giải thích được giữ 8-15 giây. |
| Không chữ số trên màn hình | **Làm tốt hơn, nhưng vẫn theo `card-rules.md`.** Số nằm *trong* sa bàn giải thích (là một phần của hình) thì không tính là thẻ. Thẻ đè lên tư liệu vẫn tối đa khoảng 10 thẻ, mỗi hồi 1 thẻ. **[cần Sếp]** xác nhận cách tính này. |

## 3. Hình: công thức một tập 10-12 phút
**Tỉ lệ đích** (tính trên khoảng 11 phút có lời):
- **Video tư liệu: từ 80%** (luật 1). Cắt 3-6 giây/cảnh. Cảnh có tiếng gốc dài hơn.
- **Sa bàn giải thích (Remotion): 10-15%.** Gồm 3-5 khối, mỗi khối 15-40 giây, đặt ở chỗ cơ chế khó hiểu: quỹ đạo, phanh, nhiệt, khoảng cách, so sánh quy mô.
- **Ảnh tĩnh thật (Ken Burns 3-6%) và ảnh AI: dưới 5%.** Ảnh AI chỉ làm vật thể cho sa bàn hoặc cảnh không thể có tư liệu.

**Bộ mẫu Remotion dùng chung** (đang là việc chờ Sếp ở DNA mục 16.4, đề xuất làm luôn):
| Mẫu | Dùng cho | Ghi chú |
|---|---|---|
| `GridStage` | Nền sa bàn: lưới, vignette, máy quay chậm (dolly, orbit nhẹ), parallax 2.5D | Bản 3D dùng `@remotion/three` cho quỹ đạo |
| `OrbitPath` | Đường bay, quỹ đạo, điểm đốt động cơ, mốc thời gian chạy theo | Số liệu lấy từ `facts.md` |
| `ScaleCompare` | Nhân bản hoặc xếp cạnh vật thể để so sánh quy mô | Học từ "5 so với 20 nhà máy" |
| `TelemetryCounter` | Con số chạy (độ cao, tốc độ, nhiệt độ) trong sa bàn | Có tiếng tick nhỏ khi nhảy số |
| `ArchivalFrame` | Bọc tư liệu: hạt nhẹ, giữ màu gốc, nhãn năm góc dưới trái (font Menlo) | Theo DNA mục 8 |
| `OTonSubtitle` | Phụ đề tiếng gốc, lần đầu có tên người nói và năm | Không đặt thẻ cùng lúc |
| `RevealCard` | Ảnh gốc NASA hiện ra như trên màn hình phòng điều khiển, quét dòng | Học từ phần 2 11:30. Dùng cho khoảnh khắc "bức ảnh lịch sử" |
| `ChapterBreak` | Tên chương ngắn, có sub-hit và một nhịp lặng | |
| `SourceCredits`, `EndScreen` | Màn ghi nguồn và màn kết 15-20 giây | Theo DNA mục 8 |

**Quy trình ảnh AI cho sa bàn** (9router, `cx/gpt-image-2.6-sunburst`):
- Khung prompt cố định: "white matte clay model of <vật thể>, isolated, soft studio light, no text, no logo".
- Tách nền rồi đặt lên `GridStage`.
- Không tạo người nhận diện được, không tạo logo NASA, không tạo khoảnh khắc lịch sử.
- Gemini duyệt riêng các cảnh AI xem có sai khoa học không: số chân, hình dạng tàu, hành tinh.

## 4. Âm thanh: chỗ mình hơn hẳn đối thủ
**Lớp và mức âm lượng** (thành phẩm -14 LUFS, đỉnh dưới -1 dBTP):
| Lớp | Mức so với giọng | Cách làm |
|---|---|---|
| Giọng Konrad | 0 dB (chuẩn) | TTS cắt theo chương, mốc từng từ bằng mlx-whisper |
| Tiếng gốc NASA | Ngang giọng, lọc ồn nhẹ | 3-5 đoạn mỗi tập, có phụ đề |
| Nhạc nền | -18 đến -20 dB khi có giọng, lên khoảng -10 dB ở khoảng không lời | **Ducking tự động trong Remotion**: lấy mốc từng từ, hạ nhạc khi có giọng, nâng lên khi giọng nghỉ trên 1,2 giây (hàm `volume` theo frame, như bản LaikaV4 nhưng chạy tự động) |
| Ambience (tiếng nền) | -28 đến -32 dB | Drone không gian nhẹ, tiếng ù khoang tàu, tiếng phòng điều khiển. Chạy dưới các đoạn lặng để lặng không thành "chết tiếng" |
| SFX | Theo cảnh | Mục dưới |

**Bản đồ nhạc cho 12 phút** (học từ Vikonus, rút gọn): 3-4 bài.
1. Mở đầu và bối cảnh: bí ẩn, piano hoặc synth thưa.
2. Chuẩn bị và cơ chế: pulse đều.
3. Sự cố và cao trào: căng, bass sâu.
4. Cú lật và kết: lắng.

Chuyển bài **đúng câu rẽ** trong kịch bản (dòng `[RẼ]` trong bản giao cho dựng). **Cắt hẳn nhạc 1-1,5 giây** trước câu lật lớn nhất (học từ phần 4 05:29), chỉ còn ambience. Không dùng violin bi lụy kéo dài (DNA mục 9).

**Bảng SFX có chủ đích** (khoảng 15-30 điểm mỗi tập, ưu tiên âm thật NASA):
| Khi nào | Âm | Nguồn |
|---|---|---|
| Liên lạc mặt đất và tàu | Quindar tone (tiếng bíp mở/đóng kênh của Apollo), nhiễu radio | NASA audio (phạm vi công cộng) |
| Phóng, động cơ | Tiếng gầm thật của buổi phóng, bị cắt khi chuyển sang chân không | Phim phóng NASA |
| Đếm ngược, telemetry | Tiếng đếm ngược thật, tick nhỏ khi số chạy | NASA, tự tạo |
| Vào sa bàn, thẻ hiện | Soft whoosh (nhẹ, dưới -20 dB) | Freesound CC0 hoặc tự tổng hợp |
| Chuyển chương | Sub-hit trầm + 0,5 giây lặng | Tự tổng hợp |
| Sự cố | Tiếng báo động hoặc master alarm thật, nhịp tim (như Laika) | NASA, CC0 |
| **Không dùng** | Tiếng nổ lấy làm điểm nhấn ở tập có người chết (DNA mục 7). Tiếng "ầm" trong chân không giả như phim (chỉ dùng drone trầm). | |

**Nguồn nhạc:** chờ Sếp (DNA mục 16.4). Đề xuất theo thứ tự:
1. YouTube Audio Library: miễn phí, an toàn Content ID.
2. Epidemic Sound hoặc Artlist nếu chịu trả phí: Vikonus nghi dùng loại này.
3. Nhạc AI (vidIQ có công cụ tạo nhạc): chỉ dùng sau khi kiểm điều khoản thương mại.

Vẫn kiểm Content ID ở chế độ riêng tư trước khi đăng.

## 5. Nhịp và giữ chân (phần dựng phải làm)
- **Hook 30-60 giây:** cắt nhanh 2-4 giây/cảnh, mở bằng tư liệu mạnh nhất cộng một câu tiếng gốc.
- **Mỗi 60-90 giây có một "kích thích"**: đổi loại hình (tư liệu → sa bàn → tiếng gốc), một SFX thật, hoặc một thẻ. Vikonus bị chỗ chết 40-110 giây khi lặp cảnh cùng loại (phần 1 03:06-04:29, phần 4 14:07-15:58). Gemini soát bản dựng phải ghi lại mọi đoạn quá 45 giây chỉ có một loại hình.
- **"Thí nghiệm tưởng tượng"** (phần 1 10:47): đưa thành một kiểu đoạn trong kịch bản, ví dụ "Was wäre passiert, wenn…" (Chuyện gì sẽ xảy ra nếu…). Dựng bằng sa bàn có ghi "Symbolbild". Đây là việc của kịch bản; ghi lại để bên viết cân nhắc.
- **Kết:** không để đoạn chiêm nghiệm dài quá 60 giây (Vikonus mất người ở 10% cuối). Khoảng lặng 1-1,5 giây trước câu kết, rồi vào màn ghi nguồn và màn kết.

## 6. Thử nghiệm đề xuất
1. **Dựng bộ mẫu Remotion** ở mục 3 trong `pilot/` (dùng chung, không gắn vào Laika). Ước khoảng 1-2 phiên làm.
2. **Dựng bản thử tiếp theo** (Laika bản 5, hoặc đề NASA như Skylab/Apollo 13 đang chờ Sếp) bằng bộ mẫu này, gồm:
   - 1-2 khối sa bàn.
   - Âm thanh đủ 5 lớp, ducking tự động.
   - 15 điểm SFX trở lên.
3. **Gemini chấm mù** bản 4 và bản mới trên cùng thang. Mục tiêu từ 8/10, thời lượng video tư liệu vẫn từ 80%.
4. Đo bằng ffmpeg: tỉ lệ loại hình, giây/cảnh, LUFS -14, khoảng cách nhạc với giọng.

## 7. Cần Sếp quyết
1. Có thêm "sa bàn blueprint bằng Remotion" vào DNA mục 8 làm kiểu đồ họa chính cho phần giải thích, tối đa khoảng 15% thời lượng, không?
2. Ma-nơ-canh không mặt bằng AI: cấm hẳn, hay cho phép ở cảnh không thể có tư liệu kèm nhãn?
3. Số liệu nằm trong sa bàn có tính vào ngân sách thẻ của `card-rules.md` không?
4. Nguồn nhạc: YouTube Audio Library (miễn phí) hay thư viện trả phí?
5. Cho làm bộ mẫu Remotion và bản thử ở mục 6 không? Nếu có, dùng đề nào?
