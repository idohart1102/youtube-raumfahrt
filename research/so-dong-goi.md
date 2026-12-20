# Sổ đóng gói Raumzeugen
Skill `dong-goi` ghi sổ này sau mỗi giai đoạn. `check_title.py --register` đọc sổ để kiểm luật xoay vòng:
- Khuôn tiêu đề chỉ được dùng lại sau 2 tập khác khuôn.
- Không dùng bố cục thumbnail giống tập ngay trước.
- Không dùng tiêu đề có dấu "|" ở 2 tập liền nhau.

Ghi ngay khi chốt tiêu đề ở giai đoạn 1 (để tập gối đầu sau thấy được), theo thứ tự chốt, **kèm ngày chốt tiêu đề** (YYYY-MM-DD; máy xếp xoay vòng theo cột này, cùng ngày thì theo mã tập; thiếu thì so theo mã tập và cảnh báo; MrBeast quyết 2026-12-08). E001 lấy ngày ghi dòng sổ, E002-E005 lấy ngày Sếp duyệt trong `status.yaml` của tập; giai đoạn 2 cập nhật bố cục thumbnail thật; ngày đăng và số liệu điền sau. Xoay vòng tính theo **bộ áo** (= kênh, `docs/bo-ao.md`, Sếp chốt 2026-12-05).

| Mã tập | Bộ áo | Khuôn | Bố cục | Có dấu \| | Tiêu đề | Ngày chốt tiêu đề | Ngày đăng | CTR 48 giờ | Sửa sau đăng | View ngày 7 / 28 |
|---|---|---|---|---|---|---|---|---|---|---|
| E001 | raumzeugen | K5 | A | không | Apollo 8: Warum zu Weihnachten 1968 kein Rettungsboot mitflog | 2026-12-05 |  |  |  |  |
| E002 | raumzeugen | K8 | C (P1b „1.450 KM ZU SEHEN“ chờ MrBeast chọn; T1b cũ) | không | Atomwaffe im All: Was uns Starfish Prime schon 1962 gezeigt hat | 2026-12-05 |  |  |  |  |
| E003 | raumzeugen | ngoài bảng (Sếp duyệt) | A hoặc B (dự kiến) | không | Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern | 2026-12-06 |  |  |  |  |
| E004 | raumzeugen | K3 | C (C2c và P2c cùng giao kho, Sếp chọn khi đăng; luật 2026-12-06) | không | Skylab 4: Der Streik im All, den es so nie gegeben hat | 2026-12-06 |  |  |  |  |
| E005 | raumzeugen | K3 | A | không | Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte | 2026-12-06 |  |  |  |  |
| E006 | raumzeugen | ngoài bảng (Sếp duyệt) | B hoặc C (dự kiến) | không | Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet | 2026-12-08 |  |  |  |  |
| E007 | raumzeugen | ngoài bảng (Sếp duyệt) | B (PA1) / C (PA2) (ngoại lệ MrBeast 2026-12-09: sản xuất song song E006 cùng ngày 2026-12-08, Sếp chọn PA/thứ tự đăng tránh trùng) | không | An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser | 2026-12-08 |  |  |  |  |
| E008 | raumzeugen | K5 | chưa định (thumbnail hoãn, Sếp hướng dẫn sau) | không | Nancy Grace Roman: Warum ein Geheimdienst sein Teleskop verschenkte | 2026-12-10 |  |  |  |  |
| E010 | raumzeugen | ngoài bảng (Sếp duyệt) | A (PA1) / C (PA2) (dự kiến, bố cục 2 vùng kiểu E008) | không | Eis bei 430 Grad: Das Rätsel am Merkur, das zwei Sonden lösen sollen | 2026-12-12 |  |  |  |  |
| E012 | raumzeugen | ngoài bảng (Sếp duyệt tiêu đề 2026-12-17) | T4 (PA1: 200 M, STARLINER / STEUERUNG WEG?) / T2 (PA2: DIESE BOX / WAR SCHULD?) | không | Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte | 2026-12-17 |  |  |  |  |
