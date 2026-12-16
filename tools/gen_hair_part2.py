#!/usr/bin/env python3
"""Part 2: Strandline signature pages + concepts + showcase + write all files."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_hair_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__home__"]=None; del PAGES["__home__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

STRAND_JS = r"""
<script>(function(){var cv=document.getElementById('strand-cv');if(!cv)return;var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,2);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var t=Math.random()*10,run=!reduce;
var strands=[];for(var i=0;i<28;i++)strands.push({y:i/28,a:.25+Math.random()*.5,f:.4+Math.random()*.9,p:Math.random()*7,c:i%5===0?'#c93312':(i%3===0?'#8a8478':'#e9e0cd')});
function draw(){t+=.008;ctx.clearRect(0,0,W,H);ctx.lineWidth=1.4;
for(var i=0;i<strands.length;i++){var s=strands[i];ctx.beginPath();ctx.strokeStyle=s.c;ctx.globalAlpha=.75;
for(var x=0;x<=W;x+=14){var y=s.y*H+Math.sin(x/W*6.28*s.f+t+s.p)*22*s.a+Math.sin(x/W*12.56*s.f-t*1.4)*7;x?ctx.lineTo(x,y):ctx.moveTo(x,y);}ctx.stroke();}
ctx.globalAlpha=1;if(run)requestAnimationFrame(draw);}
var io=new IntersectionObserver(function(e){var vis=e[0].isIntersecting;if(reduce||!vis)return;if(!run){run=true;draw();}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden){run=false;}else if(!reduce){run=true;draw();}});
draw();})();</script>"""

def look_data_js():
    items=[]
    for slug,name,cats,img,note in LOOKS:
        items.append(f'{{slug:"{slug}",name:"{name}",cats:"{cats}",img:"{img}",note:{note!r}}}')
    return "["+",".join(items)+"]"

# ---------- HOME ----------
page("", "Hair, edited like a magazine",
 "Strandline Hair Atelier — a fictional fashion-editorial hair studio: interactive lookbook, stylist directory, appointment engine and honest salon economics.",
 f"""<div class="marq" aria-hidden="true"><div>&nbsp;Cut · Color · Texture · Occasion · Editorial ·&nbsp;Cut · Color · Texture · Occasion · Editorial ·&nbsp;Cut · Color · Texture · Occasion · Editorial ·&nbsp;Cut · Color · Texture · Occasion · Editorial ·</div></div>
<section class="spread"><div class="wrap"><div class="hero-grid"><div>
<p class="kick">N°01 — the atelier issue · fictional studio</p>
<h1>Hair, <em>edited.</em></h1>
<p class="lede">Strandline is a fictional hair atelier run like an independent fashion magazine: precision cuts, dimensional color, celebrated texture — every look an invented editorial study, every visit a considered appointment. Nothing here books, employs or guarantees anything real.</p>
<div class="actions"><a class="btn verm" href="{BASE}/lookbook/">Open the lookbook</a><a class="btn" href="{BASE}/booking/">Book a chair</a></div>
<div class="rule-double"></div>
<p class="cap">P.01 — nine editorial studies · five fictional stylists · one honest price guide</p></div>
<figure class="hero-fig"><span class="stamp">Fictional<br>campaign</span><img src="{IMG}/hero-crop.jpg" alt="Editorial campaign portrait of a fictional model with a precision bob" fetchpriority="high"><figcaption>Cover study — precision bob · fictional model</figcaption></figure></div>
<canvas class="strands" id="strand-cv" role="img" aria-label="Slow animated field of flowing hair-like strands in ink, paper and vermilion" style="margin-top:34px"></canvas>
<p class="cap">Procedural strand field — original canvas work; still when reduced-motion is set or offscreen.</p></div></section>{STRAND_JS}
<section class="spread"><div class="wrap"><p class="kick">N°02 — the looks</p><h2>Nine studies, <em>no filler.</em></h2>
<div class="lookgrid">""" + "".join(
f'<figure><img loading="lazy" src="{IMG}/{img}" alt="{name} — fictional editorial hair study"><figcaption><b>{name}</b>{cats}</figcaption></figure>' for _,name,cats,img,_ in LOOKS[:6]) + f"""</div>
<div class="actions"><a class="btn" href="{BASE}/lookbook/">Full lookbook</a><a class="btn line" href="{BASE}/discover/">Find your inspiration</a></div></div></section>
<section class="spread"><div class="wrap"><p class="kick">N°03 — the people (fictional)</p><h2>Five chairs, <em>five obsessions.</em></h2>
<div class="ed3">""" + "".join(
f'<div><p class="no">{sid}</p><h3>{n}</h3><p>{sp}</p><p class="cap"> fictional persona · {days}</p></div>' for sid,n,sp,_,days,_ in STYLISTS) + f"""</div>
<div class="actions"><a class="btn" href="{BASE}/stylists/">Meet the (fictional) stylists</a></div></div></section>
<section class="spread"><div class="wrap"><div class="ed2"><div class="card verm-top"><h3>The price guide</h3><p>Every service, duration and illustrative price on one page. No surprises, no asterisks, no fake scarcity.</p><a class="more" href="{BASE}/pricing/">Read the guide →</a></div>
<div class="card"><h3>The honest calculator</h3><p>What extra bookings are worth after capacity, attendance and margins — shown with the math.</p><a class="more" href="{BASE}/calculator/">Open the calculator →</a></div></div></div></section>""", BASE+"/")

# ---------- INFO PAGES ----------
INFO=[
("services","Services, the full menu","Cuts, color, texture, treatments and occasion styling — every category with durations and honest boundaries.",
 [("Cut with intention","Precision work starts with a consultation and ends with a finish style you can repeat at home. Restyles get a longer appointment because change deserves unhurried decisions."),
 ("Color as craft","Single process, balayage, gloss — outcomes depend on starting point, history and hair condition. This atelier promises process, never a guaranteed shade."),
 ("Texture, celebrated","Curl and coil patterns are cut dry and shaped to live their best life with your routine, not against it.")],
 [("Price guide",BASE+"/pricing/"),("Book",BASE+"/booking/")]),
("cuts","Haircut & styling","Consultation-led precision cuts for all lengths, with restyle appointments for bigger changes.",
 [("The signature cut (60 min)","Consultation, cleanse, precision cut, finish style. You leave knowing how to recreate it — or knowing exactly what to ask next time."),
 ("Restyles (90 min)","A considered change of shape gets room to breathe: try, check in motion, adjust. No rushed transformations."),
 ("Fringe trims (15 min)","Between-visit maintenance for fringe wearers — quick, exact, illustrative price.")],
 [("Stylists",BASE+"/stylists/"),("Pricing",BASE+"/pricing/")]),
("color","Hair coloring","Single-process color, gloss and creative color — with honest expectations about lift, tone and upkeep.",
 [("Single process","Root-to-end or regrowth coverage with toner. What it covers, what it cannot lift, and how often tone needs refreshing."),
 ("Creative color","Coppers, roses, high-contrast placement — planned around your canvas and your maintenance appetite. Digital swatches inspire; they never promise."),
 ("The honesty rule","No chemical formulas, no bleach-at-home guidance, no guaranteed outcomes. Individual assessment happens in the chair.")],
 [("Color studio",BASE+"/studio/"),("Balayage",BASE+"/balayage/")]),
("balayage","Highlights & balayage","Hand-painted dimension and lived-in blondes, with toner and bond care built in.",
 [("Lived-in dimension","Soft regrowth, lower maintenance, light that moves when you do. The 180-minute appointment includes painting, processing, toner and finish."),
 ("Blondes, maintained","Toner refreshes between full visits keep dimension honest. The membership page sketches a maintenance rhythm.")],
 [("Color",BASE+"/color/"),("Membership",BASE+"/membership/")]),
("texture","Texture & curl services","Curl-by-curl shaping, dry finishing and routines built around your pattern.",
 [("Shaped dry","Curls are cut in their natural state so length and shape are honest on day one and day thirty."),
 ("Pattern, not prescription","No curl-typing judgments, no product mandates — education and options, fitted to your routine.")],
 [("Stylists",BASE+"/stylists/"),("Treatments",BASE+"/treatments/")]),
("treatments","Hair treatments","Conditioning rituals, scalp care and the honest limits of repair.",
 [("Treatment ritual (40 min)","Cleanse, conditioning, scalp massage — maintenance and comfort, not miracles."),
 ("What treatments cannot do","No restoration guarantees, no hair-loss promises, no medical claims. Scalp concerns beyond cosmetics go to qualified clinicians.")],
 [("Membership",BASE+"/membership/"),("FAQ",BASE+"/faq/")]),
("creative","Creative styling","Editorial shapes, fashion color and photographic finishes for portfolios and bold appetites.",
 [("Editorial sessions","Longer bookings for constructed shapes and finishes meant to be photographed — including the atelier's own fictional campaigns."),
 ("Consultation first","Creative work starts with reference images and an honest feasibility conversation, never a promise.")],
 [("Lookbook",BASE+"/lookbook/"),("Occasion",BASE+"/occasion/")]),
("occasion","Occasion styling","Event and bridal-party styling with trials, timing plans and calm mornings.",
 [("The trial","A dedicated appointment to build the style, photograph it and note what it needs on the day."),
 ("The morning","Staggered start times per head, touch-up kits, one calm point of contact. Illustrative timing in the booking engine.")],
 [("Booking",BASE+"/booking/"),("Stylists",BASE+"/stylists/")]),
("experience","The salon experience","What a visit feels like: consultation, cleanse ritual, unhurried work, honest checkout.",
 [("Arrival","Consultation with references, honest timing, no upsell scripts. Coats, coffee, a chair that fits."),
 ("In the chair","Cleanse ritual, considered work, explanations as you go. Phones welcome, magazines optional, pressure absent."),
 ("Checkout","Rebooking only if you want it, product only if you ask, the price you saw in the guide.")],
 [("About",BASE+"/about/"),("Membership",BASE+"/membership/")]),
("about","About the (fictional) studio","Why Strandline exists as a demonstration: fashion rigor, honest operations, invented people.",
 [("Fictional, specifically","Every model, stylist, price and review-free claim is invented. Resemblance to real studios is unintentional; impersonation is not the game."),
 ("How we would work","Consultation before scissors, process before promises, maintenance only when wanted. The process pages are the behavior contract."),
 ("The team is invented","Five personas with service obsessions — no names of real people, no credentials, no clientele claims.")],
 [("Stylists",BASE+"/stylists/"),("Journal",BASE+"/journal/")]),
("journal","Journal","Notes on craft, maintenance and the ideas behind the collections. Educational, never prescriptive.",
 [("From the studio desk","Short essays: why fringes are checked in motion, how toner fades honestly, what a trial morning teaches."),
 ("No advice column","General education only. Individual hair, scalp and chemical questions belong with a qualified professional in person.")],
 [("Lookbook",BASE+"/lookbook/"),("Education",BASE+"/discover/")]),
("faq","FAQ","Honest boundaries: bookings, prices, hair questions and what this site never does.",
 [("Is this a real salon?","No. Strandline is a fictional demonstration. No bookings, charges, messages or services are real."),
 ("Will my hair look like the photos?","The campaign images are fictional editorial studies, not customer results and not guarantees. Consultation determines what is achievable for you."),
 ("Do you take my data?","No. Booking, discovery saves and dashboard state live in the page only.")],
 [("Contact",BASE+"/contact/"),("Pricing",BASE+"/pricing/")]),
("contact","Contact the (fictional) atelier","A synthetic contact form: validated in the page, filed locally, never sent anywhere.",
 [("What this form does","Checks a category, a message and a preferred reply window, then files a local reference. Nobody reads it because nobody receives it."),
 ("Prefer to play customer?","The booking engine is the full simulated journey; the desk shows the business side of the same counter.")],
 [("Booking",BASE+"/booking/"),("FAQ",BASE+"/faq/")]),
]
for slug,title,desc,sections,links in INFO:
    body = f"""<section class="spread"><div class="wrap"><p class="kick">{slug} · fictional atelier</p><h1 style="font-size:clamp(44px,7vw,96px)">{title}</h1><p class="lede">{desc}</p><div class="rule-double"></div></div></section>"""
    for h,p in sections:
        body += f'<section class="spread"><div class="wrap"><h2>{h}</h2><p style="max-width:70ch">{p}</p></div></section>'
    body += '<section class="spread"><div class="wrap"><div class="ed2">'+"".join(
        f'<div class="card"><h3>{t}</h3><a class="more" href="{h}">Open →</a></div>' for t,h in links)+'</div></div></section>'
    page(slug,title,desc,body)
