#!/usr/bin/env python3
"""Wrenbury Pool Co. (OMEGA X 19) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/pool-services")
BASE = "/examples/pool-services"
IMG = "/assets/omega/wrenbury"
BRAND = "Wrenbury Pool Co."
CSS = r"""
:root{--paper:#f6f2e8;--paper2:#efe7d3;--ink:#122b30;--ink2:#1d3f45;--teal:#0e7c7b;--teal-d:#0a5c5b;--brass:#a8823f;--brass-d:#7d5f27;--line:#d9cfb6;--card:#fffdf6;--mut:#5f6e6f;--sea:#e2efea;
--serif:Georgia,"Iowan Old Style","Times New Roman",serif;--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.65}
.skip{position:absolute;left:-999px;top:0;background:var(--ink);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.tick{background:var(--ink);color:#e9e2cf;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;padding:9px 10px;text-transform:uppercase;font-weight:400}
.tick b{color:#fff;font-weight:700}
.topbar{background:var(--paper);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1400px;margin:auto;padding:16px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .wm{font-family:var(--serif);font-weight:400;font-size:26px;letter-spacing:.01em}
.wordmark .wm em{font-style:italic;color:var(--teal-d)}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.26em;color:var(--mut);text-transform:uppercase}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink2);text-decoration:none;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;padding:10px 11px;font-weight:700}
nav.primary a:hover{color:var(--teal-d);text-decoration:underline;text-underline-offset:4px}
nav.primary a.cta{background:var(--teal-d);color:#fff;margin-left:8px;text-decoration:none}
nav.primary a.cta:hover{background:var(--ink)}
.menu-btn{display:none;background:none;border:1.5px solid var(--ink);color:var(--ink);width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1400px;margin:auto;padding:0 4%}
section.block{padding:68px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--teal-d)}
h1,h2,h3{font-family:var(--serif);line-height:1.04;letter-spacing:0;margin:.3em 0;font-weight:400}
h1{font-size:clamp(48px,7.5vw,108px)}
h1 em,h2 em{font-style:italic;color:var(--teal-d)}
h2{font-size:clamp(30px,4.2vw,54px)}
.lede{font-size:18px;max-width:62ch;color:var(--ink2)}
.btn{display:inline-block;background:var(--teal-d);color:#fff;font-weight:700;padding:15px 22px;text-decoration:none;font-size:13px;letter-spacing:.05em;text-transform:uppercase;border:0;cursor:pointer}
.btn:hover{background:var(--ink)}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}
.btn.brass{background:var(--brass-d);color:#fff}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:44px;align-items:center;padding:54px 0 60px}
.hero-grid>*{min-width:0}
.hero-fig{margin:0}
.hero-fig img{width:100%;display:block;border:1px solid var(--line);max-width:100%}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;color:var(--mut);text-transform:uppercase;margin-top:8px}
.rule{border:0;border-top:3px double var(--brass);margin:0}
.lanes{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.lanes>div{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--teal-d);padding:26px}
.lanes>div:nth-child(2){border-top-color:var(--brass)}
.lanes .no{font-family:var(--mono);font-size:11px;color:var(--teal-d);letter-spacing:.2em}
.lanes h3{font-size:23px}.lanes p{font-size:14.5px;color:var(--ink2)}
.lanes a{color:var(--teal-d);font-weight:700;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid2>*{min-width:0}
.card{background:var(--card);border:1px solid var(--line);padding:24px}
.card.teal-top{border-top:4px solid var(--teal-d)}
.card h3{font-size:22px;margin:.2em 0}
.card p{font-size:14.5px;color:var(--ink2)}
.card a.more{color:var(--teal-d);font-weight:700;font-size:13px}
img.frame{width:100%;display:block;border:1px solid var(--line);max-width:100%}
table.spec{width:100%;border-collapse:collapse;background:var(--card);font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:#f6f2e8;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:400}
.twrap{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#cfe4da;padding:18px;overflow:auto;white-space:pre-wrap;border:1px solid var(--ink)}
form.sim{background:var(--card);border:1px solid var(--line);padding:24px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:700;font-size:12.5px;letter-spacing:.04em;display:grid;gap:6px;text-transform:uppercase;color:var(--ink2)}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1.5px solid var(--line);background:#fff;color:var(--ink);width:100%}
select option{color:#111}
fieldset{border:1.5px solid var(--line);padding:20px;background:var(--paper)}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--teal-d);padding:0 10px}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#f7ecd4;border:1px solid var(--brass);color:#5c4a1e;padding:16px;font-size:14px}
.alert-ok{background:#e3f0e6;border:1px solid #4d9e5f;color:#1d4a2a;padding:16px;font-size:14px}
footer.site{background:var(--ink);color:#b9c4c2;padding:36px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#e9e2cf}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:1.5px solid var(--ink2);background:transparent;color:var(--ink);padding:10px 14px;font-size:12px;font-weight:700;letter-spacing:.04em;cursor:pointer;text-transform:uppercase}
.pills button[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#cfe4da;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--brass)}
.vector{width:100%;height:260px;display:block;background:var(--sea);border:1px solid var(--line)}
.sched{display:grid;gap:8px}
.sclass{border:1px solid var(--line);background:var(--card);padding:14px 16px;display:grid;grid-template-columns:1fr auto;gap:10px;align-items:center}
.sclass b{font-family:var(--serif);font-size:19px;font-weight:400}
.sclass small{color:var(--mut);font-family:var(--mono);font-size:11px;display:block}
.sclass .spots{font-family:var(--mono);font-size:12px;color:var(--teal-d)}
.sclass.full{background:#f1ecdc;border-style:dashed}
.sclass .spots.low{color:#a3541e}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.lanes{grid-template-columns:1fr}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}nav.primary{display:none;position:absolute;top:122px;left:0;right:0;background:var(--paper);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:1px solid var(--line)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:48px 0}}
@media(max-width:520px){.wordmark small{display:none}.wordmark .wm{font-size:20px}.topbar-in{gap:10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Services",BASE+"/services/"),("Care plans",BASE+"/plans/"),("Schedule",BASE+"/schedule/"),("Studio",BASE+"/studio/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#122b30">
<title>{title} | {BRAND} — fictional pool studio</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/wrenbury.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="tick"><b>N°19 — fictional studio</b> · no real visits, bookings, chemistry diagnoses or construction</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><rect x="4" y="4" width="32" height="32" fill="none" stroke="#122b30" stroke-width="2"/><path d="M8 24 q4 -4 8 0 t8 0 t8 0" fill="none" stroke="#0a5c5b" stroke-width="2"/><path d="M8 29 q4 -4 8 0 t8 0 t8 0" fill="none" stroke="#a8823f" stroke-width="2"/></svg><span><span class="wm">Wrenbury <em>Pool Co.</em></span><small>pool studio · fictional</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/booking/">Book a visit</a></nav></div></header><main id="main">'
FOOT=["philosophy","services","maintenance","repairs","renovation","construction","equipment","water-care","safety","commercial","gallery","process","studio","lab","discovery","estimator","booking","schedule","plans","portal","desk","calculator","configurator","checklist","sweep","about","faq","contact","resources"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. Every pool, visit, reading and figure is invented — never real service, chemistry advice or construction.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("philosophy","Pool philosophy","Still water, honestly kept — chemistry first, equipment second, promises never.",
 [("The creed, briefly","Clear water is a system, not a product. Circulation, filtration, balance and patience — in that order."),
 ("What fiction allows","Invented pools, invented readings, real structure. Demos never diagnose water, prescribe chemicals or promise outcomes.")],
 [("Services",BASE+"/services/"),("Water care",BASE+"/water-care/")],"ripple.jpg","Still-water surface study"),
("services","Pool services","Weekly care, repairs, renovation and construction — one studio, four disciplines.",
 [("Four disciplines","Maintenance keeps water honest; repairs fix equipment; renovation renews surfaces; construction builds new pools. Each has its own page and its own math."),
 ("Start with discovery","Three questions route you to the right discipline before any visit is discussed.")],
 [("Discovery",BASE+"/discovery/"),("Estimator",BASE+"/estimator/")],"hero-dawn.jpg","Limestone pool at dawn"),
("maintenance","Weekly pool maintenance","A dated visit, a logged reading, a photographed pool — every week, in fiction.",
 [("What a visit includes","Skim, brush, vacuum check, basket empty, chemistry reading, equipment glance — logged with a date, never a shrug."),
 ("Capped routes","Each route holds a fixed number of pools so visits stay unhurried. Booking enforces the cap, even in fiction.")],
 [("Plans",BASE+"/plans/"),("Schedule",BASE+"/schedule/")],"skimmer.jpg","Skimming study"),
("repairs","Pool equipment repairs","Pumps, filters, heaters, lights, automation — diagnosed by structure, quoted before touched.",
 [("Quote first","No part is ordered before a written figure exists. The estimator shows how figures are built."),
 ("No heroics","Leaks near electrics, gas heaters and structural cracks route to licensed specialists — the page says so.")],
 [("Estimator",BASE+"/estimator/"),("Equipment",BASE+"/equipment/")],"equipment.jpg","Equipment pad study"),
("renovation","Pool renovation","Resurface, retile, recoping, redecking — renewing the vessel without moving it.",
 [("Surface honesty","Plaster, pebble and quartz each state lifespan ranges and care needs. No surface is forever."),
 ("Phased work","Waterline tile first, interior second, deck last — the process page orders the disruption.")],
 [("Process",BASE+"/process/"),("Gallery",BASE+"/gallery/")],"tile.jpg","Waterline tile study"),
("construction","Pool construction","New vessels in gunite, fibreglass or vinyl — drawn, permitted and built in order.",
 [("Three shells","Gunite for shapes, fibreglass for speed, vinyl for budget. The studio compares them side by side."),
 ("Permits before diggers","Soil, setback, barrier and drainage checks precede any excavation — even in fiction.")],
 [("Studio",BASE+"/studio/"),("Configurator",BASE+"/configurator/")],"courtyard.jpg","Courtyard pool study"),
("equipment","Equipment guide","Pumps, filters, heaters, chlorinators, covers — what each machine is for, plainly.",
 [("The essentials","Pumps move, filters trap, heaters warm, covers keep. Sizing is illustrative; manuals decide."),
 ("No shopping advice","Descriptions educate; purchases are fictional, maintenance is the staff's.")],
 [("Repairs",BASE+"/repairs/"),("Water care",BASE+"/water-care/")],"equipment.jpg","Pump and filter study"),
("water-care","Water care","Circulation, filtration, balance — the three-legged stool every clear pool stands on.",
 [("Balance before blue","pH, alkalinity and sanitiser ranges are stated as educational bands, never prescriptions for your pool."),
 ("The lab demonstrates","The water lab visualises turnover and balance concepts with invented readings.")],
 [("Lab",BASE+"/lab/"),("Checklist",BASE+"/checklist/")],"testkit.jpg","Water testing study"),
("safety","Pool safety","Barriers, covers, alarms and supervision — layers, never a single device.",
 [("Layers stated","Fencing heights, gate behaviour, cover ratings and alarm types are described as categories to discuss with local authorities."),
 ("No reassurance theater","Nothing here certifies a pool safe. Supervision and local codes decide.")],
 [("Construction",BASE+"/construction/"),("FAQ",BASE+"/faq/")],"cover.jpg","Safety cover study"),
("commercial","Commercial pools","HOA, hotel and club water — logs, redundancy and posted hours, in fiction.",
 [("What differs","Bather loads, log frequency, equipment redundancy and closure thresholds — all stated, all invented."),
 ("Single contact","One desk, one log, one schedule. The desk page runs the simulation.")],
 [("Desk",BASE+"/desk/"),("Schedule",BASE+"/schedule/")],"courtyard.jpg","Hotel courtyard pool study"),
("gallery","Pool gallery","Twelve commissioned frames: one estate, four seasons of light, zero stock.",
 [("One estate, honestly","Every frame studies the same fictional limestone pool in different light and detail."),
 ("Commissioned, not found","Each frame lists its study intent. No before-and-after, no transformations claimed.")],
 [("Studio",BASE+"/studio/"),("Process",BASE+"/process/")],"spillover.jpg","Spa spillover study"),
("process","How work proceeds","Survey, figure, schedule, build, commission, keep — six stages with exits.",
 [("Exits at every stage","Survey can decline, figures can be refused, schedules can pause. The page names each exit."),
 ("Paper before water","Nothing wet happens before the figure is signed — in fiction, a checkbox.")],
 [("Estimator",BASE+"/estimator/"),("Booking",BASE+"/booking/")],"coping.jpg","Coping edge study"),
("about","About the (fictional) studio","A pool studio that exists to demonstrate: calm design, honest math, invented water.",
 [("Fictional, specifically","Every pool, visit, reading and figure is invented. Resemblance to real studios is unintentional."),
 ("How we would run it","Capped routes, logged visits, quoted repairs. The desk page runs the simulation.")],
 [("Process",BASE+"/process/"),("FAQ",BASE+"/faq/")],"hero-dawn.jpg","Dawn pool study"),
("faq","FAQ","Honest boundaries: visits, chemistry, construction questions and what this site never does.",
 [("Is this a real pool company?","No. Wrenbury is a fictional demonstration. No visits, repairs or construction are real."),
 ("Will my pool look like the photos?","The campaign images inspire; they never promise. Real pools need real surveys.")],
 [("Contact",BASE+"/contact/"),("Plans",BASE+"/plans/")],"ripple.jpg","Water texture study"),
("contact","Contact the (fictional) studio","A synthetic inquiry form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a topic, a message and an example reply window, then files a local reference. Nobody receives it."),
 ("Prefer the journey","Discovery to plans to booking is the full simulated path; the desk shows the business side.")],
 [("Booking",BASE+"/booking/"),("FAQ",BASE+"/faq/")],"nocturne.jpg","Dusk pool study"),
("resources","Pool resources","Plain-language guides: turnover, balance bands, seasonal rhythms — educational, never prescriptive.",
 [("No chemical advice","Dosing questions go to qualified professionals with your actual readings, not web pages."),
 ("Guides, not prescriptions","Starting points and definitions; your water and technician write the rest.")],
 [("Lab",BASE+"/lab/"),("FAQ",BASE+"/faq/")],"testkit.jpg","Testing kit study"),
]
for slug,title,desc,sections,links,img,alt in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional studio</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p></div></section>'
    body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">Fictional study · commissioned imagery</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
WATER_JS = r"""
<script>(function(){var cv=document.getElementById('water-cv');if(!cv)return;var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,1.5);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var t=0,run=!reduce;
function line(y,amp,fq,sp,col,lw){ctx.strokeStyle=col;ctx.lineWidth=lw;ctx.beginPath();for(var x=0;x<=W;x+=6){var yy=y+Math.sin(x/W*Math.PI*2*fq+t*sp)*amp+Math.sin(x/W*Math.PI*2*fq*2.7+t*sp*.6)*amp*.4;x===0?ctx.moveTo(x,yy):ctx.lineTo(x,yy);}ctx.stroke();}
function draw(){t+=.02;var g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#e2efea');g.addColorStop(1,'#0a5c5b');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
line(H*.3,7,3,.9,'rgba(255,255,255,.85)',2);line(H*.45,9,2,.7,'rgba(10,92,91,.4)',2);line(H*.6,11,4,1.1,'rgba(255,255,255,.9)',2.2);line(H*.75,8,2.6,.8,'rgba(125,95,39,.55)',2);
if(run)requestAnimationFrame(draw);}
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!reduce){if(!run){run=true;draw();}}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden)run=false;else if(!reduce){run=true;draw();}});
draw();})();</script>"""
print("PART1 PAGES:",len(PAGES))
