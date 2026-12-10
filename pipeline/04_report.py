from config import WORK, OUTDIR, ASSETS
import pandas as pd, numpy as np, re, html, math
d = pd.read_pickle(WORK+'/dm.pkl')
E = d[d.端 != '噪声'].copy()
N = d[d.端 == '噪声']
OUT = OUTDIR+'/2026年小红书留学生需求洞察报告.html'
TAGT = '2026 · 小红书留学生需求洞察'
SPIKES = ['留学生辅导', '留学生做饭给外国人吃', '当留学生瞒着家人偷偷回国']

def oy(g, excl=False):
    o = g[~g.new]
    if excl: o = o[~o.搜索词.isin(SPIKES)]
    return o.p.sum() / o.prev.sum() - 1 if o.prev.sum() > 0 else np.nan
def nw(g): return g[g.new].p.sum() / g.p.sum()
def W(x): return f'{x/1e4:.1f}万'
def P(x, sign=True):
    if x is None or (isinstance(x, float) and np.isnan(x)): return '新'
    return (f'{x*100:+.0f}%' if sign else f'{x*100:.0f}%')
def W2(x): return W(x) if x >= 10000 else f'{int(x):,}人'
def esc(s): return html.escape(str(s))

TOT = d.p.sum(); ET = E.p.sum()
DN = {'看': '看留学生', '在外': '在外过日子', '出发': '出发准备', '回国': '回国落地', '来华': '来华留学生', '泛词': '国别/院校泛称'}
ST = {k: dict(p=g.p.sum(), oy=oy(g), oyx=oy(g, True), nw=nw(g), n=len(g), sh=g.p.sum()/ET, newp=g[g.new].p.sum()) for k, g in E.groupby('端')}
DIR = {k: dict(p=g.p.sum(), oy=oy(g), oyx=oy(g, True), nw=nw(g), n=len(g), 端=g.端.iloc[0], 大类=g.大类.iloc[0]) for k, g in E.groupby('方向')}
OLD_ALL = oy(E); OLD_X = oy(E, True); NEW_SH = nw(E)
DOING = E[E.端.isin(['回国', '出发']) | E.大类.isin(['在外生活实务'])]
DOING_OY = oy(DOING)
LIFE_NEW = E[(E.端 == '在外') & E.new].p.sum()

FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans SC',sans-serif"
B, B2, LB, RED, GOLD, INK, MUT = '#304ce5', '#8a9be6', '#c9d3f2', '#c9553a', '#c9a14a', '#26345b', '#52678c'
ECOL = {'看': '#304ce5', '在外': '#c9a14a', '出发': '#5fa59b', '回国': '#d86a4f', '来华': '#8a6fc9', '泛词': '#b4bdd6'}

def T(x, y, s, size=14, fill=INK, anchor='start', weight=400, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(s)}</text>'
def svg(w, h, body): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">{body}</svg>'
def chipsvg(x, y, s, up):
    bg, fg = ('#e6ebfd', B) if up == 1 else (('#fbe7e1', RED) if up == -1 else ('#f4ecd8', '#8a6a24'))
    return f'<rect x="{x}" y="{y-17}" width="74" height="24" rx="12" fill="{bg}"/>' + T(x+37, y, s, 13.5, fg, 'middle', 600)

def hbars(items, w=700, rowh=38, lw=150, chip=True, maxv=None, valf=None, color=None):
    """items: list of (label, value, yoy or None(new) or 'skip', highlight)"""
    h = rowh*len(items) + 6
    mv = maxv or max(v for _, v, *_ in items)
    bw = w - lw - (100 if chip else 20) - 70
    o = ''
    for i, it in enumerate(items):
        lab, v, y = it[0], it[1], it[2]
        hi = it[3] if len(it) > 3 else False
        cy = i*rowh + rowh/2 + 4
        o += T(lw-12, cy+5, lab, 14.5, INK, 'end')
        L = max(2, bw*v/mv)
        c = color(it) if color else (B if hi else B2)
        o += f'<rect x="{lw}" y="{cy-8}" width="{L:.1f}" height="16" rx="3" fill="{c}"/>'
        o += T(lw+L+8, cy+5, (valf or W2)(v), 13.5, MUT)
        if chip and y != 'skip':
            if y is None or (isinstance(y, float) and np.isnan(y)): o += chipsvg(w-78, cy+5, '新词', 0)
            else: o += chipsvg(w-78, cy+5, P(y), 1 if y >= 0 else -1)
    return svg(w, h, o)

def divbars(items, w=700, rowh=40, lw=170, rng=1.0, note=None):
    """diverging yoy bars: (label, yoy, people)"""
    h = rowh*len(items) + 40
    cx = lw + (w-lw-90)/2; half = (w-lw-90)/2
    o = f'<line x1="{cx}" y1="6" x2="{cx}" y2="{h-30}" stroke="#c8d6ed"/>'
    for i, (lab, y, p) in enumerate(items):
        cy = i*rowh + rowh/2 + 8
        o += T(lw-12, cy+5, lab, 14.5, INK, 'end')
        L = half*min(abs(y), rng)/rng
        x = cx if y >= 0 else cx-L
        o += f'<rect x="{x:.1f}" y="{cy-9}" width="{max(L,2):.1f}" height="18" rx="3" fill="{B if y>=0 else "#e48c73"}"/>'
        tx = cx+L+8 if y >= 0 else cx-L-8
        o += T(tx, cy+5, P(y), 14, B if y >= 0 else RED, 'start' if y >= 0 else 'end', 700)
        o += T(w-4, cy+5, W(p), 13, MUT, 'end')
    o += T(cx, h-8, '老词人数同比（0 线居中，右侧为体量）', 12.5, MUT, 'middle')
    return svg(w, h, o)

def stacked(items, segs, cols, w=700, rowh=46, lw=120, valf=W, legend=True):
    """items: (label, {seg: v}); horizontal stacked bars"""
    h = rowh*len(items) + (40 if legend else 8)
    mv = max(sum(v.values()) for _, v in items)
    bw = w - lw - 80
    o = ''
    for i, (lab, v) in enumerate(items):
        cy = i*rowh + rowh/2 + (34 if legend else 4)
        o += T(lw-12, cy+5, lab, 14.5, INK, 'end')
        x = lw
        for s in segs:
            L = bw*v.get(s, 0)/mv
            if L > 0:
                o += f'<rect x="{x:.1f}" y="{cy-11}" width="{L:.1f}" height="22" fill="{cols[s]}"/>'
                if L > 46: o += T(x+L/2, cy+5, f'{v[s]/sum(v.values())*100:.0f}%', 12, '#fff', 'middle', 600)
                x += L
        o += T(x+8, cy+5, valf(sum(v.values())), 13.5, MUT)
    if legend:
        x = lw
        for s in segs:
            o += f'<rect x="{x}" y="4" width="12" height="12" rx="2" fill="{cols[s]}"/>' + T(x+18, 15, s, 13, MUT)
            x += 30 + 14*len(s)
    return svg(w, h, o)

def scatter(pts, w=980, h=520):
    """pts: (label, x=oldyoy, y=newshare, size=people, 端)"""
    l, r, t, b = 70, 30, 20, 50
    xmin, xmax = -0.8, 1.2
    def X(v): return l + (min(max(v, xmin), xmax)-xmin)/(xmax-xmin)*(w-l-r)
    def Y(v): return t + (1-v)*(h-t-b)
    o = f'<rect x="{X(0)}" y="{t}" width="{w-r-X(0)}" height="{Y(0.5)-t}" fill="#eef1fd" opacity=".7"/>'
    o += f'<line x1="{X(0)}" y1="{t}" x2="{X(0)}" y2="{h-b}" stroke="#b9c7f4" stroke-dasharray="4 4"/>'
    o += f'<line x1="{l}" y1="{Y(0.5)}" x2="{w-r}" y2="{Y(0.5)}" stroke="#b9c7f4" stroke-dasharray="4 4"/>'
    for v in [-0.8, -0.4, 0, 0.4, 0.8, 1.2]: o += T(X(v), h-b+20, P(v) if v else '0', 12, MUT, 'middle')
    for v in [0, .25, .5, .75, 1]: o += T(l-8, Y(v)+4, f'{v*100:.0f}%', 12, MUT, 'end')
    o += T((l+w-r)/2, h-8, '老词人数同比 →', 13, MUT, 'middle')
    o += T(14, t+(h-t-b)/2, '新词人数占比 →', 13, MUT, 'middle', extra=f'transform="rotate(-90 14 {t+(h-t-b)/2})"')
    o += T(w-r-8, t+20, '新说法多 · 老需求也在涨', 13, B, 'end', 600)
    o += T(X(0)-8, t+20, '新说法多 · 老说法在退', 13, MUT, 'end', 600)
    o += T(w-r-8, h-b-10, '老需求稳中有升', 13, MUT, 'end', 600)
    o += T(l+8, h-b-10, '老需求退潮、没有新说法补位', 13, RED, 'start', 600)
    for lab, x, y, s, e in sorted(pts, key=lambda z: -z[3]):
        rr = 5 + 26*math.sqrt(s/120000)
        o += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{rr:.1f}" fill="{ECOL[e]}" fill-opacity=".55" stroke="{ECOL[e]}"/>'
    return svg(w, h, o)

# ---------------- page helpers
pages = []
def page(bc, title, body, concl, src='数据：小红书站内含“留学生”的搜索词。人数按词相加，同一人搜多个词会重复计入；同比按反推去年人数加权，只算老词。', cls=''):
    k, v = concl
    pages.append(f'<section class="pg {cls}"><div class="bc">{bc}</div><div class="tag">{TAGT}</div><h2 class="t">{title}</h2><div class="rule"></div><div class="body">{body}</div><div class="concl"><b>{k}</b><span>{v}</span></div><div class="src">{src}</div></section>')
def panel(h, s, inner, extra=''): return f'<div class="panel {extra}"><div class="ph">{h}</div><div class="ps">{s}</div>{inner}</div>'
def divider(no, t, s): pages.append(f'<section class="pg divider"><div class="glow"></div><div class="pno">PART {no}</div><div class="ptt">{t}</div><div class="pst">{s}</div></section>')
def num(l, b, s, neg=False, unit=''): return f'<div class="num{" neg" if neg else ""}"><div class="nl">{l}</div><div class="nb">{b}<small>{unit}</small></div><div class="ns">{s}</div></div>'
def chips(ws, cls=''):
    o = '<div class="chips">'
    for w, p, y in ws:
        tag = '新词' if (y is None or (isinstance(y, float) and np.isnan(y))) else P(y)
        c = 'nw' if tag == '新词' else ('dn' if y < 0 else '')
        o += f'<span class="chip {c}">⌕ {esc(w)}<b>{tag}</b></span>'
    return o + '</div>'
def topw(g, n): g = g.sort_values('p', ascending=False).head(n); return list(zip(g.搜索词, g.p, g.py))

PARTS = [('01', '留学生，成了公共话题', '四成搜索来自围观，九成以上是今年才出现的新词'),
         ('02', '办事的词，在变冷', '回国、出发、在外办事，老词同比全部为负'),
         ('03', '过日子的词，在变热', '一天怎么过、饭怎么做、住哪里：新说法正在接班'),
         ('04', '把日子，讲给TA听', '六种搜索者与品牌内容、搜索承接打法')]

# ============ 1 cover
pages.append(f'''<section class="pg cover"><div class="glow"></div><div class="eyebrow">XIAOHONGSHU SEARCH INSIGHT · 2026</div>
<h1>2026年小红书<br>留学生需求洞察报告</h1>
<div class="subt">日子感<i>|</i>“留学生”正从一张办事清单，变成一种被看见的生活</div>
<div class="cv-kpi"><div><b>{len(E):,}</b><span>有效搜索词<br>（另有{len(N)}个历史梗等噪声词单列）</span></div>
<div><b>{ET/1e4:.1f}<small>万</small></b><span>搜索人数（按词相加）</span></div>
<div><b>{NEW_SH*100:.0f}<small>%</small></b><span>人数来自今年新出现的搜索词</span></div>
<div><b>{DOING_OY*100:.0f}<small>%</small></b><span>办事类老词人数同比<br>（回国、出发、在外实务）</span></div></div></section>''')

# ============ 2 dark
def row(nm, ds, y, up=None):
    up = (isinstance(y,str) or y >= 0) if up is None else up
    return f'<div class="row"><div><span class="nm">{nm}</span><span class="ds">{ds}</span></div><span class="chip2 {"up" if up else "down"}">{P(y) if not isinstance(y,str) else y}</span></div>'
dl = DIR
hosted = E[E.搜索词.str.contains('寄宿家庭')]
lifec = E[E.方向 == 'vlog/日常/真实现状']
dark = f'''<section class="pg dark"><div class="bc">给品牌的投放建议 / 小红书平台视角</div><div class="tag">{TAGT}</div>
<h2 class="t">留学生预算，从<span class="b">“办事”</span>挪向<span class="b">“过日子”</span></h2>
<div class="hsub">落户、免税车、考公这些“身份兑换”词整体降温；一天怎么过、饭怎么做、寄宿家庭怎么住，正以新说法大量出现。把预算从回国政策节点，挪到出发前和在外日常两个场景。</div>
<div class="hgrid"><div class="hc g"><div class="ht">加投人群</div>
{row('在外过日子的人', f'在外类新词 {W(LIFE_NEW)}，占该类 {ST["在外"]["nw"]*100:.0f}%', '新词')}
{row('出发前的家庭', f'寄宿家庭相关 {W(hosted.p.sum())}，几乎都是新词', '新词')}
{row('留港规划者', f'英澳留学生拿香港身份 {W(dl["香港身份"]["p"])}', dl['香港身份']['oy'])}
{row('公派申请者', f'公派/奖学金申请 {W(dl["公派/自费奖学金/申请"]["p"])}', dl['公派/自费奖学金/申请']['oy'])}</div>
<div class="hc g"><div class="ht">需求在增长</div>
{row('留学生的日常', f'一天/日常大赏/vlog {W(lifec.p.sum())}', dl['vlog/日常/真实现状']['oy'])}
{row('寄宿家庭与短租', f'租房/宿舍/寄宿 {W(dl["租房/宿舍/寄宿家庭"]["p"])}，新词 {dl["租房/宿舍/寄宿家庭"]["nw"]*100:.0f}%', dl['租房/宿舍/寄宿家庭']['oy'])}
{row('香港身份', '英国/澳洲留学生毕业拿HK身份', dl['香港身份']['oy'])}
{row('公派申请条件', '单词“公派留学生申请条件”4,396人', dl['公派/自费奖学金/申请']['oy'])}
{row('留学辅导', '单词“留学生辅导”3.4万人，需谨慎', E[E.搜索词=='留学生辅导'].py.iloc[0])}</div>
<div class="hc r"><div class="ht">需求在减少</div>
{row('免税车/购车', f'{W(dl["免税车/购车"]["p"])}', dl['免税车/购车']['oy'])}
{row('考公/国考/选调', f'{W(dl["考公/国考/选调"]["p"])}', dl['考公/国考/选调']['oy'])}
{row('落户', f'{W(dl["落户"]["p"])}，上海落户相关 -46%', dl['落户']['oy'])}
{row('档案/建档', f'{W(dl["档案/建档"]["p"])}', dl['档案/建档']['oy'])}
{row('打工兼职/赚钱', f'{W(dl["打工兼职/赚钱"]["p"])}', dl['打工兼职/赚钱']['oy'])}
</div>
<div class="hc o"><div class="ht">人群结构在变化</div>
{row('围观者成了最大人群', f'看留学生的搜索占有效人数 {ST["看"]["sh"]*100:.0f}%', f'{ST["看"]["nw"]*100:.0f}%新', True)}
{row('在外过日子的人', f'占 {ST["在外"]["sh"]*100:.0f}%，剔除两个暴涨单词后老词 {P(ST["在外"]["oyx"])}', f'{ST["在外"]["nw"]*100:.0f}%新', True)}
{row('回国办事的人在减少', f'占 {ST["回国"]["sh"]*100:.0f}%', ST['回国']['oy'])}
{row('来华留学生被看见', f'外国人在中国留学 {W(ST["来华"]["p"])}', f'{ST["来华"]["nw"]*100:.0f}%新', True)}</div></div>
<div class="kwbar"><div class="kb"><b>素材方向</b><span>留学生的一天/日常大赏</span><span>寄宿家庭真实体验</span><span>出国行李与零食清单</span><span>留学生简易家常菜</span><span>英澳毕业拿香港身份</span><span>公派申请全流程</span></div>
<div class="kb"><b>搜索词包</b><span class="k">沉浸式记录留学生的一天</span><span class="k">为什么留学生要去寄宿家庭</span><span class="k">留学生打包行李零食</span><span class="k">留学生简易家常菜食谱大赏</span><span class="k">英国留学生香港身份怎么拿</span><span class="k">公派留学生申请条件</span></div></div>
<div class="src">“+X%”为老词人数同比；“新词”为今年新出现、无同比的搜索词。</div></section>'''
pages.append(dark)

# ============ 3 toc
toc = '<section class="pg toc"><div class="eyebrow2">CONTENTS</div><div class="toclist">' + ''.join(f'<div class="ti"><span class="tn">{a}</span><div><div class="tt">{b}</div><div class="ts">{c}</div></div></div>' for a, b, c in PARTS) + '</div></section>'
pages.append(toc)

# ============ 4 theme
theme = f'''<div class="theme"><div><div class="th-q">搜“留学生”的人，<br><b>要的不是攻略，</b><br><b class="blue">是日子。</b></div>
<div class="th-p">一年前，“留学生”在搜索框里是一张办事清单：落户、免税车、考公、学历认证。今年，这些老词整体 <b class="red">{P(DOING_OY)}</b>；
新增的搜索几乎都换了说法——<b class="blue">“留学生的一天”“日常大赏”“为什么要去寄宿家庭”“简易家常菜”</b>。<br>
我们把这个新变量叫作<b class="blue">“日子感”</b>：人们想知道一个留学生具体怎么吃、怎么住、怎么熬过 due，而不是这个身份能兑换什么。</div></div>
<div class="th-r">{num('新词人数占比', f'{NEW_SH*100:.0f}', '今年新出现的说法撑起一半以上', unit='%')}
{num('老词人数同比', f'{OLD_X*100:.0f}', '剔除3个暴涨/暴跌单词后', True, '%')}
{num('围观占比', f'{ST["看"]["sh"]*100:.0f}', '事件、梗、名人与名场面', unit='%')}
{num('在外新词', f'{LIFE_NEW/1e4:.1f}', '日常、做饭、寄宿家庭等新说法', unit='万人')}</div></div>'''
page('主题 / 日子感', '从“身份能换什么”，到<span class="b">“日子怎么过”</span>', theme, ('核心判断', f'办事词降温 {P(DOING_OY)}，过日子的新说法补位：品牌要讲的是留学生的具体一天，而不是政策清单。'))

# ============ PART 1
divider(*PARTS[0])
lv = pd.cut(E.p, [0, 999, 9999, 99999, 1e9], labels=['1千以下', '1千-1万', '1万-10万', '10万+'])
lvs = E.groupby(lv, observed=False).p.agg(['count', 'sum'])
o = ''
lvs = lvs[lvs['count'] > 0]
for i, (k, r) in enumerate(lvs[::-1].iterrows()):
    y = 50 + i*100
    o += T(0, y+6, k, 18, INK, 'start', 600) + T(0, y+28, f'{int(r["count"]):,} 个词', 13, MUT)
    L = 380*r['sum']/lvs['sum'].max()
    o += f'<rect x="120" y="{y-8}" width="{L:.0f}" height="30" rx="4" fill="{B if i<1 else B2}"/>' + T(130+L, y+13, f'{W(r["sum"])} · {r["sum"]/ET*100:.0f}%', 15, INK, 'start', 600)
layer = svg(640, 330, o) + f'<div class="note">另有“瓦剌留学生”1个10万+大词（12.9万人）属明英宗历史梗，已作为噪声剔除。</div>'
order = ['看', '在外', '回国', '泛词', '出发', '来华']
seg = stacked([(DN[k], {'老词': E[(E.端 == k) & ~E.new].p.sum(), '新词': E[(E.端 == k) & E.new].p.sum()}) for k in order], ['老词', '新词'], {'老词': B2, '新词': B}, w=700, lw=120, rowh=60)
page('01 留学生，成了公共话题 / 总盘', f'{ET/1e4:.0f}万人次搜“留学生”，<span class="b">新词占{NEW_SH*100:.0f}%</span>',
     f'<div class="g2"><div>{panel("搜索量分层", "大词不多，1千以下的长尾词占一半以上词数", layer)}</div><div>{panel("6 种搜索动机的新老词构成", "搜索人数；深蓝为今年新出现的词", seg + f'<div class="note">老词同比：看留学生 {P(ST["看"]["oy"])} · 在外 {P(ST["在外"]["oy"])} · 回国 {P(ST["回国"]["oy"])} · 出发 {P(ST["出发"]["oy"])} · 来华 {P(ST["来华"]["oy"])}</div>')}</div></div>',
     ('总盘', f'老词同比 {P(OLD_ALL)}，增量几乎全部来自新词：看留学生 {ST["看"]["nw"]*100:.0f}% 是新词，在外过日子 {ST["在外"]["nw"]*100:.0f}% 是新词。'))

# top20
t20 = E.sort_values('p', ascending=False).head(20)
COLE = lambda it: ECOL[E.loc[E.搜索词 == it[0], '端'].iloc[0]]
t20a = hbars([(w, p, y) for w, p, y in zip(t20.搜索词[:10], t20.p[:10], t20.py[:10])], w=700, rowh=44, lw=210, color=COLE, maxv=t20.p.max())
t20b = hbars([(w, p, y) for w, p, y in zip(t20.搜索词[10:], t20.p[10:], t20.py[10:])], w=700, rowh=44, lw=210, color=COLE, maxv=t20.p.max())
leg = '<div class="lg">' + ''.join(f'<i class="sq" style="background:{ECOL[k]}"></i>{DN[k]}' for k in order) + '</div>'
nt20 = (t20.端 == '看').sum()
page('01 留学生，成了公共话题 / Top20', f'Top20 搜索词里，<span class="b">{t20.new.sum()} 个是今年新词</span>', f'<div class="g2"><div>{panel("Top 1-10", "搜索人数与同比", t20a)}</div><div>{panel("Top 11-20", "颜色为搜索动机", t20b+leg)}</div></div>',
     ('排行', f'Top20 中 {nt20} 个是围观类（事件、梗），其余是“日常大赏/一天/寄宿家庭”这类过日子的新说法；免税车是唯一上榜的办事词，且 {P(E[E.搜索词=="留学生免税车"].py.iloc[0])}。'),
     src='注：已剔除“瓦剌留学生”等明英宗历史梗（与留学生群体无关），其单词即达12.9万人。')

# watch what
L1 = E[E.端 == '看'].groupby('方向').p.sum().sort_values(ascending=False)
wl = hbars([(k, v, DIR[k]['oy'] if not np.isnan(DIR[k]['oy']) else None, i < 3) for i, (k, v) in enumerate(L1.items())], w=700, rowh=44, lw=200)
nnum = f'{num("看留学生的搜索", W(ST["看"]["p"]).replace("万",""), f"占有效人数 {ST["看"]["sh"]*100:.0f}%", unit="万人")}{num("其中新词", f"{ST["看"]["nw"]*100:.0f}", "多数是事件发酵后的追问", unit="%")}{num("人均搜索次数", f"{E[E.端=="看"].c.sum()/ST["看"]["p"]:.2f}", "低于办事类，看完就走", unit="次")}'
page('01 留学生，成了公共话题 / 看什么', f'四成搜索在<span class="b">“看留学生”</span>：事件、梗、名人、名场面', f'<div class="g2 w62"><div>{panel("看留学生的 9 个方向", "搜索人数与老词同比；事件类几乎全是新词", wl)}</div><div class="stack">{nnum}</div></div>',
     ('围观', f'在韩中国女留学生遇害案单一事件 {W(DIR["在韩中国女留学生遇害案"]["p"])}，旭日旗事件 {W(DIR["旭日旗/披日本国旗事件"]["p"])}：留学生的公共形象，今年主要由新闻塑造。'))

# two faces
neg = E[E.大类 == '社会事件']; posi = E[E.方向.isin(['才艺/锦旗/唱国歌等名场面'])]; meme = E[E.方向 == '留学生梗与精神状态']
na = hbars([(w, p, y) for w, p, y in topw(neg, 8)], w=700, rowh=44, lw=230, color=lambda it: '#e48c73')
pa_ = hbars([(w, p, y) for w, p, y in topw(pd.concat([posi, meme]), 8)], w=700, rowh=44, lw=230, color=lambda it: B)
page('01 留学生，成了公共话题 / 两张脸', '同一个身份，<span class="b">两张脸</span>：案件与名场面', f'<div class="g2"><div>{panel(f"案件与争议 · {W(neg.p.sum())}", "遇害案、旭日旗、学术不端、礼品卡被捕等", na)}</div><div>{panel(f"名场面与梗 · {W(posi.p.sum()+meme.p.sum())}", "送锦旗、伯克利戏腔、精神状态belike、奶嗝文学", pa_)}</div></div>',
     ('形象', f'负面事件 {W(neg.p.sum())} 是名场面与梗的 {neg.p.sum()/(posi.p.sum()+meme.p.sum()):.1f} 倍；但“送锦旗”“精神状态belike”这类自嘲与温情内容，是品牌能安全参与的那一面。'))

# country
cc = ['韩国', '俄罗斯', '英国', '德法意欧', '美国', '日本', '澳洲新西兰', '新马泰', '香港澳门', '加拿大']
SEGC = {'看留学生': B, '在外过日子': GOLD, '出发准备': '#5fa59b', '回国落地': '#d86a4f', '其他': '#c9cfe0'}
def cseg(c):
    g = E[E.国别 == c]
    return {'看留学生': g[g.端 == '看'].p.sum(), '在外过日子': g[g.端 == '在外'].p.sum(), '出发准备': g[g.端 == '出发'].p.sum(), '回国落地': g[g.端 == '回国'].p.sum(), '其他': g[g.端.isin(['泛词', '来华'])].p.sum()}
cs = stacked([(c, cseg(c)) for c in cc], list(SEGC), SEGC, w=920, rowh=48, lw=110)
nl = E[(E.国别 != '') & ~E.端.isin(['看', '泛词'])]
crow = [(c, nl[nl.国别 == c].p.sum(), oy(nl[nl.国别 == c])) for c in cc]
crow = sorted(crow, key=lambda z: -z[1])
cb = hbars([(c, p, y, y > 0) for c, p, y in crow], w=460, rowh=50, lw=100)
kr = cseg('韩国')
page('01 留学生，成了公共话题 / 国别', f'韩国相关 {W(sum(kr.values()))}，<span class="b">{kr["看留学生"]/sum(kr.values())*100:.0f}% 来自围观</span>', f'<div class="g2 w62"><div>{panel("按国别：搜索动机构成", "含国家/城市名的搜索词", cs)}</div><div>{panel("剔除围观后：过日子与办事", "出发、在外、回国、来华的人数与老词同比", cb)}</div></div>',
     ('国别', f'韩国、俄罗斯的热度主要来自案件与旭日旗事件；剔除围观后，韩国（{W(crow[0][1])}）与英国（{W(crow[1][1])}）是过日子与办事搜索最多的两国，只有{"、".join(c for c,p,y in crow if y>0)}老词同比为正。'))

# ============ PART 2
divider(*PARTS[1])
back = [k for k in DIR if DIR[k]['端'] == '回国']
back = sorted(back, key=lambda k: DIR[k]['oy'])
bd = divbars([(k, DIR[k]['oy'], DIR[k]['p']) for k in back], w=760, rowh=42, lw=160)
nb = f'{num("回国类老词同比", f"{ST["回国"]["oy"]*100:.0f}", f"剔除单词暴跌后仍为 {P(ST["回国"]["oyx"])}", True, "%")}{num("唯一逆势", P(DIR["香港身份"]["oy"]), f"英澳留学生拿香港身份 · {W(DIR["香港身份"]["p"])}")}{num("回国类新词占比", f"{ST["回国"]["nw"]*100:.0f}", "说法几乎没有更新", unit="%")}'
page('02 办事的词，在变冷 / 回国', f'回国办事的老词，<span class="b">一个方向都没涨</span>（香港身份除外）', f'<div class="g2 w62"><div>{panel("回国落地 11 个方向", "老词人数同比", bd)}</div><div class="stack">{nb}</div></div>',
     ('回国', f'免税车 {P(DIR["免税车/购车"]["oy"])}、考公 {P(DIR["考公/国考/选调"]["oy"])}、落户 {P(DIR["落户"]["oy"])}：“留学生身份能换什么”的搜索整体退潮；“回国适应”-72%主要由单词“当留学生瞒着家人偷偷回国”-99%拉低。'))

# city & shrink words
cities = ['上海', '北京', '深圳', '杭州', '厦门', '广州', '成都', '宁波']
crs = []
for c in cities:
    g = E[E.搜索词.str.contains(c) & (E.大类 == '落户与人才政策')]
    if g.p.sum() > 300: crs.append((c, g.p.sum(), oy(g), oy(g) > 0))
cb2 = hbars(crs, w=600, rowh=50, lw=70)
sh = E[~E.new & (E.prev >= 1500) & (E.py <= -0.3) & (E.端 == '回国')].sort_values('prev', ascending=False).head(10)
o = ''; mv = sh.prev.max()
for i, (w, p, pv, y) in enumerate(zip(sh.搜索词, sh.p, sh.prev, sh.py)):
    cy = 24 + i*36
    o += T(200, cy+5, w, 14, INK, 'end')
    o += f'<rect x="212" y="{cy-9}" width="{300*pv/mv:.0f}" height="8" rx="2" fill="#d9deee"/><rect x="212" y="{cy+1}" width="{300*p/mv:.0f}" height="8" rx="2" fill="#e48c73"/>'
    o += T(212+300*pv/mv+8, cy+5, f'{pv/1e4:.2f}万→{p/1e4:.2f}万', 12.5, MUT) + T(700, cy+5, P(y), 14, RED, 'end', 700)
shsvg = svg(700, 380, o)
page('02 办事的词，在变冷 / 落户与考公', '上海落户、免税车、考公：<span class="b">大词同步萎缩</span>', f'<div class="g2"><div>{panel("按城市：落户与人才补贴", "老词同比；只有厦门逆势", cb2)}</div><div>{panel("回国类萎缩最多的大词", "灰=去年 / 红=今年 搜索人数", shsvg)}</div></div>',
     ('城市', f'上海仍是落户第一城（{W(crs[0][1])}），但同比 {P(crs[0][2])}；“杭州留学生人才补贴”+77% 与“留学生补贴取消原因”新词并存，说明大家在追问补贴还在不在。'))

# depart & abroad practical
prac = [k for k in DIR if DIR[k]['端'] in ('出发',) or DIR[k]['大类'] in ('在外生活实务', '海外政策', '学业课堂', '穿搭好物', '社交情感')]
prac = [k for k in prac if DIR[k]['p'] > 5000 and DIR[k]['大类'] != '学业课堂']
prac = sorted(prac, key=lambda k: DIR[k]['oy'])
pd_ = divbars([(k, DIR[k]['oy'], DIR[k]['p']) for k in prac], w=820, rowh=44, lw=170, rng=1.0)
page('02 办事的词，在变冷 / 出发与在外实务', f'出发与在外的老词也在退：<span class="b">实务类 {P(oy(E[E.大类.isin(["在外生活实务","出发准备"])]))}</span>', f'<div class="g2 w62"><div>{panel("出发与在外各方向", "老词人数同比", pd_)}</div><div class="stack">{num("机票/留学生票", P(DIR["机票/留学生票"]["oy"]), "留学生票怎么买、要什么证明", True)}{num("打工兼职/赚钱", P(DIR["打工兼职/赚钱"]["oy"]), "日本打工-65%、澳洲兼职-44%", True)}{num("逆势：公派申请", P(DIR["公派/自费奖学金/申请"]["oy"]), "公派留学生申请条件 4,396人")}</div></div>',
     ('实务', '行李、签证、机票、银行卡、打工的老说法都在降；但这不等于需求消失——行李类新词占 37%，“打包行李零食”“收拾行李零食”以内容形式回来了。'))

# ============ PART 3
divider(*PARTS[2])
pts = [(k, v['oy'] if not np.isnan(v['oy']) else 1.2, v['nw'], v['p'], v['端']) for k, v in DIR.items() if v['p'] > 4000 and v['端'] in ('在外', '出发', '回国', '来华')]
qs = scatter(pts, w=1000, h=540)
lbl = ''
for lab, x, y, s, e in pts:
    pass
qleg = '<div class="qlg">' + ''.join(f'<div class="lgi"><i style="background:{ECOL[k]}"></i>{DN[k]}</div>' for k in ['在外', '出发', '回国', '来华']) + '<div style="margin-top:20px;color:#52678c;font-size:13px;line-height:1.7">气泡大小=搜索人数<br>只画4千人以上方向<br>（不含看留学生）</div></div>'
# label the bubbles in html overlay: add text in svg instead
def scatter_l(pts, w=1000, h=540):
    base = scatter(pts, w, h)
    l, r, t, b = 70, 30, 20, 50
    def X(v): return l + (min(max(v, -0.8), 1.2)+0.8)/2.0*(w-l-r)
    def Y(v): return t + (1-v)*(h-t-b)
    lab = ''
    used = []
    for k, x, y, s, e in sorted(pts, key=lambda z: -z[3]):
        rr = 5 + 26*math.sqrt(s/120000)
        tx, ty = X(x)+rr+4, Y(y)+5
        if any(abs(ty-uy) < 15 and abs(tx-ux) < 90 for ux, uy in used): continue
        used.append((tx, ty))
        name = k.split('/')[0]
        lab += T(tx, ty, name, 12.5, INK)
    return base.replace('</svg>', lab + '</svg>')
qs = scatter_l(pts)
page('03 过日子的词，在变热 / 需求地图', '新说法最多的，<span class="b">是过日子的那几件事</span>', f'<div class="quad">{qs}{qleg}</div>',
     ('地图', '右上（老说法在涨、新说法也多）只有日常vlog、租房寄宿和香港身份；做饭、行李、回国适应新词占比高但老词在退，是“换了说法”；左下挤满回国办事类：老需求在退，也没有新说法补位。'))

# daily life
lv_ = E[E.方向 == 'vlog/日常/真实现状']
dw = hbars([(w, p, y) for w, p, y in topw(lv_, 10)], w=700, rowh=44, lw=230, color=lambda it: GOLD)
kws = ['一天', '日常', '大赏', 'vlog', '真实', '现状']
kc = [(k, E[E.搜索词.str.contains(k, case=False) & (E.端 == '在外')].p.sum(), E[E.搜索词.str.contains(k, case=False) & (E.端 == '在外')]) for k in kws]
kb = hbars([(k, p, oy(g), True) for k, p, g in kc], w=500, rowh=44, lw=80)
page('03 过日子的词，在变热 / 一天怎么过', f'“留学生的一天”成了新搜索入口：<span class="b">{W(lv_.p.sum())}</span>', f'<div class="g2 w58"><div>{panel("日常内容 Top10", "前10里8个是今年新词", dw)}</div><div>{panel("在外类搜索里的内容词根", "人数与老词同比", kb+'<div class="note">“大赏”“沉浸式”“太真实了”这类内容平台的说法进入搜索，说明用户是在找“一个具体的人怎么过”。</div>')}</div></div>',
     ('日常', f'日常内容方向 {W(lv_.p.sum())}，新词占 {DIR["vlog/日常/真实现状"]["nw"]*100:.0f}%，老词同比 {P(DIR["vlog/日常/真实现状"]["oy"])}；“留学生日常”单词 +697%。'))

# eat & live
food = E[E.方向 == '做饭/食谱/吃什么']; live = E[E.方向 == '租房/宿舍/寄宿家庭']
fw = hbars([(w, p, y) for w, p, y in topw(food, 8)], w=700, rowh=44, lw=230, color=lambda it: GOLD)
lw_ = hbars([(w, p, y) for w, p, y in topw(live, 8)], w=700, rowh=44, lw=230, color=lambda it: GOLD)
page('03 过日子的词，在变热 / 吃和住', '吃什么、住哪里：<span class="b">“菜谱”退场，“大赏”和“寄宿家庭”进场</span>', f'<div class="g2"><div>{panel(f"做饭与吃 · {W(food.p.sum())}", "老词“留学生菜谱/做饭”约-48%，“家常菜食谱大赏”等新词补位", fw)}</div><div>{panel(f"住 · {W(live.p.sum())}", f"新词占 {DIR['租房/宿舍/寄宿家庭']['nw']*100:.0f}%：寄宿家庭成为新问题", lw_)}</div></div>',
     ('吃住', f'“为什么留学生要去寄宿家庭”1.2万人（新词）；“留学生做饭给外国人吃”+10275% 是单个视频带起的暴涨，做饭方向剔除它后老词 {P(oy(food[food.搜索词!="留学生做饭给外国人吃"]))}，需谨慎看待。'))

# study + exceptions
st_ = E[E.大类 == '学业课堂']
sw = hbars([(w, p, y) for w, p, y in topw(st_, 9)], w=700, rowh=44, lw=210)
hk = E[E.方向 == '香港身份']; gp = E[E.方向 == '公派/自费奖学金/申请']
ex = hbars([(w, p, y) for w, p, y in topw(pd.concat([hk, gp]), 8)], w=700, rowh=44, lw=230, color=lambda it: B)
page('03 过日子的词，在变热 / 学业与例外', '学业求助与两个<span class="b">“确定性”例外</span>', f'<div class="g2"><div>{panel(f"学业课堂 · {W(st_.p.sum())}", "“留学生辅导”单词 3.4万人 +1737%，赶due +878%", sw)}</div><div>{panel("逆势增长：香港身份与公派申请", f"香港身份 {P(DIR['香港身份']['oy'])}，公派/奖学金 {P(DIR['公派/自费奖学金/申请']['oy'])}", ex)}</div></div>',
     ('例外', f'学业方向老词 {P(DIR["留学辅导/作业/论文"]["oy"])} 几乎全靠“留学生辅导”一个词，剔除后为 {P(DIR["留学辅导/作业/论文"]["oyx"])}，需谨慎；真正的趋势性增长在“毕业拿香港身份”和“公派申请条件”。'))

# intent
IN = ['围观内容', '办事问法', '比选清单']
ic = {'围观内容': GOLD, '办事问法': '#d86a4f', '比选清单': '#5fa59b'}
rows_ = []
for k in ['看', '在外', '回国', '出发', '来华']:
    g = E[E.端 == k]
    rows_.append((DN[k], {i: g[g.问法 == i].p.sum() for i in IN}))
isv = stacked(rows_, IN, ic, w=640, rowh=64, lw=110)
ir = [(i, E[E.问法 == i].p.sum(), oy(E[E.问法 == i]), i == '围观内容') for i in IN]
ib = hbars(ir, w=560, rowh=70, lw=90)
page('03 过日子的词，在变热 / 搜索意图', '“怎么办”的问法在降，<span class="b">“看看别人怎么过”在涨</span>', f'<div class="g2 w55"><div>{panel("各动机的问法构成", "仅含带意图词的搜索（其余为对象词）", isv)}</div><div>{panel("三种问法的体量与老词同比", "围观内容=日常/一天/大赏/vlog/现状；办事问法=怎么/流程/条件/政策；比选=推荐/清单/测评", ib)}</div></div>',
     ('意图', f'“围观内容”问法老词 {P(oy(E[E.问法=="围观内容"]))}、新词占 {nw(E[E.问法=="围观内容"])*100:.0f}%；“办事问法”老词 {P(oy(E[E.问法=="办事问法"]))}：用户更愿意通过别人的生活来获取信息。'))

# growth/shrink
old = E[~E.new]
gr = old[(old.p >= 800) & (old.端 != '看')].sort_values('py', ascending=False).head(10)
srk = old[(old.prev >= 1500) & (old.端 != '看')].sort_values('py').head(10)
gsv = hbars([(w, p, y, True) for w, p, y in zip(gr.搜索词, gr.p, gr.py)], w=700, rowh=44, lw=230)
ssv = hbars([(w, p, y) for w, p, y in zip(srk.搜索词, srk.p, srk.py)], w=700, rowh=44, lw=230, color=lambda it: '#e48c73')
page('03 过日子的词，在变热 / 涨跌榜', '涨得最多的是内容，<span class="b">跌得最多的是“回国”和“落户”</span>', f'<div class="g2"><div>{panel("增长 Top10（今年≥800人的老词，不含围观类）", "单个词暴涨需谨慎：多为单条内容或事件带动", gsv)}</div><div>{panel("萎缩 Top10（去年≥1500人的老词，不含围观类）", "≤-75% 视为接近消失", ssv)}</div></div>',
     ('涨跌', '增长榜里“做饭给外国人吃”“留学生辅导”“悉尼留学生群”是单词暴涨，不代表方向整体；萎缩榜里上海落户、免税车、国考连续出现，是方向性的退潮。'))

# 来华
lh = E[E.端 == '来华']
lhw = hbars([(w, p, y) for w, p, y in topw(lh, 10)], w=760, rowh=44, lw=230, color=lambda it: '#8a6fc9')
page('03 过日子的词，在变热 / 来华留学生', f'另一种留学生：<span class="b">外国人在中国的日子</span> {W(lh.p.sum())}', f'<div class="g2 w62"><div>{panel("来华留学生 Top10", "外国留学生在中国的生活、食堂与院校", lhw)}</div><div class="stack">{num("来华留学生", W(lh.p.sum()).replace("万",""), f"新词占 {nw(lh)*100:.0f}%", unit="万人")}{num("老词同比", P(oy(lh)), "国别泛称在降，生活内容在涨", True)}{num("外国留学生vlog", "+151%", "吃剩菜盲盒、食堂、在中国的韩国留学生")}</div></div>',
     ('来华', '来华留学生的搜索同样从“某国留学生”转向“他们在中国怎么吃、怎么过”，“外国留学生吃剩菜盲盒”“外国留学生vlog”是新的入口。'))

# ============ PART 4
divider(*PARTS[3])
P6 = [('围观者', '看留学生', ST['看'], '事件追问、梗、名人、名场面', ['韩国失联女留学生', '留学生精神状态belike', '中国留学生毕业典礼送导师锦旗']),
      ('在外过日子的人', '在外过日子', ST['在外'], '一天怎么过、吃什么、住哪里、学业', ['沉浸式记录留学生的一天', '留学生简易家常菜食谱大赏', '留学生赶due']),
      ('出发前的家庭', '出发准备', ST['出发'], '行李零食、寄宿、签证、公派申请', ['留学生打包行李零食', '公派留学生申请条件', '入台证韩国留学生']),
      ('回国落地的人', '回国落地', ST['回国'], '落户、考公、求职、免税车、认证', ['上海留学生落户', '留学生考公', '英国留学生香港身份怎么拿']),
      ('来华留学生', '来华留学生', ST['来华'], '外国人在中国的生活与院校', ['外国留学生vlog', '在中国的韩国留学生', '哈工大留学生']),
      ('泛搜索者', '国别/院校泛称', ST['泛词'], '只搜“X国留学生”的模糊入口', ['留学生', '韩国留学生', '俄罗斯留学生'])]
cards = ''
for nm, sub, s, ds, kw in P6:
    cards += f'<div class="play big"><div class="pa">{nm}</div><div class="pb">{W(s["p"])} · 占 {s["sh"]*100:.0f}% · 新词 {s["nw"]*100:.0f}%</div><div class="pc">老词同比 <b class="{"blue" if s["oy"]>=0 else "red"}">{P(s["oy"])}</b> · {ds}</div><div class="pk">代表搜索词</div>' + ''.join(f'<span class="chip kw">⌕ {k}</span> ' for k in kw) + '</div>'
page('04 把日子，讲给TA听 / 人群', '没有年龄字段，就按<span class="b">“为什么搜”</span>分出六种人', f'<div class="plays" style="grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;height:100%">{cards}</div>',
     ('人群', '围观者体量最大但最难转化；在外过日子与出发前的家庭是最值得投入的两类：新说法多、意图具体、能接住品牌内容。'))

PL = [('01', '把清单拍成日子', '出发准备', ['Before：留学生行李必带清单', 'After：打包行李零食vlog / 开箱', '行李类新词占37%'], ['留学生打包行李零食', '留学生收拾行李零食']),
      ('02', '用“一天”承接产品', '在外日常', ['Before：产品功能图文', 'After：“留学生的一天”里自然出现', '日常方向新词占72%'], ['沉浸式记录留学生的一天', '多国留学生活日常大赏']),
      ('03', '回答寄宿与短租', '住', ['寄宿家庭新词1.7万人', '首尔/伦敦短租、公寓上涨', '真实体验+比选'], ['为什么留学生要去寄宿家庭', '首尔留学生短租']),
      ('04', '回国只讲确定的事', '回国', ['落户/考公/免税车整体退潮', '香港身份、公派申请逆势涨', '给流程、给条件、给时间线'], ['英国留学生香港身份怎么拿', '公派留学生申请条件'])]
pl = ''
for a, b, c, ul, kw in PL:
    pl += f'<div class="play"><div class="pa">{a}</div><div class="pb">{b}</div><div class="pc">{c}</div><ul>' + ''.join(f'<li>{x}</li>' for x in ul) + '</ul><div class="pk">搜索承接</div>' + ''.join(f'<span class="chip kw">⌕ {k}</span> ' for k in kw) + '</div>'
pl = f'<div class="plays big">{pl}</div><div class="avoid"><b>避开</b><span>借案件与旭日旗事件做营销</span><span>只讲政策红利的硬广</span><span>“瓦剌留学生”等历史梗流量</span></div>'
page('04 把日子，讲给TA听 / 打法', '四个打法：<span class="b">把品牌放进留学生的一天</span>', pl, ('打法', '用“日子”的说法接住新需求，用“确定性”接住回国需求；围观流量只做观察，不做借势。'))

PV = [('01', '决策场', f'{ST["在外"]["nw"]*100:.0f}%', '在外类新词占比：留学生的生活决策正在从攻略站转移到小红书的日常内容里。'),
      ('02', '人群重定义', f'{ST["看"]["sh"]*100:.0f}%', '“留学生”搜索者里四成是围观者，按动机而非身份划分人群，投放更准。'),
      ('03', '招商方向', W(LIFE_NEW+E[(E.端=="出发")&E.new].p.sum()), '出发与在外的新词人数：行李、食品、家居、通讯、教育辅导可共同招商。'),
      ('04', '调预算', P(DOING_OY), '办事类老词同比：帮客户把回国政策节点的预算挪向出发季与开学季。'),
      ('05', '反哺搜索', f'{E.new.sum():,}', '今年新出现的搜索词：用于更新联想词与内容标签，识别“大赏/一天/belike”类新意图。')]
pv = '<div class="pv">' + ''.join(f'<div class="pvc"><div class="pvn">{a}</div><div class="pvt">{b}</div><div class="pvb">{c}</div><div class="pvd">{dd}</div></div>' for a, b, c, dd in PV) + '</div>'
page('04 把日子，讲给TA听 / 平台价值', '对小红书平台的价值：<span class="b">日子感是一种新的流量语言</span>', pv, ('平台', '留学生搜索的增量在内容里，而不在政策里：这正是小红书相对攻略网站的优势场景。'))

pages.append(f'''<section class="pg closing"><div class="glow"></div><div class="cl">
<p>留学生的身份，<br>正在变得不那么好“兑换”。</p>
<p>但留学生的日子，<br>正在被越来越多人看见。</p>
<p class="b">讲清楚一天怎么过，<br>就能接住这一届留学生。</p></div>
<div class="src">数据：小红书站内含“留学生”的搜索词 {len(d):,} 个（有效 {len(E):,} 个，噪声 {len(N)} 个单列）。人数按词相加，同一人搜索多个词会重复计入。</div></section>''')

css = open(ASSETS+'/base.css').read()
css += '.plays.big{height:calc(100% - 60px)}.big .pa{font-size:44px}.big .pb{font-size:22px;margin-top:12px}.big .pc{font-size:16px;margin:8px 0 12px}.big ul{font-size:18px!important;line-height:2!important}.big .pk{font-size:14px;margin-top:16px}.big .chip.kw{font-size:15px!important}.play.big .pa{font-size:34px}.play.big .pb{font-size:18px}.play.big .pc{font-size:15px}.dark .hc{height:466px}.dark .kwbar{top:698px}.chips .chip{max-width:100%}.play .chip.kw{display:inline-flex;margin:3px 0}.quad svg{height:100%;width:auto;max-width:82%}'
js = open(ASSETS+'/base.js').read()
htm = f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>2026年小红书留学生需求洞察报告</title><style>{css}</style></head><body><div id="deck">' + ''.join(f'<div class="sc">{p}</div>' for p in pages) + f'</div><script>{js}</script></body></html>'
open(OUT, 'w').write(htm)
print('pages', len(pages), len(htm))
