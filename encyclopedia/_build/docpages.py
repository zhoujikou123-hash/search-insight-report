import os as _os
WK=_os.path.abspath(_os.environ.get('BUILD_WORK','work'));_os.makedirs(WK,exist_ok=True)
HERE=_os.path.dirname(_os.path.abspath(__file__))
REPORTS=_os.environ.get('REPORTS','/mnt/project-files/').rstrip('/')+'/'
import sys,json,re
sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__)))
from common import *
key,path,cat=sys.argv[1],sys.argv[2],sys.argv[3]
s=open(path).read()
if key=='kz': s=kzmap(s)
css=scope_css(get_css(s),'.r-'+key)
soup=BeautifulSoup(s,'html.parser')
main=soup.find('main')
items=[]
for el in main.find_all(recursive=False):
    cls=el.get('class') or []
    if 'toc' in cls: continue
    if 'part' in cls:
        items.append({'t':'part','pn':el.find(class_='pn').get_text(strip=True),'h':el.find('h2').get_text(strip=True),
          'ps':(el.find(class_='ps').get_text(strip=True) if el.find(class_='ps') else ''),'ps2':(el.find(class_='ps2').get_text(strip=True) if el.find(class_='ps2') else '')});continue
    if 'prol' in cls or 'hl' in cls:
        items.append({'t':'fit','html':str(el),'crumb':el.find(class_='sec-no').find(string=True).strip(),'title':el.find('h2').get_text(strip=True)});continue
    if el.name=='section':
        sn=el.find(class_='sec-no',recursive=False); h2=el.find('h2',recursive=False)
        crumb=sn.find(string=True).strip() if sn else ''
        title=h2.get_text(strip=True) if h2 else ''
        kids=[k for k in el.find_all(recursive=False) if k not in (sn,h2)]
        concl=None
        if kids and 'concl' in (kids[0].get('class') or []): concl=str(kids.pop(0))
        elif len(kids)>1 and 'guide' in (kids[0].get('class') or []) and 'concl' in (kids[1].get('class') or []):
            concl=str(kids.pop(1))
        units=[];pend=''
        for k in kids:
            c=k.get('class') or []
            h=str(k)
            if k.name=='h3' or 'guide' in c or 'lane' in c: pend+=h;continue
            if ('source' in c) and units: units[-1]+=h;continue
            units.append(pend+h);pend=''
        if pend: units.append(pend)
        items.append({'t':'sec','crumb':crumb,'title':title,'concl':concl,'units':units})
json.dump({'key':key,'cat':cat,'css':css,'items':items},open(f'{WK}/doc_{key}.json','w'),ensure_ascii=False)
print(key,len(items),[ (i['t'],len(i.get('units',[]))) for i in items])
