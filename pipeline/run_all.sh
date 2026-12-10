#!/usr/bin/env bash
# 用法：INPUT=/path/搜索词表.xlsx ./run_all.sh
set -e
cd "$(dirname "$0")"
for s in 00_load 01_classify 02_metrics 03_build_xlsx 04_report; do
  echo "== $s"; python3 "$s.py"
done
