#!/usr/bin/env python3
"""OUTPUT Athletics (OMEGA X 18) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/fitness")
BASE = "/examples/fitness"
IMG = "/assets/omega/output"
BRAND = "OUTPUT Athletics"
CSS = r"""
:root{--ink:#101114;--ink2:#1b1d24;--lime:#c6f02e;--lime-d:#7a9a12;--chalk:#f4f3ec;--gray:#8b8d96;--line:#2a2d36;--card:#17181e;--rust:#c2501e;
--cond:"Arial Narrow","Helvetica Neue",Helvetica,Arial,sans-serif;--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--ink);color:var(--chalk);font-family:var(--sans);font-size:16.5px;line-height:1.65}
.skip{position:absolute;left:-999px;top:0;background:var(--lime);color:#101114;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.tick{background:var(--lime);color:#101114;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.2em;padding:9px 10px;text-transform:uppercase;font-weight:700}
.topbar{background:var(--ink);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1400px;margin:auto;padding:14px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:center;gap:12px;text-decoration:none;color:#fff;margin-right:auto}
.wordmark .wm{font-family:var(--cond);font-weight:800;font-size:24px;letter-spacing:.06em;text-transform:uppercase;font-style:italic}
.wordmark .wm em{font-style:normal;background:var(--lime);color:#101114;padding:0 8px;transform:skewX(-8deg);display:inline-block}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.26em;color:var(--gray)}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:#cfd0d8;text-decoration:none;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;padding:10px 11px;font-weight:800;font-style:italic}
nav.primary a:hover{background:#ffffff18;color:#fff}
nav.primary a.cta{background:var(--lime);color:#101114;margin-left:8px;font-style:normal}
.menu-btn{display:none;background:none;border:2px solid var(--gray);color:#fff;width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1400px;margin:auto;padding:0 4%}
section.block{padding:68px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--lime)}
h1,h2,h3{font-family:var(--cond);line-height:.95;letter-spacing:0;margin:.3em 0;font-weight:800;text-transform:uppercase;font-style:italic}
h1{font-size:clamp(54px,9vw,134px)}
h1 em,h2 em{font-style:normal;color:var(--lime)}
h2{font-size:clamp(30px,4.5vw,58px)}
.lede{font-size:18px;max-width:62ch;color:#b9bac2}
.btn{display:inline-block;background:var(--lime);color:#101114;font-weight:900;padding:15px 22px;text-decoration:none;font-size:13px;letter-spacing:.05em;text-transform:uppercase;border:0;cursor:pointer;font-style:italic}
.btn.ghost{background:transparent;color:#fff;border:2px solid #ffffff55}
.btn.line{background:transparent;color:var(--chalk);border:2px solid var(--gray)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:44px;align-items:center;padding:54px 0 60px}
.hero-grid>*{min-width:0}
.hero-fig{margin:0;position:relative}
.hero-fig img{width:100%;display:block;border:2px solid #ffffff33;clip-path:polygon(0 0,100% 4%,98% 100%,2% 96%);max-width:100%}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;color:var(--gray);text-transform:uppercase;margin-top:8px}
.slash{background:var(--lime);color:#101114;font-family:var(--cond);font-weight:800;font-style:italic;font-size:clamp(20px,3vw,34px);text-transform:uppercase;padding:14px 4%;transform:skewY(-1.2deg)}
 lanes{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.lanes>div{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--lime);padding:26px;transform:skewY(-.6deg)}
.lanes>div:nth-child(2){border-top-color:#fff}
.lanes .no{font-family:var(--mono);font-size:11px;color:var(--lime);letter-spacing:.2em}
.lanes h3{font-size:23px}.lanes p{font-size:14.5px;color:#b9bac2}
.lanes a{color:var(--lime);font-weight:800;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid2>*{min-width:0}
.card{background:var(--card);border:1px solid var(--line);padding:24px}
.card.lime-top{border-top:4px solid var(--lime)}
.card h3{font-size:22px;margin:.2em 0}
.card p{font-size:14.5px;color:#b9bac2}
.card a.more{color:var(--lime);font-weight:800;font-size:13px}
img.frame{width:100%;display:block;border:2px solid #ffffff33;max-width:100%}
table.spec{width:100%;border-collapse:collapse;background:#17181e;font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
table.spec th{background:#000;color:var(--lime);font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:400}
.twrap{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:#000;color:#d8e6a0;padding:18px;overflow:auto;white-space:pre-wrap;border:1px solid var(--line)}
form.sim{background:#17181e;border:1px solid var(--line);padding:24px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:800;font-size:12.5px;letter-spacing:.04em;display:grid;gap:6px;text-transform:uppercase}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1.5px solid #ffffff44;background:#0c0d12;color:#fff;width:100%}
select option{color:#111}
fieldset{border:1.5px solid var(--line);padding:20px;background:#101114}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--lime);padding:0 10px}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#2a2410;border:1px solid #a86a00;color:#ffd98a;padding:16px;font-size:14px}
.alert-ok{background:#16240f;border:1px solid #4d9e5f;color:#bfe8c9;padding:16px;font-size:14px}
footer.site{background:#000;color:#8b8d96;padding:36px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#d8e6a0}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--lime);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:1.5px solid #ffffff44;background:transparent;color:#fff;padding:10px 14px;font-size:12px;font-weight:800;letter-spacing:.04em;cursor:pointer;text-transform:uppercase;font-style:italic}
.pills button[aria-pressed="true"]{background:var(--lime);border-color:var(--lime);color:#101114}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:#000;color:#d8e6a0;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--lime)}
.vector{width:100%;height:240px;display:block;background:#0c0d12;border:1px solid var(--line)}
.sched{display:grid;gap:8px}
.sclass{border:1px solid var(--line);background:#17181e;padding:14px 16px;display:grid;grid-template-columns:1fr auto;gap:10px;align-items:center}
.sclass b{font-family:var(--cond);font-size:18px;text-transform:uppercase;font-style:italic}
.sclass small{color:var(--gray);font-family:var(--mono);font-size:11px;display:block}
.sclass .spots{font-family:var(--mono);font-size:12px;color:var(--lime)}
.sclass.full{opacity:.55}
.sclass .spots.low{color:#ff8a4d}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.lanes{grid-template-columns:1fr}.lanes>div{transform:none}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}nav.primary{display:none;position:absolute;top:118px;left:0;right:0;background:#101114;flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:1px solid var(--line)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:48px 0}}
@media(max-width:520px){.wordmark small{display:none}.wordmark .wm{font-size:19px}.topbar-in{gap:10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Train",BASE+"/programs/"),("Schedule",BASE+"/schedule/"),("Coaches",BASE+"/trainers/"),("Fuel",BASE+"/resources/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#101114">
<title>{title} | {BRAND} — fictional athletics club</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/output.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="tick"><b>rep N°18 — fictional club</b> · no real classes, coaches, bookings or memberships</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><path d="M6 30 L20 6 L26 6 L12 30 Z" fill="#c6f02e"/><path d="M16 30 L30 6 L34 6 L20 30 Z" fill="#f4f3ec"/></svg><span><span class="wm">out<em>put</em></span><small>athletics · fictional</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/booking/">Book a class</a></nav></div></header><main id="main">'
FOOT=["philosophy","programs","strength","functional","group","conditioning","cycling","mobility","beginners","coaching","smallgroup","facility","equipment","trainers","lab","discovery","schedule","booking","membership","portal","resources","desk","calculator","about","faq","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. All athletes, coaches, classes and numbers are invented — never real people, bookings or outcomes.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("philosophy","Training philosophy","Progressive overload, consistency, recovery — stated like training principles, never medical advice.",
 [("The creed, briefly","Show up, add a little, sleep, repeat. Programs organize the work; coaches watch the form; the log keeps you honest."),
 ("What fiction allows","Invented athletes, invented numbers, real structure. Demos never diagnose, prescribe or promise.")],
 [("Programs",BASE+"/programs/"),("Lab",BASE+"/lab/")],"interior.jpg","Gym floor — fictional study"),
("programs","Fitness programs","Six tracks, one menu — strength, conditioning, group, coaching, mobility, beginners.",
 [("Pick a track","Each program states focus, session shape, duration and format. Browsing, not assessment."),
 ("Beginners start here","A dedicated on-ramp with coaching eyes on every rep — in fiction, with patience.")],
 [("Discovery",BASE+"/discovery/"),("Beginners",BASE+"/beginners/")],"rig.jpg","Rig zone — fictional study"),
("strength","Strength training","Barbells, dumbbells, racks — progressive loading with coaching supervision (fictional).",
 [("The big patterns","Squat, hinge, push, pull, carry — coached, spotted, logged. Form before load, always."),
 ("No max-out theater","Percentages are examples; attempts are supervised; egos are parked at the door.")],
 [("Coaching",BASE+"/coaching/"),("Equipment",BASE+"/equipment/")],"hero-lift.jpg","Barbell squat — fictional study"),
("functional","Functional training","Rigs, sleds, ropes, odd objects — capacity for the rest of life.",
 [("What functional means here","Carry, drag, climb, throw — general physical preparedness, not circus tricks."),
 ("Scaled always","Every movement has an easier and harder sibling. Coaches assign; demos only describe.")],
 [("Group",BASE+"/group/"),("Schedule",BASE+"/schedule/")],"rig.jpg","Functional zone — fictional study"),
("group","Group fitness","Loud music, clear coaching, capped rosters — energy with a plan.",
 [("Capped for coaching","Every class has a headcount limit so coaches can actually coach. Booking enforces it, even in fiction."),
 ("First-timers","Arrive early, meet the coach, scale openly. Nobody keeps score except the clock.")],
 [("Schedule",BASE+"/schedule/"),("Membership",BASE+"/membership/")],"class.jpg","Group class — fictional study"),
("conditioning","Conditioning","Engines built honestly: intervals, monostructural work, measured rest.",
 [("The menu","Rowers, bikes, ski ergs, running — intervals scaled to the athlete in front of the machine."),
 ("No vomit comet","Intensity is prescribed in ranges, demonstrated in fiction, supervised in reality.")],
 [("Cycling",BASE+"/cycling/"),("Lab",BASE+"/lab/")],"rower.jpg","Erg row — fictional study"),
("cycling","Indoor cycling","Rhythm rooms and watt-based intervals — illustrative numbers, real sweat (elsewhere).",
 [("The room","Bikes in rows, music loud, metrics illustrative. Your legs do the accounting."),
 ("Numbers are examples","Watts and zones on screen are fictional; real training zones need real testing.")],
 [("Schedule",BASE+"/schedule/"),("Membership",BASE+"/membership/")],"cycle.jpg","Cycle studio — fictional study"),
("mobility","Mobility & movement","Joint prep, range exploration, recovery rooms — education, never therapy.",
 [("What it is","Guided positions, breathing, tempo — the movement lab visualizes the ideas."),
 ("What it isn't","No diagnoses, no rehab protocols, no injury predictions. Pain talks to clinicians.")],
 [("Lab",BASE+"/lab/"),("Recovery",BASE+"/portal/")],"mobility.jpg","Mobility zone — fictional study"),
("beginners","Beginner fitness","An on-ramp with training wheels: fundamentals, coaching density, zero intimidation.",
 [("First four weeks","Positions before loading, machines before barbells, questions always welcome."),
 ("No fitness tests","Nobody is assessed, ranked or sorted. Browsing preferences only.")],
 [("Discovery",BASE+"/discovery/"),("Coaching",BASE+"/coaching/")],"interior.jpg","Open floor — fictional study"),
("coaching","Personal training","One coach, one athlete, one plan — fictional personas, real structure.",
 [("How it works","Assessment chat, program, sessions, reviews — credits tracked, never oversold."),
 ("No credential theater","Personas list interests, not certifications. Real coaches show real papers.")],
 [("Trainers",BASE+"/trainers/"),("Booking",BASE+"/booking/")],"sprint.jpg","Coached sprint — fictional study"),
("smallgroup","Small-group training","Four athletes, one coach, shared suffering — the middle path.",
 [("Why four","Small enough for eyes-on coaching, big enough for energy and price sense."),
 ("Capped rosters","Booking enforces the cap; waitlists promote fairly, in fiction.")],
 [("Schedule",BASE+"/schedule/"),("Membership",BASE+"/membership/")],"class.jpg","Small group — fictional study"),
("facility","Training facility","Seven zones, one roof: strength, functional, conditioning, classes, mobility, recovery, reception.",
 [("The floor","Zones with equipment lists and etiquette. The explorer maps them; the photos prove the vibe."),
 ("House rules","Rerack, wipe, share, spot. Enforced by culture, described on the resources page.")],
 [("Explorer",BASE+"/facility/"),("Equipment",BASE+"/equipment/")],"interior.jpg","Facility floor — fictional study"),
("equipment","Equipment explorer","Bars, racks, ergs, bikes, bells — what each tool is for, in plain language.",
 [("The essentials","Barbells for loading, dumbbells for balance, ergs for engines, racks for safety."),
 ("No shopping advice","Descriptions educate; purchases are your business, maintenance is the staff's.")],
 [("Facility",BASE+"/facility/"),("Strength",BASE+"/strength/")],"dumbbells.jpg","Dumbbell rack — fictional study"),
("trainers","Trainer directory","Six fictional coaches with obsessions, schedules and classes — personas, never resumes.",
 [("Personas, not people","Interests and class associations only. No certifications, achievements or testimonials."),
 ("Same IDs everywhere","TRN-01…TRN-06 run through schedule, booking and the desk identically.")],
 [("Schedule",BASE+"/schedule/"),("Coaching",BASE+"/coaching/")],"sprint.jpg","Coaches in motion — fictional study"),
("resources","Fitness resources","Plain-language guides: frequencies, etiquette, recovery basics — educational, never prescriptive.",
 [("No medical advice","Training, nutrition and rehab questions go to qualified professionals, not web pages."),
 ("Guides, not programs","Starting points and definitions; your coach and body write the rest.")],
 [("FAQ",BASE+"/faq/"),("Lab",BASE+"/lab/")],"texture.jpg","Knurled steel — fictional study"),
("about","About the (fictional) club","An athletic brand that exists to demonstrate: loud design, honest math, invented athletes.",
 [("Fictional, specifically","Every athlete, coach, class and record is invented. Resemblance to real clubs is unintentional."),
 ("How we would run it","Capped classes, coached floors, honest membership math. The desk page runs the simulation.")],
 [("Facility",BASE+"/facility/"),("FAQ",BASE+"/faq/")],"interior.jpg","Club floor — fictional study"),
("faq","FAQ","Honest boundaries: bookings, memberships, training questions and what this site never does.",
 [("Is this a real gym?","No. OUTPUT is a fictional demonstration. No classes, memberships or coaching are real."),
 ("Will I get fit like the photos?","The campaign images inspire; they never promise. Real training needs real coaching.")],
 [("Contact",BASE+"/contact/"),("Membership",BASE+"/membership/")],"apparel.jpg","Kit still life — fictional study"),
("contact","Contact the (fictional) club","A synthetic inquiry form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a topic, a message and an example reply window, then files a local reference. Nobody receives it."),
 ("Prefer the journey","Discovery to membership to booking is the full simulated path; the desk shows the business side.")],
 [("Booking",BASE+"/booking/"),("FAQ",BASE+"/faq/")],"recovery.jpg","Recovery lounge — fictional study"),
]
for slug,title,desc,sections,links,img,alt in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional club</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p></div></section>'
    body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">Fictional study · commissioned imagery</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
VECTOR_JS = r"""
<script>(function(){var cv=document.getElementById('vec-cv');if(!cv)return;var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,2);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var t=0,run=!reduce;
var ps=[];for(var i=0;i<70;i++)ps.push({x:Math.random(),y:Math.random(),s:.4+Math.random()*.9});
function flow(x,y){return Math.sin(x*4+t*.9)+Math.cos(y*3-t*.7);}
function draw(){t+=.016;ctx.clearRect(0,0,W,H);ctx.lineWidth=1.6;
ps.forEach(function(p){var a=Math.atan2(flow(p.x,p.y+.02)-flow(p.x,p.y),.02);
var len=10+8*Math.sin(t*2+p.x*9);var x=p.x*W,y=p.y*H;
ctx.strokeStyle=p.s>.9?'#c6f02e':'#ffffff55';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+Math.cos(a)*len,y+Math.sin(a)*len);ctx.stroke();
p.x+=Math.cos(a)*.002*p.s;p.y+=Math.sin(a)*.002*p.s;if(p.x<0)p.x+=1;if(p.x>1)p.x-=1;if(p.y<0)p.y+=1;if(p.y>1)p.y-=1;});
if(run)requestAnimationFrame(draw);}
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!reduce){if(!run){run=true;draw();}}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden)run=false;else if(!reduce){run=true;draw();}});
draw();})();</script>"""
print("PART1 PAGES:",len(PAGES))
