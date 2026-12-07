"""Chạy mọi test core một lượt, mỗi file một tiến trình riêng có trần thời gian; in bảng ĐẠT/TRƯỢT và thoát 1 khi có file trượt.

  .venv/bin/python core/tests/run_all.py                 # mọi core/tests/test_*.py
  .venv/bin/python core/tests/run_all.py regress v5      # chỉ file có tên chứa một trong các chuỗi
  .venv/bin/python core/tests/run_all.py --timeout 900

Không cần media của tập: test nào thiếu dữ liệu thật thì tự bỏ qua ca đó (in "bỏ qua"), không tính trượt.
Log từng file ở $TMPDIR/rz-tests/<tên>.log. Mỗi file chạy với TMPDIR riêng (rz-run-*), ĐẠT thì xóa ngay, TRƯỢT thì giữ để xem
(audit trước E006: test để lại ~4 GB thư mục tạm rz-* vì mkdtemp không dọn; doctor.py báo khi còn sót > 1 GB).
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('only', nargs='*')
    ap.add_argument('--timeout', type=int, default=900)
    a = ap.parse_args()
    files = sorted(HERE.glob('test_*.py'))
    if a.only:
        files = [f for f in files if any(s in f.name for s in a.only)]
    logd = Path(tempfile.gettempdir()) / 'rz-tests'
    logd.mkdir(exist_ok=True)
    bad = []
    t_all = time.time()
    for f in files:
        t0 = time.time()
        tmp = Path(tempfile.mkdtemp(prefix=f'rz-run-{f.stem}-'))
        try:
            p = subprocess.run([sys.executable, str(f)], cwd=REPO, capture_output=True, text=True, timeout=a.timeout,
                               env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'TMPDIR': str(tmp)})
            rc, out = p.returncode, (p.stdout or '') + (p.stderr or '')
        except subprocess.TimeoutExpired as e:
            rc, out = 124, f'quá {a.timeout} s\n{e.stdout or ""}'
        (logd / f'{f.stem}.log').write_text(out if isinstance(out, str) else out.decode('utf-8', 'replace'))
        last = [l for l in str(out).strip().splitlines() if l.strip()][-1:] or ['']
        print(f"{'ĐẠT ' if rc == 0 else 'TRƯỢT'} {time.time() - t0:5.0f}s {f.name}: {last[0][:140]}", flush=True)
        if rc != 0:
            bad.append(f.name)
            print(f'      thư mục thử giữ lại: {tmp}')
        else:
            shutil.rmtree(tmp, ignore_errors=True)
    print(f'\n{len(files) - len(bad)}/{len(files)} file ĐẠT trong {time.time() - t_all:.0f}s; log ở {logd}')
    if bad:
        print('TRƯỢT: ' + ', '.join(bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
