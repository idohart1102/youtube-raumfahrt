"""Nghiệm thu luật thumbnail v5.0 (Sếp chốt 2026-12-06): đúng 2 phương án, Sếp chọn, phần thumbnail chưa giao kho tới khi
Sếp chọn, prune không xóa phương án khi Sếp chưa chọn. Chạy lại mỗi lần sửa status.py/deliver.py/prune.py/sigs.py.

  .venv/bin/python core/tests/test_thumb_choice.py [<thư mục thử>]

Chạy trên tập giả E901-E904 trong thư mục thử: không đụng episodes/, docs/kho.md thật hay Drive (rclone ghi ra thư mục cục bộ).
"""
import argparse, json, os, shutil, sys, tempfile, datetime as dt
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
SCR = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp(prefix='rz-thumb-'))).resolve()
sys.path.insert(0, str(REPO / 'core' / 'scripts'))
os.environ['RZ_CORE_ANY'] = '1'
import rz, sigs, status, deliver, prune
from PIL import Image

shutil.rmtree(SCR / 'root', ignore_errors=True)
root = SCR / 'root'; (root / 'docs').mkdir(parents=True)
kho = (REPO / 'docs/kho.md').read_text(encoding='utf-8')
hdr = next(l for l in kho.splitlines() if l.startswith('| Mã |'))
ncol = len(hdr.strip('|').split('|'))
rows = ''.join(f'| {c} |' + ' |' * (ncol - 1) + '\n' for c in ('E901', 'E902', 'E905'))
(root / 'docs/kho.md').write_text(hdr + '\n|' + '---|' * ncol + '\n' + rows, encoding='utf-8')
shutil.copy(REPO / 'docs/bo-ao.md', root / 'docs/bo-ao.md')
rz.ROOT = root; rz.EPISODES = root / 'episodes'
deliver.D = dict(deliver.D, remote=':local', kho=str(SCR / 'drive' / 'kho'), published=str(SCR / 'drive' / 'dadang'))
shutil.rmtree(SCR / 'drive', ignore_errors=True)
status.missing = lambda ep: []   # cổng khác của tập giả: coi như đủ (thử riêng phần thumbnail)

def img(p, color):
    p.parent.mkdir(parents=True, exist_ok=True); Image.new('RGB', (1280, 720), color).save(p)

def mk(code):
    ep = rz.EPISODES / f'{code}_test'
    for d in ('goi-dang/thumb', 'goi-dang/thumb-nhap', 'research/thumb-mau', 'render', 'qa'):
        (ep / d).mkdir(parents=True, exist_ok=True)
    rz.save_yaml(ep / 'status.yaml', {'step': '5', 'skin': 'raumzeugen', 'duration_s': 1400})
    img(ep / 'goi-dang/thumb/P1.png', '#203040'); img(ep / 'goi-dang/thumb/P2.png', '#402030')
    img(ep / 'goi-dang/thumb/P2-check.png', '#999999')
    img(ep / 'goi-dang/thumb-nhap/D1.png', '#111111'); img(ep / 'goi-dang/thumb-nhap/D2.png', '#222222')
    rz.save_yaml(ep / 'goi-dang/thumb-nhap/nhap.yaml', {'D1.png': {'nguon': 'F07 NASA', 'rejected': 'trượt bước 5 dòng 1'},
                                                       'D2.png': {'nguon': 'F08 NASA'}})
    img(ep / 'research/thumb-mau/abcDEF12345.jpg', '#555555')
    (ep / 'render/final.mp4').write_bytes(b'video')
    (ep / 'goi-dang/metadata.md').write_text('| # | Titel |\n|---|---|\n| 1 | Testtitel: Ein Versuch |\n', encoding='utf-8')
    for f in ('de.srt', 'chapters.txt'):
        (ep / 'goi-dang' / f).write_text('x\n', encoding='utf-8')
    img(ep / 'goi-dang/preview.png', '#000000')
    (ep / 'footage.yaml').write_text('{}\n'); (ep / 'log.md').write_text('')
    (ep / 'qa/dieu9.md').write_text('\n'.join(f'| {i} | x | Có |' for i in range(1, 12)) + '\n', encoding='utf-8')
    return ep

def gates_pass(ep):
    out = ep / 'qa/thumb_carbon.md'; out.write_text('ĐẠT 88\n')
    (ep / 'qa/gemini_runs.jsonl').write_text(json.dumps({'out': f'x/{ep.name}/qa/thumb_carbon.md'}) + '\n')
    rz.gate_log(ep, 'thumbnail', 'ĐẠT', rz.CFG['models']['carbon'], out=out, score=88, in_sha=sigs.current(ep, 'thumbnail'))
    with (ep / 'qa/thumb_check.md').open('a') as f:
        for p in rz.thumbs(ep):
            f.write(f'| {p.stem}.png@{rz.file_sha(p, 10)} | ĐẠT |\n')
    for n, sc in (('P1.png', 87), ('P2.png', 82)):
        status.cmd_vidiq(argparse.Namespace(episode=str(ep), pending=False, reason='', score=sc, thumb=n))

def ns(**k): return argparse.Namespace(**k)
def expect_exit(f, *a, contains=''):
    try:
        f(*a)
    except SystemExit as e:
        assert contains in str(e), (contains, str(e)); print('  chặn đúng:', str(e)[:130]); return
    raise AssertionError('không chặn')
OK = []
def ok(msg): OK.append(msg); print('ĐẠT', len(OK), msg)

offer = lambda ep, p1='P1.png', p2='P2.png': status.cmd_thumb_offer(ns(episode=str(ep), p1=p1, p2=p2, why1='điểm cao nhất, bước 5 đạt',
    why2='chủ thể người thay vật thể', text1='1.450 KM (1.450 km)', text2='ALLEIN (một mình)', nguon1='F07 NASA PD', nguon2='F09 NASA PD'))

# ---- A: tập E901, Sếp chọn SAU khi chốt + giao kho
ep = mk('E901')
assert sigs.thumb_choice_on(ep) and not sigs.thumb_choice_on(Path('E001_x'))
ok('thumb_choice_on: E901 có, E001 không')
img(ep / 'goi-dang/thumb/P3.png', '#000000')
expect_exit(offer, ep, contains='đúng 2 phương án'); (ep / 'goi-dang/thumb/P3.png').unlink()
ok('thumb-offer chặn khi thumb/ có 3 file')
expect_exit(offer, ep, contains='qua đủ cổng'); ok('thumb-offer chặn khi chưa qua cổng')
legacy_sig = sigs.thumbs_sig(ep)
gates_pass(ep)
assert sigs.thumbs_done(ep)[0], sigs.thumbs_done(ep)
offer(ep)
assert sigs.thumbs_sig(ep) == legacy_sig, 'sig cặp phải trùng công thức cũ'
tc = sigs.thumb_choice(ep); assert tc['offer']['1']['vidiq'] == 87 and tc['pick'] is None
assert (ep / 'goi-dang/thumb-chon.md').exists() and (ep / 'goi-dang/thumb-chon.jpg').exists()
ok('thumb-offer: ghi thumb_choice.json, thumb-chon.md + ảnh ghép, điểm vidIQ, sig giữ nguyên')
items, notes = prune.candidates(ep)
assert not [i for i in items if i[0].startswith('thumb')], items
assert any('Sếp chưa chọn' in n for n in notes)
ok('prune: Sếp chưa chọn → không xóa nháp, ảnh mẫu, phương án nào')
status.cmd_signoff(ns(episode=str(ep)))
so = rz.load_json(ep / 'qa/signoff.json'); assert so['thumb_choice'] is None and set(so['thumbs']) == {'P1-vidiq87-vi-1-450-km.png', 'P2-vidiq82-vi-mot-minh.png'}
ok('signoff khi chưa chọn: thumb_choice = null, khóa cả cặp')
deliver.deliver(ns(episode=str(ep), dry_run=False))
up = sorted(p.name for p in (SCR / 'drive/kho').rglob('*') if p.is_file())
assert not any('thumb' in n for n in up), up
st = rz.status(ep); assert not st.get('thumb_delivered')
assert 'THUMBNAIL CHỜ SẾP CHỌN' in (root / 'docs/kho.md').read_text()
ok(f'deliver khi chưa chọn: giao {len(up)} file, không thumbnail, sổ kho ghi CHỜ SẾP CHỌN')
expect_exit(deliver.deliver_thumb, ns(episode=str(ep), dry_run=False), contains='Sếp chưa chọn'); ok('deliver.py thumb chặn khi chưa chọn')
expect_exit(deliver.published, ns(episode=str(ep), channel='Raumzeugen', date='2026-12-20', dry_run=True), contains='chưa giao kho')
ok('published chặn khi thumbnail chưa giao')
rz.set_status(ep, purge_at=(dt.datetime.now() - dt.timedelta(hours=1)).isoformat(timespec='minutes'))
deliver.purge(ns(dry_run=False))
assert (ep / 'goi-dang/thumb/P1-vidiq87-vi-1-450-km.png').exists() and (ep / 'goi-dang/thumb/P2-vidiq82-vi-mot-minh.png').exists() and not (ep / 'render/final.mp4').exists()
ok('purge 12 giờ: xóa media, giữ 2 phương án chờ Sếp chọn')
expect_exit(status.cmd_thumb_choice, ns(episode=str(ep), pick='2', note='ngắn'), contains='--note'); ok('thumb-choice cần --note')
status.cmd_thumb_choice(ns(episode=str(ep), pick='2', note='Sếp chọn trên item E901, 2026-12-07 09:00'))
assert rz.load_json(ep / 'qa/signoff.json')['thumb_choice'] == ['P2-vidiq82-vi-mot-minh.png']
assert 'Sếp chọn' in (ep / 'goi-dang/thumb-phieu.md').read_text() and 'Sếp chọn phương án 2' in (ep / 'log.md').read_text()
ok('thumb-choice: ghi signoff.json thumb_choice, phiếu, log')
items, notes = prune.candidates(ep)
kinds = sorted((k, p.name) for k, p, _ in items)
print('  prune sẽ xóa:', kinds)
assert kinds == [('thumb-khong-chon', 'P1-vidiq87-vi-1-450-km.png')], kinds   # nháp, ảnh mẫu đã bị purge 12 giờ xóa (luật cũ giữ nguyên)
prune.apply(ep, items)
lg = (ep / 'log.md').read_text()
assert '[thumb-khong-chon] goi-dang/thumb/P1-vidiq87-vi-1-450-km.png' in lg and 'F07 NASA PD' in lg
assert not (ep / 'goi-dang/thumb/P1-vidiq87-vi-1-450-km.png').exists() and (ep / 'goi-dang/thumb/P2-vidiq82-vi-mot-minh.png').exists()
assert sigs.thumb_choice(ep)['offer']['1']['deleted']
assert sigs.thumbs_done(ep)[0], sigs.thumbs_done(ep)
ok('prune sau khi chọn (tập đã purge): xóa P1 không chọn, giữ P2; log trước; cổng vẫn ĐẠT')
deliver.deliver_thumb(ns(episode=str(ep), dry_run=False))
up = sorted(p.name for p in (SCR / 'drive/kho').rglob('*thumb*'))
assert up == ['E901_thumb_P2-vidiq82-vi-mot-minh.png'], up
assert 'Thumbnail: Sếp chọn 2 (P2-vidiq82-vi-mot-minh.png)' in (root / 'docs/kho.md').read_text()
ok('deliver.py thumb: chỉ giao bản Sếp chọn, sổ kho ghi lựa chọn')
deliver.published(ns(episode=str(ep), channel='Raumzeugen', date='2026-12-20', dry_run=True))
ok('published được sau khi giao thumbnail')

# ---- B: tập E902, Sếp chọn TRƯỚC khi chốt, prune trước khi chốt
ep = mk('E902'); gates_pass(ep); offer(ep)
status.cmd_thumb_choice(ns(episode=str(ep), pick='1', note='Sếp chọn trên item E902, 2026-12-07 10:00'))
items = prune.candidates(ep)[0]; kinds = sorted((k, p.name) for k, p, _ in items); print('  prune sẽ xóa:', kinds)
assert kinds == [('thumb-khong-chon', 'P2-vidiq82-vi-mot-minh-check.png'), ('thumb-khong-chon', 'P2-vidiq82-vi-mot-minh.png'), ('thumb-nhap', 'D1.png'), ('thumb-nhap', 'abcDEF12345.jpg')], kinds
prune.apply(ep, items)
assert (ep / 'goi-dang/thumb-nhap/D2.png').exists() and rz.load_yaml(ep / 'goi-dang/thumb-nhap/nhap.yaml')['D1.png']['deleted']
assert not (ep / 'goi-dang/thumb/P2-vidiq82-vi-mot-minh.png').exists() and not (ep / 'goi-dang/thumb/P2-check.png').exists()
status.cmd_signoff(ns(episode=str(ep)))
assert rz.load_json(ep / 'qa/signoff.json')['thumb_choice'] == ['P1-vidiq87-vi-1-450-km.png']
deliver.deliver(ns(episode=str(ep), dry_run=False))
up = sorted(p.name for p in (SCR / 'drive/kho').rglob('E902_thumb*'))
assert up == ['E902_thumb_P1-vidiq87-vi-1-450-km.png'] and rz.status(ep).get('thumb_delivered'), up
ok('Sếp chọn trước khi chốt: prune xóa P2 + tờ kiểm, signoff vẫn đủ cổng, deliver giao đúng P1')

# ---- C: sửa ảnh sau khi trình Sếp
ep = mk('E903'); gates_pass(ep); offer(ep)
img(ep / 'goi-dang/thumb/P1-vidiq87-vi-1-450-km.png', '#ffffff')
expect_exit(status.cmd_signoff, ns(episode=str(ep)), contains='')
expect_exit(status.cmd_thumb_choice, ns(episode=str(ep), pick='1', note='Sếp chọn trên item E903, 2026-12-07'), contains='khác cặp')
ok('sửa ảnh sau khi trình: signoff và thumb-choice bị chặn')
ep = mk('E904'); gates_pass(ep); offer(ep)
status.cmd_thumb_choice(ns(episode=str(ep), pick='both', note='Sếp chọn chạy Test & Compare cả 2, 2026-12-07'))
items, _ = prune.candidates(ep); assert not [i for i in items if i[0] == 'thumb-khong-chon']
ok('Sếp chọn cả 2 (Test & Compare): không xóa phương án nào')
# ---- D: tập đã chốt và vào kho theo luật cũ (vd E002 trước 2026-12-06): không bị chặn ngược
ep = mk('E905'); gates_pass(ep)
rz.save_json(ep / 'qa/signoff.json', {'thumbs': {p.name: rz.file_sha(p, 16) for p in rz.thumbs(ep)}})
rz.set_status(ep, drive_link=':local:' + str(SCR / 'drive/kho/E905'), step='trong-kho')
assert not sigs.thumb_choice_active(ep)
deliver.published(ns(episode=str(ep), channel='Raumzeugen', date='2026-12-20', dry_run=True))
kinds = sorted((k, p.name) for k, p, _ in prune.candidates(ep)[0])
assert ('thumb-nhap', 'D1.png') in kinds and not any(k == 'thumb-khong-chon' for k, _ in kinds), kinds
ok('tập đã chốt theo luật cũ: published không bị chặn, prune nháp như cũ')
print(f'\nTỔNG: {len(OK)} mục ĐẠT')
