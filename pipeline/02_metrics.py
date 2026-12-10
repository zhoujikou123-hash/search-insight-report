from config import WORK, OUTDIR, ASSETS
import pandas as pd, numpy as np, re
d=pd.read_pickle(WORK+'/dc.pkl')
d['new']=d.py.isna()
d['prev']=np.where(d.new,0,d.p/(1+d.py.fillna(0)))
def agg(g):
    old=g[~g.new]
    return pd.Series({'词数':len(g),'人数':g.p.sum(),'老词yoy':old.p.sum()/old.prev.sum()-1 if len(old) else np.nan,'整体yoy':g.p.sum()/g.prev.sum()-1 if g.prev.sum()>0 else np.nan,'新词占比':g[g.new].p.sum()/g.p.sum()})
T=d.p.sum()
print('total',len(d),T, agg(d).to_dict())
pd.set_option('display.width',250)
for k in [['端'],['端','大类'],['端','大类','方向']]:
    r=d.groupby(k).apply(agg); r['占比']=r.人数/T; print(r.sort_values('人数',ascending=False).round(3).to_string())
dn=d[d.端!='噪声']; print('non-noise',agg(dn).to_dict(), dn.p.sum())
C={'韩国':'韩国|在韩|韩留|首尔|釜山|大邱|济州','英国':'英国|伦敦|英区|ucl|UCL|英格兰|伯明翰|英高|kingston','美国':'美国|北美|纽约|伯克利|加州|洛杉矶|波士顿|康奈尔|opt|OPT|美签','俄罗斯':'俄罗斯|莫斯科|莫大|俄国|圣彼得堡|海参崴','日本':'日本|东京|大阪|京都|在日|日签','澳洲新西兰':'澳洲|澳大利亚|悉尼|墨尔本|堪培拉|新州|新西兰|奥克兰','德法意欧':'德国|法国|意大利|巴黎|米兰|罗马|西班牙|巴塞|马德里|荷兰|瑞士|奥地利|欧洲|申根|不莱梅|爱尔兰|波兰|匈牙利|芬兰|冰岛','新马泰':'新加坡|马来西亚|大马|吉隆坡|泰国|曼谷','加拿大':'加拿大|多伦多|jnd','香港澳门':'香港|澳门|港硕'}
def ctry(w):
    for k,v in C.items():
        if re.search(v,w,flags=re.I): return k
    return ''
d['国别']=d.搜索词.apply(ctry)
dn=d[d.端!='噪声']
r=dn[dn.国别!=''].groupby(['国别','端']).p.sum().unstack(fill_value=0); r['合计']=r.sum(1); print(r.sort_values('合计',ascending=False).to_string())
r2=dn[dn.国别!=''].groupby('国别').apply(agg); print(r2.sort_values('人数',ascending=False).round(3).to_string())
r3=dn[(dn.国别!='')&(dn.端!='看')].groupby('国别').apply(agg); print('非围观',r3.sort_values('人数',ascending=False).round(3).to_string())
# intent
def intent(w):
    if re.search('怎么|如何|流程|条件|材料|攻略|申请|政策|需要什么|要求|教程|指南|能.*吗|可以.*吗|吗$|时间线|步骤',w): return '办事问法'
    if re.search('推荐|清单|测评|排行|红榜|哪个|哪家|对比|必带|必备',w): return '比选清单'
    if re.search('vlog|日常|一天|大赏|现状|真实|分享|belike|梗',w,flags=re.I): return '围观内容'
    return '其他'
d['问法']=d.搜索词.apply(intent)
print(d[d.端!='噪声'].groupby(['端','问法']).apply(agg).round(3).to_string())
d.to_pickle(WORK+'/dm.pkl')
old=d[~d.new&(d.端!='噪声')]
print('TOP GROW');print(old[old.p>800].assign(y=old.py).sort_values('y',ascending=False).head(25)[['搜索词','p','py','端','方向']].to_string())
print('TOP SHRINK');print(old[old.prev>1500].sort_values('py').head(30)[['搜索词','p','py','prev','端','方向']].round(2).to_string())
print('TOP NEW');print(d[d.new&(d.端!='噪声')].head(25)[['搜索词','p','端','方向']].to_string())
