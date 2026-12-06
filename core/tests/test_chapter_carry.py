"""Thử cơ chế carry kết quả chấm chương (sổ lỗi 63, MrBeast duyệt 2026-12-06) trên E002 thật, không ghi gì vĩnh viễn.

  RZ_E002=<thư mục E002> .venv/bin/python core/tests/test_chapter_carry.py
Ca: (1) ch02 đã carry hợp lệ; (2) đổi mã băm clip một cảnh của ch02 (giả) thì carry bị từ chối, trả lại như cũ;
(3) ch07 (thật sự đổi: bỏ màn hình nguồn) bị từ chối; (4) thiếu người duyệt / thiếu số đo thì từ chối; (5) cổng khác không bị ảnh hưởng.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import rz  # noqa: E402
import sigs  # noqa: E402

R = []


def case(name, ok, detail=''):
    R.append(ok)
    print(f"[{'ĐẠT' if ok else 'KHÔNG ĐẠT'}] {name}{': ' + detail if detail else ''}")


def main():
    ep = Path(os.environ.get('RZ_E002') or rz.episode_dir('E002'))
    d = rz.load_json(ep / sigs.CARRY_FILE, {})
    rec = (d.get('carried') or {}).get('ch02')
    if not rec:
        sys.exit('E002 chưa carry ch02 (status.py carry E002 --chapter ch02 ...)')
    got, why = sigs.chapter_carry_check(ep, 'ch02')
    case('ch02 carry hợp lệ, cổng chương ĐẠT ở bản hiện tại', bool(got) and rz.gate_state(ep, 'chapter:ch02', sigs.current(ep, 'chapter:ch02'))[0], why)

    epi = rz.load_json(ep / 'build' / 'episode.json')
    sc = next(s for s in epi['scenes'] if s['ch'] == 'ch02' and s['kind'] == 'clip')
    cj = ep / 'build' / 'public' / (sc['src'][:-4] + '.json')
    raw = cj.read_bytes()
    try:
        j = json.loads(raw)
        j['hash'] = 'gia-' + str(j.get('hash'))
        cj.write_text(json.dumps(j), encoding='utf-8')
        got2, why2 = sigs.chapter_carry_check(ep, 'ch02')
        st = rz.gate_state(ep, 'chapter:ch02', sigs.current(ep, 'chapter:ch02'))[0]
        case(f'đổi clip {sc["id"]} (giả) thì carry bị từ chối và cổng ch02 mất ĐẠT', got2 is None and not st, why2)
        got3, why3 = sigs.chapter_carry_check(ep, 'ch02', {k: v for k, v in rec.items() if k != 'to_sig'})
        case('ghi carry mới trên clip đã đổi: tính lại với mã cũ không ra bản đã chấm, từ chối', got3 is None and 'khác bản đã chấm' in why3, why3)
    finally:
        cj.write_bytes(raw)
    case('trả clip về như cũ thì carry hợp lệ lại', bool(sigs.chapter_carry_check(ep, 'ch02')[0]))

    rec7 = {'from_sig': 'f96e4785480c', 'to_sig': sigs.chapter_sig(ep, 'ch07'), 'code_commit': rec['code_commit'],
            'by': 'MrBeast quyết', 'reason': 'thử'}
    got7, why7 = sigs.chapter_carry_check(ep, 'ch07', rec7)
    case('ch07 (bỏ màn hình nguồn, chương thật sự đổi) bị từ chối', got7 is None, why7)
    case('thiếu người duyệt thì từ chối', sigs.chapter_carry_check(ep, 'ch02', {**rec, 'by': ''})[0] is None)
    saved = (ep / sigs.CARRY_FILE).read_bytes()
    try:
        dd = json.loads(saved)
        dd['chapters'].pop('ch02', None)
        (ep / sigs.CARRY_FILE).write_text(json.dumps(dd), encoding='utf-8')
        case('thiếu số đo khung của chương thì từ chối', sigs.chapter_carry_check(ep, 'ch02')[0] is None)
    finally:
        (ep / sigs.CARRY_FILE).write_bytes(saved)
    case('cổng khác (render-check) không dùng carry', sigs.current(ep, 'render-check') == sigs._f(ep, 'render/final.mp4'))
    print(f'\n{sum(R)}/{len(R)} ĐẠT')
    sys.exit(0 if all(R) else 1)


if __name__ == '__main__':
    main()
