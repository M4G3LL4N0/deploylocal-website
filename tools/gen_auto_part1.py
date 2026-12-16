#!/usr/bin/env python3
"""Bore & Stroke Automotive (OMEGA X 14) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/auto-repair")
BASE = "/examples/auto-repair"
IMG = "/assets/omega/borestroke"
BRAND = "Bore & Stroke Automotive"
CSS = r"""
:root{--paper:#f4f1ea;--paper2:#ebe5d6;--ink:#23211c;--ink2:#35322a;--org:#d9531a;--org-d:#a53f0e;
--steel:#5c665f;--line:#d5cdb6;--card:#fffdf7;--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
--cond:"Arial Narrow","Helvetica Neue",Helvetica,Arial,sans-serif;--serif:Georgia,"Times New Roman",serif;
--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.7}
.skip{position:absolute;left:-999px;top:0;background:var(--org);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.specbar{background:var(--ink);color:#d8d2bd;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;padding:9px 10px;text-transform:uppercase}
.specbar b{color:#ff8a4d}
.topbar{background:var(--paper);border-bottom:3px solid var(--ink)}
.topbar-in{max-width:1360px;margin:auto;padding:14px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .wm{font-family:var(--cond);font-weight:800;font-size:24px;letter-spacing:.04em;text-transform:uppercase}
.wordmark .wm em{color:var(--org);font-style:normal}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.26em;color:var(--steel)}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink);text-decoration:none;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;padding:10px 11px;font-weight:700}
nav.primary a:hover{background:var(--ink);color:var(--paper)}
nav.primary a.cta{background:var(--org-d);color:#fff;margin-left:8px}
.menu-btn{display:none;background:none;border:2px solid var(--ink);color:var(--ink);width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1360px;margin:auto;padding:0 4%}
section.block{padding:64px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--org-d)}
h1,h2,h3{font-family:var(--cond);letter-spacing:.01em;line-height:1;text-transform:uppercase;margin:.3em 0;font-weight:800}
h1{font-size:clamp(48px,7.5vw,110px)}
h1 em,h2 em{color:var(--org);font-style:normal}
h2{font-size:clamp(30px,4.5vw,56px)}
.lede{font-size:17.5px;max-width:62ch;color:#3c382d}
.btn{display:inline-block;background:var(--ink);color:var(--paper);font-weight:800;padding:14px 20px;text-decoration:none;font-size:13px;letter-spacing:.05em;text-transform:uppercase;border:0;cursor:pointer}
.btn.org{background:var(--org-d);color:#fff}.btn.line{background:transparent;color:var(--ink);border:2px solid var(--ink)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:40px;align-items:center;padding:52px 0 56px}
.hero-grid>*{min-width:0}
.hero-fig{margin:0}.hero-fig img{width:100%;display:block;border:3px solid var(--ink)}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;color:var(--steel);text-transform:uppercase;margin-top:8px}
.callouts{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:2px solid var(--ink);background:var(--card)}
.callouts>div{padding:24px;border-right:1px solid var(--ink)}
.callouts>div:last-child{border-right:0}
.callouts .no{font-family:var(--mono);font-size:11px;color:var(--org-d);letter-spacing:.2em}
.callouts h3{font-size:21px}.callouts p{font-size:14px;color:#4a4436}
.callouts a{color:var(--org-d);font-weight:800;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--ink);padding:24px}
.card.org-top{border-top-color:var(--org)}
.card h3{font-size:21px;margin:.2em 0}
.card p{font-size:14.5px;color:#4a4436}
.card a.more{color:var(--org-d);font-weight:800;font-size:13px}
img.frame{width:100%;display:block;border:3px solid var(--ink)}
table.spec{width:100%;border-collapse:collapse;background:var(--card);font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--ink);padding:9px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:var(--paper);font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase}
.twrap{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#e8e2cc;padding:18px;overflow:auto;white-space:pre-wrap}
form.sim{background:var(--card);border:2px solid var(--ink);padding:24px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:800;font-size:12.5px;letter-spacing:.04em;display:grid;gap:6px;text-transform:uppercase}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1.5px solid var(--ink);background:#fff;color:var(--ink);width:100%}
fieldset{border:1.5px solid var(--ink);padding:20px;background:#fff}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--org-d);padding:0 10px;background:#fff}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#fff4e8;border:2px solid #a86a00;color:#6b4400;padding:16px;font-size:14px}
.alert-ok{background:#eef7e8;border:2px solid #2e7d32;color:#1b4d1e;padding:16px;font-size:14px}
.alert-danger{background:#fdecec;border:2px solid #b3261e;color:#7a1d1d;padding:16px;font-size:14px}
footer.site{background:var(--ink);color:#b7b09a;padding:34px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#e8e2cc}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--org);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:1.5px solid var(--ink);background:#fff;padding:10px 14px;font-size:12px;font-weight:800;letter-spacing:.04em;cursor:pointer;text-transform:uppercase}
.pills button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.pills.org button[aria-pressed="true"]{background:var(--org);border-color:var(--org);color:#fff}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#e8e2cc;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--org)}
.gears{width:100%;height:280px;display:block;background:var(--ink)}
.sysgrid{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
.syslist{display:grid;gap:8px}
.syslist button{text-align:left;border:1.5px solid var(--ink);background:var(--card);padding:12px 14px;cursor:pointer;font-size:13px}
.syslist button b{display:block;font-family:var(--cond);font-size:16px;text-transform:uppercase}
.syslist button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.syslist button[aria-pressed="true"] small{color:#d8d2bd}
.syslist small{color:var(--steel)}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.callouts{grid-template-columns:1fr}.callouts>div{border-right:0;border-bottom:1px solid var(--ink)}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}.sysgrid{grid-template-columns:1fr}nav.primary{display:none;position:absolute;top:118px;left:0;right:0;background:var(--paper);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:3px solid var(--ink)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:44px 0}}
@media(max-width:520px){.wordmark small{display:none}.wordmark .wm{font-size:19px}.topbar-in{gap:10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Explorer",BASE+"/explorer/"),("Services",BASE+"/repair/"),("Inspect",BASE+"/inspection/"),("Garage",BASE+"/management/"),("Journal",BASE+"/resources/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#23211c">
<title>{title} | {BRAND} — fictional auto repair</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/bore.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="specbar"><b>N°14 — fictional garage</b> · no real repairs, diagnoses, bookings or invoices</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="16" fill="none" stroke="#23211c" stroke-width="3"/><circle cx="20" cy="20" r="5" fill="#d9531a"/><path d="M20 4v8M20 28v8M4 20h8M28 20h8" stroke="#23211c" stroke-width="3"/></svg><span><span class="wm">Bore <em>&</em> Stroke</span><small>automotive · fictional</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/appointment/">Book service</a></nav></div></header><main id="main">'
FOOT=["repair","maintenance","engine","brakes","suspension","transmission","cooling","electrical","diagnostics","fluids","tires","climate","prepurchase","fleet","european","explorer","assembly","motion","inspection","planner","appointment","estimate","management","process","workshop","studies","resources","about","faq","calculator","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. Educational only — not a repair manual, not a diagnosis, never drive a vehicle you suspect is unsafe.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("repair","General automotive repair","Diagnosis-first repair for fictional vehicles: what a good shop checks, how findings become estimates, and what never happens without your approval.",
 [("Repair starts with evidence","Concern, road-test notes where relevant, inspection findings, then an estimate with parts and labor separated. Approval always precedes work in this fictional garage."),
 ("What we never do here","No fault codes read from your description, no safe-to-drive verdicts, no safety-system procedures. Those belong to qualified professionals with the vehicle in front of them.")],
 [("Diagnostics",BASE+"/diagnostics/"),("Estimates",BASE+"/estimate/")]),
("maintenance","Preventive maintenance","Inspection-led maintenance for fictional vehicles — intervals come from manufacturers and condition, never from this page.",
 [("Maintenance is inspection plus schedule","Fluids, filters, belts, tires and brakes wear on different clocks. The planner builds a discussion checklist; the manufacturer and a qualified inspection set the schedule."),
 ("No universal intervals here","Any page promising one number for every car is selling something. This one explains the questions instead.")],
 [("Planner",BASE+"/planner/"),("Fluids",BASE+"/fluids/")]),
("engine","Engine services","How a fictional shop approaches running concerns: symptoms first, evidence before parts, no remote diagnosis.",
 [("Symptoms are clues, not conclusions","Noises, smells, lights and behavior get documented in the appointment intake and investigated on the vehicle — never diagnosed from text."),
 ("Safety escalation","Smoke, fire, major fluid loss or sudden power loss: stop safely, shut down, call for professional help. Never keep driving to 'see if it clears.'")],
 [("Appointment",BASE+"/appointment/"),("Diagnostics",BASE+"/diagnostics/")]),
("brakes","Brake services","Friction, hydraulics and judgment: what an inspection covers and why brakes get conservative language.",
 [("What an inspection covers","Pads, rotors, fluid condition and lines — measured, not guessed. Findings use three honest states: no issue noted, review suggested, priority."),
 ("Brake failure signs","Long pedal, grinding, pull, warning lights: reduce speed safely, stop, professional help. This page never teaches brake repair.")],
 [("Inspection",BASE+"/inspection/"),("Assembly study",BASE+"/assembly/")]),
("suspension","Suspension & steering","Ride, handling and alignment concepts — and why steering looseness gets immediate professional attention.",
 [("What wears","Shocks, bushings, joints, tie rods: inspected for play and leakage, reported plainly."),
 ("Steering warnings","Looseness, wander or clunks: treat as priority, drive minimally, get professional assessment. No DIY steering work is described anywhere here.")],
 [("Tires & alignment",BASE+"/tires/"),("Inspection",BASE+"/inspection/")]),
("transmission","Transmission services","Shifting behavior, fluid condition and the honest limits of remote assessment.",
 [("Behavior first","Slip, flare, harsh engagement get documented as observed behavior. Causes are determined on the vehicle by qualified technicians."),
 ("Fluid and filters","Condition checks and manufacturer-scheduled service where applicable — never flush promises made blind.")],
 [("Fluids",BASE+"/fluids/"),("Appointment",BASE+"/appointment/")]),
("cooling","Cooling systems","Temperature control concepts: what overheating means and the only safe response.",
 [("Overheating protocol","Gauge climbing or steam: stop safely, shut the engine off, do not open the cooling system. Burns happen fast; pressure stays long."),
 ("What service covers","Leak checks, hose and thermostat condition, coolant condition — inspected cold, reported plainly.")],
 [("Inspection",BASE+"/inspection/"),("Engine",BASE+"/engine/")]),
("electrical","Automotive electrical","Battery, charging, starting and lighting concepts for fictional vehicles.",
 [("The usual suspects","Battery age and condition, terminal condition, alternator output, starter behavior — tested with equipment, not guessed from clicks."),
 ("What this page never does","No jump-start theater, no wiring procedures, no high-voltage hybrid/EV system instructions of any kind.")],
 [("Diagnostics",BASE+"/diagnostics/"),("Pre-purchase",BASE+"/prepurchase/")]),
("diagnostics","Vehicle diagnostics","Warning lights and scan tools, explained without pretending a code is a diagnosis.",
 [("A code is a clue","P-codes point at circuits and conditions, not parts. Real diagnosis tests, measures and confirms before anything is replaced."),
 ("What the light means","Steady versus flashing matters enormously; flashing warnings and red lights mean stop and seek help, not research.")],
 [("Explorer",BASE+"/explorer/"),("Appointment",BASE+"/appointment/")]),
("fluids","Oil & fluid services","Lubrication and hydraulics: what gets checked, what gets replaced, and on whose schedule.",
 [("More than oil","Engine oil, transmission fluid, coolant, brake fluid, power steering: different jobs, different clocks, one inspection report."),
 ("Whose interval","The manufacturer's, adjusted by condition and use — documented in your records, not invented on this page.")],
 [("Maintenance",BASE+"/maintenance/"),("Planner",BASE+"/planner/")]),
("tires","Tires & wheel alignment","The only contact patches you have: tread, pressure, age and alignment concepts.",
 [("Tread tells stories","Wear patterns suggest alignment or inflation issues — measured on a rack, confirmed by a technician."),
 ("Age matters too","Rubber ages regardless of tread. Date codes and condition both count in an honest assessment.")],
 [("Suspension",BASE+"/suspension/"),("Pre-purchase",BASE+"/prepurchase/")]),
("climate","Air conditioning","Comfort cooling concepts: what weak AC suggests and what service involves.",
 [("Weak cooling","Performance testing with gauges by qualified technicians — not can-based top-ups as a plan."),
 ("What service covers","Leak detection, pressure testing, component condition, cabin filter. Refrigerant handling is licensed work.")],
 [("Diagnostics",BASE+"/diagnostics/"),("Maintenance",BASE+"/maintenance/")]),
("prepurchase","Pre-purchase inspections","An independent look before money changes hands — what a fictional inspection covers.",
 [("Why independent","Sellers describe; inspectors measure. A structured report with the same three states used throughout this garage."),
 ("What it covers","The full inspection template — brakes, tires, suspension, fluids, cooling, electrical — plus road-test notes where relevant.")],
 [("Inspection",BASE+"/inspection/"),("Appointment",BASE+"/appointment/")]),
("fleet","Fleet services","Uptime thinking for fictional small fleets: scheduling, documentation and priority logic.",
 [("Fleets run on rhythm","Staggered maintenance windows, shared inspection history, one point of contact. Downtime is scheduled, not discovered."),
 ("What fleets get","Priority scheduling windows, consolidated reporting, maintenance cadence per vehicle role.")],
 [("Management",BASE+"/management/"),("Contact",BASE+"/contact/")]),
("european","European vehicle service","Specialist-flavored care concepts for European nameplates — without impersonating any manufacturer.",
 [("What differs","Tighter tolerances, specific fluids, scan-tool depth, documentation discipline. Generic competence plus the right information."),
 ("No badges here","No manufacturer logos, no authorization claims, no proprietary procedures. Independent expertise, honestly bounded.")],
 [("Diagnostics",BASE+"/diagnostics/"),("Workshop",BASE+"/workshop/")]),
("process","Service process","From concern to keys back: how a careful fictional repair visit runs.",
 [("Five stages","1 Intake — documented concern. 2 Inspection — measured findings. 3 Estimate — separated, approvable lines. 4 Repair — authorized work only. 5 Review — findings, records, next watch-items."),
 ("Your part","Honest symptom history, approval decisions, pickup timing. Our part: evidence, communication, documentation.")],
 [("Management",BASE+"/management/"),("FAQ",BASE+"/faq/")]),
("workshop","Workshop & equipment","Bays, lifts, alignment, diagnostics: what a capable fictional shop looks like inside.",
 [("The room","Two-post lifts, alignment rack, diagnostic station, clean teardown bench — photographed as fictional studies, never customer cars."),
 ("Equipment over adjectives","Capability is shown through tooling and process, not claimed through superlatives.")],
 [("Studies",BASE+"/studies/"),("About",BASE+"/about/")]),
("studies","Technical project studies","Six fictional studies showing range — every image a labeled conceptual study.",
 [("Studies, not claims","Each is invented: constraint, scope, what was learned. No customer cars, no outcomes promised."),
 ("Reading a study","Scope, constraints, systems touched, documentation left behind. Brief your own project with them.")],
 [("Explorer",BASE+"/explorer/"),("Process",BASE+"/process/")]),
("resources","Customer resources","Glossaries, checklists and reading for curious owners — educational, never prescriptive.",
 [("The 60-second glossary","Torque turns, tolerance fits, friction stops, pressure cools. Warning lights warn — they never diagnose."),
 ("Checklists","Appointment prep, inspection reading, estimate questions, pickup review. Print them, bring them, argue with them.")],
 [("FAQ",BASE+"/faq/"),("Maintenance",BASE+"/maintenance/")]),
("about","About the (fictional) garage","A technical-publication garage: annotation, evidence, honest estimates, invented people.",
 [("Fictional, specifically","Every vehicle, advisor, technician, price and finding is invented. Resemblance to real shops is unintentional."),
 ("How we would work","Inspect before quoting, separate parts from labor, approve before wrenching, document everything. The process page is the behavior contract.")],
 [("Process",BASE+"/process/"),("Workshop",BASE+"/workshop/")]),
("faq","FAQ","Honest boundaries: safety, diagnosis, quotes and what this site never does.",
 [("Emergencies","Smoke, fire, brake failure, steering loss: stop safely, get professional help. This site is never roadside assistance."),
 ("Quotes and booking","Demonstration estimates only; real work starts with the vehicle in the bay and a written estimate.")],
 [("Appointment",BASE+"/appointment/"),("Contact",BASE+"/contact/")]),
("contact","Contact the (fictional) garage","A synthetic contact form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a topic, a message and an example reply window, then files a local reference. Nothing is received because nothing is sent."),
 ("Prefer the full journey","The appointment engine is the simulated intake; the garage shows the business side.")],
 [("Appointment",BASE+"/appointment/"),("FAQ",BASE+"/faq/")]),
]
IMGMAP={"repair":("hero-bay.jpg","Fictional workshop bay study"),"maintenance":("metal.jpg","Machined metal study — what wears, measured"),"engine":("engine.jpg","Generic engine bay study, badges removed"),"brakes":("brakes.jpg","Disc brake study"),"suspension":("suspension.jpg","Coilover strut study"),"transmission":("transmission.jpg","Gearbox study on a stand"),"cooling":("cooling.jpg","Radiator and fan study"),"electrical":("electrical.jpg","Battery and charging study"),"diagnostics":("diagnostic.jpg","Scan-tool study, generic interface"),"tires":("tires.jpg","Wheel and tire study"),"prepurchase":("underbody.jpg","Underbody study on a lift"),"fleet":("bay2.jpg","Workshop bays study"),"european":("engine.jpg","Engine bay study"),"workshop":("bay2.jpg","Workshop bays study"),"studies":("underbody.jpg","Underbody study"),"about":("hero-bay.jpg","Fictional workshop study")}
for slug,title,desc,sections,links in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional garage</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p><div style="border-top:3px solid var(--ink);margin-top:22px"></div></div></section>'
    if slug in IMGMAP:
        fn,al=IMGMAP[slug]
        body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{fn}" alt="{al} — fictional study"><p class="cap">Fictional study · never a customer vehicle</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
