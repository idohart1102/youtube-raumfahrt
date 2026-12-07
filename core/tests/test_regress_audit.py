"""Hồi quy audit trước E006 (2026-12-07): tái hiện lỗi cũ trong sổ lỗi chưa có test riêng, và luật Sếp chốt mà máy kiểm nhưng chưa
có test. Mỗi ca ghi số sổ lỗi (Lnn) hoặc mã luật (Rxx, xem research/audit-truoc-e006.md mục 3). Không gọi model, không mạng ngoài
máy (máy chủ HTTP thử chạy ở 127.0.0.1), không đụng episodes/ thật.

  .venv/bin/python core/tests/test_regress_audit.py [<thư mục thử>]
"""
import http.server
import inspect
import os
import re
import shutil
import sys
import tempfile
import threading
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCR = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp(prefix='rz-regress-'))).resolve()
sys.path.insert(0, str(REPO / 'core' / 'scripts'))
os.environ['RZ_CORE_ANY'] = '1'
import rz  # noqa: E402

OK, BAD = [], []


def check(name, cond, detail=''):
    (OK if cond else BAD).append(name)
    print(('ĐẠT  ' if cond else 'TRƯỢT') + f' {name}' + (f' ({detail})' if detail and not cond else ''))


def src(mod):
    return (REPO / 'core' / 'scripts' / f'{mod}.py').read_text(encoding='utf-8')


shutil.rmtree(SCR / 'root', ignore_errors=True)
root = SCR / 'root'
(root / 'episodes').mkdir(parents=True)
(root / 'docs').mkdir()
rz.ROOT = root
rz.EPISODES = root / 'episodes'


def mk(code, **st):
    ep = rz.EPISODES / f'{code}_thu'
    for d in ('qa', 'voice', 'build', 'goi-dang/thumb'):
        (ep / d).mkdir(parents=True, exist_ok=True)
    rz.save_yaml(ep / 'status.yaml', {'episode': code, 'skin': 'raumzeugen', **st})
    (ep / 'log.md').write_text('', encoding='utf-8')
    return ep


# ---------- L9: Whisper tách số "321 .000" ----------
import voice  # noqa: E402
toks = voice.merge_nums([('321', '321', None), ('000', '.000', None), ('km', 'km', None)])
check('L9 voice.merge_nums gộp "321" + ".000" thành một số', [t[0] for t in toks] == ['321000', 'km'], str(toks))

# ---------- L10: phụ đề lấy chữ gốc kịch bản, chỉ dùng mốc Whisper ----------
import timeline  # noqa: E402
al = timeline.align_script('Apollo 13. Dann kam der Knall.', [{'w': 'Apollo', 's': 0, 'e': .4}, {'w': 'dreizehn', 's': .4, 'e': .9},
                                                             {'w': 'dann', 's': 1.0, 'e': 1.2}, {'w': 'kam', 's': 1.2, 'e': 1.4},
                                                             {'w': 'der', 's': 1.4, 'e': 1.5}, {'w': 'knall', 's': 1.5, 'e': 1.9}])
check('L10 timeline.align_script giữ chữ gốc "13." (không lấy chữ Whisper), có mốc cho mọi chữ',
      [w['w'] for w in al] == ['Apollo', '13.', 'Dann', 'kam', 'der', 'Knall.'] and all(w['e'] >= w['s'] for w in al), str(al))

# ---------- L17, L25, L18, L19: sổ cổng ----------
ep = mk('E950')
rz.gate_log(ep, 'plan-lint', 'ĐẠT', 'plan_lint.py', in_sha='aaa')
check('L17 cổng ĐẠT ở bản aaa thì không ĐẠT khi bản hiện tại là bbb', rz.gate_ok(ep, 'plan-lint', 'aaa') and not rz.gate_ok(ep, 'plan-lint', 'bbb'))
rz.gate_log(ep, 'meta', 'ĐẠT', 'opus', in_sha='m1')
check('L25 người không phải người chấm tự ghi ĐẠT (by=opus cho cổng meta) bị bỏ qua', not rz.gate_ok(ep, 'meta', 'm1'))
import status  # noqa: E402


class Ov:
    episode = 'E950'
    gate = 'chapter:ch01'
    reason = 'thử ngoại lệ cổng Neon High bởi Opus'
    by = 'opus'


try:
    status.cmd_override(Ov)
    msg = ''
except SystemExit as e:
    msg = str(e)
check('L18 Opus không ghi được ngoại lệ cho cổng Neon High (chapter)', 'Neon High' in msg, msg)
rz.set_status(ep, can_sep=True, can_sep_reason='thử')
try:
    rz.guard(ep)
    msg = ''
except SystemExit as e:
    msg = str(e)
check('L19 rz.guard dừng script khi can_sep', 'can_sep' in msg, msg)
rz.set_status(ep, can_sep=False)

# ---------- L28: thumbnail JPG và PNG, bỏ tờ kiểm ----------
for n in ('A.jpg', 'B.png', 'A-check.jpg', 'note.txt'):
    (ep / 'goi-dang' / 'thumb' / n).write_bytes(b'x')
check('L28 rz.thumbs nhận JPG/PNG, bỏ *-check và file khác', [p.name for p in rz.thumbs(ep)] == ['A.jpg', 'B.png'])

# ---------- L29, L36b, luật cứng 14 (R14): chữ nguồn/credit trên hình ----------
import plan_lint  # noqa: E402
bad_txt = ['QUELLEN: NASA', 'Foto: NASA', 'NASA', 'Public Domain', 'CC BY-SA 4.0', 'AS11-40-5903', 'Courtesy NASA']
good_txt = ['Mission Control, Houston · 1969', 'NASA-Pressekonferenz, 1968']
check('L29/L36b/R14 plan_lint.credit_problem bắt mọi dạng credit/nguồn trên hình',
      all(plan_lint.credit_problem(t) for t in bad_txt), str([t for t in bad_txt if not plan_lint.credit_problem(t)]))
check('R14b chú thích kiểu phim tài liệu có tên tổ chức giữa câu không bị bắt nhầm',
      not any(plan_lint.credit_problem(t) for t in good_txt), str([t for t in good_txt if plan_lint.credit_problem(t)]))

# ---------- R-KAP: thẻ chương không "Kapitel"/số chương ----------
check('R-KAP CH_NUM bắt "Kapitel 3", "3. Der Alarm", "Teil II"; không bắt tên chương thường',
      all(plan_lint.CH_NUM.search(t) for t in ('Kapitel 3: Alarm', '3. Der Alarm', 'Teil II', 'KAPITEL: Alarm'))
      and not any(plan_lint.CH_NUM.search(t) for t in ('Zwölfhundertzwei', 'Im Meer der Ruhe', '1202 Alarm')))

# ---------- R-PACE: nhịp hình (Sếp chốt 2026-12-06) ----------


def sc(i, a, b, kind='clip'):
    return {'id': i, 'start': a, 'end': b, 'kind': kind}


def pace(scenes, plan=None):
    E, W = [], []
    plan_lint.pace_checks({'scenes': scenes}, plan or {}, 999, E, W)
    return E, W


E, _ = pace([sc('a', 0, 6.5), sc('b', 6.5, 12)])
check('R-PACE1 chuyển cảnh đầu ở giây 6,5: ĐẠT', not E, str(E))
E, _ = pace([sc('a', 0, 4.0), sc('b', 4.0, 12)])
check('R-PACE2 chuyển cảnh đầu ở giây 4: LỖI (phải trong giây 5-8)', any('chuyển cảnh đầu' in e for e in E), str(E))
E, _ = pace([sc('a', 0, 6), sc('b', 6, 6.8), sc('c', 6.8, 12)])
check('R-PACE3 cảnh 0,8 s: LỖI (cấm cảnh dưới 1 s)', any('dưới 1 s' in e for e in E), str(E))
runs = [sc('a', 0, 6)] + [sc(f'r{k}', 6 + k * 1.5, 7.5 + k * 1.5) for k in range(4)] + [sc('z', 12, 20)]
E, _ = pace(runs)
check('R-PACE4 4 cảnh dưới 2 s liền nhau: LỖI', any('4 cảnh dưới 2 s' in e for e in E), str(E))
E, W = pace(runs, {f'r{k}': {'id': f'r{k}', 'montage_ok': 'dựng nhanh đếm ngược'} for k in range(4)})
check('R-PACE5 cùng chuỗi có montage_ok cho mọi cảnh: chỉ cảnh báo', not E and any('montage_ok' in w for w in W), str(E))
E, _ = pace(runs[:4] + [sc('z', 10.5, 20)])
check('R-PACE6 3 cảnh dưới 2 s liền nhau: ĐẠT (tối đa 3)', not E, str(E))

# ---------- R-DEPTH: sa bàn có chiều sâu 6-15 s trước 2:00 ----------
E = []
plan_lint.depth_check({'x': {'depth': True}}, [sc('x', 30, 40, 'sabaan')], E)
check('R-DEPTH1 sa bàn có chiều sâu 10 s ở 0:30: ĐẠT', not E, str(E))
E = []
plan_lint.depth_check({'x': {'depth': True}}, [sc('x', 125, 135, 'sabaan')], E)
check('R-DEPTH2 sa bàn bắt đầu 2:05: LỖI', bool(E))
E = []
plan_lint.depth_check({'x': {'depth': False}}, [sc('x', 30, 40, 'illus')], E)
check('R-DEPTH3 minh họa phẳng (không chiều sâu) trước 2:00: LỖI', bool(E))

# ---------- R-LOGO: logo R 80%, hiện liên tục từ giây đầu tới cuối ----------
import logo  # noqa: E402
skins = (REPO / 'core' / 'remotion' / 'src' / 'skins.ts').read_text(encoding='utf-8')
m = re.search(r"logo:\s*\{[^}]*src:\s*'brand/raumzeugen-r[^']*'[^}]*opacity:\s*([0-9.]+)", skins)
check('R-LOGO1 bộ áo raumzeugen: logo R 3 màu, đậm 0,80, góc phải trên (right/top)',
      bool(m) and float(m.group(1)) == 0.8 and 'right: 52' in m.group(0) and 'top: 44' in m.group(0), m.group(0) if m else 'không thấy ô logo')
ep6 = mk('E960')
rz.save_json(ep6 / 'edl.json', {'scenes': []})
logo._region_lum = lambda ep, s: 0.0  # không đọc media
lp = logo.plan(ep6, {'duration': 1234.5, 'scenes': [sc('a', 0, 1234.5)]})
check('R-LOGO2 logo.plan: từ 0 tới hết video, không ẩn đoạn nào', lp and lp['start'] == 0 and lp['end'] == 1234.5 and lp['hide'] == [], str(lp))
check('R-LOGO3 tập E001 không logo; tắt được bằng status.yaml logo: false',
      not logo.on(mk('E001')) and not logo.on(mk('E961', logo=False)) and logo.on(ep6))

# ---------- L31, L32, L36, L51: lỗi công cụ đã sửa không được quay lại ----------
allpy = {p.name: p.read_text(encoding='utf-8') for p in (REPO / 'core' / 'scripts').glob('*.py')}
check('L31 không script nào dùng bộ lọc drawtext (ffmpeg máy thiếu freetype)',
      not [n for n, t in allpy.items() if re.search(r"drawtext=", t)], str([n for n, t in allpy.items() if 'drawtext=' in t]))
mx = src('mix_audio')
check('L36 mix_audio: không lặp vô hạn (-stream_loop -1), lệnh ghi wav có -t và -fs',
      "'-stream_loop', '-1'" not in mx and "'-stream_loop', -1" not in mx and "'-fs'" in mx and "'-t'" in mx)
rd = src('render')
check('L51 render.py: lượt .sync.mp4 cắt đuôi tiếng dư (-shortest)', bool(re.search(r"sync\.mp4.*\n.*\n.*\n.*-shortest", rd)) or
      all(x in rd for x in ('.sync.mp4', "'-shortest', tmp")))

# L32 + audit: tải có User-Agent, thử lại khi 429, file .part không nằm lại
import footage  # noqa: E402
hits = {'n': 0, 'ua': ''}


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        hits['n'] += 1
        hits['ua'] = self.headers.get('User-Agent', '')
        if hits['n'] == 1:
            self.send_response(429)
            self.send_header('Retry-After', '0')
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'JPEGDATA')

    def log_message(self, *a):
        pass


srv = http.server.HTTPServer(('127.0.0.1', 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = SCR / 'dl.jpg'
footage.fetch(f'http://127.0.0.1:{srv.server_port}/x.jpg', out, wait=0)
check('L32 footage.fetch gửi User-Agent riêng (Wikimedia 403 với urllib mặc định)', 'Raumzeugen' in hits['ua'], hits['ua'])
check('audit-429 footage.fetch thử lại sau 429 và ghi đủ file, không để .part', out.read_bytes() == b'JPEGDATA' and hits['n'] == 2
      and not out.with_name(out.name + '.part').exists(), str(hits))
srv.shutdown()

# ---------- L14: mỗi nguồn phải có url (trang hồ sơ) ----------
fa = src('footage')
check('L14 footage.py add bắt buộc --url và giấy phép rõ', "add_argument('--url', required=True)" in fa and 'thiếu giấy phép rõ ràng' in fa)

# ---------- L30: dòng sổ kho có nhóm độ dài ----------
(root / 'docs' / 'kho.md').write_text('| Mã | Đề | Góc | Bộ áo | Nhóm độ dài | Thời lượng | Ngày xong | Trạng thái | Link Drive | Ghi chú |\n'
                                      '|---|---|---|---|---|---|---|---|---|---|\n', encoding='utf-8')
import new_episode  # noqa: E402
new_episode.kho_add('E970', 'Thử', 'góc', 'raumzeugen', '22-26')
check('L30 new_episode.kho_add ghi cột Nhóm độ dài', '| E970 | Thử | góc | raumzeugen | 22-26 |' in (root / 'docs' / 'kho.md').read_text())

# ---------- L40: sao lưu giọng trước --redo ----------
ep4 = mk('E971')
(ep4 / 'voice' / 'ch01_1.mp3').write_bytes(b'old')
(ep4 / 'voice' / 'ch01_1.words.json').write_text('{}')
d = voice.backup_before_redo(ep4, ep4 / 'voice', {'ch01_1'})
check('L40 voice.backup_before_redo chép bản giọng cũ trước khi ghi đè, ghi log.md',
      d and (d / 'ch01_1.mp3').read_bytes() == b'old' and 'sổ lỗi 40' in (ep4 / 'log.md').read_text())
check('L40b voice.py gọi backup_before_redo trước khi tạo lại đoạn --redo', 'backup_before_redo(ep' in src('voice').split('def main')[1])

# ---------- L49: màn đen vùng màn hình kết không gửi soi ----------
import contact_sheet  # noqa: E402
epi = {'endscreen': {'start': 100.0}, 'scenes': [sc('k', 90, 99.4, 'black'), sc('t', 99.2, 118, 'black'), sc('c', 80, 90)]}
check('L49 contact_sheet.tail_black: chỉ màn đen chạm vùng màn hình kết (kể cả bắt đầu sớm 0,8 s)',
      contact_sheet.tail_black(epi) == {'t'}, str(contact_sheet.tail_black(epi)))

# ---------- L88: dòng facts một nguồn vào danh sách soi kỹ ----------
import facts_xcheck  # noqa: E402
ep8 = mk('E972')
(ep8 / 'facts.md').write_text('| Mã | Dữ kiện | Nguồn |\n|---|---|---|\n| F01 | Một nguồn | [ALSJ] |\n| F02 | Hai nguồn | [ALSJ]; [EY] |\n',
                              encoding='utf-8')
ss = facts_xcheck.single_source(ep8)
check('L88 facts_xcheck.single_source: dòng chỉ một mã nguồn bị liệt kê, dòng hai nguồn thì không', set(ss) == {'F01'}, str(ss))

# ---------- R-THUMB: chữ trên thumbnail ≤ 6 từ (v5.2), máy chặn ở thumb-offer ----------
import sigs  # noqa: E402
check('R-THUMB1 sigs.thumb_words bỏ phần nghĩa tiếng Việt và dấu "/"',
      sigs.thumb_words('SKYLAB 4 / 90 MIN. / OHNE FUNK (Skylab 4 / 90 phút / không liên lạc)') == 6
      and sigs.thumb_words('1202 ALARM (báo động 1202)') == 2)


class TO:
    episode = 'E962'
    p1 = 'PA1.jpg'
    p2 = 'PA2.jpg'
    why1 = why2 = nguon1 = nguon2 = vi1 = vi2 = ''
    text1 = 'EINS ZWEI DREI VIER FÜNF SECHS SIEBEN (bảy chữ)'
    text2 = '1202 ALARM (báo động 1202)'


mk('E962')
try:
    status.cmd_thumb_offer(TO)
    msg = ''
except SystemExit as e:
    msg = str(e)
check('R-THUMB2 status.py thumb-offer từ chối chữ thumbnail 7 từ', 'quá 6 từ' in msg, msg)
TO.text1 = ''
TO.vi1 = 'bay chu'
try:
    status.cmd_thumb_offer(TO)
    msg = ''
except SystemExit as e:
    msg = str(e)
check('R-THUMB3 từ E006 thumb-offer đòi --text1/--text2 (để kiểm số từ)', 'thiếu --text1/--text2' in msg, msg)

# ---------- R-FILE: tên file video trong kho = tiêu đề; R-DICH, A6 trước rclone ----------
import deliver  # noqa: E402
ep9 = mk('E973')
(ep9 / 'goi-dang' / 'metadata.md').write_text('| 1 | Apollo 11: Der Alarm, der fast alles stoppte? | 87 |\n', encoding='utf-8')
check('R-FILE deliver.title_of: tên file = tiêu đề chính, ":" thành " –", bỏ ký tự cấm',
      deliver.title_of(ep9) == 'Apollo 11 – Der Alarm, der fast alles stoppte', deliver.title_of(ep9))
body = inspect.getsource(deliver.deliver)
i_dich, i_met, i_rcl = body.find('ban_dich.problems'), body.find("'steps'"), body.find("'rclone', 'copyto'")
check('R-DICH/A6 deliver: kiểm bản dịch tiếng Việt và số đo tập TRƯỚC khi đẩy lên Drive', 0 < i_dich < i_rcl and 0 < i_met < i_rcl)

# ---------- luật cứng 8 / audit: so kịch bản với tập ở worktree/nhánh khác ----------
import script_check  # noqa: E402
other = SCR / 'wt2'
(other / 'episodes' / 'E004_x').mkdir(parents=True)
(other / 'episodes' / 'E004_x' / 'script.de.md').write_text('---\n[KAPITEL: A]\nDer Alarm war kein Defekt und der Rechner hat alles richtig gemacht.\n',
                                                            encoding='utf-8')
(other / 'episodes' / 'E990_thu').mkdir(parents=True)
(other / 'episodes' / 'E990_thu' / 'script.de.md').write_text('---\nx\n', encoding='utf-8')
o = script_check.other_scripts(mk('E974'), roots=[root, other], refs=False)
check('L8/audit script_check.other_scripts đọc tập ở worktree khác (E004), bỏ tập thử E9xx', 'E004' in o and 'E990' not in o, str(sorted(o)))
sim = script_check.similarity(mk('E975'), ['Der Alarm war kein Defekt und der Rechner hat alles richtig gemacht.'], others=o)
check('L8/audit câu dài trùng nguyên văn tập ở worktree khác bị bắt', sim and sim[0][0] == 'E004' and sim[0][2], str(sim))

# ---------- audit: xoay vòng khuôn tiêu đề / biến thể thumbnail (E004 + E005 cùng K3 lọt vì kiểm là tùy chọn) ----------
REG = """| Mã tập | Bộ áo | Khuôn | Bố cục | Có dấu \\| | Tiêu đề | Ngày đăng |
|---|---|---|---|---|---|---|
| E003 | raumzeugen | ngoài bảng (Sếp duyệt) | A hoặc B (dự kiến) | không | x |  |
| E004 | raumzeugen | K3 | C (C2c và P2c cùng giao kho) | không | x |  |
| E005 | raumzeugen | K3 | A | không | x |  |
| E006 | raumzeugen | K3 | B | không | x |  |
| E007 | raumzeugen | K4 | A/C | không | x |  |
| E008 | kanal2 | K4 | A | không | x |  |
"""
rows = sigs._pack_rows(REG)
check('ROT0 sigs._pack_rows đọc khuôn, biến thể (bỏ phần ngoặc), bộ áo',
      rows['E004']['bocuc'] == {'C'} and rows['E007']['bocuc'] == {'A', 'C'} and rows['E003']['khuon'].startswith('NGOÀI BẢNG'), str(rows))
e6, e7, e8 = mk('E006'), mk('E007'), mk('E008', skin='kanal2')
r6 = sigs.pack_rotation(e6, rows=rows)
check('ROT1 E006 dùng K3 sau E004/E005 K3: LỖI khuôn', any('khuôn K3' in e for e in r6), str(r6))
check('ROT2 E006 biến thể B sau E005 A: không lỗi biến thể', not any('biến thể' in e for e in r6), str(r6))
r7 = sigs.pack_rotation(e7, rows=rows)
check('ROT3 E007 K4 không lỗi khuôn; nhưng phương án biến thể A/C: không trùng B của E006', not r7, str(r7))
r7b = sigs.pack_rotation(e7, bocuc={'B', 'C'}, rows=rows)
check('ROT4 thumb-offer --bien B/C sau E006 B: LỖI biến thể', any('biến thể' in e for e in r7b), str(r7b))
check('ROT5 bộ áo khác tính riêng (E008 kanal2 K4 không đụng E007 raumzeugen K4)', not sigs.pack_rotation(e8, rows=rows))
r9 = sigs.pack_rotation(mk('E009'), rows=rows)
check('ROT6 tập chưa ghi sổ đóng gói: LỖI (phải ghi trước qc-promise)', any('chưa có dòng' in e for e in r9), str(r9))
check('ROT7 tập trước E006 không kiểm (E005 giữ nguyên)', sigs.pack_rotation(mk('E005'), rows=rows) == [])
gr = src('gemini_run')
check('ROT8 gemini_run qc-promise và status signoff/thumb-offer gọi pack_rotation',
      "gate == 'promise'" in gr and 'pack_rotation(ep)' in gr and src('status').count('pack_rotation(') >= 2)

# ---------- tập thử E9xx chỉ là tập thử ----------
check('audit rz.probe: E990 có probe: true là tập thử; E005 ghi nhầm probe: true vẫn không',
      rz.probe(mk('E990', probe=True)) and not rz.probe(mk('E005', probe=True)) and not rz.probe(mk('E991')))

print(f'\n{len(OK)}/{len(OK) + len(BAD)} ĐẠT')
sys.exit(1 if BAD else 0)
