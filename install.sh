#!/usr/bin/env bash
# 一键安装总控技能到 ~/workspace/custom-skills/ 并自检
set -e
SRC="$(cd "$(dirname "$0")" && pwd)/skills"
DEST="${MUSE_SKILLS_DIR:-$HOME/workspace/custom-skills}"
mkdir -p "$DEST"
for d in "$SRC"/*/; do
  name="$(basename "$d")"
  rm -rf "$DEST/$name"; cp -r "$d" "$DEST/$name"
  echo "已安装: $name"
done
echo "--- 自检 ---"
python3 "$(dirname "$0")/selfcheck.py" "$DEST"
echo "依赖技能见 DEPENDENCIES.md,请到原仓库安装;配音Key自己配置"
