#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
for b in ch03,ch04 ch05,ch06 ch07,ch08 ch09,ch10; do
  echo "=== $(date +%T) qc $b"; .venv/bin/python core/scripts/gemini_run.py --role qc-chapter E012 --chapter $b --parallel 2 --note 'vòng v5 sau sửa có tiền kiểm (Sếp/MrBeast mở 2026-12-19)' 2>&1 | grep -E 'KẾT LUẬN|ĐẠT|can_sep|lỗi|Error|DỪNG' | tail -6
done
echo DONE
