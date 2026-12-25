#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

# 优先使用当前环境；未激活 PySide6 环境时使用项目的 MyPyside。
runner=()
if ! command -v pyside6-uic >/dev/null || ! command -v python >/dev/null; then
    runner=(conda run --no-capture-output -n MyPyside)
fi

shopt -s globstar nullglob dotglob
for file in ui/**/*.ui; do
    output="${file%/*}/ui_$(basename -- "$file" .ui).py"
    if [[ -s "$output" && ! "$file" -nt "$output" ]]; then
        continue
    fi
    printf '编译 %s → %s\n' "$file" "$output"
    "${runner[@]}" pyside6-uic "$file" -o "$output"
done

exec "${runner[@]}" python main.py "$@"
