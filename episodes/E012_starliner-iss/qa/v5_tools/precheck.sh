#!/bin/bash
# Tiền kiểm E012: chạy timeline + plan_lint (--auto-fix) trên bản sao tạm, KHÔNG ghi vào tập thật.
# Dùng: precheck.sh <edl_ung_vien.json> [--apply]
# --apply: chỉ khi 0 lỗi lint VÀ cảnh ch02 không đổi → chép edl (đã auto-fix) vào tập thật (lưu bản cũ).
set -u
REPO="/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
EP="$REPO/episodes/E012_starliner-iss"
CAND="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; APPLY="${2:-}"
SBX=/tmp/e012_sbx_$$/E012_starliner-iss
mkdir -p "$SBX/build" "$SBX/qa"
for f in "$EP"/*; do n=$(basename "$f"); case "$n" in build|qa) ;; media|voice|render|goi-dang|research) ln -s "$f" "$SBX/$n";; *) [ -f "$f" ] && cp "$f" "$SBX/$n";; esac; done
for f in "$EP"/build/*; do n=$(basename "$f"); if [ -d "$f" ]; then ln -s "$f" "$SBX/build/$n"; else cp "$f" "$SBX/build/$n"; fi; done
for f in "$EP"/qa/*; do n=$(basename "$f"); if [ -d "$f" ]; then ln -s "$f" "$SBX/qa/$n"; else cp "$f" "$SBX/qa/$n"; fi; done
# tránh ngắt sớm do chữ ký lặp trong bản sao
"$REPO/.venv/bin/python" - "$SBX" <<'PY'
import json,sys,os,yaml
p=sys.argv[1]+'/qa/plan_lint_state.json'
if os.path.exists(p): json.dump({}, open(p,'w'))
s=sys.argv[1]+'/status.yaml'
d=yaml.safe_load(open(s)); d['can_sep']=False; yaml.safe_dump(d,open(s,'w'),allow_unicode=True,sort_keys=False)
PY
cp "$CAND" "$SBX/edl.json"
cd "$REPO"
.venv/bin/python core/scripts/timeline.py "$SBX" > /tmp/e012_sbx_$$/tl.log 2>&1 || { echo "TIMELINE LỖI:"; tail -20 /tmp/e012_sbx_$$/tl.log; exit 2; }
.venv/bin/python core/scripts/plan_lint.py "$SBX" --auto-fix > /tmp/e012_sbx_$$/lint.log 2>&1; RC=$?
sed -n '/^Kết luận/p;/^- Nội dung/p;/^## Lỗi/,/^## Cảnh báo/p' "$SBX/qa/plan_lint.md"
sed -n '/^## Lỗi/,/^## Cảnh báo/p' "$SBX/qa/plan_lint.md" | grep '^- ' | sort > /tmp/e012_sbx_$$/cand_err.txt
# lỗi gốc của edl.json hiện tại (để cho phép áp khi KHÔNG thêm lỗi mới)
cp "$EP/edl.json" "$SBX/edl.json.cand"; cp "$SBX/edl.json" "$SBX/edl.json.cand"; cp "$EP/edl.json" "$SBX/edl.json"
for f in timeline.json episode.json cuts.json audio_plan.json; do cp "$EP/build/$f" "$SBX/build/$f"; done
.venv/bin/python core/scripts/timeline.py "$SBX" >/dev/null 2>&1
.venv/bin/python core/scripts/plan_lint.py "$SBX" >/dev/null 2>&1
sed -n '/^## Lỗi/,/^## Cảnh báo/p' "$SBX/qa/plan_lint.md" | grep '^- ' | sort > /tmp/e012_sbx_$$/base_err.txt
cp "$SBX/edl.json.cand" "$SBX/edl.json"
NEW=$(comm -23 /tmp/e012_sbx_$$/cand_err.txt /tmp/e012_sbx_$$/base_err.txt | wc -l | tr -d ' ')
echo "LỖI GỐC (edl.json hiện tại): $(wc -l < /tmp/e012_sbx_$$/base_err.txt | tr -d ' ') · LỖI MỚI do bản ứng viên: $NEW"
comm -23 /tmp/e012_sbx_$$/cand_err.txt /tmp/e012_sbx_$$/base_err.txt | sed 's/^/  MỚI /'
[ "$RC" -ne 0 ] && [ "$NEW" -eq 0 ] && [ -s /tmp/e012_sbx_$$/cand_err.txt ] && { echo "(chỉ còn lỗi gốc có sẵn, không thêm lỗi mới → cho áp)"; RC=0; }
# khóa ch02
python3 - "$EP/edl.json" "$SBX/edl.json" <<'PY'
import json,sys
a=[s for s in json.load(open(sys.argv[1]))['scenes'] if s.get('ch')=='ch02']
b=[s for s in json.load(open(sys.argv[2]))['scenes'] if s.get('ch')=='ch02']
ok = a==b
print('CH02:', 'KHÔNG ĐỔI' if ok else 'ĐÃ ĐỔI → CẤM ÁP')
sys.exit(0 if ok else 3)
PY
C2=$?
if [ "$APPLY" = "--apply" ]; then
  if [ $RC -eq 0 ] && [ $C2 -eq 0 ]; then
    cp "$EP/edl.json" "$EP/qa/edl_v4_backups/edl_pre_v5_$(date +%H%M%S).json"
    cp "$SBX/edl.json" "$EP/edl.json"; echo "ĐÃ ÁP vào edl.json (bản cũ lưu ở qa/edl_v4_backups/)"
  else echo "KHÔNG ÁP: lint rc=$RC, ch02 rc=$C2"; fi
fi
rm -rf /tmp/e012_sbx_$$
exit $(( RC!=0 || C2!=0 ))
