#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
SET='{"permissions":{"allow":["Bash(*)","Read(*)","Edit(*)","Write(*)","Glob(*)","Grep(*)"],"deny":["Bash(git push:*)","Bash(git reset --hard:*)"]},"additionalDirectories":["/tmp/e012_tools"]}'
for spec in "ch00,ch03:sua-noi-dung_ch00-ch03.md:ch00-ch03" "ch01,ch09:sua-noi-dung_ch01-ch09.md:ch01-ch09" "ch04:sua-noi-dung_ch04.md:ch04" "ch05:sua-noi-dung_ch05.md:ch05" "ch06,ch10:sua-noi-dung_ch06-ch10.md:ch06-ch10" "ch07,ch08:sua-noi-dung_ch07-ch08.md:ch07-ch08"; do
  IFS=: read CH PACK TAG <<< "$spec"
  B=$(.venv/bin/python core/scripts/status.py opus-budget E012 2>&1 | grep -o '[0-9]*/1400' | cut -d/ -f1)
  echo "=== $(date +%T) $CH budget=$B"
  [ "$B" -ge 1360 ] && { echo "STOP budget"; exit 76; }
  P=$(sed "s/{CH}/$CH/g; s/{PACK}/$PACK/g; s/{TAG}/$TAG/g" /tmp/e012_tools/prompt.txt)
  P="$P

LẦN TRƯỚC phiên này bị chặn quyền nên chỉ đề xuất mù, đề xuất ở /tmp/e012_tools/out_$TAG.log (đọc để đỡ tốn lượt, nhưng phải kiểm khung thật trước khi chọn). Lần này đã có quyền Bash/Read/Edit/Write và /tmp/e012_tools. Mỗi lệnh Bash nên ngắn, một việc. Trần cứng 25 lượt: làm lỗi NẶNG trước, chạy tiền kiểm sớm."
  claude --model claude-opus-5-5 --effort medium --max-turns 25 --strict-mcp-config --mcp-config '{"mcpServers":{}}' --settings "$SET" --add-dir /tmp/e012_tools -p "$P" > /tmp/e012_tools/out2_$TAG.log 2>&1
  rc=$?; echo "rc=$rc"
  echo "{\"ts\": \"$(date +%Y-%m-%dT%H:%M:%S)\", \"session\": \"sua-noi-dung\", \"chapters\": \"$CH\", \"model\": \"claude-opus-5-5\", \"max_turns\": 25, \"turns\": 1, \"rc\": $rc, \"note\": \"v5 sau qc-chapter v4 (Sếp 2026-12-19), có tiền kiểm precheck\"}" >> episodes/E012_starliner-iss/qa/opus_turns.jsonl
  grep -q 'ĐÃ ÁP' /tmp/e012_tools/out2_$TAG.log && echo applied-in-log
  ls episodes/E012_starliner-iss/qa/fix_v5_$TAG.md 2>/dev/null
done
echo DONE
