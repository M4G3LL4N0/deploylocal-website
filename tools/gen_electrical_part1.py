#!/usr/bin/env python3
"""Arcford Electric (OMEGA X 12) — deterministic site generator.
Fictional concept. All illustrations original inline SVG. No recovered assets."""
import os, json
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/electrical")
BASE = "/examples/electrical"
BRAND = "Arcford Electric"
DISC = "Fictional concept — no real business, licences, bookings or advice."

CSS = r"""
:root{
  --ink:#0d1117; --ink2:#131a24; --panel:#161e2a; --line:#263244;
  --paper:#f4f6f8; --card:#ffffff; --txt:#1b2534; --mut:#5b6b80;
  --volt:#2f7bff; --volt2:#7dd3fc; --lime:#c8f04a; --amber:#ffb224; --danger:#d64545;
  --mono:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace;
  --sans:-apple-system,BlinkMacSystemFont,"Inter","Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --disp:"Arial Narrow","Helvetica Neue",Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--txt);font-family:var(--sans);line-height:1.65;font-size:16px}
.skip{position:absolute;left:-999px;top:0;background:var(--lime);color:#0d1117;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.disclosure{background:var(--ink);color:#dbe6f5;text-align:center;padding:9px 12px;font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.disclosure b{color:var(--lime)}
.topbar{background:var(--ink);color:#e8eff9;border-bottom:1px solid var(--line)}
.topbar-in{max-width:1320px;margin:auto;padding:14px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none;margin-right:auto}
.wordmark .bolt{width:38px;height:38px;flex:none}
.wordmark b{font-family:var(--disp);font-size:21px;letter-spacing:.06em;text-transform:uppercase}
.wordmark small{display:block;font-size:10px;letter-spacing:.28em;color:var(--volt2);font-family:var(--mono);text-transform:uppercase}
nav.primary{display:flex;gap:4px;align-items:center}
nav.primary a{color:#cdd9ea;text-decoration:none;font-size:13px;padding:10px 12px;border-radius:6px;letter-spacing:.02em}
nav.primary a:hover{background:#ffffff14;color:#fff}
nav.primary a.cta{background:var(--lime);color:#0d1117;font-weight:800}
.menu-btn{display:none;background:none;border:1px solid var(--line);color:#fff;width:44px;height:44px;border-radius:8px;font-size:20px}
.hero-dark{background:radial-gradient(1100px 500px at 85% -10%,#1d3a6e 0%,transparent 60%),linear-gradient(180deg,var(--ink2),var(--ink));color:#e9f1fc}
.wrap{max-width:1320px;margin:auto;padding:0 4%}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:40px;align-items:center;padding:64px 0 56px}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--volt2)}
h1,h2,h3{line-height:1.04;letter-spacing:-.02em;margin:.35em 0}
h1{font-size:clamp(40px,5.4vw,76px);font-weight:800;text-transform:uppercase;font-family:var(--disp);letter-spacing:.01em}
h1 .thin{color:var(--lime)}
.lede{color:#b9c7dc;font-size:17px;max-width:56ch}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.btn{display:inline-block;background:var(--lime);color:#0d1117;font-weight:800;padding:14px 20px;text-decoration:none;font-size:13px;letter-spacing:.04em;border:0;cursor:pointer;border-radius:3px}
.btn.ghost{background:transparent;color:#fff;border:1px solid #ffffff55}
.btn.dark{background:var(--ink);color:#fff}
.btn.line{background:#fff;color:var(--ink);border:1px solid var(--line)}
.spec-row{display:flex;gap:26px;flex-wrap:wrap;margin-top:26px;font-family:var(--mono);font-size:12px;color:#9fb2cc}
.spec-row b{color:#fff;font-size:15px;display:block}
.net-shell{background:#0a0e14;border:1px solid var(--line);border-radius:10px;padding:18px;position:relative}
.net-shell canvas{width:100%;height:340px;display:block;background:radial-gradient(400px 200px at 50% 40%,#14305c,transparent),#0a0e14;border-radius:6px}
.nodebar{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.nodebar button{background:#101826;border:1px solid var(--line);color:#cfe0f7;font-family:var(--mono);font-size:11.5px;padding:9px 12px;border-radius:20px;cursor:pointer}
.nodebar button[aria-pressed="true"]{background:var(--lime);border-color:var(--lime);color:#0d1117}
.net-note{font-size:12.5px;color:#9fb2cc;margin-top:10px;min-height:44px}
.net-note b{color:var(--lime)}
section.block{padding:64px 0}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#1750b8}
section.block .eyebrow{color:#1750b8}
h2{font-size:clamp(28px,3.6vw,46px);font-weight:800;text-transform:uppercase;font-family:var(--disp)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.card{background:var(--card);border:1px solid #dde4ec;border-top:3px solid var(--volt);padding:24px;border-radius:6px}
.card h3{font-size:18px;margin:.2em 0;text-transform:uppercase;font-family:var(--disp);letter-spacing:.03em}
.card p{color:var(--mut);font-size:14.5px}
.card a.more{font-weight:700;font-size:13px;color:#1750b8;text-decoration:none}
legend{font-family:var(--mono);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#1750b8;padding:0 8px}
.strip{background:var(--ink);color:#dbe6f5;padding:56px 0}
.strip h2{color:#fff}
table.spec{width:100%;border-collapse:collapse;font-size:14px;background:#fff}
table.spec th,table.spec td{border:1px solid #dde4ec;padding:10px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:#fff;font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase}
.data{font-family:var(--mono);font-size:13px;background:#0a0e14;color:#cfe0f7;padding:18px;border-radius:6px;overflow:auto}
form.sim{background:#fff;border:1px solid #dde4ec;padding:24px;border-radius:6px;display:grid;gap:14px;max-width:760px}
label.fl{font-weight:700;font-size:13px;display:grid;gap:6px}
select,input[type=text],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1px solid #b9c4d2;border-radius:4px;background:#fff;color:var(--txt);width:100%}
fieldset{border:1px solid #dde4ec;border-radius:6px;padding:18px}
legend{font-family:var(--mono);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#1750b8;padding:0 8px;background:#fff}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-danger{background:#fdecec;border:2px solid var(--danger);color:#7a1d1d;padding:16px;border-radius:6px;font-size:14px}
.alert-ok{background:#eefbee;border:1px solid #4d9e5f;color:#1d4d28;padding:16px;border-radius:6px;font-size:14px}
footer.site{background:var(--ink);color:#9fb2cc;padding:34px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#dbe6f5}
footer.site nav{display:flex;gap:6px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--volt);outline-offset:2px}
.scene{border-radius:10px;min-height:380px;position:relative;overflow:hidden;border:1px solid var(--line);background:#0a0e14;transition:background 0.5s}
.scene .room{position:absolute;inset:0}
.scene .lbl{position:absolute;left:14px;bottom:12px;font-family:var(--mono);font-size:11px;color:#fff;background:#00000090;padding:6px 10px;border-radius:4px}
.pill-group{display:flex;gap:8px;flex-wrap:wrap}
.pill-group button{border:1px solid var(--line);background:#fff;padding:10px 14px;border-radius:20px;font-size:13px;font-weight:700;cursor:pointer}
.pill-group button[aria-pressed="true"]{background:var(--ink);color:#fff}
input[type=range]{width:100%;accent-color:var(--volt);height:40px}
.board{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ticket{background:#0a0e14;color:#d7e3f7;border:1px dashed var(--volt2);padding:18px;border-radius:6px;font-family:var(--mono);font-size:13px;white-space:pre-wrap}
.stepdots{display:flex;gap:6px;margin:8px 0}
.stepdots span{height:6px;flex:1;background:#dde4ec;border-radius:3px}
.stepdots span.on{background:var(--volt)}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.grid3{grid-template-columns:1fr}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}nav.primary{display:none;position:absolute;top:118px;left:0;right:0;background:var(--ink);flex-direction:column;padding:14px 4% 20px;z-index:20}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:44px 0}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""

BOLT = '<svg class="bolt" viewBox="0 0 40 40" aria-hidden="true"><rect x="2" y="2" width="36" height="36" rx="8" fill="#2f7bff"/><path d="M22 6 11 22h7l-2 12 12-16h-7l4-12z" fill="#c8f04a"/></svg>'

NAV = [("Services","/examples/electrical/#services"),("Lighting","/examples/electrical/lighting/"),
 ("EV charging","/examples/electrical/ev/"),("Projects","/examples/electrical/projects/"),
 ("Planner","/examples/electrical/planner/")]

def head(title, desc, canon, extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d1117">
<title>{title} | {BRAND} — fictional electrical concept</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/arcford.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional concept)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="disclosure"><b>Fictional concept</b> · {DISC}</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/">{BOLT}<span><b>Arcford</b><small>electric · est. 2016 (fictional)</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">""" + "".join(
 f'<a href="{h}">{t}</a>' for t,h in NAV) + f'<a class="cta" href="{BASE}/contact/">Plan a visit</a></nav></div></header><main id="main">'

FOOT_LINKS = ["residential","commercial","panels","inspections","repairs","lighting","outdoor","ev","smart-home","backup","storage","efficiency","renovation","maintenance","explorer","projects","process","resources","areas","about","faq","planner","dispatch","calculator","contact"]

def foot():
    links = " ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT_LINKS)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. Educational only — not an electrician, not advice. Never touch energized equipment; in danger call 911.</span><nav aria-label="All Arcford pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""

def hero_std(kicker, title, lede, cta1, cta1href, cta2=None, cta2href=None):
    c2 = f'<a class="btn ghost" href="{cta2href}">{cta2}</a>' if cta2 else ''
    return f"""<div class="hero-dark"><div class="wrap"><div style="padding:56px 0 48px;max-width:900px">
<p class="kicker">{kicker}</p><h1>{title}</h1><p class="lede">{lede}</p>
<div class="actions"><a class="btn" href="{cta1href}">{cta1}</a>{c2}</div></div></div></div>"""

NET_JS = r"""
<script>(function(){
var cv=document.getElementById('net-cv');if(!cv)return;
var ctx=cv.getContext('2d');var W,H;function size(){var r=cv.getBoundingClientRect();W=cv.width=r.width*2;H=cv.height=680;}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var nodes={supply:{x:.08,y:.5},panel:{x:.3,y:.5},light:{x:.55,y:.22},appl:{x:.55,y:.5},hvac:{x:.55,y:.78},ev:{x:.8,y:.3},batt:{x:.8,y:.62},solar:{x:.8,y:.88}};
var info={supply:['Utility supply','Conceptual service entry. An inspection page explains what a professional checks before any work.'],panel:['Service panel','The distribution heart. Panel upgrades are planned by licensed electricians after an on-site assessment.'],light:['Lighting','Ambient, accent and task layers. Try the lighting studio for a conceptual visualization.'],appl:['Appliances','Large loads live on dedicated circuits — a professional verifies capacity on site.'],hvac:['HVAC','Heating and cooling are major electrical loads; coordination matters in renovations.'],ev:['EV charging','Level 1 vs Level 2 concepts, usage patterns and a cost estimator live on the EV page.'],batt:['Battery storage','Stored energy concepts for outages and time-of-use — see the storage page.'],solar:['Solar (optional)','Daytime generation concept that can pair with storage. Sizing requires a professional assessment.']};
var pulses=[];for(var i=0;i<26;i++)pulses.push({e:i%8,t:Math.random()});
var edges=[['supply','panel'],['panel','light'],['panel','appl'],['panel','hvac'],['panel','ev'],['panel','batt'],['batt','ev'],['solar','batt']];
var keys=Object.keys(nodes);var cur='panel';var running=true;var t=0;
function pos(n){return{x:nodes[n].x*W,y:nodes[n].y*H};}
function draw(){t+=.008;ctx.clearRect(0,0,W,H);
ctx.lineWidth=3;edges.forEach(function(e,i){var a=pos(e[0]),b=pos(e[1]);
var g=ctx.createLinearGradient(a.x,a.y,b.x,b.y);g.addColorStop(0,'#2f7bff');g.addColorStop(1,'#7dd3fc');
ctx.strokeStyle='#22334d';ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();
if(running){var p=(t+(i*.13))%1;var x=a.x+(b.x-a.x)*p,y=a.y+(b.y-a.y)*p;
ctx.fillStyle='#c8f04a';ctx.beginPath();ctx.arc(x,y,7,0,7);ctx.fill();
ctx.fillStyle='#c8f04a33';ctx.beginPath();ctx.arc(x,y,16,0,7);ctx.fill();}});
keys.forEach(function(k){var p=pos(k);ctx.beginPath();ctx.arc(p.x,p.y,k===cur?20:14,0,7);
ctx.fillStyle=k===cur?'#c8f04a':'#101826';ctx.fill();ctx.lineWidth=3;ctx.strokeStyle=k===cur?'#c8f04a':'#7dd3fc';ctx.stroke();});
requestAnimationFrame(draw);}
var note=document.getElementById('net-note');
function pick(k){cur=k;note.innerHTML='<b>'+info[k][0]+'</b> — '+info[k][1];
document.querySelectorAll('.nodebar button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.n===k));});}
document.querySelectorAll('.nodebar button').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.n);});});
var io=new IntersectionObserver(function(es){running=es[0].isIntersecting&&!reduce&&!document.hidden;},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){running=!document.hidden&&!reduce;});
if(reduce){running=false;}
pick('panel');draw();window.__netPick=pick;})();</script>
"""

def net_block(compact=False):
    btns = "".join(f'<button data-n="{k}" aria-pressed="false" type="button">{l}</button>' for k,l in
      [("supply","Supply"),("panel","Panel"),("light","Lighting"),("appl","Appliances"),("hvac","HVAC"),("ev","EV"),("batt","Battery"),("solar","Solar")])
    return f"""<div class="net-shell" role="group" aria-label="Living Energy Network — conceptual interactive diagram">
<canvas id="net-cv" role="img" aria-label="Animated conceptual energy network showing supply, panel, lighting, appliances, HVAC, EV charging, battery and optional solar"></canvas>
<div class="nodebar" role="group" aria-label="Choose a system element">{btns}</div>
<p class="net-note" id="net-note" aria-live="polite"></p>
<p style="font-size:11.5px;color:#9fb2cc;margin:6px 0 0">Conceptual illustration only — not a wiring diagram, load calculation or installation guide. Reduced-motion and offscreen pausing built in.</p></div>"""

PAGES = {}
def page(slug, title, desc, body, canon=None):
    PAGES[slug] = (title, desc, body, canon or (BASE + "/" if slug=="" else BASE + "/" + slug + "/"))

# ---------- HOME ----------
PAGES[""] = ("Home", "Arcford Electric — a fictional energy-technology electrical services concept with an interactive energy network, lighting studio and EV educator.",
hero_std("Residential · commercial · fictional concept", 'Current, <span class="thin">understood.</span>',
 "Arcford is a fictional electrical studio: one team for panels, lighting, EV charging, backup and smart-home power — explained plainly, planned carefully, never rushed. Nothing here books, diagnoses or dispatches anything real.",
 "Explore the energy network","#network","Plan a visit", BASE+"/contact/") + f"""
<div class="hero-dark" style="padding-bottom:54px"><div class="wrap" id="network">{net_block()}{NET_JS}</div></div>
<section class="block"><div class="wrap" id="services">
<p class="eyebrow">What we explain</p><h2>Every service, plainly scoped.</h2>
<div class="grid3">
<div class="card"><h3>Panels & inspections</h3><p>Capacity, safety checks and what an electrician looks at first.</p><a class="more" href="{BASE}/panels/">Panel upgrades →</a> · <a class="more" href="{BASE}/inspections/">Inspections →</a></div>
<div class="card"><h3>Lighting, indoors & out</h3><p>Layered light you can preview in the conceptual studio.</p><a class="more" href="{BASE}/lighting/">Lighting studio →</a> · <a class="more" href="{BASE}/outdoor/">Outdoor →</a></div>
<div class="card"><h3>EV, storage & backup</h3><p>Charging concepts, batteries and generators — with honest estimators.</p><a class="more" href="{BASE}/ev/">EV explorer →</a> · <a class="more" href="{BASE}/storage/">Storage →</a></div>
<div class="card"><h3>Smart home & efficiency</h3><p>Wiring foundations for automation plus measured efficiency ideas.</p><a class="more" href="{BASE}/smart-home/">Smart home →</a> · <a class="more" href="{BASE}/efficiency/">Efficiency →</a></div>
<div class="card"><h3>Repair & renovation</h3><p>What to do (and not do) when something stops working mid-project.</p><a class="more" href="{BASE}/repairs/">Repairs →</a> · <a class="more" href="{BASE}/renovation/">Renovation →</a></div>
<div class="card"><h3>Care plans & process</h3><p>Maintenance visits, the service process and where we work.</p><a class="more" href="{BASE}/maintenance/">Maintenance →</a> · <a class="more" href="{BASE}/process/">Process →</a></div>
</div></div></section>
<section class="strip"><div class="wrap"><p class="eyebrow" style="color:var(--lime)">Signature · living energy network</p>
<h2>Eight nodes. One system you can read.</h2>
<p style="color:#b9c7dc;max-width:70ch">Supply, panel, lighting, appliances, HVAC, EV, battery and optional solar — select any node for a plain-language explanation. The full explorer adds load-shape concepts and seasonal sketches.</p>
<div class="actions"><a class="btn" href="{BASE}/explorer/">Open the full explorer</a><a class="btn ghost" href="{BASE}/planner/">Start the service planner</a></div></div></section>
<section class="block"><div class="wrap"><p class="eyebrow">Two ways in</p><h2>Homes and facilities, different playbooks.</h2>
<div class="grid2"><div class="card"><h3>Residential</h3><p>Panels, troubleshooting, lighting scenes, EV at home, backup for outages.</p><a class="more" href="{BASE}/residential/">Residential services →</a></div>
<div class="card"><h3>Commercial</h3><p>Tenant improvements, lighting retrofits, fleet charging, maintenance agreements.</p><a class="more" href="{BASE}/commercial/">Commercial services →</a></div></div></div></section>""", BASE+"/")

INFO_PAGES = [
("residential","Residential services","Panels, troubleshooting, lighting, EV, backup and smart-home wiring for fictional homes.",
 [("Everyday electrical, explained","Most home visits fall into five buckets — panels and capacity, something that stopped working, lighting, EV charging, and backup. Each page describes what a professional typically checks, what information helps the first conversation, and what never to touch yourself."),
  ("What helps the first conversation","Age of the home and panel, what changed recently, photos of labels (never open the panel), and whether anything smells hot, sparks or trips repeatedly — that last group routes to safety guidance first."),
  ("Renters and owners","Owners approve panel and wiring work. Renters should route everything through the property manager and never attempt repairs.")],
 [("Panel upgrades",BASE+"/panels/"),("Repair help",BASE+"/repairs/"),("EV at home",BASE+"/ev/")]),
("commercial","Commercial services","Tenant improvements, lighting retrofits, fleet EV, maintenance agreements for fictional facilities.",
 [("Facilities think in uptime","Commercial work is scheduled around operations: phased panel work, after-hours lighting retrofits, load planning for new equipment, and documented maintenance that keeps inspectors and insurers satisfied."),
  ("What a walkthrough covers","Panel schedules, lighting zones, critical loads, EV fleet plans, generator and storage goals, and the maintenance cadence the building needs."),
  ("Agreements, not surprises","Facilities choose planned maintenance over emergency calls. The maintenance page sketches what a cadence covers.")],
 [("Maintenance agreements",BASE+"/maintenance/"),("Process",BASE+"/process/"),("Service areas",BASE+"/areas/")]),
("panels","Electrical panel upgrades","What a service panel does, when pros recommend replacement, and how upgrades are planned.",
 [("The panel is the heart","Every circuit starts here. Breakers protect wires — not people, not equipment. A panel earns replacement when it is full, damaged, obsolete, or cannot safely carry what the building now needs."),
  ("Signals a professional checks","Frequent tripping, warmth or scorch marks near the panel (do not touch — see safety guidance), flicker across many rooms, fuses instead of breakers, or a coming load like EV charging or an addition."),
  ("How an upgrade is planned","On-site assessment, utility coordination, permit and inspection, scheduled outage window, labeled schedule afterward. Only licensed electricians do this work.")],
 [("Book an inspection",BASE+"/inspections/"),("EV load planning",BASE+"/ev/")]),
("inspections","Electrical inspections","What a home or facility inspection covers and how to prepare for one.",
 [("An inspection is a survey, not a repair","A professional walks the service entry, panel, grounding, visible wiring, devices, detectors and major loads, then reports findings in priority order: safety first, then capacity, then convenience."),
  ("How to prepare","Clear access to the panel, list symptoms with dates, note recent renovations, and have utility bills handy if efficiency is in scope."),
  ("After the report","Safety items first, then capacity for planned loads, then wishlist lighting and convenience. The planner turns findings into a structured request.")],
 [("Start the planner",BASE+"/planner/"),("Common repairs",BASE+"/repairs/")]),
("repairs","Electrical repairs","Triage guidance: what to do, what never to touch, and when to call for help.",
 [("First: make it safe","If you see smoke, flames, sparking, or smell hot plastic: leave the area, call 911 if there is fire, and call the utility emergency line for wires down. Do not touch the panel, water on electrical fire, or damaged cords."),
  ("What you can check safely","One tripped breaker you reset once; a GFCI test button; a lamp in a dead outlet to isolate the problem. If it trips again, stop and call a professional."),
  ("What never to DIY","Opening panels, replacing breakers, splicing in walls, bypassing safety devices, or working in a wet panel area. This page never instructs those steps.")],
 [("Safety planner",BASE+"/planner/"),("Maintenance",BASE+"/maintenance/")]),
("outdoor","Outdoor lighting","Path, patio, security and landscape lighting concepts for fictional exteriors.",
 [("Outside light does three jobs","Wayfinding, gathering and security. Path markers guide feet, warm pools gather people, and shielded downlights deter trespass without glaring at neighbors."),
  ("Built for weather","Exterior fixtures, boxes and connections are rated for wet locations and installed by professionals. Solar path markers are decoration; wired systems do the real work."),
  ("Dark-sky manners","Aim down, warm the color, dim late. Good outdoor lighting respects the street as much as the yard.")],
 [("Lighting studio",BASE+"/lighting/"),("Maintenance",BASE+"/maintenance/")]),
("smart-home","Smart-home infrastructure","Wiring, networking and panel foundations behind reliable automation.",
 [("Automation fails at the wiring layer","Smart switches need neutrals, hubs need clean power and coverage, cameras need weatherproof feeds. A retrofit survey maps all three before any device is bought."),
  ("Start with infrastructure","Panel space, neutral conductors, network drops and a UPS for the rack. Devices come last and can change without rewiring."),
  ("Privacy and control","Local control where possible, documented passwords, guest networks. Convenience should never outrun understanding.")],
 [("Efficiency",BASE+"/efficiency/"),("Renovation wiring",BASE+"/renovation/")]),
("backup","Backup power","Generator concepts for outages: portable, standby and what sizing really involves.",
 [("Three outage strategies","Ride through briefly (battery, see storage), run essentials for days (standby generator), or minimal portable power with strict safety rules."),
  ("Generator safety is non-negotiable","Never run a generator indoors or in a garage, never backfeed through an outlet, and only operate professionally installed transfer equipment. Carbon monoxide kills quietly."),
  ("Sizing is professional work","Essential circuits, fuel choice, noise and permits all shape the answer. This page explains the questions, never the answer.")],
 [("Battery storage",BASE+"/storage/"),("Maintenance",BASE+"/maintenance/")]),
("storage","Battery storage","How home and small-commercial batteries work, conceptually, with and without solar.",
 [("What a battery buys","Minutes-to-hours of chosen circuits, quiet backup without fuel, and time-of-use arbitrage where rates allow. Not whole-home indefinite power."),
  ("Pairing with solar","Daytime generation charges the battery; the battery carries the evening. Sizing either side requires a professional site assessment."),
  ("Care and lifespan","Cool locations, documented maintenance, monitoring alerts. The maintenance page sketches a cadence.")],
 [("Backup power",BASE+"/backup/"),("Efficiency",BASE+"/efficiency/")]),
("efficiency","Energy efficiency","Measured ways to use less: lighting, controls, loads and rates.",
 [("Efficiency is measured, not promised","LED retrofits, dimming, occupancy and daylight controls, and shifting flexible loads off peak rates. Savings depend on behavior and tariffs — this site estimates nothing as a guarantee."),
  ("The order that pays","First measure (bills and a walkthrough), then lighting and controls, then major loads, then generation and storage."),
  ("What to skip","Any device promising miraculous bill cuts, and any rewiring sold door-to-door without assessment.")],
 [("Lighting",BASE+"/lighting/"),("Resources",BASE+"/resources/")]),
("renovation","Renovation & construction","Electrical scope for remodels, additions and tenant improvements.",
 [("Rough-in decides everything","Device locations, circuit homeruns, lighting zones and panel capacity get set before drywall. Changes after paint cost multiples."),
  ("The sequence","Design review, load check, permit, rough-in, inspection, trim, final. Each inspection gates the next trade."),
  ("Living through it","Phased power, labeled temporary circuits, dust protection for devices. The process page shows the whole journey.")],
 [("Process",BASE+"/process/"),("Commercial",BASE+"/commercial/")]),
("maintenance","Preventive maintenance","Seasonal checks and care plans that keep fictional systems safe and documented.",
 [("Maintenance is documentation plus eyes","Torque checks, thermal scans and detector tests by professionals; filter and lamp schedules you can follow; one labeled panel schedule everyone can read."),
  ("A sample cadence","Spring: exterior and GFCI checks. Summer: cooling loads and surge protection. Fall: heating, detectors, backup readiness. Winter: lighting scenes and storm readiness."),
  ("Care plans","The dispatch simulation shows how a request becomes a scheduled visit with requirements and follow-up.")],
 [("Dispatch simulation",BASE+"/dispatch/"),("Inspections",BASE+"/inspections/")]),
("projects","Project portfolio","Six fictional project studies showing range — every image an original conceptual illustration.",
 [("Studies, not claims","Each study is labeled fictional with the questions it explores. No addresses, no clients, no outcomes promised."),
  ("Reading a study","Scope, constraints, lighting approach, energy moves and what the owner learned. Use them to brief your own project.")],
 [("Individual studies",BASE+"/projects/study/"),("Process",BASE+"/process/")]),
("process","Service process","From first call to follow-up: how a careful electrical visit runs.",
 [("Five steps","1 Discovery — what changed and what matters. 2 Assessment — on-site survey. 3 Estimate — scoped options. 4 Work — permitted, inspected. 5 Follow-up — labeled, documented, reviewed."),
  ("Your part","Clear access, honest symptom history, decisions on finish options. Our part: shoe covers, testing, cleanup, labels."),
  ("After the visit","Panel schedule updated, test records left, maintenance suggestions dated. The dispatch page simulates the whole flow.")],
 [("Dispatch simulation",BASE+"/dispatch/"),("FAQ",BASE+"/faq/")]),
("resources","Customer resources","Glossaries, checklists and reading for curious owners — educational only.",
 [("The 60-second glossary","Amps measure flow, volts measure pressure, watts measure work. Breakers protect wires. GFCIs protect people near water. AFCIs watch for arcing. Surge devices sacrifice themselves for your gear."),
  ("Checklists","Inspection prep, outage kit, renovation rough-in questions, EV readiness questions. Print them, bring them, argue with them."),
  ("Further reading","Utility safety pages, detector manufacturers, and your local permit office — linked conceptually, verified locally.")],
 [("FAQ",BASE+"/faq/"),("Efficiency",BASE+"/efficiency/")]),
("areas","Service areas","Fictional coverage map and what determines whether a visit fits.",
 [("Where the vans go (fictionally)","Agave Flats core, Copper Mesa, Rio Seco and the tech corridor — plus commercial routes along the interstate. Every area is illustrative."),
  ("What affects scheduling","Distance, parking and access, permit jurisdiction, utility territory and outage-window constraints."),
  ("Outside the map","Call anyway in the fiction: phased commercial work travels further than a single outlet repair.")],
 [("Contact",BASE+"/contact/"),("Commercial",BASE+"/commercial/")]),
("about","About Arcford","A fictional studio story: how an energy-technology electrician would talk and work.",
 [("Why fictional, why specific","Demonstration sites fail when they hedge. Arcford commits: graphite and signal color, spec-sheet honesty, lighting you can preview, math you can inspect — all wrapped in disclosures that nothing here is real."),
  ("How we would work","Assess before promising, label everything, photograph panels, leave schedules, follow up in writing. The process page is the behavior contract."),
  ("The team (fictional)","A residential lead, a commercial lead, a lighting designer and a dispatcher — roles, not people. No names, no faces, no invented credentials.")],
 [("Process",BASE+"/process/"),("FAQ",BASE+"/faq/")]),
("faq","FAQ","Honest answers with boundaries: safety, scope, scheduling and what this site never does.",
 [("Emergencies","Smoke, fire, sparking, shock or hot plastic smell: leave, call 911 for fire, call the utility for wires down. This site is never an emergency service."),
  ("Quotes and booking","This demonstration gives no quotes and books nothing. Real work starts with an on-site assessment and a written estimate."),
  ("DIY boundaries","Reset a tripped breaker once, test a GFCI, try a lamp in a dead outlet. Everything past that is professional work.")],
 [("Repairs",BASE+"/repairs/"),("Contact",BASE+"/contact/")]),
("contact","Consultation & contact","A synthetic request form: what happens next, response windows, and what never happens here.",
 [("What this form does","Validates a structured request in the page, shows a review summary, and files it locally as a simulation. Nothing leaves the browser; nobody is dispatched."),
  ("What a real first visit covers","Symptom history, panel and access survey, options with trade-offs, written estimate. Expect 60–90 minutes for residential."),
  ("Prefer the guided path","The planner asks smarter questions; dispatch shows both sides of the counter.")],
 [("Planner",BASE+"/planner/"),("Dispatch",BASE+"/dispatch/")]),
]
for slug,title,desc,sections,links in INFO_PAGES:
    body = hero_std("Arcford Electric · fictional concept", title, desc, "Start the planner", BASE+"/planner/", "All services", BASE+"/#services")
    for h,p in sections:
        body += f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:72ch">{p}</p></div></section>'
    body += f'<section class="block"><div class="wrap"><div class="grid2">' + "".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links) + '</div></div></section>'
    page(slug,title,desc,body)

# keep residential/commercial etc already generated; remove accidental dupes none.
