import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':390,'height':760});pg.on('pageerror',lambda e:print('ERR',e))
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(2500)
    await pg.evaluate("()=>document.querySelector('#title').classList.remove('on')")
    n=0
    for w,bg in (('toi',"'poi',''"),('hata',"'kobo','ken'")):
      await pg.evaluate(f"()=>{{window.__show({bg});window.__fin();window.__works.{w}();}}");await pg.wait_for_timeout(1800)
      while await pg.locator('#wk.on').count():
        await pg.screenshot(path=f'/tmp/q{n}.png');n+=1
        await pg.evaluate("()=>(document.querySelector('#wk .opt[data-v=ok]')||document.querySelector('#wk .wkgo'))?.click()");await pg.wait_for_timeout(1500)
        if n>12:break
    print(n);await b.close()
asyncio.run(main())
