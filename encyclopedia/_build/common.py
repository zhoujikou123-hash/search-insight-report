import re,json
from bs4 import BeautifulSoup
from scope import split_top,split_sel,scope_sel
KEEP=re.compile(r'^\s*(--[\w-]+|font[\w-]*|color|line-height|letter-spacing|-webkit-font-smoothing)\s*:')
def scope_css(css,S):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    res=[]
    for pre,body in split_top(css):
        if pre.startswith('@media') : continue
        if pre.startswith('@'): res.append(pre+'{'+body+'}');continue
        sels=[scope_sel(s,S) for s in split_sel(pre)]
        root=[s for s in sels if s==S]; other=[s for s in sels if s!=S]
        if other: res.append(','.join(other)+'{'+body+'}')
        if root:
            decl=';'.join(d for d in body.split(';') if KEEP.match(d))
            if decl: res.append(S+'{'+decl+'}')
    return '\n'.join(res)
def get_css(s): return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
KZMAP={'#0B2545':'#26345B','#1F6FB2':'#304CE5','#1C2833':'#26345B','#5D6D7E':'#52678C','#C0504D':'#D4574E','#3A8E5C':'#304CE5',
 '#E2F0E7':'#E6EBFD','#F6E1E0':'#FBE7E1','#F4F6F8':'#F3F5FE','#D5DBE1':'#D0D9E9','#9FB3CF':'#AAB6E8','#7F93AD':'#8397BE','#B8BEC6':'#C8D6ED','#C9D3DF':'#D0D9E9','#EEF3F9':'#EEF1FD','#D9E2EC':'#DCE2FB','#E9ECEF':'#E9EDF2'}
def kzmap(s):
    for a,b in KZMAP.items(): s=re.sub(re.escape(a),b,s,flags=re.I)
    return s
def split_title(t):
    t=t.strip()
    for sep in ['，','：',',']:
        i=t.find(sep)
        if 0<i<len(t)-1: return t[:i+1],t[i+1:]
    return t,''
