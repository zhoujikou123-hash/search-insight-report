"""读入小红书搜索词表，统一成流水线用的列：
搜索词 / p(搜索人数) / py(人数同比, 小数) / c(搜索次数) / cy(次数同比, 小数) / 年龄段(可选)
同比为空 = 今年新出现的词。"""
import re
import numpy as np
import pandas as pd
from config import INPUT, WORK

raw = pd.read_excel(INPUT)
cols = list(raw.columns)

def pick(*keys, avoid=()):
    for c in cols:
        s = str(c)
        if all(k in s for k in keys) and not any(a in s for a in avoid) and not re.search(r'\.\d+$', s):
            return c
    return None

def pct(x):
    """'35.2%' / 0.352 / '--' → 0.352 / NaN"""
    if pd.isna(x): return np.nan
    if isinstance(x, str):
        s = x.strip().replace(',', '')
        if s in ('', '-', '--', 'null', 'None'): return np.nan
        if s.endswith('%'): return float(s[:-1]) / 100
        x = float(s)
    return float(x)

word = pick('搜索词') or cols[0]
YOY = ('同比', '变化率', 'yoy', 'YOY')
p = pick('人数', avoid=YOY)
py = next((x for k in YOY if (x := pick('人数', k))), None)
c = pick('次数', avoid=YOY)
cy = next((x for k in YOY if (x := pick('次数', k))), None)
age = pick('年龄')

d = pd.DataFrame({'搜索词': raw[word].astype(str).str.strip(),
                  'p': pd.to_numeric(raw[p], errors='coerce').fillna(0),
                  'py': raw[py].map(pct) if py else np.nan,
                  'c': pd.to_numeric(raw[c], errors='coerce') if c else np.nan,
                  'cy': raw[cy].map(pct) if cy else np.nan})
if age: d['年龄段'] = raw[age].fillna('年龄未知')
d = d[d.搜索词 != ''].reset_index(drop=True)
d.to_pickle(WORK + '/d.pkl')
print(f'读入 {len(d):,} 行；列映射：搜索词={word} 人数={p} 人数同比={py} 次数={c} 次数同比={cy} 年龄={age}')
print(f'同比为空（新词）占 {d.py.isna().mean():.0%} 行')
