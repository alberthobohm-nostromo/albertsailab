import asyncio,re
from playwright.async_api import async_playwright
band=re.search(r'id="band" d="([^"]+)"',open('out/ramey-memo/index.html').read()).group(1)
mark=re.search(r'<a class="home" href="/">(<svg.*?</svg>)',open('out/index.html').read(),re.S).group(1)
tj=re.search(r'<script>(/\* Line 2.*?)</script>',open('out/index.html').read(),re.S).group(1)
css='<link rel="stylesheet" href="/assets/site.css"><style>body{width:1200px;height:630px;overflow:hidden;position:relative}*{max-width:none!important}</style>'
A=f'''<!DOCTYPE html>{css}<div style="position:absolute;left:0;top:0;width:470px;height:630px;overflow:hidden"><img src="/ramey-memo/a/hero.jpg" style="position:absolute;width:738px;left:-112px;top:-112px"><i style="position:absolute;left:{738*.312-112:.0f}px;top:{820*.746-112:.0f}px;width:{738*.186:.0f}px;height:{820*.132:.0f}px;border:2px solid #F7F1E8"></i></div>
<div style="position:absolute;left:560px;top:0;width:640px;height:630px;overflow:hidden"><div style="position:absolute;width:2025px;height:630px;left:-700px;top:0"><img src="/ramey-memo/a/sheet-crop.jpg" style="width:2025px;height:630px"><svg viewBox="0 0 1800 560" style="position:absolute;inset:0;width:2025px;height:630px"><path d="{band}" fill="none" stroke="#F7F1E8" stroke-width="2.6"/></svg></div></div>
<svg style="position:absolute;inset:0;mix-blend-mode:difference" width="1200" height="630"><path d="M{738*.498-112:.0f},{820*.746-112:.0f}L560,0M{738*.498-112:.0f},{820*.878-112:.0f}L560,630" stroke="#dcd6cc" stroke-width="1.6"/></svg>'''
B=f'''<!DOCTYPE html>{css}<div style="position:absolute;left:0;right:0;top:64px;display:flex;justify-content:center;align-items:center;gap:26px;font:500 74px/1 var(--ser);letter-spacing:-.02em"><span style="width:72px">{mark.replace('<svg','<svg style="width:72px;height:72px"',1)}</span>Alberts AI Lab</div><canvas id="t" style="position:absolute;left:0;top:170px;width:1200px;height:440px"></canvas><script>{tj}</script><script>new Terrain(document.getElementById('t'),{{amp:.44,top:.36,lines:40,lean:0,from:4070,to:6900}})</script>'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for n,h in (('ramey-memo',A),('lab',B)):
            open('out/_og.html','w').write(h); pg=await b.new_page(viewport={"width":1200,"height":630}); await pg.goto('http://127.0.0.1:8778/_og.html'); await pg.wait_for_timeout(1800); await pg.screenshot(path=f'og/{n}-2.jpg',type='jpeg',quality=86); await pg.close()
        await b.close()
asyncio.run(main())
