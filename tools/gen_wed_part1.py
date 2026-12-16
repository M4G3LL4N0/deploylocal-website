#!/usr/bin/env python3
"""Damask Estate (OMEGA X 15) — generator part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/wedding-venues")
BASE = "/examples/wedding-venues"
IMG = "/assets/omega/damask"
BRAND = "Damask Estate"
CSS = r"""
:root{--paper:#f6efe0;--ivory:#faf6ec;--ink:#2a2620;--ink2:#4a4237;--green:#2f4a38;--rose:#c98a7d;--rose-d:#7c4438;--gold:#b98a3c;--line:#ddd0b4;--card:#fffdf4;
--serif:Georgia,"Times New Roman",Times,serif;--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.75}
.skip{position:absolute;left:-999px;top:0;background:var(--green);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.chapter-bar{background:var(--ink);color:#e9dcc2;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.24em;padding:9px 10px;text-transform:uppercase}
.chapter-bar b{color:#f0c98a}
.topbar{background:var(--ivory);border-bottom:1px solid var(--ink)}
.topbar-in{max-width:1360px;margin:auto;padding:14px 4%;display:flex;align-items:center;gap:22px}
.wordmark{display:flex;align-items:baseline;gap:12px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .wm{font-family:var(--serif);font-style:italic;font-size:27px;letter-spacing:.01em}
.wordmark .wm b{font-style:normal;font-weight:400;border:1px solid var(--ink);border-radius:50%;width:34px;height:34px;display:inline-flex;align-items:center;justify-content:center;font-size:18px;margin-right:8px}
.wordmark small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.3em;color:var(--ink2)}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink);text-decoration:none;font-size:12px;letter-spacing:.1em;text-transform:uppercase;padding:10px 11px}
nav.primary a:hover{background:var(--ink);color:var(--ivory)}
nav.primary a.cta{background:var(--green);color:#fff;margin-left:8px}
.menu-btn{display:none;background:none;border:1px solid var(--ink);color:var(--ink);width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1360px;margin:auto;padding:0 4%}
section.block{padding:72px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.32em;text-transform:uppercase;color:var(--rose-d)}
h1,h2,h3{font-family:var(--serif);font-weight:400;line-height:1.05;letter-spacing:-.01em;margin:.3em 0}
h1{font-size:clamp(48px,7.5vw,104px)}
h1 em,h2 em{color:var(--green);font-style:italic}
h2{font-size:clamp(30px,4.5vw,56px)}
.lede{font-size:18px;max-width:62ch;color:#4c4436}
.btn{display:inline-block;background:var(--ink);color:var(--ivory);font-weight:700;padding:15px 24px;text-decoration:none;font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;border:0;cursor:pointer}
.btn.green{background:var(--green);color:#fff}.btn.line{background:transparent;color:var(--ink);border:1px solid var(--ink)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.hero-grid{display:grid;grid-template-columns:1.02fr .98fr;gap:48px;align-items:center;padding:56px 0 64px}
.hero-fig{margin:0}.hero-fig img{width:100%;display:block}
.hero-fig{border:1px solid var(--ink);padding:12px;background:var(--ivory)}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;color:#675c47;text-transform:uppercase;margin-top:8px}
.chapters{display:grid;gap:0;border-top:1px solid var(--ink)}
.chapter{display:grid;grid-template-columns:120px 1fr 1fr;gap:28px;align-items:center;padding:44px 0;border-bottom:1px solid var(--line)}
.chapter .no{font-family:var(--serif);font-style:italic;font-size:44px;color:var(--rose-d)}
.chapter img{width:100%;display:block;border:1px solid var(--ink)}
.chapter h3{font-size:clamp(26px,3.5vw,44px)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--ink);background:var(--card)}
.grid3>div{padding:28px;border-right:1px solid var(--line)}
.grid3>div:last-child{border-right:0}
.grid3 .no{font-family:var(--mono);font-size:11px;color:var(--rose-d);letter-spacing:.2em}
.grid3 h3{font-size:23px;font-style:italic}
.grid3 p{font-size:14.5px;color:#4c4436}
.grid3 a{color:var(--rose-d);font-weight:700;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}.grid2>*{min-width:0}
.card{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--green);padding:26px}
.card.rose-top{border-top-color:var(--rose)}
.card h3{font-size:22px;font-style:italic;margin:.2em 0}
.card p{font-size:14.5px;color:#4c4436}
.card a.more{color:var(--rose-d);font-weight:700;font-size:13px}
img.frame{width:100%;display:block;border:1px solid var(--ink)}
.botanic{width:100%;height:120px;display:block}
table.spec{width:100%;border-collapse:collapse;background:var(--card);font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:var(--paper);font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:400}
.twrap{overflow-x:auto}#AV-cal{overflow-x:auto}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#ece0c4;padding:18px;overflow:auto;white-space:pre-wrap}
form.sim{background:var(--card);border:1px solid var(--ink);padding:26px;display:grid;gap:14px;max-width:780px}
label.fl{font-weight:700;font-size:12.5px;letter-spacing:.05em;display:grid;gap:6px;text-transform:uppercase}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1px solid var(--ink);background:#fff;color:var(--ink);width:100%}
fieldset{border:1px solid var(--ink);padding:20px;background:#fff}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--rose-d);padding:0 10px;background:#fff}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.alert-note{background:#fff8ec;border:1px solid #a86a00;color:#6b4400;padding:16px;font-size:14px}
.alert-ok{background:#eef7e8;border:1px solid #2e7d32;color:#1b4d1e;padding:16px;font-size:14px}
footer.site{background:var(--ink);color:#bfae8b;padding:36px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
footer.site a{color:#ece0c4}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--green);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:1px solid var(--ink);background:#fff;padding:10px 14px;font-size:12px;font-weight:700;letter-spacing:.05em;cursor:pointer}
.pills button[aria-pressed="true"]{background:var(--ink);color:var(--ivory)}
.pills.rose button[aria-pressed="true"]{background:var(--rose-d);border-color:var(--rose-d);color:#fff}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#ece0c4;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--rose)}
.lookgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.lookgrid figure{margin:0;background:var(--card);border:1px solid var(--ink)}
.lookgrid img{width:100%;display:block;aspect-ratio:4/5;object-fit:cover}
.lookgrid figcaption{padding:12px 14px;font-size:13px}
.lookgrid figcaption b{display:block;font-family:var(--serif);font-style:italic;font-size:17px}
.floorplan{position:relative;border:1px solid var(--ink);background:var(--ivory);height:420px;overflow:hidden}
.fp-item{position:absolute;border:2px solid var(--green);background:#ffffffcc;font-family:var(--mono);font-size:11px;padding:6px 8px;cursor:move;user-select:none}
.fp-item.sel{border-color:var(--rose-d);box-shadow:0 0 0 3px #c98a7d55}
.fp-item.clash{border-color:#b3261e;background:#fdecec}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.chapter{grid-template-columns:70px 1fr}.chapter img{grid-column:2}.grid3{grid-template-columns:1fr}.grid3>div{border-right:0;border-bottom:1px solid var(--line)}.grid2{grid-template-columns:1fr}.board{grid-template-columns:1fr}.lookgrid{grid-template-columns:1fr 1fr}nav.primary{display:none;position:absolute;top:120px;left:0;right:0;background:var(--ivory);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:1px solid var(--ink)}nav.primary.open{display:flex}.menu-btn{display:block}section.block{padding:48px 0}}
@media(max-width:520px){.lookgrid{grid-template-columns:1fr}.wordmark small{display:none}.wordmark .wm{font-size:20px}.topbar-in{gap:10px}.chapter{grid-template-columns:1fr}.chapter .no{font-size:30px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Estate",BASE+"/estate/"),("Gallery",BASE+"/gallery/"),("Packages",BASE+"/packages/"),("Journal",BASE+"/faq/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2a2620">
<title>{title} | {BRAND} — fictional wedding estate</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/damask.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="chapter-bar"><b>Chapter N°15 — fictional estate</b> · no real weddings, bookings, holds or contracts</div>
<header class="topbar"><div class="topbar-in">
<a class="wordmark" href="{BASE}/"><span class="wm"><b>D</b>amask</span><small>wedding estate · fictional</small></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/availability/">Check availability</a></nav></div></header><main id="main">'
FOOT=["estate","garden","indoor","hall","conservatory","suites","experiences","intimate","celebration","destination","rehearsal","studio","explorer","floorplan","seasons","floral","catering","gallery","collections","packages","availability","estimator","planner","management","calculator","guests","access","about","faq","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. All weddings, couples and celebrations are invented editorial studies — never real events, clients or guarantees.</span><nav aria-label="All pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
INFO=[
("estate","The estate","A honey-stone manor, walled gardens and a conservatory — one coherent fictional property, photographed as one place.",
 [("One property, many rooms","Ceremony garden, reception hall, conservatory, courtyard, suites and terraces share walls, stone and light. The explorer maps them; the gallery photographs them as one estate."),
 ("What fictional means here","Invented rooms, invented dimensions, invented celebrations. Resemblance to real venues is unintentional; impersonation is not the game.")],
 [("Explorer",BASE+"/explorer/"),("Gallery",BASE+"/gallery/")],"courtyard.jpg","Arrival courtyard — fictional study"),
("garden","Garden ceremony spaces","Vows under ancient oaks: the ceremony garden, its seasons and its honest contingencies.",
 [("The garden","A walled lawn with a stone exedra, rose alleys and room for ceremony seating. Capacity is illustrative; weather is never promised."),
 ("If it rains","The conservatory stands ready as the indoor contingency — same light, same flowers, different ceiling. Decided days ahead, never morning-of panic.")],
 [("Seasons",BASE+"/seasons/"),("Floor plan",BASE+"/floorplan/")],"garden.jpg","Ceremony garden — fictional study"),
("indoor","Indoor ceremony spaces","Stone, candlelight and high windows: the hall and conservatory as ceremony rooms.",
 [("Two rooms","The reception hall seats ceremonies in the round; the conservatory holds them under glass. Both photographed as fictional studies."),
 ("Sound and light","High stone carries music beautifully and swallows whispers; candles do the rest. Details, not promises.")],
 [("Hall",BASE+"/hall/"),("Conservatory",BASE+"/conservatory/")],"indoor.jpg","Indoor ceremony — fictional study"),
("hall","Reception hall","Long tables under oak beams: the hall, its capacities and its candlelit moods.",
 [("The room","Illustrative dimensions and configurations live on the explorer; the floor-plan designer tests your guest count against them."),
 ("Evening","Candlelight is the house style after dark — the seasons page shows the same room at golden hour and by night.")],
 [("Floor plan",BASE+"/floorplan/"),("Seasons",BASE+"/seasons/")],"hall.jpg","Reception hall — fictional study"),
("conservatory","Conservatory & courtyard","Glass, citrus trees and open sky: the brightest rooms on the estate.",
 [("The conservatory","Ceremonies under glass, dinners among citrus trees, rain-plan without compromise."),
 ("The courtyard","Arrival drinks, golden-hour portraits, string lights after dark — weather permitting, always.")],
 [("Garden",BASE+"/garden/"),("Suites",BASE+"/suites/")],"conservatory.jpg","Conservatory — fictional study"),
("suites","Preparation suites","Morning rooms with tall mirrors, linen light and nowhere to be but present.",
 [("Two suites","One for each party, each with sitting room, tall mirrors and a door that closes. Photographed empty — fictional models appear only in the gallery."),
 ("The morning","Staggered starts, one calm coordinator, timelines in the management demo.")],
 [("Experiences",BASE+"/experiences/"),("Gallery",BASE+"/gallery/")],"suites.jpg","Preparation suite — fictional study"),
("experiences","Wedding experiences","Four ways to use the estate — intimate, full, far-flung or rehearsed.",
 [("Choose a shape","Intimate gatherings, full-estate celebrations, destination weekends, rehearsal dinners. Each has its own page, prices and rhythms."),
 ("Everything fictional","Guest counts are capacities, prices are illustrations, dates are examples.")],
 [("Intimate",BASE+"/intimate/"),("Celebration",BASE+"/celebration/")],"exterior.jpg","The estate at golden hour — fictional study"),
("intimate","Intimate weddings","Small guest lists, long tables, the whole estate feeling like a house party.",
 [("Under thirty guests","One long table in the courtyard or conservatory, ceremony in the garden nook, dinner by candlelight."),
 ("Why small works here","Fewer moving parts, longer conversations, photographs with everyone in them.")],
 [("Packages",BASE+"/packages/"),("Estimator",BASE+"/estimator/")],"table.jpg","Courtyard table — fictional study"),
("celebration","Full-estate celebrations","The whole property, one day, everyone you love — up to illustrative capacity.",
 [("Exclusive use","One event per day, always. The availability calendar enforces it even in simulation."),
 ("The arc","Ceremony in the garden, drinks in the courtyard, dinner in the hall, dancing under string lights.")],
 [("Availability",BASE+"/availability/"),("Floor plan",BASE+"/floorplan/")],"evening.jpg","Evening celebration — fictional study"),
("destination","Destination weddings","Weekends, not days: arrival dinners, the wedding, farewell brunch across the estate.",
 [("Three days","Rehearsal dinner, wedding day, farewell brunch — one property, no shuttles, fictional logistics."),
 ("Who it suits","Guests who travel get the estate, not a ballroom. The guest page briefs them.")],
 [("Rehearsal",BASE+"/rehearsal/"),("Guests",BASE+"/guests/")],"courtyard.jpg","Arrival courtyard — fictional study"),
("rehearsal","Rehearsal dinners","The night before, done properly: long tables, toasts, no wedding-day logistics.",
 [("Where","Courtyard in summer, conservatory in winter, hall for large parties — illustrative, weather-aware."),
 ("Why separate","Rehearsals deserve their own evening. The planner keeps them distinct from the wedding brief.")],
 [("Catering",BASE+"/catering/"),("Planner",BASE+"/planner/")],"candlelit.jpg","Candlelit dinner — fictional study"),
("floral","Floral & décor inspiration","Garden-led arrangements and three house styles — inspiration with honest limits.",
 [("Cut from the grounds (conceptually)","The estate gardens inspire the arrangements; actual flowers come from growers, seasons vary, nothing is guaranteed."),
 ("Three directions","Meadow-natural, sculptural-modern, candlelit-classic — the studio lets you try each against your season.")],
 [("Studio",BASE+"/studio/"),("Seasons",BASE+"/seasons/")],"floral.jpg","Floral study — fictional"),
("catering","Catering information","Feast-first thinking: formats, tastings and the questions that matter.",
 [("Formats","Seated, family-style, stations, late-night — matched to guest count and room, never upsold by default."),
 ("Tastings","Fictional tastings are described, never served here. Real menus are confirmed with caterers, in person.")],
 [("Packages",BASE+"/packages/"),("Estimator",BASE+"/estimator/")],"candlelit.jpg","Candlelit dinner — fictional study"),
("packages","Wedding packages","Three illustrative collections — what each includes, what stays à la carte, how to compare.",
 [("Intimate, Estate, Grand","Tiered by guest count and spaces, not by romance. Every line item visible; bundled services never double-counted in the estimator."),
 ("Compare honestly","The estimator loads any package as a starting configuration — change everything.")],
 [("Estimator",BASE+"/estimator/"),("Availability",BASE+"/availability/")],"table.jpg","Table setting — fictional study"),
("guests","Guest information","For the people you love: arrival, stay, access and the shape of the day.",
 [("Arrival and stay","Fictional directions, illustrative lodging, shuttle concepts for the surrounding area — verify everything for real events."),
 ("The day, for guests","Ceremony time, what to wear for gravel and grass, where to be and when. Kindness is logistics.")],
 [("Access",BASE+"/access/"),("FAQ",BASE+"/faq/")],"courtyard.jpg","Arrival — fictional study"),
("access","Accessibility information","An honest account of a fictional old building: step-free routes, limits and how to plan around them.",
 [("What exists (fictionally)","Step-free ceremony lawn access, accessible facilities, reserved seating areas, hearing-loop concept in the hall."),
 ("What to discuss","Old stone means thresholds and gravel. Every access need gets a planning conversation — never an assumption.")],
 [("Contact",BASE+"/contact/"),("Planner",BASE+"/planner/")],"detail.jpg","Architectural detail — fictional study"),
("gallery","Photography gallery","The estate in nine studies — gardens, rooms, tables, flowers and fictional couples.",
 [("Studies, not weddings","Every frame is commissioned fictional imagery. No real couples, no real events, no before-and-after."),
 ("Three collections","Garden light, candlelit rooms, details and flowers — composed sequences with notes.")],
 [("Collections",BASE+"/collections/"),("Studio",BASE+"/studio/")],"couple.jpg","Fine-art portrait — fictional models"),
("about","About the (fictional) estate","A garden estate that exists to demonstrate: fine-art rigor, honest operations, invented celebrations.",
 [("Fictional, specifically","Every room, couple, price and celebration is invented. Resemblance to real venues is unintentional."),
 ("How we would work","One event per day, consultation before configuration, dates held in writing, weather plans decided early.")],
 [("Estate",BASE+"/estate/"),("FAQ",BASE+"/faq/")],"exterior.jpg","The manor — fictional study"),
("faq","FAQ","Honest boundaries: availability, prices, weather, vendors and what this site never does.",
 [("Is this a real venue?","No. Damask Estate is a fictional demonstration. No dates, holds, contracts or services are real."),
 ("Will my wedding look like the photos?","The campaign images inspire; they never promise. Real events depend on season, vendors and professional planning.")],
 [("Contact",BASE+"/contact/"),("Packages",BASE+"/packages/")],"detail.jpg","Stone detail — fictional study"),
("contact","Contact the (fictional) estate","A synthetic inquiry form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a category, a message and an example reply window, then files a local reference. Nobody receives it."),
 ("Prefer the journey","The planner builds a full brief; availability checks dates. Both stay in the page.")],
 [("Planner",BASE+"/planner/"),("Availability",BASE+"/availability/")],"stationery.jpg","Stationery study — fictional"),
]
for slug,title,desc,sections,links,img,alt in INFO:
    body=f'<section class="block"><div class="wrap"><p class="kick">{slug} · fictional estate</p><h1 style="font-size:clamp(40px,6vw,84px)">{title}</h1><p class="lede">{desc}</p></div></section>'
    body+=f'<section class="block" style="padding-top:0"><div class="wrap"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">Fictional study · commissioned imagery</p></figure></div></section>'
    for h,p in sections:
        body+=f'<section class="block"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body+='<section class="block"><div class="wrap"><div class="grid2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
BOTANIC_JS = r"""
<script>(function(){document.querySelectorAll('canvas.botanic').forEach(function(cv){var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,2);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var t=0,run=!reduce,seed=+cv.dataset.seed||1;
function rnd(){seed=(seed*1103515245+12345)>>>0;return seed/4294967296;}
function branch(x,y,a,len,w){if(w<.6||len<6)return;var nx=x+Math.cos(a)*len,ny=y+Math.sin(a)*len;
ctx.strokeStyle='rgba(47,74,56,'+(0.25+w*0.12)+')';ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(x,y);
var mx=x+Math.cos(a+.5)*len*.5,my=y+Math.sin(a+.5)*len*.5;ctx.quadraticCurveTo(mx,my,nx,ny);ctx.stroke();
if(rnd()<.5){ctx.fillStyle='rgba(201,138,125,.5)';ctx.beginPath();ctx.ellipse(nx,ny,4+w,2+w*.5,a,0,7);ctx.fill();}
branch(nx,ny,a-.45+rnd()*.3,len*.76,w*.72);branch(nx,ny,a+.4+rnd()*.35,len*.78,w*.72);}
function draw(){t+=.004;ctx.clearRect(0,0,W,H);var n=Math.max(2,Math.floor(W/260));
for(var i=0;i<n;i++){seed=7+i*13;var sway=Math.sin(t+i)*.06;branch(60+i*(W-120)/Math.max(1,n-1),H-8,-Math.PI/2+sway,44,3.2);}if(run)requestAnimationFrame(draw);}
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!reduce){if(!run){run=true;draw();}}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden)run=false;else if(!reduce){run=true;draw();}});
draw();});})();</script>"""
print("PART1 PAGES:",len(PAGES))
