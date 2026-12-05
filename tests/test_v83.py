# pc-v83: press and hold a session in the Week list and drag it onto another day. A rest day = move, a session = swap,
# both with Undo. Days that are over, logged or started refuse the drop. A quick tap still opens the day, a scroll never
# lifts a row, and the drag works with mouse and with touch.
from playwright.sync_api import sync_playwright
from lib import *
WED,THU,FRI,SAT,TUE="2026-11-25","2026-11-26","2026-11-27","2026-11-28","2026-11-24"
def week(p):
    p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
def ctr(p,d):
    b=p.locator(f'#wlist .wrow[data-d="{d}"] .wmain').bounding_box();return b["x"]+b["width"]/2,b["y"]+b["height"]/2
def sid(p,d): return p.evaluate(f"()=>__app.sid('{d}')")
def drag(p,a,t,hold=500,steps=8):
    x,y=ctr(p,a);x2,y2=ctr(p,t);p.mouse.move(x,y);p.mouse.down();p.clock.run_for(hold);p.wait_for_timeout(50)
    lifted=p.locator(f'#wlist .wrow[data-d="{a}"].drg').count()==1;info={}
    for i in range(1,steps+1):p.mouse.move(x+(x2-x)*i/steps,y+(y2-y)*i/steps);p.wait_for_timeout(15)
    info["hot"]=p.evaluate("()=>{var r=document.querySelector('#wlist .dhot');return r?r.dataset.d:null}")
    info["dno"]=p.evaluate("()=>[].map.call(document.querySelectorAll('#wlist .dno'),function(r){return r.dataset.d})")
    p.mouse.up();p.wait_for_timeout(300);return lifted,info
with sync_playwright() as pw:
    b=launch(pw)
    c,p=tabs_app(b,WED);week(p)
    ok("the Week list says how to move a session",p.locator(".whint").is_visible() and "Press and hold" in p.locator(".whint").inner_text())
    fri0,sat0=sid(p,FRI),sid(p,SAT)
    lifted,info=drag(p,FRI,THU)
    ok("holding a row lifts it",lifted)
    ok("pc-v84: past days of this week are valid drop targets too",TUE not in info["dno"] and info["dno"]==[],info)
    ok("the rest day under the finger is highlighted",info["hot"]==THU,info)
    ok("dropping on a rest day moves the session there",sid(p,THU)==fri0 and p.evaluate(f"()=>__app.S_('{FRI}').rest")==1,(sid(p,THU),sid(p,FRI)))
    ok("the toast says what moved and offers Undo","Moved" in p.locator("#toast").inner_text() and p.locator(".tact").count()==1,p.locator("#toast").inner_text())
    ok("the drag does not open the day",p.locator("body.open").count()==0)
    p.locator(".tact").click();p.wait_for_timeout(300)
    ok("Undo puts it back",sid(p,FRI)==fri0 and sid(p,THU)!=fri0)
    drag(p,FRI,SAT)
    ok("dropping on another session swaps the two",sid(p,SAT)==fri0 and sid(p,FRI)==sat0,(sid(p,FRI),sid(p,SAT)))
    ok("…and the toast names both","is now on" in p.locator("#toast").inner_text())
    p.locator(".tact").click();p.wait_for_timeout(300)
    tue0=sid(p,TUE);drag(p,TUE,FRI)
    ok("pc-v84: a missed past session can be dragged onto a later session and they swap",sid(p,FRI)==tue0 and sid(p,TUE)==fri0,(sid(p,TUE),sid(p,FRI)))
    p.locator(".tact").click();p.wait_for_timeout(300)
    ok("no lifted or greyed rows are left behind",p.locator("#wlist .drg,#wlist .dno,#wlist .dok,#wlist .dhot").count()==0 and p.locator("body.wdrag").count()==0)
    # a short hold is a tap; moving before the hold is a scroll
    x,y=ctr(p,THU);p.mouse.move(x,y);p.mouse.down();p.clock.run_for(150);p.mouse.move(x,y+40);p.clock.run_for(600)
    ok("moving before the hold never lifts a row",p.locator("#wlist .drg").count()==0);p.mouse.up();p.wait_for_timeout(300)
    if p.locator("body.open").count():p.click("#close");p.wait_for_timeout(300)
    x,y=ctr(p,THU);p.mouse.click(x,y);p.wait_for_timeout(300)
    ok("a quick tap still opens the day",p.locator("body.open").count()==1)
    p.click("#close");p.wait_for_timeout(300)
    # sideways drag of a lifted row does not change week
    lab=p.locator("#wlab").inner_text();x,y=ctr(p,FRI);p.mouse.move(x,y);p.mouse.down();p.clock.run_for(500);p.mouse.move(x-150,y,steps=6);p.mouse.up();p.wait_for_timeout(300)
    ok("a sideways drag of a lifted row does not change week",p.locator("#wlab").inner_text()==lab and sid(p,FRI)==fri0)
    ok("no page errors",not errs,errs);c.close()
    # a logged day can't be lifted
    c,p=tabs_app(b,WED,seed={"wo_log":[{"date":SAT,"name":"Bell Circuit + Gentle Hills 5K","type":"main","sid":"kbh2811","min":40,"sets":5,"of":5,"feel":"6","notes":""}]});week(p)
    lifted,info=drag(p,SAT,THU)
    ok("a logged day can't be lifted",not lifted and sid(p,THU)!="kbh2811")
    ok("pc-v84: holding a logged day says why it stays","already logged" in p.locator("#toast").inner_text() and "stays on its day" in p.locator("#toast").inner_text(),p.locator("#toast").inner_text())
    ok("…and does not open it",p.locator("body.open").count()==0)
    lifted,info=drag(p,FRI,SAT)
    ok("…and refuses a drop",SAT in info["dno"] and sid(p,SAT)=="kbh2811",info)
    c.close()
    # touch: the same through real touch events, and the page does not scroll while dragging
    c,p=tabs_app(b,WED);week(p);cdp=c.new_cdp_session(p)
    def t(kind,x,y):cdp.send("Input.dispatchTouchEvent",{"type":kind,"touchPoints":[] if kind=="touchEnd" else [{"x":x,"y":y}]})
    x,y=ctr(p,FRI);x2,y2=ctr(p,THU);s0=p.evaluate("scrollY")
    t("touchStart",x,y);p.clock.run_for(500);p.wait_for_timeout(50)
    for i in range(1,9):t("touchMove",x,y+(y2-y)*i/8);p.wait_for_timeout(15)
    s1=p.evaluate("scrollY");t("touchEnd",x,y2);p.wait_for_timeout(400)
    ok("touch: hold and drag moves the session",sid(p,THU)==fri0,(sid(p,THU),fri0))
    ok("touch: the page does not scroll under the drag",s1==s0,(s0,s1))
    ok("touch: the drop does not open a day",p.locator("body.open").count()==0)
    ok("no page errors (touch)",not errs,errs);c.close();b.close()
exit(done())
