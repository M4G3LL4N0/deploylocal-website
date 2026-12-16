#!/usr/bin/env python3
"""Part 3: Strandline lookbook, discovery, stylists, studio, booking, desk, calculator + concepts + showcase."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_hair_part2.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__h2__"]=None; del PAGES["__h2__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

def svc_opts():
    return "".join(f'<option value="{i}" data-min="{m}" data-price="{p}">{n} — {m} min · ${p} (illustrative)</option>' for i,(n,p,m,_) in enumerate(SERVICES))
def sty_opts():
    return '<option value="">No preference</option>'+"".join(f'<option value="{sid}">{n} — {sp.split("·")[0]}</option>' for sid,n,sp,_,_,_ in STYLISTS)

# ---------- LOOKBOOK ----------
page("lookbook","The lookbook","Nine fictional editorial studies with category filters, fullscreen viewing and keyboard navigation.",
f"""<section class="spread"><div class="wrap"><p class="kick">Signature · the lookbook</p><h1>Issue N°01, <em>nine looks.</em></h1>
<p class="lede">An independent fashion publication, not a gallery grid. Filter by story, open any study fullscreen, move with arrows, keys or touch. Every image a fictional editorial study — never a customer result, never a promise.</p>
<div class="pills verm" id="lookFilters" role="group" aria-label="Filter looks"><button data-f="all" aria-pressed="true">All nine</button><button data-f="Precision" aria-pressed="false">Precision</button><button data-f="Texture" aria-pressed="false">Texture</button><button data-f="Color" aria-pressed="false">Color</button><button data-f="Movement" aria-pressed="false">Movement</button><button data-f="Short" aria-pressed="false">Short form</button><button data-f="Occasion" aria-pressed="false">Occasion</button><button data-f="Editorial" aria-pressed="false">Editorial</button></div></div></section>
<section class="spread"><div class="wrap"><div class="lookgrid" id="lookGrid">"""+"".join(
f'<figure data-cats="{cats}" data-full="{IMG}/{img}" data-name="{name}" data-note="{note}" tabindex="0" role="button" aria-label="{name} — {cats}, fictional study — open fullscreen"><img loading="lazy" src="{IMG}/{img}" alt="{name} — fictional editorial hair study"><figcaption><b>{name}</b> — {cats}, fictional study</figcaption></figure>'
for _,name,cats,img,note in LOOKS)+"""</div></div></section>
<div class="lightbox" id="lb" hidden role="dialog" aria-modal="true" aria-label="Look fullscreen viewer"><div class="lb-btns"><button id="lbPrev" aria-label="Previous look">←</button><button id="lbNext" aria-label="Next look">→</button><button id="lbClose" aria-label="Close viewer">× Close</button></div><div><img id="lbImg" alt=""><p class="lb-cap" id="lbCap"></p></div></div>
<script>(function(){var figs=[...document.querySelectorAll('#lookGrid figure')];
document.getElementById('lookFilters').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.dataset.f;
document.querySelectorAll('#lookFilters button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
figs.forEach(function(g){g.style.display=(f==='all'||g.dataset.cats.includes(f))?'':'none';});});
var lb=document.getElementById('lb'),img=document.getElementById('lbImg'),cap=document.getElementById('lbCap'),cur=0,dir=1;
function vis(){return figs.filter(function(g){return g.style.display!=='none';});}
function open(i,d){var v=vis();if(!v.length)return;cur=(i+v.length)%v.length;dir=d||1;
img.style.transition='none';img.style.transform='translateX('+(40*dir)+'px)';img.style.opacity='0';
img.src=v[cur].dataset.full;img.alt=v[cur].dataset.name+' — fictional editorial study';
img.onload=function(){img.style.transition='transform .28s ease,opacity .28s ease';img.style.transform='none';img.style.opacity='1';};
cap.textContent=v[cur].dataset.name+' — '+v[cur].dataset.note;lb.hidden=false;document.getElementById('lbClose').focus();}
function close(){lb.hidden=true;}function step(d){open(cur+d,d);}
figs.forEach(function(g){g.addEventListener('click',function(){open(vis().indexOf(g),1);});
g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(vis().indexOf(g),1);}});});
document.getElementById('lbClose').onclick=close;document.getElementById('lbPrev').onclick=function(){step(-1);};document.getElementById('lbNext').onclick=function(){step(1);};
lb.addEventListener('click',function(e){if(e.target===lb)close();});
document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1);});
var tx=null;lb.addEventListener('touchstart',function(e){tx=e.changedTouches[0].clientX;},{passive:true});
lb.addEventListener('touchend',function(e){if(tx==null)return;var dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>40)step(dx<0?1:-1);tx=null;},{passive:true});
window.__look={open:open,count:function(){return figs.length;}};})();</script>""")

# ---------- COLLECTIONS ----------
page("lookbook/collections","Three collections","Precision, texture and color — three composed sequences with the inspiration behind each.",
"""<section class="spread"><div class="wrap"><p class="kick">Lookbook · collections</p><h1>Three <em>stories.</em></h1><p class="lede">Each collection is a composed sequence with its visual inspiration stated outright. Studies, not guarantees.</p></div></section>"""+ "".join(
f"""<section class="spread"><div class="wrap"><p class="kick">Collection {i}</p><h2>{t}</h2><p class="lede">{d}</p>
<div class="ed2"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{a}" alt="{t} lead study — fictional editorial"><p class="cap">Lead study · fictional</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{b}" alt="{t} second study — fictional editorial"><p class="cap">Second study · fictional</p></figure></div></div></section>"""
for i,(t,d,a,b) in enumerate([
 ("Line & Discipline","Inspiration: Swiss typography and architecture — hair reduced to line, shine and exact edges.","hero-crop.jpg","look-fringe.jpg"),
 ("Weight & Air","Inspiration: movement photography and dance — lengths that fly and land, coils with gravity and grace.","look-long.jpg","look-curl.jpg"),
 ("Fire, Diluted","Inspiration: oxidized copper and dried roses — warmth built translucent, never flat.","look-color.jpg","detail-texture.jpg")],1)))

# ---------- DISCOVER ----------
TAGS={"precision-bob":["short","straight","low","none","editorial"],"long-layers":["long","wavy","medium","none","everyday"],
"coily-sculpture":["medium","coily","medium","none","everyday"],"full-fringe":["medium","straight","low","none","editorial"],
"copper-melt":["medium","wavy","high","warm","editorial"],"twisted-updo":["long","straight","high","none","occasion"],
"platinum-pixie":["short","straight","high","cool","editorial"],"hair-toss":["long","wavy","low","none","editorial"],
"texture-macro":["any","curly","low","warm","editorial"]}
import json as _j
page("discover","Hairstyle discovery","Browse fictional inspiration by length, texture, maintenance, color and occasion. Filters browse — they never judge.",
f"""<section class="spread"><div class="wrap"><p class="kick">Signature · discovery</p><h1>Browse, <em>don't guess.</em></h1>
<p class="lede">Filters return matching fictional studies from the lookbook — no suitability scores, no uploaded photos, no personal judgments. Anything chemical starts with an in-person consultation.</p>
<div class="ed2"><form class="sim" id="disForm" onsubmit="return false">
<label class="fl">Length<select id="F_len"><option value="">Any</option><option>short</option><option>medium</option><option>long</option></select></label>
<label class="fl">Texture<select id="F_tex"><option value="">Any</option><option>straight</option><option>wavy</option><option>curly</option><option>coily</option></select></label>
<label class="fl">Maintenance appetite<select id="F_mnt"><option value="">Any</option><option>low</option><option>medium</option><option>high</option></select></label>
<label class="fl">Color inspiration<select id="F_col"><option value="">Any</option><option>none</option><option>warm</option><option>cool</option></select></label>
<label class="fl">Occasion<select id="F_occ"><option value="">Any</option><option>everyday</option><option>occasion</option><option>editorial</option></select></label>
<div class="fbtns"><button class="btn verm" type="button" id="F-save">Save visible to inspiration list</button><button class="btn line" type="button" id="F-clear">Clear list</button></div>
<div class="data" id="F-saved" aria-live="polite">Inspiration list: empty (stored in this page only).</div></form>
<div><div class="lookgrid" id="disGrid" style="grid-template-columns:1fr 1fr">"""+"".join(
f'<figure data-slug="{s}" tabindex="0"><img loading="lazy" src="{IMG}/{img}" alt="{n} — fictional study"><figcaption><b>{n}</b>{c}</figcaption></figure>' for s,n,c,img,_ in LOOKS)+"""</div></div></div></div></section>
<script>(function(){var tags="""+_j.dumps(TAGS)+""";
function apply(){var f={len:F_len.value,tex:F_tex.value,mnt:F_mnt.value,col:F_col.value,occ:F_occ.value};
document.querySelectorAll('#disGrid figure').forEach(function(g){var t=tags[g.dataset.slug];var ok=(!f.len||t[0]===f.len)&&(!f.tex||t[1]===f.tex||(f.tex==='curly'&&t[1]==='coily'))&&(!f.mnt||t[2]===f.mnt)&&(!f.col||t[3]===f.col)&&(!f.occ||t[4]===f.occ);g.style.display=ok?'':'none';});}
['F_len','F_tex','F_mnt','F_col','F_occ'].forEach(function(id){document.getElementById(id).addEventListener('change',apply);});
var saved=[];document.getElementById('F-save').onclick=function(){document.querySelectorAll('#disGrid figure').forEach(function(g){if(g.style.display!=='none'&&!saved.includes(g.dataset.slug))saved.push(g.dataset.slug);});
document.getElementById('F-saved').textContent='Inspiration list ('+saved.length+'): '+saved.join(', ')+(saved.length?' — show these at your consultation (fictional).':' (stored in this page only).');};
document.getElementById('F-clear').onclick=function(){saved=[];document.getElementById('F-saved').textContent='Inspiration list: empty (stored in this page only).';};
window.__discover={apply:apply,saved:function(){return saved;}};})();</script>""")

# ---------- STYLISTS ----------
page("stylists","Stylist directory","Five fictional personas with distinct obsessions, illustrative availability and portfolio entry points.",
f"""<section class="spread"><div class="wrap"><p class="kick">Signature · the chairs (all fictional)</p><h1>Pick an <em>obsession.</em></h1>
<p class="lede">Personas, not people: no qualifications, no years, no celebrity clients, no reviews. The same identifiers (STY-01…) run through booking and the desk.</p>
<div class="pills" id="styFilters" role="group" aria-label="Filter stylists"><button data-f="all" aria-pressed="true">Everyone</button><button data-f="precision" aria-pressed="false">Precision</button><button data-f="color" aria-pressed="false">Color</button><button data-f="texture" aria-pressed="false">Texture</button><button data-f="editorial" aria-pressed="false">Editorial</button><button data-f="occasion" aria-pressed="false">Occasion</button></div></div></section>
<section class="spread"><div class="wrap"><div class="ed3" id="styGrid">"""+"".join(
f"""<div data-tags="{tags}"><p class="no">{sid} · {days}</p><h3>{n}</h3><p>{sp}.</p>
<figure style="margin:0 0 10px"><img class="frame" loading="lazy" src="{IMG}/{img}" alt="{n} signature study — fictional campaign portrait"></figure>
<div class="actions" style="margin-top:6px"><a class="btn" href="{BASE}/stylists/work/#{sid}">View portfolio</a><a class="btn line" href="{BASE}/booking/?sty={sid}">Book {n.split()[0]}</a></div></div>"""
for sid,n,sp,tags,days,img in STYLISTS)+"""</div></div></section>
<script>(function(){document.getElementById('styFilters').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.dataset.f;
document.querySelectorAll('#styFilters button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
document.querySelectorAll('#styGrid>div').forEach(function(d){d.style.display=(f==='all'||d.dataset.tags.includes(f))?'':'none';});});})();</script>""")

# ---------- PORTFOLIO ----------
page("stylists/work","Portfolio views","One study wall per fictional stylist — signature looks with honest framing.",
"""<section class="spread"><div class="wrap"><p class="kick">Stylists · portfolio</p><h1>Five walls, <em>five eyes.</em></h1><p class="lede">Each wall gathers that persona's signature studies. Fictional campaign work — never client results.</p>
<div class="pills" id="wBtns" role="group" aria-label="Choose a stylist wall">"""+"".join(
f'<button data-w="{sid}" aria-pressed="{"true" if i==0 else "false"}">{n}</button>' for i,(sid,n,_,_,_,_) in enumerate(STYLISTS))+"""</div></div></section>
<section class="spread"><div class="wrap"><div id="wall"></div></div></section>
<script>(function(){var looks="""+look_data_js()+""";var walls={"STY-01":["precision-bob","full-fringe","texture-macro"],"STY-02":["copper-melt","long-layers","texture-macro"],"STY-03":["coily-sculpture","long-layers","texture-macro"],"STY-04":["twisted-updo","hair-toss","copper-melt"],"STY-05":["full-fringe","copper-melt","platinum-pixie"]};
var names="""+_j.dumps({s:n for s,n,_,_,_,_ in STYLISTS})+""";
function show(sid){var w=document.getElementById('wall');w.innerHTML='<h2>'+names[sid]+' <em>'+sid+'</em></h2><div class="lookgrid">'+walls[sid].map(function(s){var l=looks.filter(function(x){return x.slug===s;})[0];
return '<figure><img loading="lazy" src="/assets/omega/strandline/'+l.img+'" alt="'+l.name+' — fictional study"><figcaption><b>'+l.name+'</b>'+l.cats+'</figcaption></figure>';}).join('')+'</div><p class="cap">Fictional wall — illustrative availability per the directory; booking uses the same '+sid+' identifier.</p>';
document.querySelectorAll('#wBtns button').forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.w===sid));});}
document.getElementById('wBtns').addEventListener('click',function(e){var b=e.target.closest('button');if(b)show(b.dataset.w);});
var h=(location.hash||'').replace('#','');show(walls[h]?h:'STY-01');window.__wall=show;})();</script>""")

# ---------- STUDIO ----------
page("studio","Color & texture studio","Warm and cool families, layered tonal studies and texture galleries — inspiration with honest limits.",
f"""<section class="spread"><div class="wrap"><p class="kick">Signature · color & texture</p><h1>Swatches <em>that behave.</em></h1>
<p class="lede">Digital color inspires; it never predicts. Outcomes depend on starting level, history, condition and a professional's assessment. No formulas, no bleach guidance, no guaranteed shades.</p></div></section>
<section class="spread"><div class="wrap"><div class="ed2"><div>
<fieldset><legend>Color family</legend><div class="pills verm" id="famBtns" role="group" aria-label="Color family"><button data-fam="warm" aria-pressed="true">Warm coppers</button><button data-fam="cool" aria-pressed="false">Cool ash</button><button data-fam="neutral" aria-pressed="false">Neutral lived-in</button></div>
<div id="famSw" style="display:flex;height:120px;border:2px solid var(--ink);margin-top:12px" role="img" aria-label="Layered tonal gradient study"></div>
<p class="cap" id="famNote" aria-live="polite"></p></fieldset></div>
<div><h2>Layered studies</h2><p style="max-width:60ch">Three gradients, three attitudes. The copper melt study sits at the center of the warm family; ash lives opposite. Your canvas decides the route.</p>
<div class="ed2"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/look-color.jpg" alt="Dimensional copper-rose color study"><p class="cap">Copper melt · fictional</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/detail-texture.jpg" alt="Macro strand texture study"><p class="cap">Strand study · fictional</p></figure></div></div></div></div></section>
<section class="spread"><div class="wrap"><h2>Texture gallery</h2><div class="lookgrid">"""+"".join(
f'<figure><img loading="lazy" src="{IMG}/{i}" alt="{n} — fictional texture study"><figcaption><b>{n}</b>fictional study</figcaption></figure>' for i,n in [("look-curl.jpg","Coily sculpture"),("look-long.jpg","Weight & air"),("look-motion.jpg","The toss")])+"""</div></div></section>
<script>(function(){var fams={warm:{g:'linear-gradient(90deg,#3a1c0d,#8a3c14,#d4692a,#f0a35e)',n:'Warm coppers — depth at the root, light at the ends. Fades honestly toward gold; gloss refreshes keep it true.'},cool:{g:'linear-gradient(90deg,#1c1a18,#4a4a48,#8f8b80,#d8d2c2)',n:'Cool ash — smoke over shadow. Demands a light canvas and regular toning; warmth always returns first.'},neutral:{g:'linear-gradient(90deg,#241a10,#5c452a,#a08050,#e0c896)',n:'Neutral lived-in — the lowest-maintenance dimension. Regrowth blurs, appointments stretch, hair still reads finished.'}};
function set(f){document.getElementById('famSw').style.background=fams[f].g;document.getElementById('famNote').textContent=fams[f].n;}
document.getElementById('famBtns').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;set(b.dataset.fam);
document.querySelectorAll('#famBtns button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
set('warm');window.__fam=set;})();</script>""")

# ---------- PRICING ----------
page("pricing","Service & price guide","Every service with duration and illustrative price. The numbers in booking and the desk come from this table.",
"""<section class="spread"><div class="wrap"><p class="kick">Pricing · fictional guide</p><h1>On the <em>menu.</em></h1><p class="lede">Illustrative prices for a fictional atelier. Real work is quoted after consultation; nothing here charges anyone.</p>
<div style="overflow-x:auto"><table class="spec"><tr><th>Service</th><th>Minutes</th><th>Illustrative $</th><th>Notes</th></tr>"""+"".join(
f"<tr><td>{n}</td><td>{m}</td><td>${p}</td><td>{d}</td></tr>" for n,p,m,d in SERVICES)+"""</table></div>
<p class="cap">Additions in booking: finish style +$25 (15 min) · treatment ritual +$60 (40 min) · gloss refresh +$75 (45 min).</p>
<div class="actions"><a class="btn verm" href="/examples/hair-salons/booking/">Book from this guide</a><a class="btn line" href="/examples/hair-salons/membership/">Maintenance rhythms</a></div></div></section>""")
