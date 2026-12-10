import re
def split_top(css):
    """yield (prelude, body) for top-level blocks"""
    i=0;n=len(css);out=[]
    while i<n:
        j=css.find('{',i)
        if j<0: break
        pre=css[i:j].strip()
        depth=1;k=j+1
        while k<n and depth:
            if css[k]=='{':depth+=1
            elif css[k]=='}':depth-=1
            k+=1
        out.append((pre,css[j+1:k-1]))
        i=k
    return out
def split_sel(s):
    parts=[];d=0;cur=''
    for ch in s:
        if ch in '([':d+=1
        if ch in ')]':d-=1
        if ch==',' and d==0: parts.append(cur);cur=''
        else: cur+=ch
    parts.append(cur);return [p.strip() for p in parts if p.strip()]
def scope_sel(sel,S):
    if sel in ('html','body',':root','html body'): return S
    m=re.match(r'^(html|body|:root)\b\s*(.*)$',sel)
    if m:
        rest=m.group(2)
        if not rest: return S
        if rest[0] in '.#:[': return S+rest   # body.x
        return S+' '+rest
    return S+' '+sel
def scope_css(css,S,drop_media=True):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    res=[]
    for pre,body in split_top(css):
        if pre.startswith('@media'):
            if drop_media: continue
            res.append(pre+'{'+scope_css(body,S)+'}')
        elif pre.startswith('@'):
            res.append(pre+'{'+body+'}')
        else:
            res.append(','.join(scope_sel(s,S) for s in split_sel(pre))+'{'+body+'}')
    return '\n'.join(res)
