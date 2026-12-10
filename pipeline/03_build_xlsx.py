from config import WORK, OUTDIR, ASSETS
import pandas as pd, numpy as np, json, re
d=pd.read_pickle(WORK+'/dm.pkl')
D={'看':'围观吃瓜（看留学生）','在外':'在外过日子','出发':'出发准备','回国':'回国落地','来华':'来华留学生','泛词':'国别/院校泛称','噪声':'噪声（非留学生本义）'}
d['动机']=d.端.map(D)
def agg(g):
    old=g[~g.new]; ps=old.prev.sum()
    return pd.Series({'词数':len(g),'搜索人数':g.p.sum(),'搜索次数':g.c.sum(),'老词人数同比':(old.p.sum()/ps-1) if ps>0 else np.nan,'新词人数':g[g.new].p.sum(),'新词占比':g[g.new].p.sum()/g.p.sum()})
T=d.p.sum(); E=d[d.端!='噪声']
def mainc(g):
    s=g[g.国别!=''].groupby('国别').p.sum()
    return s.idxmax() if len(s) else '—'
def rep(g): return '、'.join(g.sort_values('p',ascending=False).搜索词.head(5))
lvl=pd.cut(d.p,[0,999,9999,99999,1e9],labels=['<1千','1千-1万','1万-10万','10万+'])
# sheets
summ=[['数据','小红书含“留学生”的搜索词 %d 个，搜索人数合计 %.1f 万（按词相加，同一人搜多个词会重复计入）'%(len(d),T/1e4)],
['字段','无年龄段字段；用动机（看/出发/在外/回国/来华）与国别替代年龄维度'],
['噪声','“瓦剌留学生”等明英宗历史梗与店铺名 %d 个词，%.1f 万人（%.1f%%），单列不计入分析'%((d.端=='噪声').sum(),d[d.端=='噪声'].p.sum()/1e4,d[d.端=='噪声'].p.sum()/T*100)],
['有效','有效词 %d 个、%.1f 万人；新词（无同比）占人数 %.0f%%；老词人数同比 %+.0f%%'%(len(E),E.p.sum()/1e4,E[E.new].p.sum()/E.p.sum()*100,(E[~E.new].p.sum()/E[~E.new].prev.sum()-1)*100)],
['口径','同比按反推去年人数加权（去年=今年/(1+同比)），只在老词上计算；新词单独看占比']]
for k,g in E.groupby('端'):
    a=agg(g); summ.append(['动机：'+D[k],'%.1f 万人（占有效 %.0f%%），老词同比 %+.0f%%，新词占 %.0f%%'%(a.搜索人数/1e4,a.搜索人数/E.p.sum()*100,a.老词人数同比*100,a.新词占比*100)])
S1=pd.DataFrame(summ,columns=['项目','结论'])
S2=d.groupby('动机').apply(agg).reset_index(); S2['占比']=S2.搜索人数/T
S3=d.groupby(['动机','大类','方向']).apply(lambda g: pd.concat([agg(g),pd.Series({'主力国别':mainc(g),'代表词':rep(g)})])).reset_index().sort_values('搜索人数',ascending=False)
cc=['韩国','英国','美国','俄罗斯','日本','澳洲新西兰','德法意欧','新马泰','香港澳门','加拿大']
rows=[]
for (k,dd),g in E.groupby(['动机','方向']):
    r={'动机':k,'方向':dd,'搜索人数':g.p.sum()}
    for c in cc:
        x=g[(g.国别==c)&~g.new]; r[c]=(x.p.sum()/x.prev.sum()-1) if x.prev.sum()>300 else np.nan
    rows.append(r)
S4=pd.DataFrame(rows).sort_values('搜索人数',ascending=False)
old=E[~E.new]
g1=old[old.p>=500].sort_values('py',ascending=False).head(60)
g2=E[E.new].sort_values('p',ascending=False).head(60)
g3=old[(old.py<=-0.4)&(old.prev>=1000)].sort_values('prev',ascending=False).head(80)
def L(x,t): x=x[['搜索词','p','py','动机','方向']].copy(); x.columns=['搜索词','搜索人数','人数同比','动机','方向']; x.insert(0,'类型',t); return x
g3=g3.assign(t=np.where(g3.py<=-0.75,'接近消失(≤-75%)','萎缩(≤-40%)'))
S5=pd.concat([L(g1,'增长Top'),L(g2,'新兴Top'),pd.concat([L(g3[g3.t==t],t) for t in g3.t.unique()])])
S6=d[['搜索词','p','py','c','cy','动机','大类','方向','国别','问法']].copy(); S6.columns=['搜索词','搜索人数','人数同比','搜索次数','次数同比','动机','大类','方向','国别','问法']
S6['是否新词']=d.new.map({True:'新词',False:''})
S7=d.groupby(lvl,observed=False).p.agg(['count','sum']).reset_index(); S7.columns=['分层','词数','搜索人数']
out=OUTDIR+'/留学生搜索词_需求分析.xlsx'
import os; os.makedirs(os.path.dirname(out),exist_ok=True)
with pd.ExcelWriter(out,engine='openpyxl') as w:
    S1.to_excel(w,sheet_name='结论摘要',index=False); S2.to_excel(w,sheet_name='动机类型汇总',index=False); S3.to_excel(w,sheet_name='方向清单',index=False)
    S4.to_excel(w,sheet_name='方向×国别同比',index=False); S5.to_excel(w,sheet_name='增长_新兴_萎缩',index=False); S7.to_excel(w,sheet_name='长尾分层',index=False); S6.to_excel(w,sheet_name='全量词映射',index=False)
from openpyxl import load_workbook
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Font, PatternFill, Alignment
wb=load_workbook(out)
for ws in wb:
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='304CE5')
    ws.freeze_panes='A2'
    for col in ws.columns:
        h=str(col[0].value); ws.column_dimensions[col[0].column_letter].width=60 if h in('结论','代表词') else (22 if h in('搜索词','方向','动机') else 13)
        if any(k in h for k in ['同比','占比']) or h in cc:
            for c in col[1:]: c.number_format='0%'
ws=wb['结论摘要']
for r in ws.iter_rows(min_row=2):
    r[1].alignment=Alignment(wrap_text=True)
ws=wb['方向×国别同比']
ws.conditional_formatting.add('D2:M%d'%(ws.max_row),ColorScaleRule(start_type='num',start_value=-0.8,start_color='F8696B',mid_type='num',mid_value=0,mid_color='FFFFFF',end_type='num',end_value=0.8,end_color='63BE7B'))
wb.save(out); print('ok',out)
