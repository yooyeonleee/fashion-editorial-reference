from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':500},has_touch=True,is_mobile=True)
    pg=ctx.new_page();pg.goto('file:///tmp/r/artists/kr-01-kang-hyewon.html')
    cdp=ctx.new_cdp_session(pg)
    def swipe(x1,x2):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x1,'y':200}]})
        for i in range(1,11):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x1+(x2-x1)*i/10,'y':200}]})
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        pg.wait_for_timeout(900)
        return pg.evaluate("Math.round(document.getElementById('c').scrollLeft/innerWidth)")
    print(swipe(300,100),swipe(300,100),swipe(100,300))
