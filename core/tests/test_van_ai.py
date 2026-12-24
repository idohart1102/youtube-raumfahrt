"""Bước soi văn AI (van_ai.py): mốc áp, khóa an toàn khi áp câu sửa, 2 vòng, lượt bổ sung, cổng script. Không gọi model.

  .venv/bin/python core/tests/test_van_ai.py
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import rz  # noqa: E402
import van_ai as v  # noqa: E402

R = []


def case(name, ok, detail=''):
    R.append(bool(ok))
    print(f"[{'ĐẠT' if ok else 'KHÔNG ĐẠT'}] {name}{': ' + str(detail)[:300] if detail and not ok else ''}")


FILL = '\n'.join(f'Die Kapsel fliegt weiter und die Männer lesen Werte vor, Zeile {chr(97 + i)}.' for i in range(24))
SRC = f"""# ghi chú
---
Rund 200 Meter vor der Station stoppt die Kapsel.
Abonnier diesen Kanal, dann lesen wir den Bericht gemeinsam.

[KAPITEL: Das Leck]
Es war kein Zufall.
[BEAT_01] Es war ein Muster.
Kranz sagt: „Wir warten.“
Drei Ventile klemmen.

{FILL}

[KAPITEL: Schluss]
Was hättest du getan?
{FILL}
Danke an alle, die bis hier gelesen haben, und schreibt es unten in die Kommentare.
"""
L = v.body_lines(SRC)
N = {x['raw']: x['n'] for x in L}
RULES = {'subscribe_only': r'\babonnier\w*', 'like_comment': r'\bKommentar\w*', 'channel_ref': r'diesen Kanal'}


def ed(a, b, moi, cu=None):
    by = {x['n']: x['raw'] for x in L}
    return {'tu': a, 'den': b, 'cu': cu or ' '.join(by[n] for n in range(a, b + 1)), 'moi': moi, 'ly_do': 'thử'}


# (1) mốc áp
rz_lang = rz.lang
rz.lang = lambda: 'de'
case('1a DE: E013 không áp, E014 áp', not v.applies(Path('E013_x')) and v.applies(Path('E014_x')))
case('1b tập trước mốc: cổng không đòi gì', v.state(Path('E013_x'))[0])
rz.lang = lambda: 'en'
case('1c EN: E003 không áp, E004 áp', not v.applies(Path('E003_x')) and v.applies(Path('E004_x')))
rz.lang = lambda: 'ja'
case('1d ngôn ngữ chưa khai mốc: không áp', not v.applies(Path('E020_x')))
rz.lang = lambda: 'de'
case('1e người soi là Opus 5.6 medium, khác người viết', v.C['model'] == 'claude-opus-5-6-medium' and rz.CFG['models']['claude_opus'] not in v.C['model'])

# (2) đọc dòng khớp rz.parse_script
want = [(c['id'], l) for c in rz.parse_script(SRC)['chapters'] for i in c['items'] if i['type'] == 'seg' for l in i['lines']]
case('2 dòng lời và chương khớp parse_script', [(x['ch'], x['raw']) for x in L] == want)

# (3) dòng khóa
keep = v.protect(L, SRC, RULES, ('Drei Ventile klemmen',))
last = L[-1]['n']
case('3 khóa Nhịp 1, Nhịp 3, chữ đã chốt', {N['Abonnier diesen Kanal, dann lesen wir den Bericht gemeinsam.'], last, N['Drei Ventile klemmen.']} <= keep, keep)
q = SRC.replace('Was hättest du getan?\n', '').replace(FILL + '\nDanke', FILL.replace('Zeile l.', 'Zeile l.\nWas hättest du getan?') + '\nDanke')
kq = v.protect(v.body_lines(q), q, RULES)
case('3b khóa câu hỏi Nhịp 2', next(x['n'] for x in v.body_lines(q) if '?' in x['raw']) in kq)

# (4) áp câu sửa
a = N['Es war kein Zufall.']
z = N['Kranz sagt: „Wir warten.“']
base = sum(x['words'] for x in L)
keep = v.protect(L, SRC, RULES)
good = ed(a, a + 1, ['[BEAT_01] Dahinter steckte ein Muster.'])
new, ok, bad = v.apply_edits(SRC, [good], keep, 'de', base)
case('4a gộp hai dòng, giữ thẻ, phần khác y nguyên', len(ok) == 1 and not bad
     and new == SRC.replace('Es war kein Zufall.\n[BEAT_01] Es war ein Muster.', '[BEAT_01] Dahinter steckte ein Muster.'), bad)
BAD = {
    'đổi thẻ': ed(a, a + 1, ['Dahinter steckte ein Muster.']),
    'đổi lời trích': ed(z, z, ['Kranz sagt: „Wir warten noch.“']),
    'đổi con số': ed(z + 1, z + 1, ['Vier Ventile klemmen.']),
    'không khớp nguyên văn': ed(a, a, ['Das war Absicht.'], cu='Es war Zufall.'),
    'trong một đoạn': ed(z + 1, z + 3, ['Drei Ventile klemmen.'], cu='x'),
    'CTA': ed(last, last, ['Danke fürs Lesen.']),
    'trống': ed(a, a, ['']),
    'thiếu trường': {'tu': 'x'},
    'vượt độ dài': ed(a, a, ['Es war kein Zufall, ' + 'und das wussten alle ' * 10 + '.']),
}
for k, e in BAD.items():
    n2, ok, bad = v.apply_edits(SRC, [e], keep, 'de', base)
    case(f'4b chặn: {k}', n2 == SRC and not ok and k in bad[0]['chan'], bad or ok)
case('4c trùng dòng: chỉ áp câu đầu', len(v.apply_edits(SRC, [good, ed(a, a, ['Das war Absicht.'])], keep, 'de', base)[1]) == 1)
case('4d số viết bằng chữ tiếng Anh', v.numbers('Three men, 5,000 miles', 'en') != v.numbers('Two men, 5,000 miles', 'en'))

# (5) câu trả lời
J = lambda d: '```json\n' + json.dumps(d, ensure_ascii=False) + '\n```'  # noqa: E731
CH = [{'id': f'ch0{i}', 'nhan_xet': 'ổn'} for i in range(3)]
case('5a thiếu chương thì không nhận', v.parse_reply(J({'chuong': CH[:2], 'sua': [], 'giu': []}), ['ch00', 'ch01', 'ch02'])[0] is None)
case('5b json hỏng thì không nhận', v.parse_reply('```json\n{"chuong": [}\n```', ['ch00'])[0] is None)

# (6) trọn luồng trên tập giả
td = Path(tempfile.mkdtemp(prefix='rz-vanai-'))
ep = td / 'E914_test'
(ep / 'qa').mkdir(parents=True)
(ep / 'status.yaml').write_text('code: E914\ncan_sep: false\n', encoding='utf-8')
(ep / 'log.md').write_text('# E914\n', encoding='utf-8')
sp = ep / 'script.de.md'
sp.write_text(SRC, encoding='utf-8')
rz.script_path = lambda e: Path(e) / 'script.de.md'
import runner  # noqa: E402
runner.check_en_quota_guard = lambda *a, **k: (True, None)
calls = []


def fake(replies):
    it = iter(replies)

    def call(model, prompt, cwd, timeout):
        calls.append((model, prompt))
        return 0, next(it), '', 1.0
    return call


case('6a chưa soi: cổng chưa cho qua', not v.state(ep)[0])
v.soi(ep, call=fake(['hỏng', J({'chuong': CH, 'sua': [good], 'giu': []}), J({'chuong': CH, 'sua': [], 'giu': [{'dong': z, 'cau': 'x', 'ly_do': 'y'}]})]))
md = (ep / 'qa' / 'van-ai.md').read_text(encoding='utf-8')
case('6b hỏng thì hỏi lại, sửa vòng 1, đọc lại vòng 2 rồi đóng', len(calls) == 3 and 'VÒNG 2' in calls[2][1] and 'Dahinter steckte' in sp.read_text(encoding='utf-8')
     and v.state(ep)[0], v.state(ep))
case('6c báo cáo đủ chương, câu cũ, câu mới, lý do, câu giữ', all(x in md for x in ('**ch02**', 'Cũ: Es war kein Zufall.', 'Mới: [BEAT_01] Dahinter', 'Lý do: thử', 'cân nhắc mà giữ')))
v.soi(ep, call=fake([]))
case('6d bản đã soi: không gọi lại', len(calls) == 3)
sp.write_text(sp.read_text(encoding='utf-8').replace('Drei Ventile klemmen.', 'Drei Ventile klemmen im Servicemodul.'), encoding='utf-8')
case('6e sửa kịch bản sau khi soi: cổng đòi soi lại', not v.state(ep)[0])
cur = v.body_lines(sp.read_text(encoding='utf-8'))
other = next(x for x in cur if x['raw'].startswith('Rund 200'))
v.soi(ep, call=fake([J({'chuong': CH, 'giu': [], 'sua': [{'tu': other['n'], 'den': other['n'], 'cu': other['raw'], 'moi': ['Rund 200 Meter davor stoppt sie.'], 'ly_do': ''}]})]))
case('6f lượt bổ sung: một phiên, không sửa dòng cũ', len(calls) == 4 and 'LƯỢT BỔ SUNG' in calls[3][1] and other['raw'] in sp.read_text(encoding='utf-8') and v.state(ep)[0])
case('6g lời dặn đủ dòng lời, có nhãn khóa, không sót chỗ điền', all(x['raw'] in calls[0][1] for x in L) and '[GIỮ]' in calls[0][1] and not re.search(r'\{[A-Z_]+\}', calls[0][1]))

# hai vòng đều sửa: vẫn dừng ở 2
sp.write_text(SRC, encoding='utf-8')
(ep / 'qa' / 'van_ai.json').unlink()
calls.clear()
s1 = J({'chuong': CH, 'giu': [], 'sua': [ed(a, a, ['Das war kein Zufall.'])]})
s2 = J({'chuong': CH, 'giu': [], 'sua': [ed(a, a, ['Zufall war das nicht.'], cu='Das war kein Zufall.')]})
v.soi(ep, call=fake([s1, s2]))
case('6h tối đa 2 vòng', len(calls) == 2 and v.state(ep)[0] and 'Zufall war das nicht.' in sp.read_text(encoding='utf-8'))

# (7) cổng script trong gemini_run.py
import gemini_run  # noqa: E402
import sigs  # noqa: E402
sigs_state, rz.episode_dir = sigs.state, lambda c: ep
sigs.state = lambda e, g: (True, '') if g == 'script-machine' else (False, 'bảng phủ thử')
gemini_run.run_agy = lambda *a, **k: sys.exit('đã gọi model')


def gate():
    sys.argv = ['gemini_run.py', '--role', 'qc-script', 'E914']
    try:
        gemini_run.main()
    except SystemExit as e:
        return str(e.code)
    return ''


case('7a đã soi đúng bản: qua chốt van-ai, tới chốt bảng phủ', 'bảng phủ thử' in gate(), gate())
(ep / 'qa' / 'van-ai.md').unlink()
case('7b thiếu qa/van-ai.md: cổng từ chối', 'chưa soi văn AI' in gate(), gate())
frm = v.C['from']
v.C['from'] = {'de': 'E915'}
case('7c tập trước mốc: cổng như cũ', 'bảng phủ thử' in gate(), gate())
v.C['from'] = frm
sigs.state = sigs_state
rz.lang = rz_lang
shutil.rmtree(td, ignore_errors=True)

print(f'\n{sum(R)}/{len(R)} ĐẠT')
sys.exit(0 if all(R) else 1)
