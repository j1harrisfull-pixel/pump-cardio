# pc-v86: the full screen clock has a way out that keeps the timer running ("Workout", top left). A bar above the tab bar
# shows the running timer and Open brings the clock back, even from another tab. Double tap never zooms
# (touch-action: manipulation everywhere).
from playwright.sync_api import sync_playwright
from lib import *
THU="2026-11-12"
rect=lambda p,s:p.evaluate("s=>{var r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}",s)
with sync_playwright() as pw:
    b=launch(pw)
    c,p=tabs_app(b,THU)
    ok("double tap cannot zoom: touch-action is manipulation on the page and on buttons",p.evaluate("()=>['html','body','button','#tabbar'].every(function(s){var e=document.querySelector(s);return e&&getComputedStyle(e).touchAction=='manipulation'})"))
    p.click('#home [data-hm="start"]');p.wait_for_timeout(300);tid=p.locator("#sess [data-t]").first.get_attribute("data-t")
    p.locator("#sess [data-t]").first.click();p.clock.run_for(14000);p.wait_for_timeout(300)
    r=rect(p,"#tmin")
    ok("the clock has a Workout button top left, 44 px, apart from Stop",p.locator("#tmin").is_visible() and "Workout" in p.locator("#tmin").inner_text() and r[0]<30 and r[1]<70 and r[3]-r[1]>=44 and r[2]<rect(p,"#stop")[0],r)
    ok("the session time no longer overlaps it",rect(p,"#sct")[0]>r[2] or rect(p,"#sct")[1]>r[3])
    p.click("#tmin");p.wait_for_timeout(300)
    ok("Workout hides the clock and shows the session",p.locator("#bar.show").count()==0 and p.locator("body.open").count()==1 and p.locator("#sess").is_visible())
    ok("the timer keeps running",ls(p,"wo_timer") is not None)
    ok("a bar above the tab bar shows it with the time and Open",p.locator("#tmini").is_visible() and "Open" in p.locator("#tmini").inner_text() and p.locator("#tabbar").is_visible() and rect(p,"#tmini")[3]<=rect(p,"#tabbar")[1]+1,(rect(p,"#tmini"),rect(p,"#tabbar")))
    t1=p.locator("#tmt").inner_text();p.clock.run_for(3000);p.wait_for_timeout(300);t2=p.locator("#tmt").inner_text()
    ok("the bar's time counts while you look at the workout",t1!=t2,(t1,t2))
    ok("the dock does not sit on top of it",p.locator("#dock").is_hidden())
    p.locator("#sess").evaluate("e=>window.scrollTo(0,300)");p.wait_for_timeout(100)
    ok("you can scroll and read the workout",p.evaluate("scrollY")>0)
    p.click("#tmini");p.wait_for_timeout(300)
    ok("Open brings the clock back where it was",p.locator("#bar.show").count()==1 and p.locator("#tmini").is_hidden() and ls(p,"wo_timer") is not None)
    p.click("#tmin");p.wait_for_timeout(200);p.locator(f'#sess [data-t="{tid}"]').first.click();p.wait_for_timeout(300)
    ok("tapping the same block's start button reopens the running timer instead of restarting it",p.locator("#bar.show").count()==1 and p.evaluate("()=>JSON.parse(localStorage.getItem('wo_timer')).t0")==ls(p,"wo_timer")["t0"] and p.locator("#time").inner_text()!="0:10")
    # from another tab
    p.click("#tmin");p.wait_for_timeout(200);p.click('#tabbar [data-tab="prog"]');p.wait_for_timeout(300)
    ok("on another tab the timer bar is still there",p.locator("#tmini").is_visible() and p.locator("body.open").count()==0)
    p.click("#tmini");p.wait_for_timeout(400)
    ok("Open from another tab opens the day and the clock",p.locator("#bar.show").count()==1 and p.locator("body.open").count()==1)
    # finishing while hidden shows Done, then clears
    p.click("#tmin");p.wait_for_timeout(200)
    for _ in range(80):
        if ls(p,"wo_timer") is None:break
        p.click("#tmini");p.wait_for_timeout(50);p.click("#tnext");p.wait_for_timeout(50);p.click("#tmin");p.wait_for_timeout(50)
    p.clock.run_for(5000);p.wait_for_timeout(300)
    ok("when the timer ends the bar goes and the block is marked done",ls(p,"wo_timer") is None and p.locator("#tmini").is_hidden() and (ls(p,"wo_"+THU) or {}).get("s",{}).get(tid)==1,ls(p,"wo_"+THU))
    ok("no page errors",not errs,errs);c.close()
    c,p=tabs_app(b,THU,scheme="dark");p.click('#home [data-hm="start"]');p.wait_for_timeout(300);p.locator("#sess [data-t]").first.click();p.clock.run_for(12000);p.wait_for_timeout(200);p.click("#tmin");p.wait_for_timeout(200)
    ok("dark: the timer bar is a dark surface",p.evaluate("()=>{var m=getComputedStyle(document.getElementById('tmini')).backgroundColor.match(/\\d+/g);return +m[0]+ +m[1]+ +m[2]<200}"))
    c.close();b.close()
exit(done())
