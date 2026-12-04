# Bản test Apollo 13 (dưới 60 giây), 2026-12-04

> **Lịch sử (2026-12-04):** bản test 58 giây này dùng chữ "KI-Illustration" và "Erzählstimme" trên hình và ghi "tập 12 phút". Luật hiện hành: nhãn "KI-Illustration" chỉ cho ảnh AI trông như thật, không có chữ báo giọng trên hình, độ dài 15-30 phút. Xem `docs/craft-playbook.md` B.1 và `docs/channel-dna.md`.

Thử phương án dựng ở `research/edit-study-vikonus-2026-12-04/ke-hoach-test.md`. Gồm 3 bản dựng từ cùng một composition:

| Bản | Hình | Âm thanh |
|---|---|---|
| A (`Apollo13A`) | Tư liệu cộng ảnh, không sa bàn | Nhạc phủ kín dưới giọng khoảng 18 dB, không SFX |
| B (`Apollo13B`) | Tư liệu cộng sa bàn (KI-Illustration) | Nhạc tự hạ theo giọng, tắt khi có tiếng gốc và trước cú lật; có SFX |
| C (`Apollo13C`) | Như B | Như B nhưng không nhạc |

Các file:
- `prep.py`: cắt clip, xử lý tiếng gốc, tổng hợp SFX bằng ffmpeg, tính `src/timeline.json` theo mốc từng từ.
- `edl.json`: danh sách cắt dựng (nguồn, mốc vào, độ dài).
- `src/Test.tsx`: composition.
- Dữ kiện: `research/apollo13-test/facts.md`. Bảng nguồn: `research/apollo13-test/sources.md`.

Media không có trong Git. Chúng nằm ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/apollo13-test/`, gồm raw/, voice/, img/, music/, public/, out/.

Chạy lại:
```
npm install
python3 -I prep.py "<cache>/apollo13-test"
npx remotion render src/index.ts Apollo13B out.mp4 --public-dir="<cache>/apollo13-test/public" \
  --props='{"variant":"B","music":"audio/music.mp3","musicGainDb":-17.5}'
ffmpeg -i out.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k final.mp4
```

Lưu ý:
- Nhạc trong bản test lấy từ Pixabay, chỉ dùng để thử. Kênh thật dùng YouTube Audio Library (Sếp chốt 2026-12-04).
- Tư liệu video chỉ chiếm 62% (bản B) và 77% (bản A). Bản 60 giây có sa bàn và 3 ảnh, nên chưa đạt luật 1 (từ 80%). Ở tập 12 phút, phần sa bàn và ảnh sẽ loãng ra.
