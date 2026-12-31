"""Sếp duyệt 31/12/2026: việc dọn tập đã giao do dondep của Trump làm. --purge-due và doctor không được xóa media của tập nào nữa.

  .venv/bin/python core/tests/test_purge_dondep.py

Ca: (1) purge() và `deliver.py --purge-due`, có và không có --dry-run, không xóa hay ghi gì, kể cả tập quá hạn và ổ thấp;
(2) đối chứng: gỡ chốt thì đúng tập giả đó bị xóa, tức ca 1 xanh nhờ chốt chứ không phải vì tập giả không đủ điều kiện;
(3) doctor.auto_purge trả [] và không gọi tiến trình nào; (4) heavy_slot khi ổ thấp báo Trump, không bảo chạy --purge-due;
(5) skill không còn bảo bot tự chạy --purge-due.
Chạy trên tập giả trong thư mục tạm; Drive giả, không gọi rclone.
"""
import argparse
import contextlib
import hashlib
import io
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
os.environ['RZ_CORE_ANY'] = '1'
import deliver  # noqa: E402
import doctor  # noqa: E402
import rz  # noqa: E402

BAD = []


def check(name, cond, detail=''):
    print(('ĐẠT  ' if cond else 'TRƯỢT') + f' {name}' + (f' ({detail})' if detail and not cond else ''))
    if not cond:
        BAD.append(name)


def snap(root: Path) -> dict:
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'dir' for p in root.rglob('*')}


def mk(code: str, purge_at: str) -> None:
    ep = rz.EPISODES / f'{code}_gia'
    for rel in ('render/final.mp4', 'build/public/clips/s001.mp4', 'build/audio/master.wav', 'media/raw/F01.mp4', 'voice/a.mp3',
                'goi-dang/thumb/P1.png'):
        (ep / rel).parent.mkdir(parents=True, exist_ok=True)
        (ep / rel).write_bytes(rel.encode())
    (ep / 'log.md').write_text('', encoding='utf-8')
    rz.save_yaml(ep / 'status.yaml', {'drive_link': 'gia:kho', 'drive_video': 'T.mp4', 'drive_md5_ok': '2026-12-08T10:00',
                                      'thumb_delivered': '2026-12-08T10:00', 'purge_at': purge_at})


def quiet(fn, *a) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*a)
    return buf.getvalue()


def cli(*args) -> str:
    old, sys.argv = sys.argv, ['deliver.py', *args]
    try:
        return quiet(deliver.main)
    finally:
        sys.argv = old


def main() -> int:
    scr = Path(tempfile.mkdtemp(prefix='rz-purge-dondep-'))
    try:
        rz.ROOT, rz.EPISODES = scr, scr / 'episodes'
        mk('E995', '2000-01-01T00:00')  # quá hạn từ lâu
        mk('E996', '2099-01-01T00:00')  # chưa hạn, đủ điều kiện xóa sớm B7 cũ
        deliver.lsjson = lambda link: {'T.mp4': 1}
        rz.machine_state = lambda: {'disk_free_gb': 5.0, 'ram_free_gb': 8.0, 'swap_used_gb': 0.0}
        base = snap(scr)
        check('1 dấu chặn có trong deliver.py', deliver.DON_TAP_DO_DONDEP is True)
        for dry in (False, True):
            out = quiet(deliver.purge, argparse.Namespace(dry_run=dry))
            check(f'1 purge(dry_run={dry}) không đổi gì, báo dondep', snap(scr) == base and 'dondep của Trump' in out, out)
        for args in (('--purge-due',), ('--purge-due', '--dry-run')):
            out = cli(*args)
            check(f'1 deliver.py {" ".join(args)} không đổi gì, báo dondep', snap(scr) == base and 'dondep của Trump' in out, out)

        def no_run(*a, **k):
            raise AssertionError(f'auto_purge gọi tiến trình: {a}')
        real_run, doctor.subprocess.run = doctor.subprocess.run, no_run
        try:
            got = [doctor.auto_purge(), doctor.auto_purge({'disk_free_gb': 1.0}), doctor.auto_purge({'disk_free_gb': 1.0}, dry=True)]
        finally:
            doctor.subprocess.run = real_run
        check('3 doctor.auto_purge luôn trả [], không gọi tiến trình', got == [[], [], []] and snap(scr) == base, str(got))

        try:
            rz.disk_block(5.0, {'disk_free_min_gb': 10}, 'render')
            msg = ''
        except SystemExit as e:
            msg = str(e)
        check('4 ổ thấp: hàng đợi nặng chặn, báo Trump, không bảo chạy --purge-due', 'Trump' in msg and 'purge-due' not in msg, msg)

        deliver.DON_TAP_DO_DONDEP = False
        try:
            quiet(deliver.purge, argparse.Namespace(dry_run=False))
        finally:
            deliver.DON_TAP_DO_DONDEP = True
        left = [c for c in ('E995', 'E996') if (rz.EPISODES / f'{c}_gia/render/final.mp4').exists()]
        check('2 đối chứng: gỡ chốt thì cả hai tập giả bị xóa', left == [], str(left))
    finally:
        shutil.rmtree(scr, ignore_errors=True)

    sk = next((d for d in (HERE.parents[1] / '.agents' / 'skills', HERE.parent / 'skills') if d.is_dir()), None)
    for name in ('san-xuat-tap', 'giao-kho'):
        lines = [x for x in (sk / name / 'SKILL.md').read_text(encoding='utf-8').splitlines() if 'purge-due' in x]
        check(f'5 skill {name} chỉ nhắc --purge-due là đã tắt', bool(lines) and all(re.search(r'đã tắt', x) for x in lines), str(lines))
    print(f'\n{"TRƯỢT: " + ", ".join(BAD) if BAD else "mọi ca ĐẠT"}')
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main())
