import os as _os
WK=_os.path.abspath(_os.environ.get('BUILD_WORK','work'));_os.makedirs(WK,exist_ok=True)
HERE=_os.path.dirname(_os.path.abspath(__file__))
REPORTS=_os.environ.get('REPORTS','/mnt/project-files/').rstrip('/')+'/'
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=_os.environ.get('CHROME') or None)
    pg=await b.new_page(viewport={'width':1600,'height':900})
    await pg.goto(f'file://{WK}/book.html');await pg.wait_for_timeout(1500)
    await pg.emulate_media(media='print')
    await pg.pdf(path=_os.environ.get('OUTDIR',WK)+'/2026小红书成人职业兴趣百科全书.pdf',width='1600px',height='900px',print_background=True,prefer_css_page_size=True)
    await b.close()
asyncio.run(main())
