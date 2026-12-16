#!/usr/bin/env python3
"""Sudsworth Cleaning Co. (OMEGA X 16) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/cleaning")
BASE = "/examples/cleaning"
IMG = "/assets/omega/sudsworth"
BRAND = "Sudsworth Cleaning Co."
CSS = r"""
:root{--paper:#fdf6e9;--ink:#20222e;--butter:#ffd23f;--ultra:#2b3fe0;--ultra-d:#1f2ea8;--coral:#ff6b57;--coral-d:#c2432f;--mint:#bfe8c9;--line:#20222e;--card:#ffffff;
--round:"Arial Rounded MT Bold","Helvetica Rounded",Arial,sans-serif;--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.65}
.skip{position:absolute;left:-999px;top:0;background:var(--ultra);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.sticker-bar{background:var(--ink);color:#ffe9a8;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.18em;padding:9px 10px}
.sticker-bar b{color:var(--coral)}
.topbar{background:var(--butter);border-bottom:3px solid var(--ink)}
.topbar-in{max-width:1360px;margin:auto;padding:12px 4%;display:flex;align-items:center;gap:20px}
.wordmark{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .wm{font-family:var(--round);font-weight:900;font-size:25px;letter-spacing:-.01em}
.wordmark .wm em{font-style:normal;background:var(--ultra);color:#fff;border-radius:12px;padding:0 8px}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.24em}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink);text-decoration:none;font-size:12.5px;font-weight:800;padding:10px 11px;border-radius:12px}
nav.primary a:hover{background:var(--ink);color:#fff}
nav.primary a.cta{background:var(--coral-d);color:#fff;margin-left:8px;border:2px solid var(--ink)}
.menu-btn{display:none;background:#fff;border:2px solid var(--ink);color:var(--ink);width:44px;height:44px;border-radius:12px;font-size:20px;cursor:pointer}
.wrap{max-width:1360px;margin:auto;padding:0 4%}
section.block{padding:64px 0}
.kick{display:inline-block;font-family:var(--mono);font-size:11px;letter-spacing:.22em;text-transform:uppercase;background:var(--ink);color:#fff;padding:6px 12px;border-radius:20px}
h1,h2,h3{font-family:var(--round);line-height:1;letter-spacing:-.015em;margin:.35em 0;font-weight:900}
h1{font-size:clamp(46px,7.5vw,108px);text-transform:lowercase}
h1 em,h2 em{font-style:normal;color:var(--ultra)}
h2{font-size:clamp(30px,4.5vw,54px)}
.lede{font-size:18px;max-width:60ch}
.btn{display:inline-block;background:var(--ink);color:#fff;font-weight:900;padding:15px 22px;text-decoration:none;font-size:13px;letter-spacing:.04em;border:0;cursor:pointer;border-radius:16px}
.btn.coral{background:var(--coral-d);color:#fff}.btn.blue{background:var(--ultra-d);color:#fff}.btn.line{background:#fff;color:var(--ink);border:2px solid var(--ink)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:40px;align-items:center;padding:52px 0 56px}
.hero-grid>*{min-width:0}
.badge{display:inline-block;background:var(--ultra);color:#fff;font-family:var(--mono);font-size:11px;letter-spacing:.12em;padding:10px 14px;border-radius:14px;transform:rotate(-3deg);border:2px solid var(--ink)}
.hero-fig{margin:0}.hero-fig img{width:100%;display:block;border:3px solid var(--ink);border-radius:24px;max-width:100%}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;color:#5c5c66;margin-top:8px}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.cards3>div{background:var(--card);border:2px solid var(--ink);border-radius:20px;padding:24px}
.cards3>div:nth-child(1){background:#fff8dd}.cards3>div:nth-child(2){background:#eef0ff}.cards3>div:nth-child(3){background:#ffe9e4}
.cards3 .no{font-family:var(--mono);font-size:11px;color:var(--ultra-d);letter-spacing:.2em}
.cards3 h3{font-size:22px}.cards3 p{font-size:14.5px}
.cards3 a{color:var(--ultra-d);font-weight:800;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid2>*{min-width:0}
.card{background:var(--card);border:2px solid var(--ink);border-radius:20px;padding:24px}
.card.pop{border-top:8px solid var(--coral)}
.card h3{font-size:22px;margin:.2em 0}
.card p{font-size:14.5px;color:#3c3c48}
.card a.more{color:var(--coral-d);font-weight:800;font-size:13px}
img.frame{width:100%;display:block;border:3px solid var(--ink);border-radius:20px;max-width:100%}
table.spec{width:100%;border-collapse:collapse;background:#fff;font-size:14.5px}
table.spec th,table.spec td{border:1.5px solid var(--ink);padding:9px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:#fff;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase}
.twrap{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#ffe9a8;padding:18px;border-radius:16px;overflow:auto;white-space:pre-wrap}
form.sim{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:24px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:800;font-size:12.5px;display:grid;gap:6px}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:2px solid var(--ink);border-radius:12px;background:#fff;color:var(--ink);width:100%}
fieldset{border:2px solid var(--ink);border-radius:16px;padding:20px;background:#fffdf6}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--ultra-d);padding:0 10px;background:#fffdf6}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#fff8ec;border:2px solid #a86a00;color:#6b4400;padding:16px;border-radius:14px;font-size:14px}
.alert-ok{background:#eef7e8;border:2px solid #2e7d32;color:#1b4d1e;padding:16px;border-radius:14px;font-size:14px}
footer.site{background:var(--ink);color:#cfc8e8;padding:34px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#ffe9a8}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--ultra);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:2px solid var(--ink);background:#fff;padding:10px 14px;font-size:12.5px;font-weight:800;cursor:pointer;border-radius:20px}
.pills button[aria-pressed="true"]{background:var(--ink);color:#fff}
.pills.coral button[aria-pressed="true"]{background:var(--coral-d);border-color:var(--coral-d);color:#fff}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#ffe9a8;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-radius:16px;border-left:8px solid var(--coral)}
.bubbles{width:100%;height:220px;display:block;background:linear-gradient(180deg,#2b3fe0,#1f2ea8);border-radius:20px;border:2px solid var(--ink)}
.sweep{position:relative;border:3px solid var(--ink);border-radius:20px;overflow:hidden;height:380px;background:#cfc4a8}
.sweep .dusty,.sweep .cleaned{position:absolute;inset:0;display:grid;place-items:center}
.sweep .dusty{background:linear-gradient(120deg,#b7ab8b,#cfc4a8);color:#6b5f45}
.sweep .cleaned{background:linear-gradient(120deg,#fff8dd,#ffe9a8);color:#20222e}
.sweep .big{font-family:var(--round);font-size:clamp(40px,6vw,84px);font-weight:900}
.marq{overflow:hidden;background:var(--coral);color:#20222e;font-weight:700;border-top:3px solid var(--ink);border-bottom:3px solid var(--ink);font-family:var(--mono);font-size:12px;letter-spacing:.22em;padding:10px 0}
.marq div{display:inline-block;white-space:nowrap;animation:mq 24s linear infinite}
@keyframes mq{to{transform:translateX(-50%)}}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.cards3{grid-template-columns:1fr}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}nav.primary{display:none;position:absolute;top:116px;left:0;right:0;background:var(--butter);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:3px solid var(--ink)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:44px 0}}
@media(max-width:520px){.wordmark small{display:none}.wordmark .wm{font-size:19px}.topbar-in{gap:10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Configure",BASE+"/configurator/"),("Plans",BASE+"/plans/"),("Estimate",BASE+"/estimator/"),("Crew",BASE+"/crew/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffd23f">
<title>{title} | {BRAND} — fictional cleaning co.</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/suds.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="sticker-bar"><b>the good clean</b> · fictional cleaning co. · no real bookings, crews, subscriptions or visits</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="22" r="13" fill="#2b3fe0"/><circle cx="15" cy="18" r="4" fill="#fff"/><circle cx="26" cy="15" r="2.5" fill="#ffd23f"/><circle cx="29" cy="24" r="1.8" fill="#ff6b57"/></svg><span><span class="wm">sud<em>sworth</em></span><small>cleaning co. · fictional</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/booking/">Book a clean</a></nav></div></header><main id="main">'
FOOT=["residential","standard","deep","movein","moveout","apartment","commercial","office","recurring","rental","additions","checklist","configurator","plans","estimator","booking","portal","crew","calculator","process","resources","areas","about","faq","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. Educational only — no real homes, crews, bookings or outcomes.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("residential","Home cleaning, happily","Regular and one-off cleans for fictional homes — scopes, rhythms and honest boundaries.",
 [("What a visit covers","Rooms, kitchen, bathrooms, floors and touch points — scoped per service level, never padded with mystery tasks."),
 ("What never happens","No health claims, no chemical advice, no guaranteed outcomes. Just a clear scope, done well, in fiction.")],
 [("Standard",BASE+"/standard/"),("Deep clean",BASE+"/deep/")],"hero-living.jpg","Sunny living room — fictional study"),
("standard","Standard cleaning","The regular tidy: maintenance-level cleaning for lived-in fictional homes.",
 [("The scope","Dust, vacuum, mop, bathrooms, kitchen surfaces, mirrors, trash — the repeatable routine that keeps a home feeling reset."),
 ("Cadence","Weekly, biweekly or every four weeks — the plans page does the math honestly.")],
 [("Plans",BASE+"/plans/"),("Checklist",BASE+"/checklist/")],"bedroom.jpg","Tidy bedroom — fictional study"),
("deep","Deep cleaning","The full reset: detail work beyond the routine, priced and scoped separately.",
 [("What deep adds","Baseboards, grout lines, inside appliances (example), blinds, vents and buildup zones — the rarely-touched inventory."),
 ("Not magic","Deep cleans reset visible soil; they don't restore damage, remediate hazards or guarantee anything.")],
 [("Estimator",BASE+"/estimator/"),("Additions",BASE+"/additions/")],"bathroom.jpg","Bright bathroom — fictional study"),
("movein","Move-in cleaning","Empty-home detailing before the boxes arrive — fictional freshness, honestly scoped.",
 [("The empty advantage","No furniture means every corner reachable: cabinets, closets, floors, fixtures, all detailed."),
 ("Timing","Book the clean between keys and movers — the booking engine models the window.")],
 [("Booking",BASE+"/booking/"),("Move-out",BASE+"/moveout/")],"kitchen.jpg","Bright kitchen — fictional study"),
("moveout","Move-out cleaning","Leave it lovely: end-of-lease detailing with a checklist landlords respect.",
 [("The checklist","Every surface a walkthrough checks — the room-by-room list is the standard, not an upsell."),
 ("Deposits","No deposit promises made here; just the documented scope a fictional landlord would want.")],
 [("Checklist",BASE+"/checklist/"),("Apartment",BASE+"/apartment/")],"office.jpg","Tidy home office — fictional study"),
("apartment","Apartment cleaning","Small-space expertise: studios to three-beds, fictional freshness per square foot.",
 [("Small but mighty","Compact kitchens, shared halls, storage puzzles — scoped by rooms, not just area."),
 ("Turnover-ready","Between tenants? The rental page models checkout-to-check-in windows.")],
 [("Rental turnover",BASE+"/rental/"),("Estimator",BASE+"/estimator/")],"lifestyle.jpg","Sunlit apartment — fictional study"),
("commercial","Commercial cleaning","Offices and shared spaces kept presentable — plus a synthetic proposal flow for fictional facilities.",
 [("The scope","Lobbies, desks, restrooms, kitchens, trash and floors — scheduled around your hours, never during them."),
 ("Proposals, not promises","The proposal builder below turns scope into a structured brief. Binding quotes happen in person, in writing.")],
 [("Office",BASE+"/office/"),("Estimator",BASE+"/estimator/")],"commercial.jpg","Clean office lobby — fictional study"),
("office","Office cleaning","Desks, meeting rooms and kitchens that welcome Monday — fictional scope, real structure.",
 [("After-hours rhythm","Evening and weekend windows keep workdays untouched; the crew calendar models capacity."),
 ("What offices get","Checklists per zone, restroom cadence, consumable notes — the crew page shows the operations side.")],
 [("Crew",BASE+"/crew/"),("Commercial",BASE+"/commercial/")],"commercial.jpg","Office interior — fictional study"),
("recurring","Recurring home cleaning","The subscription without the trap: pause, skip, reschedule, cancel — all modeled honestly.",
 [("Frequencies that mean things","Weekly (52/yr), biweekly (26/yr), every-four-weeks (13/yr) — never blurred into fake monthlies."),
 ("No dark patterns","Cancel in the same place you joined, in fiction. The plans page proves the math.")],
 [("Plans",BASE+"/plans/"),("Portal",BASE+"/portal/")],"lifestyle.jpg","Kept home — fictional study"),
("rental","Turnover cleaning","Checkout-to-check-in sprints for fictional short-term rentals — windows, linens, restock.",
 [("The window","Checkout to check-in minus travel and inspection: the demo flags impossible turnarounds honestly."),
 ("Checklist discipline","Rooms, linen, restock, observations — crew-assigned, status-tracked, escalated when short.")],
 [("Crew",BASE+"/crew/"),("Booking",BASE+"/booking/")],"bedroom.jpg","Turnover-ready bedroom — fictional study"),
("additions","Optional additions","Extras with honest prices and durations — inside oven, fridge, laundry, windows (example).",
 [("Priced separately","Each addition shows illustrative price and minutes; the estimator adds them without double-counting the base."),
 ("Never required","Additions are offered, never presumed. The booking review lists exactly what was chosen.")],
 [("Estimator",BASE+"/estimator/"),("Booking",BASE+"/booking/")],"supplies.jpg","Supply flatlay — fictional study"),
("process","Service process","From configuration to follow-up: how a careful fictional visit runs.",
 [("Five stages","1 Configure — rooms and scope. 2 Estimate — visible math. 3 Book — crew-checked. 4 Visit — checklist-led. 5 Follow-up — notes, rebook."),
 ("Your part","Access, priorities, honesty about pets and clutter. Our part: the checklist, the time, the reset.")],
 [("Crew",BASE+"/crew/"),("FAQ",BASE+"/faq/")],"equipment.jpg","Crew caddy — fictional study"),
("resources","Cleaning resources","Plain-language guides: frequencies, supplies, move checklists — educational, never prescriptive.",
 [("No chemical advice","We never instruct mixing products or handling hazards. Specialist needs go to qualified assessors."),
 ("Guides, not guarantees","Frequencies are starting points; your home and crew decide the rest.")],
 [("FAQ",BASE+"/faq/"),("Checklist",BASE+"/checklist/")],"texture.jpg","Stone surface with beads — fictional study"),
("areas","Service areas","Fictional zones, honest capacity: where the (invented) crews go.",
 [("Zones, not promises","Three fictional zones with crew counts; availability decides, not the map."),
 ("Outside the lines","Edge cases get a conversation, not an automatic no — in fiction.")],
 [("Booking",BASE+"/booking/"),("Contact",BASE+"/contact/")],"lifestyle.jpg","Neighborhood light — fictional study"),
("about","About the (fictional) co.","A consumer brand that exists to demonstrate: expressive design, honest math, invented people.",
 [("Fictional, specifically","Every home, crew member, price and review-free claim is invented. Resemblance to real companies is unintentional."),
 ("How we would work","Scope before price, checklist before visit, pause before pressure. The process page is the behavior contract.")],
 [("Process",BASE+"/process/"),("FAQ",BASE+"/faq/")],"hero-living.jpg","Brand home — fictional study"),
("faq","FAQ","Honest boundaries: bookings, prices, frequencies and what this site never does.",
 [("Is this a real service?","No. Sudsworth is a fictional demonstration. No bookings, charges, visits or subscriptions are real."),
 ("Will my home look like the photos?","The campaign images inspire; they never promise. Real homes vary; real crews assess.")],
 [("Contact",BASE+"/contact/"),("Plans",BASE+"/plans/")],"texture.jpg","Beaded stone — fictional study"),
("contact","Contact the (fictional) co.","A synthetic contact form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a topic, a message and an example reply window, then files a local reference. Nobody receives it."),
 ("Prefer the journey","The configurator plus booking is the full simulated path; the crew page shows the business side.")],
 [("Booking",BASE+"/booking/"),("FAQ",BASE+"/faq/")],"product.jpg","Bottle mockups — fictional study"),
]
for slug,title,desc,sections,links,img,alt in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional co.</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p></div></section>'
    body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">Fictional study · commissioned imagery</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
BUBBLE_JS = r"""
<script>(function(){document.querySelectorAll('canvas.bubbles').forEach(function(cv){var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,2);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var run=!reduce;
var bs=[];for(var i=0;i<34;i++)bs.push({x:Math.random(),y:Math.random(),r:3+Math.random()*14,v:.0006+Math.random()*.0016,w:Math.random()*7});
function draw(){ctx.clearRect(0,0,W,H);bs.forEach(function(b){b.y-=b.v;if(b.y<-.05){b.y=1.05;b.x=Math.random();}
var x=b.x*W+Math.sin(Date.now()/1400+b.w)*12,y=b.y*H;
ctx.beginPath();ctx.arc(x,y,b.r,0,7);ctx.fillStyle='#ffffff22';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#ffffffaa';ctx.stroke();
ctx.beginPath();ctx.arc(x-b.r*.3,y-b.r*.3,b.r*.22,0,7);ctx.fillStyle='#ffffff88';ctx.fill();});
if(run)requestAnimationFrame(draw);}
cv.addEventListener('click',function(e){var r=cv.getBoundingClientRect();var mx=(e.clientX-r.left)/r.width,my=(e.clientY-r.top)/r.height;
bs.forEach(function(b){var dx=b.x-mx,dy=b.y-my;if(dx*dx+dy*dy<.004)b.y=1.05;});});
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!reduce){if(!run){run=true;draw();}}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden)run=false;else if(!reduce){run=true;draw();}});
draw();});})();</script>"""
print("PART1 PAGES:",len(PAGES))
