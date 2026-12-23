# Giọng Konrad: thông số chuẩn
Chốt 2026-12-04 sau bài thử TTS (Sếp giao: "test ngắn và lựa chọn thông số chuẩn cho Konrad, để giọng đọc tự nhiên với người Đức nhất có thể"). Căn cứ: `research/voice-test-2026-12-04/`. File âm thanh: `00. Dữ liệu - Nghiên cứu chung/cache/raumfahrt-voice-test/`.

## Thông số đang dùng (`core/config.yaml` mục voice)
| Thông số | Giá trị |
|---|---|
| Giọng | Konrad, `vYm4B0DErmDBF04R0grX` (ElevenLabs, qua `platform/tts`) |
| Model | `eleven_multilingual_v2` |
| stability | 0,45 |
| similarity | 0,8 |
| style | 0,15 |
| speed | 1,0 |
| Tốc độ đo được | khoảng 130 chữ/phút, gồm khoảng nghỉ trong đoạn. Tập 12-16 phút (chuẩn từ E014) cần khoảng 1.400-1.900 chữ lời đọc; tập 22-26 phút (E013 trở về trước) khoảng 2.550-3.100 (sổ tay A.4) |

## Bài thử
Cùng một đoạn tiếng Đức khoảng 62 giây về Apollo 13, gồm ngày, giờ, số lớn, năm, điện áp và 5 tên người Mỹ. Whisper chép lại cả 7 bản đúng gần như từng chữ. Gemini 4 Neon High nghe mù, không biết bản nào là thông số nào.

**Vòng 1** (5 bản):
| Bản | Điểm | Hạng |
|---|---|---|
| multilingual_v2, stability 0,45, style 0,15, speed 0,95 | 8,2 | 1 |
| eleven_v3, stability 1,0 | 7,9 | 2 |
| eleven_v3, stability 0,0 | 7,7 | 3 |
| eleven_v3, stability 0,5 (thông số cũ) | 7,3 | 4 |
| multilingual_v2, stability 0,6, style 0, speed 1,0 | 6,8 | 5 |

Góp ý chính:
- Nên nhanh hơn 3-5%.
- "Fred Haise" bị Đức hóa thành "Heise".
- "Swigert" đọc không đồng nhất.
- Bản thắng có tiếng lấy hơi hơi rõ.

**Vòng 2** (cùng model, speed 1,0, từ điển phát âm Haise → Hays):
| Bản | Điểm |
|---|---|
| **stability 0,45, style 0,15, speed 1,0** | **8,2**: tự nhiên nhất, nhịp hợp tập 25 phút, gần như không tiếng thở |
| stability 0,55, style 0,1, speed 1,0 | 7,6: sạch nhưng đều đều, câu chốt hơi máy |
| Bản thắng vòng 1 (speed 0,95) | 6,4: tiếng hít thở lặp lại, nghe 25 phút sẽ mệt |

## Cách đọc đã kiểm
- Đọc đúng, không cần sửa: ngày kiểu Đức ("13. April 1970"), giờ ("21:07 Uhr"), số lớn ("321.000"), năm, "28 Volt", Jim Lovell, Gene Kranz (đọc kiểu Mỹ, chấp nhận được).
- Đã sửa bằng `core/lexicon.yaml`:
  - Haise → "Hays".
  - Swigert → "Swaigert", để đọc đồng nhất.
- Còn theo dõi: "In Houston" đôi khi nuốt âm H.

## Khi nào đổi
- Đổi thông số giọng phải làm lại bài thử mù cùng đoạn văn này, có ít nhất 2 bản so sánh. Ghi kết quả vào file này.
- Đổi giọng giữa chừng một tập bắt buộc làm lại cả tập (bộ máy bản 4).
- Tên mới đọc sai: thêm vào `core/lexicon.yaml` và ghi vào `docs/error-log.md`.
