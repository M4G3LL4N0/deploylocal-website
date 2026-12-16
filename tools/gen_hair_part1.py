#!/usr/bin/env python3
"""Strandline Hair Atelier (OMEGA X 13) — deterministic generator, part 1: system + content pages."""
import os
ROOT = os.path.expanduser("~/deploylocal-muse-worktree/site-source/examples/hair-salons")
BASE = "/examples/hair-salons"
IMG = "/assets/omega/strandline"
BRAND = "Strandline Hair Atelier"
CSS = r"""
:root{--paper:#f5efe3;--paper2:#efe6d3;--ink:#16130e;--ink2:#241f16;--verm:#c93312;--verm-d:#9c260c;
--smoke:#6f675a;--line:#ddd0b8;--card:#fffdf6;--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
--serif:Georgia,"Times New Roman",Times,serif;--sans:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.7}
.skip{position:absolute;left:-999px;top:0;background:var(--verm);color:#fff;padding:10px 16px;font-weight:800;z-index:99}
.skip:focus{left:8px;top:8px}
.folio{background:var(--ink);color:#e9e0cd;text-align:center;font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;padding:9px 10px;text-transform:uppercase}
.folio b{color:#ff8a66}
.mast{background:var(--paper);border-bottom:2px solid var(--ink)}
.mast-in{max-width:1360px;margin:auto;padding:16px 4%;display:flex;align-items:center;gap:26px}
.wordmark{display:flex;align-items:baseline;gap:12px;text-decoration:none;color:var(--ink);margin-right:auto}
.wordmark .s{font-family:var(--serif);font-weight:900;font-size:26px;letter-spacing:-.02em}
.wordmark .s em{color:var(--verm);font-style:normal}
.wordmark small{font-family:var(--mono);font-size:9.5px;letter-spacing:.3em;color:var(--smoke)}
nav.primary{display:flex;gap:2px;align-items:center}
nav.primary a{color:var(--ink);text-decoration:none;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;padding:10px 12px;font-weight:700}
nav.primary a:hover{background:var(--ink);color:var(--paper)}
nav.primary a.cta{background:var(--verm);color:#fff;margin-left:8px}
.menu-btn{display:none;background:none;border:2px solid var(--ink);color:var(--ink);width:44px;height:44px;font-size:20px;cursor:pointer}
.wrap{max-width:1360px;margin:auto;padding:0 4%}
section.spread{padding:72px 0;border-bottom:1px solid var(--line)}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.32em;text-transform:uppercase;color:var(--verm)}
h1,h2,h3{font-family:var(--serif);line-height:.98;letter-spacing:-.015em;margin:.3em 0;font-weight:900}
h1{font-size:clamp(52px,9vw,132px);text-transform:uppercase}
h1 em,h2 em{color:var(--verm);font-style:italic}
h2{font-size:clamp(34px,5vw,64px);text-transform:uppercase}
.lede{font-size:18px;max-width:60ch;color:#3d362a}
.btn{display:inline-block;background:var(--ink);color:var(--paper);font-weight:800;padding:15px 22px;text-decoration:none;font-size:13px;letter-spacing:.06em;text-transform:uppercase;border:0;cursor:pointer}
.btn.verm{background:var(--verm);color:#fff}.btn.line{background:transparent;color:var(--ink);border:2px solid var(--ink)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:end;padding:56px 0 64px}
.hero-fig{margin:0;position:relative}
.hero-fig img{width:100%;display:block;border:2px solid var(--ink)}
.hero-fig figcaption{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;margin-top:8px;color:var(--smoke);text-transform:uppercase}
.stamp{position:absolute;top:-24px;right:-14px;background:var(--verm);color:#fff;font-family:var(--mono);font-size:11px;letter-spacing:.14em;padding:12px 14px;transform:rotate(6deg)}
.rule-double{border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);height:5px;margin:26px 0}
.ed3{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:2px solid var(--ink)}
.ed3>div{padding:28px;border-right:1px solid var(--ink);background:var(--card)}
.ed3>div:last-child{border-right:0}
.ed3 .no{font-family:var(--mono);font-size:11px;color:var(--verm);letter-spacing:.2em}
.ed3 h3{font-size:24px;text-transform:uppercase}
.ed3 p{font-size:14.5px;color:#4a4234}
.ed3 a:not(.btn){color:var(--verm-d);font-weight:800;font-size:13px}
.ed2{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--ink);padding:26px}
.card.verm-top{border-top-color:var(--verm)}
.card h3{font-size:22px;text-transform:uppercase;margin:.2em 0}
.card p{font-size:14.5px;color:#4a4234}
.card a.more{color:var(--verm-d);font-weight:800;font-size:13px}
img.frame{width:100%;display:block;border:2px solid var(--ink)}
.cap{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;color:var(--smoke);text-transform:uppercase;margin-top:8px}
table.spec{width:100%;border-collapse:collapse;background:var(--card);font-size:14.5px}
table.spec th,table.spec td{border:1px solid var(--ink);padding:10px 12px;text-align:left;vertical-align:top}
table.spec th{background:var(--ink);color:var(--paper);font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase}
.data{font-family:var(--mono);font-size:13px;background:var(--ink);color:#f0e7d2;padding:18px;overflow:auto;white-space:pre-wrap}
form.sim{background:var(--card);border:2px solid var(--ink);padding:26px;display:grid;gap:16px;max-width:780px}
label.fl{font-weight:800;font-size:12.5px;letter-spacing:.04em;display:grid;gap:6px;text-transform:uppercase}
select,input[type=text],input[type=date],input[type=number],input:not([type]),textarea{font:inherit;padding:11px 12px;border:1.5px solid var(--ink);background:#fff;color:var(--ink);width:100%;border-radius:0}
fieldset{border:1.5px solid var(--ink);padding:20px;background:#fff}
legend{font-family:var(--mono);font-size:10.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--verm);padding:0 10px;background:#fff}
.fbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.alert-note{background:#fff8ec;border:2px solid #a86a00;color:#6b4400;padding:16px;font-size:14px}
.alert-ok{background:#eef7e8;border:2px solid #2e7d32;color:#1b4d1e;padding:16px;font-size:14px}
footer.site{background:var(--ink);color:#cfc3a9;padding:36px 4%;font-size:13px}
footer.site .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer.site a{color:#f0e7d2}
footer.site nav{display:flex;gap:4px 14px;flex-wrap:wrap}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--verm);outline-offset:2px}
.pills{display:flex;gap:8px;flex-wrap:wrap}
.pills button{border:1.5px solid var(--ink);background:#fff;padding:10px 15px;font-size:12.5px;font-weight:800;letter-spacing:.04em;cursor:pointer;text-transform:uppercase}
.pills button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.pills.verm button[aria-pressed="true"]{background:var(--verm);border-color:var(--verm);color:#fff}
.lookgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.lookgrid figure{margin:0;background:var(--card);border:2px solid var(--ink);cursor:pointer}
.lookgrid img{width:100%;display:block;aspect-ratio:3/4;object-fit:cover}
.lookgrid figcaption{padding:12px 14px;font-size:13px}
.lookgrid figcaption b{display:block;font-family:var(--serif);font-size:17px;text-transform:uppercase}
.lightbox{position:fixed;inset:0;background:#0d0bd0f;background:rgba(13,11,8,.94);display:grid;place-items:center;z-index:60;padding:4vw}
.lightbox[hidden]{display:none}
.lightbox img{max-height:78vh;max-width:90vw;border:2px solid var(--paper)}
.lightbox .lb-cap{color:var(--paper);font-family:var(--mono);font-size:12px;margin-top:10px;text-align:center}
.lightbox .lb-btns{position:absolute;top:18px;right:18px;display:flex;gap:8px}
.lightbox button{background:var(--paper);border:0;padding:10px 14px;font-weight:800;cursor:pointer}
.board{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ticket{background:var(--ink);color:#f0e7d2;padding:18px;font-family:var(--mono);font-size:13px;white-space:pre-wrap;border-left:6px solid var(--verm)}
.strands{width:100%;height:300px;display:block;background:var(--ink)}
.marq{overflow:hidden;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink);background:var(--verm);color:#fff;font-family:var(--mono);font-size:12px;letter-spacing:.24em;padding:10px 0;text-transform:uppercase}
.marq div{display:inline-block;white-space:nowrap;animation:mq 22s linear infinite}
@keyframes mq{to{transform:translateX(-50%)}}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.ed3{grid-template-columns:1fr}.ed3>div{border-right:0;border-bottom:1px solid var(--ink)}.ed2{grid-template-columns:1fr}.board{grid-template-columns:1fr}.lookgrid{grid-template-columns:1fr 1fr}nav.primary{display:none;position:absolute;top:120px;left:0;right:0;background:var(--paper);flex-direction:column;padding:14px 4% 20px;z-index:20;border-bottom:2px solid var(--ink)}nav.primary.open{display:flex}.menu-btn{display:block}section.spread{padding:48px 0}}
@media(max-width:520px){.lookgrid{grid-template-columns:1fr}.stamp{right:8px;top:-18px}.wordmark small{display:none}.wordmark .s{font-size:20px}.mast-in{gap:10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
"""
NAV=[("Lookbook",BASE+"/lookbook/"),("Discover",BASE+"/discover/"),("Stylists",BASE+"/stylists/"),("Pricing",BASE+"/pricing/"),("Journal",BASE+"/journal/")]
def head(title,desc,canon,extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#16130e">
<title>{title} | {BRAND} — fictional hair atelier</title>
<link rel="canonical" href="https://www.deploylocal.app{canon}">
<link rel="icon" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/assets/strandline.css">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — {BRAND} (fictional)">
<meta property="og:description" content="{desc}">{extra}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="folio"><b>N°13 — fictional atelier</b> · no real salon, stylists, bookings or results</div>
<header class="mast"><div class="mast-in">
<a class="wordmark" href="{BASE}/"><span class="s">STRAND<em>LINE</em></span><small>hair atelier · fictional</small></a>
<button class="menu-btn" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open menu">☰</button>
<nav class="primary" id="primary-navigation" aria-label="Primary">"""+"".join(
f'<a href="{h}">{t}</a>' for t,h in NAV)+f'<a class="cta" href="{BASE}/booking/">Book a chair</a></nav></div></header><main id="main">'
FOOT=["services","cuts","color","balayage","texture","treatments","creative","occasion","stylists","lookbook","discover","studio","experience","pricing","booking","desk","membership","calculator","about","journal","faq","contact"]
def foot():
    links=" ".join(f'<a href="{BASE}/{s}/">{s}</a>' for s in FOOT)
    return f"""</main><footer class="site"><div class="wrap"><span>{BRAND} · fictional demonstration. All models, stylists and looks are invented editorial studies — never real staff, clients or guaranteed results.</span><nav aria-label="All Strandline pages">{links}</nav></div></footer>
<script>var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.primary');if(m){{m.onclick=function(){{var o=m.getAttribute('aria-expanded')==='true';m.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);m.textContent=o?'☰':'×';}}}}</script></body></html>"""
def spread(kick,title,lede,cta1,cta1href,cta2=None,cta2href=None,folio=""):
    c2=f'<a class="btn line" href="{cta2href}">{cta2}</a>' if c2 else ''
    return f"""<section class="spread"><div class="wrap"><p class="kick">{kick}</p><h2>{title}</h2><p class="lede">{lede}</p>
<div class="actions"><a class="btn" href="{cta1href}">{cta1}</a>{c2}</div>{folio}</div></section>"""
PAGES={}
def page(slug,title,desc,body,canon=None):
    PAGES[slug]=(title,desc,body,canon or (BASE+"/" if slug=="" else BASE+"/"+slug+"/"))
LOOKS=[
 ("precision-bob","Precision Bob","Precision · Short form","hero-crop.jpg","A sharp architectural bob with a deep side part — the atelier's signature study in line and shine."),
 ("long-layers","Long Layers in Motion","Movement · Long","look-long.jpg","Chestnut lengths caught mid-motion; layering that moves without losing weight at the ends."),
 ("coily-sculpture","Coily Sculpture","Texture · Coily","look-curl.jpg","A rounded sculptural silhouette celebrating natural coil pattern, shaped dry and finished with intention."),
 ("full-fringe","Full Fringe Study","Precision · Fringe","look-fringe.jpg","A sharp full fringe as graphic device — cut dry, checked in motion, never rushed."),
 ("copper-melt","Copper Melt","Color · Dimensional","look-color.jpg","Deep root melting into luminous copper-rose ends; tonal depth built in layers, not a single process."),
 ("twisted-updo","Twisted Editorial Updo","Occasion · Editorial","look-updo.jpg","Architectural loops and one deliberate loose strand — occasion styling without clichés."),
 ("platinum-pixie","Platinum Pixie","Short form · Color","look-short.jpg","A textured platinum crop; tone maintained, edges soft, attitude intact."),
 ("hair-toss","The Toss","Movement · Editorial","look-motion.jpg","Backstage energy frozen at the peak — the hair itself as subject, neckline crop, flying strands."),
 ("texture-macro","Strand Study N°1","Texture · Detail","detail-texture.jpg","Honey and espresso waves at macro distance — the material everything else is built from."),
]
STYLISTS=[
 ("STY-01","June Park","Precision cutting · short form","precision,short","Tue–Sat","hero-crop.jpg"),
 ("STY-02","Mateo Reyes","Color artistry · dimensional blondes","color,balayage","Wed–Sun","look-color.jpg"),
 ("STY-03","Amara Diallo","Texture & curl specialist","texture,coily","Tue–Fri","look-curl.jpg"),
 ("STY-04","Sofia Marchetti","Editorial & occasion","editorial,occasion","Thu–Sun","look-updo.jpg"),
 ("STY-05","Ren Ishida","Creative color · fringe detail","color,fringe","Mon–Fri","look-fringe.jpg"),
]
SERVICES=[
 ("Signature cut",85,60,"Consultation, cleanse, precision cut, finish style."),
 ("Restyle / transformation",120,90,"Longer appointment for a considered change of shape."),
 ("Single-process color",140,120,"Root-to-end or regrowth application; toner included."),
 ("Balayage / lived-in blond",240,180,"Hand-painted dimension with toner and bond care."),
 ("Gloss / toner refresh",75,45,"Tone correction and shine between color visits."),
 ("Texture / curl shaping",95,75,"Cut and shaped with your pattern, dry-finished."),
 ("Treatment ritual",60,40,"Conditioning and scalp ritual with massage."),
 ("Occasion styling",110,60,"Editorial or event styling; trial available."),
 ("Fringe trim",15,15,"Between-visit fringe maintenance."),
]
