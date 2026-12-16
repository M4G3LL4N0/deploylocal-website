#!/usr/bin/env python3
"""Part 2: Maquette home, archive, studies, models."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_arc_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__m__"]=None; del PAGES["__m__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

STUDIES=[
 ("concrete-house","P.01","Concrete House","A sculptural dwelling around one court","concrete-house.jpg","Massing, court, stair, material"),
 ("pavilion","P.02","Light Pavilion","A cultural room under a lattice roof","pavilion.jpg","Roof, room, water, sky"),
 ("timber-works","P.03","Timber Works","A workplace of beams and daylight","timber.jpg","Span, light, air, work"),
 ("adaptive","P.04","Hall Conversion","Old brick, new steel, honest joint","reuse.jpg","Keep, cut, insert, reveal"),
]
ATRIUM_HTML = """<canvas class="glview" id="GLV" role="img" aria-label="Interactive 3D pavilion model. Drag to orbit, scroll to zoom."></canvas>
<div class="gl-fallback" id="GLF"><h3>Static study — Court House (fictional)</h3>
<svg viewBox="0 0 400 260" style="width:100%;background:#fff;border:1px solid #111110" role="img" aria-label="Isometric line drawing fallback of the pavilion"><g fill="none" stroke="#111110" stroke-width="2"><path d="M200 30 L330 100 L330 200 L200 250 L70 200 L70 100 Z"/><path d="M200 30 L200 90 M70 100 L200 150 L330 100 M200 150 L200 250"/></g><text x="200" y="245" text-anchor="middle" font-family="monospace" font-size="11">FIG.3D — COURT HOUSE, ISO (FALLBACK)</text></svg>
<p style="font-size:14px">WebGL is unavailable here, so this static isometric stands in. Nothing is lost: every viewpoint, layer and material below is described in text.</p></div>
<p class="cap" id="GL-cap">COURT HOUSE N°1 — procedural pavilion · drag to orbit · scroll to zoom · touch supported</p>"""
ATRIUM_JS = """<script src="/examples/architecture/assets/atrium.js"></script>
<script>(function(){var M=null;
function boot(){if(typeof AtriumGL==='undefined'){document.getElementById('GLF').style.display='block';document.getElementById('GLV').style.display='none';return null;}
var m=new AtriumGL(document.getElementById('GLV'),{fallback:document.getElementById('GLF')});return m;}
M=boot();window.__atrium=function(){return M;};
if(!M||!M.ready){return;}
function wire(id,fn){var el=document.getElementById(id);if(el)el.addEventListener('click',function(e){var b=e.target.closest('button');fn(b||el,e);});}
wire('GL-views',function(b){if(!b.dataset.v)return;M.setView(b.dataset.v);
document.querySelectorAll('#GL-views button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
var ex=document.getElementById('GL-ex');if(ex)ex.addEventListener('input',function(e){M.setExplode(+e.target.value/100);document.getElementById('GL-exv').textContent=e.target.value+'%';});
wire('GL-mats',function(b){if(!b.dataset.m)return;M.setPalette(b.dataset.m);
document.querySelectorAll('#GL-mats button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
document.getElementById('GL-matnote').textContent='Material study: '+b.dataset.m+' — illustrative appearance, not a product.';});
var sun=document.getElementById('GL-sun');if(sun)sun.addEventListener('input',function(e){M.setSun(+e.target.value);document.getElementById('GL-sunv').textContent=e.target.value+'°';});
wire('GL-parts',function(b){if(!b||!b.dataset.p)return;M.highlight(b.dataset.p);
document.getElementById('GL-partnote').textContent='ANNOTATION — '+b.dataset.p+': '+b.dataset.d;
document.querySelectorAll('#GL-parts button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
var rs=document.getElementById('GL-reset');if(rs)rs.onclick=function(){M.setView('aerial');M.setExplode(0);M.highlight('none');if(ex){ex.value=0;document.getElementById('GL-exv').textContent='0%';}};
})();</script>"""

# ---------- HOME ----------
page("","An exhibition, not a homepage",
 "Maquette — a fictional architecture studio presented as a curated exhibition: manifesto, form, space, material, light, context, practice.",
 """<section class="block"><div class="wrap"><p class="kick">Exhibition N°17 · fictional studio</p><h1>Space, <em>argued.</em></h1>
<p class="lede">Maquette is a fictional architecture studio shown the way museums show buildings: manifesto first, then form, space, material, light, context, practice. All models, drawings and projects are invented studies.</p>
<div class="actions"><a class="btn acc" href="/examples/architecture/models/">Enter the model gallery</a><a class="btn" href="/examples/architecture/archive/">Browse the archive</a></div></div></section>
<section class="block"><div class="wrap"><div class="exhibit">
<div><p class="pno">01 / MANIFESTO</p><h3>Massing before material.</h3><p>Section before render. Daylight before decoration. The philosophy page states the whole position in five minutes.</p><a href="/examples/architecture/philosophy/">Read →</a></div>
<div><p class="pno">02 / FORM</p><h3>One pavilion, orbited.</h3><p>A procedural Court House turns under your pointer — real geometry, real camera, no downloads.</p><a href="/examples/architecture/models/">Orbit →</a></div>
<div><p class="pno">03 / SPACE</p><h3>Four projects, four plans.</h3><p>Concrete, lattice, timber, brick — each with its own rooms and reasons.</p><a href="/examples/architecture/archive/">Study →</a></div>
</div></div></section>
<section class="block"><div class="wrap"><div class="exhibit">
<div><p class="pno">04 / MATERIAL</p><h3>Concrete, timber, stone.</h3><p>Switch the model's skin and watch light renegotiate every surface.</p><a href="/examples/architecture/materials/">Touch →</a></div>
<div><p class="pno">05 / LIGHT</p><h3>Sun, scheduled.</h3><p>Morning to dusk across the same court — shadows computed, never painted.</p><a href="/examples/architecture/daylight/">Track →</a></div>
<div><p class="pno">06 / PRACTICE</p><h3>Process, priced.</h3><p>Consultation to brief to desk to honest economics — the studio, simulated.</p><a href="/examples/architecture/consultation/">Begin →</a></div>
</div></div></section>""", BASE+"/")

# ---------- ARCHIVE ----------
page("archive","Project archive",
 "Four fictional studies with distinct identities — filter by material, type and light. No clients, no dates, no awards.",
 """<section class="block"><div class="wrap"><p class="kick">Archive · four fictions</p><h1>Built <em>never.</em></h1>
<p class="lede">Studies, not commissions. Filter them, open them, argue with them — each carries its own photographs, drawings, palette and doubts.</p>
<div class="pills acc" id="arcF" role="group" aria-label="Filter projects"><button data-f="all" aria-pressed="true">All four</button><button data-f="concrete" aria-pressed="false">Concrete</button><button data-f="timber" aria-pressed="false">Timber</button><button data-f="house" aria-pressed="false">Houses</button><button data-f="public" aria-pressed="false">Public</button></div></div></section>
<section class="block"><div class="wrap"><div class="plist" id="arcList">""" + "".join(
f"""<div class="prow" data-tags="{tags}"><span class="pno">{pno}</span><div><h3>{t}</h3><p>{d}</p></div><a href="{BASE}/studies/{slug}/">Open study →</a></div>"""
for slug,pno,t,d,tags in [("concrete-house","P.01","Concrete House","Dwelling around one court","concrete house"),("pavilion","P.02","Light Pavilion","Cultural room, lattice roof","timber public"),("timber-works","P.03","Timber Works","Workplace of beams","timber"),("adaptive","P.04","Hall Conversion","Brick hall, steel insert","public house")] ) + """</div></div></section>
<script>(function(){document.getElementById('arcF').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.dataset.f;
document.querySelectorAll('#arcF button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
document.querySelectorAll('#arcList .prow').forEach(function(r){r.style.display=(f==='all'||r.dataset.tags.indexOf(f)>=0)?'':'none';});});
window.__archive={count:function(){return document.querySelectorAll('#arcList .prow').length;}};})();</script>""")

page("studies","Project studies index",
 "Four fictional studies, one list — each with its own rooms, drawings and doubts.",
 """<section class="block"><div class="wrap"><p class="kick">Studies · index</p><h1>Four <em>arguments.</em></h1><p class="lede">Dwellings, culture, work, reuse — each study keeps its own layout, photographs and section notes.</p></div></section>
<section class="block"><div class="wrap"><div class="plist">""" + "".join(
f"""<div class="prow"><span class="pno">{pno}</span><div><h3>{t}</h3><p>{d}</p></div><a href="{BASE}/studies/{slug}/">Open study →</a></div>"""
for slug,pno,t,d in [("concrete-house","P.01","Concrete House","Dwelling around one court"),("pavilion","P.02","Light Pavilion","Cultural room, lattice roof"),("timber-works","P.03","Timber Works","Workplace of beams"),("adaptive","P.04","Hall Conversion","Brick hall, steel insert")] ) + """</div></div></section>""")

# ---------- STUDIES (distinct layouts each) ----------
page("studies/concrete-house","P.01 — Concrete House",
 "A sculptural dwelling around one court: massing, section, stair and board-formed skin. Fictional throughout.",
 """<section class="block"><div class="wrap"><p class="kick">P.01 · dwelling · fictional</p><h1>Concrete <em>House.</em></h1>
<p class="lede">One court, one stair, one long slot of window. Philosophy: mass first, openings earned, concrete left honest.</p>
<figure style="margin:0"><img class="frame" src="/assets/omega/maquette/concrete-house.jpg" alt="Concrete residence over water — fictional study"><p class="cap">South elevation — fictional study</p></figure></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div class="card acc-top"><h3>Site (invented)</h3><p>A flat half-acre, one protected oak, western sun. The court turns its back to the road and its face to the tree.</p></div>
<div class="card"><h3>Section</h3><p>Cantilever over water, stair as spine, slot window as clock. Bedrooms bridge; living grounds.</p></div></div>
<table class="spec" style="margin-top:16px"><tr><th>Aspect</th><th>Study note</th></tr><tr><td>Massing</td><td>Two bars, one void</td></tr><tr><td>Material</td><td>Board-formed concrete, oak reveals</td></tr><tr><td>Light</td><td>Slot east, court south, slit west</td></tr></table></div></section>""")
page("studies/pavilion","P.02 — Light Pavilion",
 "A cultural room under a lattice roof: roof, room, water, sky. Fictional throughout.",
 """<section class="block"><div class="wrap"><div class="grid2"><div><p class="kick">P.02 · cultural · fictional</p><h1>Light <em>Pavilion.</em></h1>
<p class="lede">A roof you read from a kilometer away; a room you hear yourself think in. Lattice above, glass within, water between.</p>
<div class="actions"><a class="btn" href="/examples/architecture/daylight/">See its sun study</a></div></div>
<figure style="margin:0"><img class="frame" src="/assets/omega/maquette/pavilion.jpg" alt="Lattice-roof pavilion — fictional study"><p class="cap">Roof and room — fictional study</p></figure></div></div></section>
<section class="block"><div class="wrap"><p class="kick">Sequence</p><h2>Plaza → water → <em>room.</em></h2><p style="max-width:70ch">Arrival across still water, threshold under deep eaves, one uninterrupted gallery. Structure performs; ornament abstains.</p></div></section>""")
page("studies/timber-works","P.03 — Timber Works",
 "A workplace of beams and daylight: span, light, air, work. Fictional throughout.",
 """<section class="block" style="text-align:center"><div class="wrap"><p class="kick">P.03 · workplace · fictional</p><h1>Timber <em>Works.</em></h1>
<p class="lede" style="margin:auto">Glulam spans, skylit atrium, worktables in rows. Commerce with fresh air.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><figure style="margin:0"><img class="frame" src="/assets/omega/maquette/timber.jpg" alt="Timber atrium workplace — fictional study"><p class="cap">Atrium — fictional study</p></figure>
<div><h2>Span <em>charts.</em></h2><table class="spec"><tr><th>Bay</th><th>Study note</th></tr><tr><td>12 m</td><td>Glulam, honest deflection</td></tr><tr><td>Atrium</td><td>Stack air, top light</td></tr><tr><td>Floors</td><td>Exposed deck, acoustic felt</td></tr></table></div></div></div></section>""")
page("studies/adaptive","P.04 — Hall Conversion",
 "Old brick, new steel, honest joint: keep, cut, insert, reveal. Fictional throughout.",
 """<section class="block"><div class="wrap"><p class="kick">P.04 · reuse · fictional</p><h1>Hall <em>Conversion.</em></h1>
<div class="twrap"><table class="spec"><tr><th>Move</th><th>Rule</th><th>Example</th></tr><tr><td>Keep</td><td>Structure and scars stay</td><td>Brick shell, truss line</td></tr><tr><td>Cut</td><td>Daylight first, fabric second</td><td>Skylight strips</td></tr><tr><td>Insert</td><td>New reads as new</td><td>Black steel mezzanine</td></tr><tr><td>Reveal</td><td>Joints expressed</td><td>Shadow gaps everywhere</td></tr></table></div>
<figure style="margin:24px 0 0"><img class="frame" src="/assets/omega/maquette/reuse.jpg" alt="Brick hall with steel insertion — fictional study"><p class="cap">The joint — fictional study</p></figure></div></section>""")

# ---------- MODELS (3D flagship) ----------
page("models","Model gallery — Court House N°1",
 "A procedural pavilion rendered live in raw WebGL: orbit, viewpoints, exploded layers, materials, sun. Zero downloads, zero dependencies.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · live geometry</p><h1>Court House <em>N°1.</em></h1>
<p class="lede">Plinth, two bars, roof plane, column grid, court walls, glazing — generated in code, lit per-frame, orbiting under your pointer. Conceptual massing only: no structure, no codes, no measurements.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>""" + ATRIUM_HTML + """
<fieldset style="margin-top:12px"><legend>Viewpoints (keyboard accessible)</legend><div class="pills" id="GL-views" role="group" aria-label="Camera viewpoints"><button type="button" data-v="aerial" aria-pressed="true">Aerial</button><button type="button" data-v="street" aria-pressed="false">Street</button><button type="button" data-v="court" aria-pressed="false">Court</button><button type="button" data-v="roof" aria-pressed="false">Roof</button></div></fieldset>
<fieldset style="margin-top:12px"><legend>Layers — <span id="GL-exv">0%</span></legend><input type="range" id="GL-ex" min="0" max="100" value="0" aria-label="Exploded separation amount" style="width:100%"></fieldset>
<div class="fbtns"><button class="btn line" type="button" id="GL-reset">Reset model</button></div></div>
<div><fieldset><legend>Materials (live switch)</legend><div class="pills acc" id="GL-mats" role="group" aria-label="Material palette"><button type="button" data-m="concrete" aria-pressed="true">Concrete</button><button type="button" data-m="timber" aria-pressed="false">Timber</button><button type="button" data-m="white" aria-pressed="false">White</button></div>
<p class="cap" id="GL-matnote">Material study: concrete — illustrative appearance, not a product.</p></fieldset>
<fieldset style="margin-top:12px"><legend>Sun — <span id="GL-sunv">20°</span></legend><input type="range" id="GL-sun" min="0" max="180" value="20" aria-label="Sun angle" style="width:100%"></fieldset>
<fieldset style="margin-top:12px"><legend>Annotations</legend><div class="pills" id="GL-parts" role="group" aria-label="Building parts">""" + "".join(
f'<button type="button" data-p="{p}" data-d="{d}" aria-pressed="false">{p}</button>' for p,d in [("plinth","the ground, thickened"),("barA","living bar, six meters"),("barB","sleeping bar, stacked"),("roof","one plane, deep eaves"),("columns","six points, honest grid"),("walls","court edges, garden side"),("glazing","daylight, carefully")]) + """</div>
<p class="cap" id="GL-partnote">ANNOTATION — pick a part.</p></fieldset></div></div>
<p class="cap" style="margin-top:12px">Pipeline: procedural boxes → per-vertex normals → one Lambert-style program → orbit camera → uniforms for explode/material/sun. Reduced motion renders one static frame; no WebGL shows the isometric fallback. Workflow documented in the handoff record.</p></div></section>""" + ATRIUM_JS)
print("PART2 PAGES:",len(PAGES))
