import os as _os
WK=_os.path.abspath(_os.environ.get('BUILD_WORK','work'));_os.makedirs(WK,exist_ok=True)
HERE=_os.path.dirname(_os.path.abspath(__file__))
REPORTS=_os.environ.get('REPORTS','/mnt/project-files/').rstrip('/')+'/'
import sys,re,json,html as H
sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__)))
from common import *
from data import VOLS,CATS
from bs4 import BeautifulSoup
P=REPORTS
e=H.escape
VOLC={v['id']:v['color'] for v in VOLS}
VOLN={v['id']:v for v in VOLS}
CSS=[open(HERE+'/shell.css').read()]
pages=[]   # dicts: html, title, ch (chapter key), id
def add(html,title,ch,pid=None): pages.append(dict(html=html,title=title,ch=ch,id=pid))
def sc(inner,cls=''): return f'<div class="bk-pg {cls}">{inner}</div>'
def head(crumb,title,tag='小红书成人职业兴趣百科全书 · 2026'):
    a,b=split_title(title)
    return f'<div class="bk-bc">{e(crumb)}</div><div class="bk-tag">{e(tag)}</div><h2 class="bk-t">{e(a)}<span class="b">{e(b)}</span></h2><div class="bk-rule"></div>'
def concl(lead,text): return f'<div class="bk-concl"><b>{e(lead)}</b><span>{text}</span></div>'
def src(t): return f'<div class="bk-src"><span>{t}</span><span>小红书成人职业兴趣百科全书 · 2026</span></div>'
def pct(v): return ('+' if v>0 else '')+(f'{v:g}')+'%'

# ---------- embedded reports ----------
def embed(c):
    s=open(P+c['src']).read();k=c['key']
    css=scope_css(get_css(s),'.r-'+k)
    soup=BeautifulSoup(s,'html.parser')
    out=[]
    if c['type'] in('A','B'):
        secs=soup.select('section.pg')
        W,Hh,z=(1600,900,1) if c['type']=='A' else (1280,720,1.25)
        for x in secs:
            t=x.select_one('.t,.pt,h1')
            title=re.sub(r'\s+','',t.get_text()) if t else ''
            if 'cover' in (x.get('class') or []): title='封面'
            pos='position:relative;' if c['type']=='A' else ''
            out.append((f'<div class="bk-pg"><div class="bk-emb r-{k}" style="width:{W}px;height:{Hh}px;transform:scale({z})">{x}</div></div>',title[:28]))
    else:
        for x in soup.select('section.slide'):
            x['class']=x.get('class',[])+['on']
            t=x.select_one('h2,h1'); title=re.sub(r'\s+','',t.get_text()) if t else ''
            if 'cover' in x['class']: title='封面'
            out.append((f'<div class="bk-pg"><div class="bk-emb r-{k}" style="width:1920px;height:1080px;transform:scale({1600/1920:.6f})">{x}</div></div>',title[:28]))
    CSS.append(css)
    if c['type']=='A': CSS.append(f'.r-{k}{{position:absolute}}')
    return out
def docfrag(c):
    k=c['key'];CSS.append(open(f'{WK}/css_{k}.css').read())
    soup=BeautifulSoup(open(f'{WK}/frag_{k}.html').read(),'html.parser')
    return [(''.join(str(ch) for ch in d.contents),d.get('data-title','')) for d in soup.find_all('div',class_='bk-sc',recursive=False)]
REPORT={c['key']:(docfrag(c) if c['type']=='doc' else embed(c)) for c in CATS}
exec(open(HERE+'/overview.py').read())
# ---------- assemble ----------
# assign numbers
for i,p in enumerate(pages): p['n']=i+1; p['id']=p['id'] or f'p{i+1}'
idx={p['id']:p['n'] for p in pages}
body=[]
for p in pages:
    h=p['html']
    h=re.sub(r'\{\{PG:([\w-]+)\}\}',lambda m:str(idx.get(m.group(1),'')),h)
    body.append(f'<div class="bk-sc" id="{p["id"]}" data-ch="{p["ch"]}" data-title="{e(p["title"])}">{h}</div>')
navbtn=''.join(f'<button data-go="{a}">{e(b)}</button>' for a,b in [('cover','总览')]+[('c-'+c['key'],c['name']) for c in CATS])
opts=''.join(f'<option value="{p["id"]}">{p["n"]} · {e(p["title"][:26])}</option>' for p in pages)
js=open(HERE+'/nav.js').read()
doc=f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>2026小红书成人职业兴趣百科全书</title><style>{chr(10).join(CSS)}</style></head><body>
<div class="bk-nav"><strong>2026 小红书<em>成人职业兴趣百科全书</em></strong><nav>{navbtn}</nav><select id="bk-jump">{opts}</select><button id="bk-prev">←</button><span id="bk-cnt"></span><button id="bk-next">→</button></div>
<div id="bk-deck">{''.join(body)}</div><script>{js}</script></body></html>'''
import os
OUT=_os.environ.get('OUTDIR',WK);os.makedirs(OUT,exist_ok=True)
out=OUT+'/2026小红书成人职业兴趣百科全书.html'
open(out,'w').write(doc)
open(f'{WK}/book.html','w').write(doc)
print('pages',len(pages),'bytes',len(doc))
