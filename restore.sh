#!/bin/zsh
set -euo pipefail

REPO_DIR="${0:A:h}"
BACKUP="${1:-}"
APP_ASAR="/Applications/WorkBuddy.app/Contents/Resources/app.asar"

if [[ -z "$BACKUP" ]]; then
  print -u2 "用法：./restore.sh <备份 app.asar 路径>"
  print -u2 "例如：./restore.sh \"\$HOME/.workbuddy/backups/workbuddy-shinchan/<时间>/app.asar\""
  exit 1
fi

if [[ ! -f "$BACKUP" ]]; then
  print -u2 "备份文件不存在：$BACKUP"
  exit 1
fi

NODE_BIN=""
if command -v node >/dev/null 2>&1; then
  NODE_BIN="$(command -v node)"
fi
if [[ -z "$NODE_BIN" ]]; then
  print -u2 "需要 Node.js。"
  exit 1
fi

"$NODE_BIN" "$REPO_DIR/scripts/restore-theme.mjs" \
  --backup "$BACKUP" \
  --target "$APP_ASAR" \
  --allow-running

print ""
print "已恢复原版 WorkBuddy，请用 Command + Q 完全退出后重新打开。"