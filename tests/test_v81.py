# pc-v81: the plan is live data. weeks/<monday>.json is fetched at runtime (never from the service worker cache), the
# last good copy is kept on the phone, a changed file shows without a rebuild (as soon as nothing is open), an invalid
# file is ignored with a "Plan update failed" note, logs are never touched, and the day menu offers "Do a different
# session" (this week's sessions or the backup) on any open day plus "Make this a rest day", both with Undo.
from playwright.sync_api import sync_playwright
from lib import *
import json, os, re
FIX=os.path.join(os.path.dirname(__file__),"fixtures","weeks","2026-11-23.json")
W0=json.load(open(FIX))
WED,FRI,MON="2026-11-25","2026-11-27","2026-11-23"
def week_with(fn):
    w=json.loads(json.dumps(W0));fn(w);return json.dumps(w)
def serve(c,body,status=200):
    c.unroute("**/weeks/2026-11-23.json*")
    c.route("**/weeks/2026-11-23.json*",lambda r:r.fulfill(status=status,body=body,content_type="application/json"))
def refresh(p,wait=True):
    p.evaluate("()=>__app.refreshPlan(true)");p.wait_for_timeout(400);p.clock.run_for(1200);p.wait_for_timeout(600)
    if wait:
        try:p.wait_for_selector("#tabbar button",timeout=8000)
        except Exception:pass
        p.wait_for_timeout(300)
def home_text(p): return p.locator("body").inner_text()
src=open(os.path.join(os.path.dirname(__file__),"..","index.html"),encoding="utf8").read()
sw=open(os.path.join(os.path.dirname(__file__),"..","sw.js"),encoding="utf8").read()
ok("index.html carries no plan (no week session ids, no WEEKS_BUILTIN)","upe2311" not in src and "mob2511" not in src and "var WEEKS_BUILTIN" not in src)
ok("the service worker never caches the plan files",'u.pathname.indexOf("/weeks/")>=0)return;' in sw)
with sync_playwright() as pw:
    b=launch(pw)
    # ---- 1. first run fetches the plan and keeps a copy ----
    LOG=[{"date":"2026-11-23","name":"Upper · Density Dash","type":"main","sid":"upe2311","min":31,"sets":10,"of":20,"feel":"7","notes":"kept"}]
    c,p=tabs_app(b,FRI,seed={"wo_log":LOG})
    cache=ls(p,"wo_plancache") or {}
    ok("first run: the plan arrives from weeks/ and is kept on the phone",MON in cache and cache.get("_t") and "Step-Up Staircase" in home_text(p),(list(cache)[:5],home_text(p)[:80]))
    ok("no Plan update failed note when all is well",p.locator("#planerr").is_hidden())
    # ---- 2. a changed file shows without a rebuild ----
    serve(c,week_with(lambda w:w["sess"]["lov2611"].__setitem__("name","Recovery · Live plan test")))
    refresh(p)
    ok("a changed week file shows after the next check, no build or version bump","Recovery · Live plan test" in home_text(p),home_text(p)[:80])
    ok("the new copy replaces the old one on the phone",(ls(p,"wo_plancache") or {}).get(MON,{}).get("sess",{}).get("lov2611",{}).get("name")=="Recovery · Live plan test")
    ok("logs are never touched by a plan update",ls(p,"wo_log")==LOG)
    ok("a renamed session that is already logged still counts as logged (matched by its session id)",p.evaluate("()=>__app.sid('2026-11-23')")=="upe2311")
    # ---- 3. not while a session is open: it waits until you leave ----
    p.click('#home [data-hm="start"]');p.wait_for_timeout(400)
    serve(c,week_with(lambda w:w["sess"]["lov2611"].__setitem__("name","Recovery · Second update")))
    p.evaluate("()=>{window.__marker=1}");refresh(p,wait=False)
    ok("an open session is never reloaded under you",p.evaluate("()=>window.__marker===1") and p.locator("body.open").count()==1)
    p.click("#close");p.wait_for_timeout(300);p.clock.run_for(1200);p.wait_for_timeout(300)
    try:p.wait_for_selector("#tabbar button",timeout=8000)
    except Exception:pass
    p.wait_for_timeout(300)
    ok("…and applies once you go back",p.evaluate("()=>window.__marker===undefined") and "Recovery · Second update" in home_text(p),home_text(p)[:80])
    # ---- 4. an invalid file is ignored and says so ----
    good=(ls(p,"wo_plancache") or {}).get(MON)
    serve(c,'{"v":1,"week":"2026-11-23",')
    refresh(p,wait=False)
    ok("broken JSON: the last good plan stays",(ls(p,"wo_plancache") or {}).get(MON)==good and "Recovery · Second update" in home_text(p))
    ok("broken JSON: Today shows Plan update failed",p.locator("#planerr").is_visible() and p.locator("#planerr").inner_text().startswith("Plan update failed"),p.locator("#planerr").inner_text())
    serve(c,week_with(lambda w:w["sess"]["lov2611"].__setitem__("nmae","typo")))
    refresh(p,wait=False)
    t=p.locator("#planerr").inner_text()
    ok("a file the validator rejects (unknown key) is ignored with the reason","unknown key" in t and "nmae" in t and (ls(p,"wo_plancache") or {}).get(MON)==good,t)
    serve(c,week_with(lambda w:w["sess"]["lov2611"].__setitem__("name","Recovery · Fixed")))
    refresh(p)
    ok("a fixed file clears the note and shows",p.locator("#planerr").is_hidden() and "Recovery · Fixed" in home_text(p),home_text(p)[:60])
    # ---- 5. offline: the last good copy opens ----
    c.unroute("**/weeks/2026-11-23.json*");c.route("**/weeks/**",lambda r:r.abort())
    p.reload();p.wait_for_selector("#tabbar button",timeout=10000);p.wait_for_timeout(600)
    ok("offline: the app opens with the last good plan and no error note","Recovery · Fixed" in home_text(p) and p.locator("#planerr").is_hidden(),home_text(p)[:60])
    ok("no page errors so far",not errs,errs);c.close()
    # ---- 6. day menu: a different session (this week's or the backup) on any open day, rest with Undo ----
    c,p=tabs_app(b,WED)
    p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
    p.locator(f'.wmore[data-wm="{FRI}"]').click();p.wait_for_timeout(250)
    ok("a future day offers Do a different session and Make this a rest day",p.locator('#dms [data-dm="do"]').count()==1 and p.locator('#dms [data-dm="rest"]').count()==1)
    p.click('#dms [data-dm="do"]');p.wait_for_timeout(250)
    rows=p.locator("#dms .dmrow")
    ok("the list starts with that day's backup, then this week's other sessions",rows.count()>=3 and rows.first.get_attribute("data-dm")=="pickbk" and rows.first.inner_text().upper().startswith("BACKUP"),[rows.nth(i).inner_text().replace("\n"," ") for i in range(min(3,rows.count()))])
    bkname=p.evaluate(f"()=>{{var t=document.querySelector('#dms .dmrow');return t.querySelector('.wn').childNodes[0].textContent}}")
    rows.first.click();p.wait_for_timeout(300)
    ok("picking the backup switches that day to it",(ls(p,"wo_alt") or {}).get(FRI)==1 and p.evaluate(f"()=>__app.sid('{FRI}')")!="lov2611",ls(p,"wo_alt"))
    p.locator(".tact").click();p.wait_for_timeout(300)
    ok("Undo puts the planned session back",not (ls(p,"wo_alt") or {}).get(FRI) and p.evaluate(f"()=>__app.sid('{FRI}')")=="lov2611")
    p.locator(f'.wmore[data-wm="{FRI}"]').click();p.wait_for_timeout(250);p.click('#dms [data-dm="do"]');p.wait_for_timeout(250)
    p.locator('#dms .dmrow[data-dm="pick"]').first.click();p.wait_for_timeout(300)
    picked=(ls(p,"wo_do") or {}).get(FRI)
    ok("picking another session of the week sets it for that day only",picked and picked!="lov2611" and p.evaluate(f"()=>__app.sid('{FRI}')")==picked,ls(p,"wo_do"))
    ok("the toast names the day, not today","Fri" in p.locator("#toast").inner_text(),p.locator("#toast").inner_text())
    p.locator(".tact").click();p.wait_for_timeout(300)
    ok("Undo clears it",not (ls(p,"wo_do") or {}).get(FRI))
    p.locator(f'.wmore[data-wm="{MON}"]').click();p.wait_for_timeout(250)
    ok("a past day that is not logged offers both too",p.locator('#dms [data-dm="do"]').count()==1 and p.locator('#dms [data-dm="rest"]').count()==1)
    p.click('#dms [data-dm="rest"]');p.wait_for_timeout(300)
    ok("Make this a rest day works with Undo",(ls(p,"wo_plan") or {}).get(MON)=="Rest" and p.locator(".tact").count()==1)
    p.locator(".tact").click();p.wait_for_timeout(300)
    ok("…Undo restores it",not (ls(p,"wo_plan") or {}).get(MON))
    p.locator(f'.wmain').first.click();p.wait_for_timeout(300)
    ok("a tap on a day only opens it",p.locator("body.open").count()==1 and not ls(p,"wo_plan") and not ls(p,"wo_alt"))
    ok("no page errors",not errs,errs);c.close();b.close()
exit(done())
