# Lớp chặn 1: kiểm kế hoạch cảnh

Kết luận: **KHÔNG ĐẠT** (6 lỗi, 5 cảnh báo)

- Nội dung 21.4 phút, 216 cảnh, tư liệu thật 60.9% (video thuần 50.2%, ảnh/tài liệu gốc có chuyển động 10.7%; sàn 55%/55%/50%, sàn riêng)
- Từng đoạn 6 phút: 0:00-6:00 66% (video 51%); 6:00-12:00 61% (video 53%); 12:00-18:00 60% (video 47%); 18:00-21:25 51% (video 51%)
- Thẻ 0/18; ảnh AI trông như thật 0 cảnh, minh họa 0 cảnh; sa bàn 0 khối

## Lỗi
- 6 cảnh reuse_ok (s289, s292, s293, s295, s290, s291), trần tạm 3 mỗi tập (E002 tự khai 12 cảnh, bản cuối chê lặp đúng vùng đó)
- s292: reuse_ok chưa có GPT 6.2 sol xác nhận hai khung khác cảnh (qa/reuse_ok.json, gpt_review.py reuse)
- s293: reuse_ok chưa có GPT 6.2 sol xác nhận hai khung khác cảnh (qa/reuse_ok.json, gpt_review.py reuse)
- s295: reuse_ok chưa có GPT 6.2 sol xác nhận hai khung khác cảnh (qa/reuse_ok.json, gpt_review.py reuse)
- s292: khung ảnh tĩnh I08-Jack-Garman-Auszeichnung.jpg cắt 1 khuôn mặt (lỗi nặng E001 ch01, đầu Anders bị xén): ghi "anchor": {"x": 0.5, "y": 0.3}
- s295: khung ảnh tĩnh I07-Steve-Bales-August-1969.jpg cắt 1 khuôn mặt (lỗi nặng E001 ch01, đầu Anders bị xén): ghi "anchor": {"x": 0.5, "y": 0.15}

## Cảnh báo
- đoạn 18:00-21:25: tư liệu thật 51% (video 51% + ảnh/tài liệu gốc 0%), sát ngưỡng 50%
- SFX 0.0 điểm/phút (sổ tay B.2: 1,5-3; E002 có 0, so kênh mẫu chê âm trường phẳng)
- s295: ảnh tĩnh 10.2 s, trên 10 giây (E001: chân dung 13 giây bị chê chùng)
- s290: ảnh tĩnh 11.4 s, trên 10 giây (E001: chân dung 13 giây bị chê chùng)
- s296: khung ảnh tĩnh I12-Gene-Kranz-an-Konsole-1965.jpg xén đỉnh đầu 1 người: ghi "anchor": {"x": 0.5, "y": 0.4}
