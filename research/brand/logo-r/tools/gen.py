"""Tạo bản nháp logo R qua 9router (model ảnh của dự án), nền trong suốt.

  PY research/brand/logo-r/tools/gen.py jobs.json [--parallel 4]
jobs.json: {"A1": "prompt riêng", ...}. Ghi gen/<id>.png và gen/manifest.jsonl (id, model, prompt, outcome, giây).
Không ghi đè file đã có. Lỗi 9router: giữ lỗi, không đổi tuyến.
"""
import base64, json, os, sqlite3, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = os.environ.get('NINEROUTER_BASE_URL', 'http://localhost:20128/v1')
MODEL = 'cx/gpt-image-2.6-sunburst'
HERE = Path(__file__).resolve().parent.parent
OUT = HERE / 'gen'
COMMON = ('Professional minimalist brand logo mark for a serious German documentary YouTube channel about real '
          'space-mission history (name "Raumzeugen", meaning "space witnesses"). Flat vector logo, solid flat colors only, '
          'no gradients, no shadows, no glow, no 3D, no texture, no outlines around the mark, crisp clean geometric edges, '
          'bold thick strokes that stay legible as a 98-pixel round avatar. Exactly one capital letter R as the core of the '
          'mark; no other letters, no words, no numbers. Colors: pure white #e9eef5 and ice blue #8fd3ff only'
          '{red}. Never orange or yellow. Must not resemble NASA, ESA, SpaceX, Rocket Lab or Blue Origin logos. '
          'Centered with generous margin, fully transparent background, nothing else in the image.\n\nDesign: ')


def key():
    k = os.environ.get('NINEROUTER_API_KEY', '').strip()
    if k:
        return k
    con = sqlite3.connect(f'file:{Path.home()}/.9router/db/data.sqlite?mode=ro', uri=True)
    row = con.execute('select key from apiKeys where isActive=1 order by createdAt limit 1').fetchone()
    return row[0]


def gen(iid, spec, k):
    target = OUT / f'{iid}.png'
    if target.exists():
        return {'id': iid, 'outcome': 'skip'}
    red = ', plus at most one small solid red #ff5a4f dot' if spec.get('red') else ''
    prompt = COMMON.format(red=red) + spec['prompt']
    body = {'model': MODEL, 'prompt': prompt, 'size': '1024x1024', 'background': 'transparent', 'output_format': 'png'}
    req = urllib.request.Request(BASE + '/images/generations', data=json.dumps(body).encode(),
                                 headers={'content-type': 'application/json', 'authorization': 'Bearer ' + k}, method='POST')
    t0 = time.monotonic()
    rec = {'id': iid, 'model': MODEL, 'prompt': prompt, 'ts': time.strftime('%Y-%m-%dT%H:%M:%S')}
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            payload = json.loads(r.read())
        target.write_bytes(base64.b64decode(payload['data'][0]['b64_json']))
        rec['outcome'] = 'success'
    except urllib.error.HTTPError as e:
        rec.update(outcome='error', http=e.code, error=e.read()[:300].decode('utf-8', 'replace'))
    except Exception as e:  # noqa: BLE001
        rec.update(outcome='error', error=str(e)[:300])
    rec['seconds'] = round(time.monotonic() - t0, 1)
    with (OUT / 'manifest.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return {x: rec[x] for x in rec if x != 'prompt'}


if __name__ == '__main__':
    jobs = json.loads(Path(sys.argv[1]).read_text())
    par = int(sys.argv[sys.argv.index('--parallel') + 1]) if '--parallel' in sys.argv else 4
    OUT.mkdir(parents=True, exist_ok=True)
    k = key()
    with ThreadPoolExecutor(par) as ex:
        for r in ex.map(lambda i: gen(i, jobs[i], k), list(jobs)):
            print(json.dumps(r, ensure_ascii=False), flush=True)
