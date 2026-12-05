# pc-v85: plan change toasts (move, swap, rest, different session, Undo) sit at the top of the screen so they never cover
# the rows that changed, and the changed days glow briefly. Other toasts stay at the bottom.
from playwright.sync_api import sync_playwright
from lib import *
WED,THU,FRI,SAT,SUN="2026-11-25","2026-11-26","2026-11-27","2026-11-28","2026-11-29"
def rect(p,sel): return p.locator(sel).bounding_box()
def overlap(a,b): return not (a["y"]+a["height"]<=b["y"] or b["y"]+b["height"]<=a["y"])
def ctr(p,d):
    b=p.locator(f'#wlist .wrow[data-d="{d}"] .wmain').bounding_box();return b["x"]+b["width"]/2,b["y"]+b["height"]/2
def drag(p,a,t):
    x,y=ctr(p,a);x2,y2=ctr(p,t);p.mouse.move(x,y);p.mouse.down();p.clock.run_for(500);p.wait_for_timeout(50)
    for i in range(1,9):p.mouse.move(x+(x2-x)*i/8,y+(y2-y)*i/8);p.wait_for_timeout(15)
    p.mouse.up();p.wait_for_timeout(350)
def flashed(p): return p.evaluate("()=>[].map.call(document.querySelectorAll('#wlist .wrow.flash'),function(r){return r.dataset.d})")
with sync_playwright() as pw:
    b=launch(pw)
    for scheme in (None,"dark"):
        c,p=tabs_app(b,WED,scheme=scheme);p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
        drag(p,SAT,SUN)
        t=rect(p,"#toast")
        ok(f"{scheme or 'light'}: a swap shows its toast at the top of the screen",p.locator("#toast.show.top").count()==1 and t["y"]<80,t)
        ok(f"{scheme or 'light'}: the toast covers neither changed row",not overlap(t,rect(p,f'#wlist .wrow[data-d="{SAT}"]')) and not overlap(t,rect(p,f'#wlist .wrow[data-d="{SUN}"]')))
        ok(f"{scheme or 'light'}: Undo is tappable at the top",p.locator("#toast .tact").is_visible())
        ok(f"{scheme or 'light'}: both changed days glow",sorted(flashed(p))==[SAT,SUN],flashed(p))
        p.clock.run_for(1600);p.wait_for_timeout(100)
        ok(f"{scheme or 'light'}: the glow fades after a moment",flashed(p)==[])
        p.locator("#toast .tact").click();p.wait_for_timeout(300)
        ok(f"{scheme or 'light'}: Undone shows at the top too and the days glow again",p.locator("#toast.show.top").count()==1 and "Undone" in p.locator("#toast").inner_text() and sorted(flashed(p))==[SAT,SUN])
        c.close()
    c,p=tabs_app(b,WED);p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
    p.locator(f'.wmore[data-wm="{FRI}"]').click();p.wait_for_timeout(250);p.click('#dms [data-dm="rest"]');p.wait_for_timeout(300)
    ok("Make this a rest day from the menu: toast at the top and that day glows",p.locator("#toast.show.top").count()==1 and flashed(p)==[FRI],flashed(p))
    c.close();c,p=tabs_app(b,WED,seed={"wo_log":[{"date":SAT,"name":"Bell Circuit + Gentle Hills 5K","type":"main","sid":"kbh2811","min":40}]});p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
    x,y=ctr(p,SAT);p.mouse.move(x,y);p.mouse.down();p.clock.run_for(500);p.wait_for_timeout(100)
    t=rect(p,"#toast")
    ok("other toasts (holding a logged day) stay at the bottom",p.locator("#toast.show").count()==1 and p.locator("#toast.top").count()==0 and t["y"]>500,t);p.mouse.up()
    ok("no page errors",not errs,errs);c.close();b.close()
exit(done())
