"""流水线路径配置。可用环境变量覆盖：
  INPUT   原始搜索词表 xlsx 路径
  WORK    中间文件目录（pickle），默认 ./work
  OUTDIR  产出目录（xlsx + HTML），默认 ./output
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.environ.get('INPUT', os.path.join(HERE, 'input.xlsx'))
WORK = os.environ.get('WORK', os.path.join(HERE, 'work'))
OUTDIR = os.environ.get('OUTDIR', os.path.join(HERE, 'output'))
ASSETS = os.path.join(HERE, '..', 'skills', 'xhs-search-insight-report', 'assets')
for _d in (WORK, OUTDIR):
    os.makedirs(_d, exist_ok=True)
