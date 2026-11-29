# pc-v82: plan data rules for intensity and Assault Runner numbers. A session may carry "intensity": "easy" or
# "moderate" (shown as a small tag on the Week row and at the top of the session; files without it still load).
# "hard" and RPE 8+ stay rejected (medical), and so do combined effort words. Assault Runner lines may show speed
# (km/h) and pace (min/km); anywhere else those are still rejected.
from playwright.sync_api import sync_playwright
from lib import *
import json, os, datetime as dt
W0=json.load(open(os.path.join(os.path.dirname(__file__),"fixtures","weeks","2026-11-23.json")))
FRI,SID="2026-11-27","lov2611"
def wk(fn):
    w=json.loads(json.dumps(W0));fn(w);return w
def setk(k,v): return lambda w:w["sess"][SID].__setitem__(k,v)
def note(t):
    def f(w):
        b=[x for x in w["sess"][SID]["blocks"] if x.get("note") is not None][0];b["note"]=t
    return f
with sync_playwright() as pw:
    b=launch(pw)
    c,p=tabs_app(b,FRI)
    V=lambda w:p.evaluate("w=>__app.validateWeek(w)",w)["errors"]
    ok("a week without intensity still loads (no new required key)",V(W0)==[])
    ok("intensity easy is accepted",V(wk(setk("intensity","easy")))==[])
    ok("intensity moderate is accepted",V(wk(setk("intensity","moderate")))==[])
    e=V(wk(setk("intensity","hard")));ok("intensity hard is rejected (medical)",any("hard" in x and "not used" in x for x in e),e)
    e=V(wk(setk("intensity","max")));ok("any other intensity is rejected",any("easy or moderate" in x for x in e),e)
    e=V(wk(note("Steady pace, RPE 8.")));ok("RPE 8 is still rejected",any("RPE 8" in x for x in e),e)
    e=V(wk(note("Hard pace, finish strong.")));ok("the effort word hard is still rejected",any("hard" in x.lower() for x in e),e)
    e=V(wk(note("Moderate to hard pace, RPE 7.")));ok("combined effort words are still rejected",e!=[],e)
    ok("Assault Runner line with speed and pace is accepted",V(wk(note("Assault Runner 10–11 km/h · 5:30–6:00 min/km. Steady pace, RPE 5–6.")))==[])
    ok("Assault Runner line with a single speed and pace is accepted",V(wk(note("Assault Runner at 9.5 km/h (6:19 min/km). Easy pace, RPE 3–4.")))==[])
    e=V(wk(note("Run outside at 10 km/h. Steady pace, RPE 5–6.")));ok("speed on a line that is not the Assault Runner is still rejected",any("km/h" in x for x in e),e)
    e=V(wk(note("Row at 5:30 min/km. Steady pace, RPE 5–6.")));ok("pace on a line that is not the Assault Runner is still rejected",any("min/km" in x for x in e),e)
    c.close()
    # ---- the tag renders: Week row and the top of the session ----
    tagged=json.dumps(wk(setk("intensity","moderate")))
    y,m,d=map(int,FRI.split("-"))
    c=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers="block")
    c.route("**/weeks/2026-11-23.json*",lambda r:r.fulfill(status=200,body=tagged,content_type="application/json"))
    c.add_init_script(HOOK);p=c.new_page();p.on("pageerror",lambda e:errs.append(str(e)));p.clock.install(time=dt.datetime(y,m,d,9,0));p.goto(URL)
    p.evaluate("()=>{localStorage.clear();localStorage.setItem('wo_startdate','\"2026-10-10\"');localStorage.setItem('wo_ver','12')}")
    p.reload();p.wait_for_selector("#tabbar button",timeout=10000);p.wait_for_timeout(300)
    p.click('#tabbar [data-tab="week"]');p.wait_for_timeout(300)
    tags=p.evaluate("()=>[].map.call(document.querySelectorAll('#wlist .wrow'),function(r){var t=r.querySelector('.itag');return [r.dataset.d,t?t.textContent:'']})")
    ok("the Week row of the tagged session shows Moderate, untagged rows show nothing",dict(tags).get(FRI)=="Moderate" and sum(1 for _,t in tags if t)==1,tags)
    p.locator(f'#wlist [data-d="{FRI}"] .wmain').click();p.wait_for_timeout(400)
    ok("the session top shows the tag beside the date line",p.locator("#itag").is_visible() and p.locator("#itag").inner_text()=="Moderate")
    r=p.evaluate("()=>{var a=document.querySelector('#itag').getBoundingClientRect();return [a.height,a.right<=390]}")
    ok("the tag is small and fits the screen",r[0]<=26 and r[1],r)
    p.click("#close");p.wait_for_timeout(300)
    p.locator('#wlist [data-d="2026-11-23"] .wmain').click();p.wait_for_timeout(400)
    ok("an untagged session shows no tag",p.locator("#itag").is_hidden())
    ok("no page errors",not errs,errs);c.close();b.close()
exit(done())
