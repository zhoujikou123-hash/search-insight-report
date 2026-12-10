import os as _os
WK=_os.path.abspath(_os.environ.get('BUILD_WORK','work'));_os.makedirs(WK,exist_ok=True)
HERE=_os.path.dirname(_os.path.abspath(__file__))
REPORTS=_os.environ.get('REPORTS','/mnt/project-files/').rstrip('/')+'/'
import sys,json,asyncio
from playwright.async_api import async_playwright
key=sys.argv[1]
D=json.load(open(f'{WK}/doc_{key}.json'))
extra='''.bk-flow>*:first-child{margin-top:0!important}.bk-flow section,.bk-flow .prol,.bk-flow .hl{margin:0!important;border-top:0!important;padding-top:0}
.bk-rail .concl{display:flex!important;flex-direction:column;gap:14px;margin:0!important;border-left:0!important;background:none!important}
.bk-rail .concl>div{border:1px solid #dce3f8!important;border-left:4px solid #304ce5!important;background:#fcfbf7!important;border-radius:10px;padding:16px 18px!important}
.bk-rail .concl b{font-size:30px!important}.bk-rail .concl span{font-size:14px!important;line-height:1.55;display:block}
.bk-fitpg .hl,.bk-fitpg .prol{margin:0!important;border-radius:14px}
'''
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{open(HERE+'/shell.css').read()}</style><style>{D['css']}</style><style>{extra}</style></head>
<body><div id="out"></div><script id="data" type="application/json">{json.dumps(D,ensure_ascii=False).replace('</','<\\/')}</script><script>{open(HERE+'/paginate.js').read()}</script></body></html>'''
open(f'{WK}/stage_{key}.html','w').write(html)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=_os.environ.get('CHROME') or None)
    pg=await b.new_page(viewport={'width':1600,'height':900})
    await pg.goto(f'file://{WK}/stage_{key}.html');await pg.wait_for_selector('body[data-done]')
    frag=await pg.evaluate("document.getElementById('out').innerHTML")
    n=await pg.evaluate("document.querySelectorAll('#out .bk-sc').length")
    open(f'{WK}/frag_{key}.html','w').write(frag)
    open(f'{WK}/css_{key}.css','w').write(D['css']+'\n'+extra)
    await pg.add_style_tag(content='.bk-sc{margin:0 0 10px}')
    await pg.screenshot(path=f'{WK}/shot_{key}.png',full_page=True)
    print(key,'pages',n)
    await b.close()
asyncio.run(main())
