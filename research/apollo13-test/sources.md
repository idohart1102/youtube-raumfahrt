# Bảng nguồn: Apollo 13 test (2026-12-04)

> **Lịch sử (2026-12-04):** các nhãn AI trên hình ghi trong file này là của bản test. Luật hiện hành ở `docs/craft-playbook.md` B.1.

Media nằm ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/apollo13-test/` (raw/, img/, music/, proof/). Bằng chứng tải về nằm ở proof/: metadata JSON, URL, ngày tải.
Danh sách cắt dựng ở `pilot/apollo13-test/edl.json`; timeline ở `src/timeline.json`.

| Dùng cho | Nguồn | ID / file | URL | Giấy phép | Credit |
|---|---|---|---|---|---|
| c01, c03, c04 (module Mặt Trăng, Trái Đất lưỡi liềm) | NASA JSC qua archive.org | Apollo-13_TV-Transmission-LM-Tour | https://archive.org/details/Apollo-13_TV-Transmission-LM-Tour | Tư liệu NASA, phạm vi công cộng (item không gắn licenseurl; người tải lên là JSC) | NASA |
| c05, c08, c09, a01, a02 (phim 16mm quay trên tàu) | NASA JSC qua archive.org | Apollo-13_Onboard-Film-Mags_AGGKAAFF | https://archive.org/details/Apollo-13_Onboard-Film-Mags_AGGKAAFF.mxf | Như trên | NASA |
| c06, c11, c12, c13 (phòng điều khiển, ba dù chính) | NASA Image and Video Library | KSC-19700417-MH-NAS01-0001-Apollo_13_Splashdown_and_Recovery_B_1373 | https://images.nasa.gov/details/KSC-19700417-MH-NAS01-0001-Apollo_13_Splashdown_and_Recovery_B_1373 | NASA media, không bản quyền tại Mỹ. Đã tránh các khung có chữ của đài truyền hình | NASA |
| Ảnh khoang dịch vụ bị hỏng | NASA | as13-59-8500 | https://images.nasa.gov/details/as13-59-8500 | NASA | NASA |
| Ảnh mẫu thử "hộp thư" ở Houston | NASA | S70-35013 | https://images.nasa.gov/details/S70-35013 | NASA | NASA |
| Ảnh "hộp thư" trên tàu | NASA | as13-62-8929 | https://images.nasa.gov/details/as13-62-8929 | NASA | NASA |
| Tiếng gốc 1 và 2, nhiễu radio | NASA JSC (Houston Audio Control Room) qua archive.org | Apollo13Highlights.mp3 | https://archive.org/details/Apollo13Highlights | Public Domain Mark 1.0 | NASA |
| Vật thể sa bàn (hộp lọc vuông, tấm có lỗ tròn) | Ảnh AI qua 9router, `cx/gpt-image-2.6-sunburst` | ki-canister-square.png, ki-socket-round.png | | Tự tạo; ghi "KI-Illustration" trên hình | |
| Giọng đọc | ElevenLabs Konrad (`eleven_v3`, stability 0,55) qua `platform/tts`, project `raumzeugen-test` | seg1-4.mp3 | | Giọng tổng hợp; ghi "Erzählstimme: KI-generiert" trên hình | |
| SFX: tiếng trầm nhấn, whoosh, tiếng va, Quindar, tiếng ù khoang tàu | Tự tổng hợp bằng ffmpeg (`prep.py`) | | | Tự tạo | |
| Nhạc (chỉ bản A, B; **chỉ dùng cho test**) | Pixabay 456494, OpenMindAudio, "Sci-Fi Underscore (Deep Space Signal, Atmospheric Tension)" | music/pixabay-456494-*.mp3 | https://pixabay.com/music/electronic-sci-fi-underscore-deep-space-signal-atmospheric-tension-456494/ | Pixabay Content License; trang bài không ghi đăng ký Content ID (kiểm 2026-12-04) | |

Đã thử nhưng không dùng:
- Phim 16mm trên trang AFJ (`apollojournals.org/afj/ap13fj/video/*.mp4`): trả lỗi 404.
- Clip "we've had a problem" trên Wikimedia Commons: nguồn qua trang trung gian freeinfosociety. Thay bằng bản NASA JSC.
