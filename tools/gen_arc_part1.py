#!/usr/bin/env python3
"""Maquette architecture studio (OMEGA X 17) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/architecture")
BASE = "/examples/architecture"
IMG = "/assets/omega/maquette"
BRAND = "Maquette"
CSS = r"""
:root{--paper:#faf9f6;--ink:#111110;--gray:#8b8b86;--line:#d8d5cc;--card:#ffffff;--accent:#d94f1e;--accent-d:#a83608;--blue:#1e3fae;
--sans:Helvetica,Arial,sans-serif;--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;--serif:Georgia,serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.65}
.skip{position:absolute;left:-999px;top:0;background:var(--accent);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.rule-bar{background:var(--ink);color:#e8e4d8;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.24em;padding:9px 10px;text-transform:uppercase}
.rule-bar b{color:#ff7a3c}
.topbar{background:var(--paper);border-bottom:3px solid var(--ink)}
.topbar-in{max-width:1400px;margin:auto;padding:14px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .wm{font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase}
.wordmark .wm em{font-style:normal;color:var(--accent)}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.26em;color:#5f5b52}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink);text-decoration:none;font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:10px 11px;font-weight:700}
nav.primary a:hover{background:var(--ink);color:#fff}
nav.primary a.cta{background:var(--accent-d);color:#fff;margin-left:8px}
.menu-btn{display:none;background:none;border:2px solid var(--ink);color:var(--ink);width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1400px;margin:auto;padding:0 4%}
section.block{padding:72px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--accent-d)}
h1,h2,h3{line-height:.98;letter-spacing:-.02em;margin:.3em 0;font-weight:800;text-transform:uppercase}
h1{font-size:clamp(52px,9vw,132px)}
h1 em,h2 em{font-style:normal;color:var(--accent)}
h2{font-size:clamp(30px,4.5vw,58px)}
.lede{font-size:18px;max-width:62ch;color:#3c3833}
.btn{display:inline-block;background:var(--ink);color:#fff;font-weight:800;padding:15px 22px;text-decoration:none;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;border:0;cursor:pointer}
.btn.acc{background:var(--accent-d);color:#fff}.btn.line{background:transparent;color:var(--ink);border:2px solid var(--ink)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.exhibit{display:grid;grid-template-columns:1fr 1fr;gap:0;border:3px solid var(--ink);background:var(--card)}
.exhibit>div{padding:34px;border-right:1px solid var(--line)}
.exhibit>div:last-child{border-right:0}
.exhibit .pno{font-family:var(--mono);font-size:11px;color:var(--accent-d);letter-spacing:.2em}
.exhibit h3{font-size:24px}
.exhibit p{font-size:14.5px;color:#4a443c}
.exhibit a{color:var(--accent-d);font-weight:800;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.grid2>*{min-width:0}
.card{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--ink);padding:26px}
.card.acc-top{border-top-color:var(--accent)}
.card h3{font-size:22px;margin:.2em 0}
.card p{font-size:14.5px;color:#4a443c}
.card a.more{color:var(--accent-d);font-weight:800;font-size:13px}
img.frame{width:100%;display:block;border:3px solid var(--ink);max-width:100%}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;color:#6f6a5e;text-transform:uppercase;margin-top:8px}
.plist{display:grid;gap:0;border:3px solid var(--ink);background:var(--card)}
.prow{display:grid;grid-template-columns:90px 1fr auto;gap:18px;align-items:center;padding:20px 24px;border-bottom:1px solid var(--line)}
.prow:last-child{border-bottom:0}
.prow .pno{font-family:var(--mono);color:var(--accent-d);font-size:13px}
.prow h3{font-size:20px;margin:0}
.prow p{font-size:13px;color:#4a443c;margin:4px 0 0}
.prow a{font-weight:800;font-size:13px;color:var(--ink);white-space:nowrap}
table.spec{width:100%;border-collapse:collapse;background:#fff;font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--ink);padding:9px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:#fff;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:400}
.twrap{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#e8e4d8;padding:18px;overflow:auto;white-space:pre-wrap}
form.sim{background:#fff;border:2px solid var(--ink);padding:24px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:800;font-size:12.5px;letter-spacing:.04em;display:grid;gap:6px;text-transform:uppercase}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:2px solid var(--ink);background:#fff;color:var(--ink);width:100%}
fieldset{border:2px solid var(--ink);padding:20px;background:#fff}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--accent-d);padding:0 10px;background:#fff}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#fff8ec;border:2px solid #a86a00;color:#6b4400;padding:16px;font-size:14px}
.alert-ok{background:#eef7e8;border:2px solid #2e7d32;color:#1b4d1e;padding:16px;font-size:14px}
footer.site{background:var(--ink);color:#b9b4a6;padding:36px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#e8e4d8}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:2px solid var(--ink);background:#fff;padding:10px 14px;font-size:12px;font-weight:800;letter-spacing:.04em;cursor:pointer;text-transform:uppercase}
.pills button[aria-pressed="true"]{background:var(--ink);color:#fff}
.pills.acc button[aria-pressed="true"]{background:var(--accent-d);border-color:var(--accent-d);color:#fff}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#e8e4d8;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--accent)}
.glview{width:100%;height:440px;display:block;background:#1a1a19;border:3px solid var(--ink);touch-action:none}
.gl-fallback{display:none;width:100%;border:3px solid var(--ink);background:#fff;padding:30px}
@media(max-width:900px){.exhibit{grid-template-columns:1fr}.exhibit>div{border-right:0;border-bottom:1px solid var(--line)}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}.prow{grid-template-columns:60px 1fr}nav.primary{display:none;position:absolute;top:118px;left:0;right:0;background:var(--paper);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:3px solid var(--ink)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:48px 0}}
@media(max-width:520px){.wordmark small{display:none}.wordmark .wm{font-size:18px}.topbar-in{gap:10px}.prow{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Models",BASE+"/models/"),("Archive",BASE+"/archive/"),("Studio",BASE+"/studio/"),("Journal",BASE+"/research/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#111110">
<title>{title} | {BRAND} — fictional architecture studio</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/maquette.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="rule-bar"><b>N°17 — fictional studio</b> · no real buildings, clients, licenses or commissions</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><rect x="6" y="6" width="28" height="28" fill="none" stroke="#111110" stroke-width="3"/><rect x="14" y="14" width="12" height="12" fill="#d94f1e"/></svg><span><span class="wm">ma<em>quette</em></span><small>architecture · fictional</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/consultation/">Consult</a></nav></div></header><main id="main">'
FOOT=["philosophy","practice","residential","commercial","cultural","interiors","reuse","urban","research","archive","studies","models","drawings","materials","explorer","daylight","process","feasibility","consultation","scope","journal","studio","desk","calculator","faq","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. All buildings, models, staff and projects are invented studies — never real commissions, clients or credentials.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("philosophy","Studio philosophy","Massing before material, section before render — a fictional practice stated plainly.",
 [("The manifesto, briefly","Buildings are arguments about living. Ours argue for daylight, honest structure, rooms that end well and details that forgive."),
 ("What fiction allows","Invented sites, invented clients, real questions. The drawings are studies; the curiosity is genuine.")],
 [("Practice",BASE+"/practice/"),("Research",BASE+"/research/")],"model.jpg","White card study model — fictional"),
("practice","Architectural practice","How a fictional studio runs: phases, drawings, reviews and honest paperwork.",
 [("Phases, plainly","Concept, development, documentation — each with drawings, decisions and a review that can still change things."),
 ("Paperwork as design","Scopes, milestones and checklists are part of the work. The desk page runs the simulation.")],
 [("Process",BASE+"/process/"),("Desk",BASE+"/desk/")],"drawings.jpg","Drawing study — fictional"),
("residential","Residential architecture","Houses as arguments: light, section, threshold — studied through one fictional concrete dwelling.",
 [("The concrete house","One sculptural residence carries the residential story: massing, courtyard, stair, material."),
 ("Houses, honestly","Every image a labeled study; every dimension fictional; no completions claimed.")],
 [("Concrete house",BASE+"/studies/concrete-house/"),("Materials",BASE+"/materials/")],"concrete-house.jpg","Concrete residence — fictional study"),
("commercial","Commercial architecture","Workplaces with daylight and dignity — one fictional timber building makes the case.",
 [("The timber works","Daylit floors, honest structure, courtyard air — commerce without the glass-box cliché."),
 ("Measured claims only","No performance promises, no certifications, no tenants. Form, light and material.")],
 [("Timber workplace",BASE+"/studies/timber-works/"),("Urban",BASE+"/urban/")],"commercial.jpg","Workplace study — fictional"),
("cultural","Cultural architecture","A pavilion for looking slowly: one fictional cultural building, inside and out.",
 [("The pavilion","Lattice roof, glass room, water court — public space that photographs itself."),
 ("Culture, fictionally","No institution, no opening date, no visitors counted. Just the building, studying light.")],
 [("Pavilion",BASE+"/studies/pavilion/"),("Daylight",BASE+"/daylight/")],"pavilion.jpg","Cultural pavilion — fictional study"),
("interiors","Interior architecture","Rooms that end well: one double-height interior studied for proportion and light.",
 [("Proportion first","Volume, aperture, surface — interiors composed like the buildings outside them."),
 ("Furnished fictionally","Styling suggests scale; nothing is specified, sold or promised.")],
 [("Adaptive reuse",BASE+"/reuse/"),("Materials",BASE+"/materials/")],"interior.jpg","Interior volume — fictional study"),
("reuse","Adaptive reuse","Old bones, new questions: a brick-and-steel hall reimagined without erasing itself.",
 [("Read the building","Structure kept, scars kept, new insertions clearly new — honesty in section."),
 ("Reuse, responsibly","No structural claims, no code clearances. Concepts that respect what stands.")],
 [("Reuse study",BASE+"/studies/adaptive/"),("Feasibility",BASE+"/feasibility/")],"reuse.jpg","Hall conversion — fictional study"),
("urban","Urban design concepts","Blocks, courts and streets: figure-ground thinking for fictional city fabric.",
 [("The court block","Perimeter rooms around shared courts — density with daylight and air."),
 ("Concepts, not plans","No zoning claims, no approvals, no traffic studies. Urban ideas at diagram scale.")],
 [("Explorer",BASE+"/explorer/"),("Research",BASE+"/research/")],"urban.jpg","Street context — fictional study"),
("research","Design research","Questions the studio asks itself: light, massing, material, threshold — documented openly.",
 [("Research areas","Daylight behavior, courtyard microclimates, timber spans, reuse diagnostics — each with a lab page or a journal entry."),
 ("Methods","Models, drawings, numbers, doubt. Findings are illustrative, methods are real.")],
 [("Daylight lab",BASE+"/daylight/"),("Journal",BASE+"/journal/")],"material.jpg","Material study — fictional"),
("feasibility","Project feasibility education","What makes a project possible: site, brief, budget, approvals — explained, never decided here.",
 [("Four lenses","Site realities, brief clarity, budget honesty, approval pathways — each a conversation, none a verdict."),
 ("No feasibility findings","This page educates; only qualified professionals with real documents determine feasibility.")],
 [("Consultation",BASE+"/consultation/"),("Scope",BASE+"/scope/")],"facade.jpg","Facade study — fictional"),
("scope","Illustrative service scope","What an architecture engagement can contain — phases, drawings, reviews, priced transparently in fiction.",
 [("The phases","Concept, development, documentation: deliverables listed, decisions gated, reviews real."),
 ("Prices are illustrations","Fee bands demonstrate structure; real fees follow real briefs, in writing.")],
 [("Consultation",BASE+"/consultation/"),("Calculator",BASE+"/calculator/")],"staircase.jpg","Stair study — fictional"),
("journal","Research journal","Short essays from the fictional studio: light notes, massing doubts, material questions.",
 [("From the drawing board","Notes on courtyards, concrete, timber spans and the ethics of the blank page."),
 ("No advice column","General education. Real projects need real professionals, retained properly.")],
 [("Research",BASE+"/research/"),("Archive",BASE+"/archive/")],"atrium.jpg","Light-well study — fictional"),
("studio","Studio information","People (invented), roles, rooms and how the fictional practice spends its days.",
 [("The team, fictionally","Partners, architects, visualizers and coordinators — roles without names, faces or credentials."),
 ("The rooms","Model shop, drawing wall, review table — photographed as studies, staffed by imagination.")],
 [("Desk",BASE+"/desk/"),("Contact",BASE+"/contact/")],"model.jpg","Studio model — fictional"),
("faq","FAQ","Honest boundaries: commissions, credentials, models and what this site never does.",
 [("Is this a real practice?","No. Maquette is a fictional demonstration. No licenses, awards, clients or buildings are real."),
 ("Are the 3D models engineering?","No. Conceptual massing studies — no structural, code or performance claims of any kind.")],
 [("Contact",BASE+"/contact/"),("Models",BASE+"/models/")],"drawings.jpg","Drawing wall — fictional"),
("contact","Contact the (fictional) studio","A synthetic inquiry form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a category, a message and an example reply window, then files a local reference. Nobody receives it."),
 ("Prefer the journey","Archive to consultation to brief is the full simulated path; the desk shows the practice side.")],
 [("Consultation",BASE+"/consultation/"),("FAQ",BASE+"/faq/")],"courtyard.jpg","Court study — fictional"),
]
for slug,title,desc,sections,links,img,alt in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional studio</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p></div></section>'
    body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">Fictional study · commissioned imagery</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
print("PART1 PAGES:",len(PAGES))
