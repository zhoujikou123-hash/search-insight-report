#!/usr/bin/env bash
# 用法：REPORTS=<各品类报告所在根目录> OUTDIR=<输出目录> ./build_all.sh
# REPORTS 下需要有 encyclopedia/_build/data.py 里 CATS[*].src 指向的 7 份品类报告 HTML。
set -e
cd "$(dirname "$0")/_build"
: "${REPORTS:=/mnt/project-files/}"
export REPORTS
# 1) 考证、陪诊师原为长页：抽取内容并在浏览器里自动分页成 16:9
python3 docpages.py kz "$REPORTS/考证分析/2026考证搜索词分析报告.html" 考证
python3 docpages.py pz "$REPORTS/陪诊师分析/2026小红书陪诊师需求洞察报告.html" 陪诊师
python3 paginate.py kz
python3 paginate.py pz
# 2) 组装整本 HTML（卷首 overview.py + 各品类页）
python3 build.py
# 3) 导出 PDF（每页 1600×900）
python3 pdf.py
