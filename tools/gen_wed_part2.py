#!/usr/bin/env python3
"""Part 2: Damask home, explorer, studio, floorplan, seasons."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_wed_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__w__"]=None; del PAGES["__w__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

AREAS=[
 ("garden","Ceremony garden","Walled lawn · stone exedra","120 guests · rose alleys · string-light ready","/examples/wedding-venues/garden/","garden.jpg"),
 ("hall","Reception hall","Oak beams · long tables","150 guests · candlelit house style","/examples/wedding-venues/hall/","hall.jpg"),
 ("conservatory","Conservatory","Glass · citrus trees","80 guests · rain-plan without compromise","/examples/wedding-venues/conservatory/","conservatory.jpg"),
 ("courtyard","Courtyard","Gravel circle · fountain","Arrival drinks · golden-hour portraits","/examples/wedding-venues/conservatory/","courtyard.jpg"),
 ("suites","Preparation suites","Two suites · tall mirrors","Morning rooms · sitting areas","/examples/wedding-venues/suites/","suites.jpg"),
 ("terrace","Terraces","Stone · sunset aspect","Lounge areas · farewell brunch","/examples/wedding-venues/celebration/","exterior.jpg"),
 ("arrival","Guest arrival","Gravel drive · cypress allée","Coaches · welcome table","/examples/wedding-venues/guests/","courtyard.jpg"),
 ("indoor","Indoor ceremony","Hall in the round","100 guests · candlelight","/examples/wedding-venues/indoor/","indoor.jpg"),
]
def site_plan():
    shapes={"garden":'<rect x="60" y="60" width="220" height="150" />',"hall":'<rect x="330" y="60" width="200" height="150" />',"conservatory":'<circle cx="640" cy="135" r="75" />',"courtyard":'<ellipse cx="200" cy="290" rx="120" ry="45" />',"suites":'<rect x="380" y="230" width="150" height="60" />',"terrace":'<rect x="560" y="230" width="180" height="60" />',"arrival":'<path d="M40 360 L760 360" />',"indoor":'<rect x="330" y="60" width="200" height="150" />'}
    labels={"garden":(170,135),"hall":(430,135),"conservatory":(640,135),"courtyard":(200,290),"suites":(455,260),"terrace":(650,260),"arrival":(400,352),"indoor":(430,135)}
    out=""
    for i,(sid,name,sub,cap,href,img) in enumerate(AREAS,1):
        x,y=labels[sid]
        out+=f'<g class="hot" data-a="{sid}"><g class="shape">{shapes[sid]}</g><circle class="pin" cx="{x}" cy="{y}" r="14"/><text class="num" x="{x}" y="{y+5}">{i}</text></g>'
    return f"""<svg id="estateSvg" viewBox="0 0 800 400" role="img" aria-label="Conceptual site plan of the fictional Damask Estate with eight selectable areas" style="width:100%;background:var(--ivory);border:1px solid var(--ink)">
<style>#estateSvg .shape *{{fill:#f6efe0;stroke:#2a2620;stroke-width:2.5}}#estateSvg .pin{{fill:#fff;stroke:#2a2620;stroke-width:2.5;cursor:pointer}}#estateSvg .num{{text-anchor:middle;font:700 13px monospace;fill:#2a2620;pointer-events:none}}#estateSvg .hot.on .shape *{{fill:#f3e2c8}}#estateSvg .hot.on .pin{{fill:#a05f52;stroke:#a05f52}}#estateSvg .hot.on .num{{fill:#fff}}</style>
<text x="400" y="30" text-anchor="middle" font-family="monospace" font-size="11" letter-spacing="3" fill="#8a7c64">FIG.02 — THE ESTATE, CONCEPTUAL · NOT TO SCALE</text>
{out}</svg>"""

SITE_JS = r"""
<script>(function(){
var data={};
document.querySelectorAll('#areaList [data-a]').forEach(function(){});
window.__explorer={pick:pick};
function pick(id){
var d=data[id];if(!d)return;
document.querySelectorAll('#estateSvg .hot').forEach(function(g){g.classList.toggle('on',g.dataset.a===id);});
document.querySelectorAll('#areaList [data-a]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.a===id));});
document.getElementById('areaName').textContent=d.name+' — '+d.sub;
document.getElementById('areaDesc').textContent=d.cap;
document.getElementById('areaImg').src=d.img;
document.getElementById('areaImg').alt=d.name+' — fictional study';
document.getElementById('areaLink').href=d.href;
}
document.querySelectorAll('#estateSvg .hot').forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.a);});});
document.getElementById('areaList').addEventListener('click',function(e){var b=e.target.closest('button');if(b)pick(b.dataset.a);});
data={
GARDEN:'x',HALL:'x'
};
pick('garden');
})();
</script>"""
SITE_JS = SITE_JS.replace("GARDEN:'x',HALL:'x'", "GARDENX")

STUDIO_JS = r"""
<script>(function(){
var PALETTES={meadow:{n:'Meadow',c:['#7a8b6f','#e8ddc0','#c98a7d']},blush:{n:'Blush',c:['#c98a7d','#f3e2c8','#8a5a4e']},candle:{n:'Candlelight',c:['#b98a3c','#3a2f22','#e8ddc0']}};
var IMG={garden:'GARDENX',hall:'HALLX',conservatory:'CONSX',courtyard:'COURTX'};
function render(){var cer=document.getElementById('S-cer').value,rec=document.getElementById('S-rec').value,
sea=document.getElementById('S-sea').value,pal=PALETTES[document.getElementById('S-pal').value],
flo=document.getElementById('S-flo').value,tab=document.getElementById('S-tab').value,lig=document.getElementById('S-lig').value;
document.getElementById('S-sw').innerHTML=pal.c.map(function(c){return '<span style="background:'+c+';width:52px;height:52px;display:inline-block;border:1px solid #2a2620" title="'+pal.n+'"></span>';}).join('');
document.getElementById('S-im1').src='/assets/omega/damask/'+IMG[cer];
document.getElementById('S-im2').src='/assets/omega/damask/'+IMG[rec];
var s='CEREMONY  '+cer+' · RECEPTION  '+rec+'\nSEASON  '+sea+' · PALETTE  '+pal.n+'\nFLORALS  '+flo+' · TABLES  '+tab+' · LIGHT  '+lig+'\n\nIllustrative coordination — availability, weather and vendors decide reality.';
document.getElementById('S-sum').textContent=s;return s;}
['S-cer','S-rec','S-sea','S-pal','S-flo','S-tab','S-lig'].forEach(function(id){document.getElementById(id).addEventListener('change',render);});
render();
var slots={A:null,B:null};
document.getElementById('S-saveA').onclick=function(){slots.A=render();document.getElementById('S-slots').textContent='Slot A saved. Configure B to compare.';renderCmp();};
document.getElementById('S-saveB').onclick=function(){slots.B=render();document.getElementById('S-slots').textContent='Slot B saved. Compare below.';renderCmp();};
document.getElementById('S-reset').onclick=function(){slots={A:null,B:null};document.getElementById('S-slots').textContent='Slots cleared.';document.getElementById('S-cmp').textContent='';};
function renderCmp(){if(slots.A&&slots.B){document.getElementById('S-cmp').textContent='— A —\n'+slots.A+'\n\n— B —\n'+slots.B;}}
try{var keep=JSON.parse(localStorage.getItem('dw-studio')||'null');}catch(e){var keep=null;}
document.getElementById('S-keep').onclick=function(){try{localStorage.setItem('dw-studio',JSON.stringify({sum:render(),at:new Date().toDateString()}));}catch(e){}document.getElementById('S-slots').textContent='Design kept for the planner (this browser only).';};
window.__studio={render:render,slots:function(){return slots;}};
})();
</script>"""
STUDIO_JS = STUDIO_JS.replace("IMG={garden:'GARDENX',hall:'HALLX',conservatory:'CONSX',courtyard:'COURTX'};",
 "IMG={garden:'garden.jpg',hall:'hall.jpg',conservatory:'conservatory.jpg',courtyard:'courtyard.jpg',suites:'suites.jpg',terrace:'exterior.jpg',arrival:'courtyard.jpg',indoor:'indoor.jpg'};")

# ---------- HOME ----------
CHAPTERS=[
 ("Arrival","The gravel crunches; the fountain runs. Guests gather where the cypress allée ends.","courtyard.jpg","Arrival courtyard — fictional study"),
 ("Preparation","Linen light, tall mirrors, nowhere else to be. Two suites, two calm hours.","suites.jpg","Preparation suite — fictional study"),
 ("Ceremony","Vows under the oaks, roses at the exedra. The garden holds its breath.","garden.jpg","Garden ceremony — fictional study"),
 ("Celebration","Drinks in the courtyard, golden hour doing the heavy lifting.","evening.jpg","Evening celebration — fictional study"),
 ("Dinner","Candlelight, long tables, toasts that run long. The hall glows.","candlelit.jpg","Candlelit dinner — fictional study"),
 ("Evening","String lights, first dance, farewell sparkless — the night ends gently.","hall.jpg","Reception hall by night — fictional study"),
]
page("","A wedding day, in six chapters",
 "Damask Estate — a fictional garden estate told as a cinematic day: arrival, preparation, ceremony, celebration, dinner, evening. Every image an invented study.",
 """<section class="block"><div class="wrap"><p class="kick">Chapter I — arrival · fictional estate</p><h1>A day in <em>six chapters.</em></h1>
<p class="lede">Damask Estate is a fictional garden estate photographed like a film: honey stone, climbing roses, candlelight. Scroll the day from gravel to last dance — every frame invented, every price illustrative, nothing here books anything real.</p>
<div class="actions"><a class="btn green" href="/examples/wedding-venues/availability/">Check availability</a><a class="btn" href="/examples/wedding-venues/studio/">Design your day</a></div>
<canvas class="botanic" data-seed="15" role="img" aria-label="Slow-growing generative botanical linework"></canvas></div></section>"""
 + "".join(
f"""<section class="block"><div class="wrap"><div class="chapter"><p class="no">{i:02d}</p><div><p class="kick">Chapter {['I','II','III','IV','V','VI'][i-1]}</p><h3>{t}</h3><p class="lede">{d}</p></div>
<figure style="margin:0"><img loading="lazy" src="{IMG}/{img}" alt="{alt}"><p class="cap">{alt}</p></figure></div></div></section>"""
for i,(t,d,img,alt) in enumerate(CHAPTERS,1))
 + """<section class="block"><div class="wrap"><p class="kick">Begin anywhere</p><h2>Three doors <em>in.</em></h2>
<div class="grid3"><div><p class="no">01</p><h3>The explorer</h3><p>Eight areas, dimensions, configurations, photographs.</p><a href="/examples/wedding-venues/explorer/">Open →</a></div>
<div><p class="no">02</p><h3>The studio</h3><p>Configure season, palette, florals, light — see the moodboard change.</p><a href="/examples/wedding-venues/studio/">Open →</a></div>
<div><p class="no">03</p><h3>The planner</h3><p>Ten stages, one coherent brief, synthetic from start to finish.</p><a href="/examples/wedding-venues/planner/">Open →</a></div></div>
<canvas class="botanic" data-seed="42" role="img" aria-label="Generative botanical divider"></canvas></div></section>""" + BOTANIC_JS)

# ---------- EXPLORER ----------
page("explorer","Estate explorer",
 "A conceptual site plan with eight selectable areas — dimensions, configurations and photographs. Labeled conceptual, never to scale.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the estate</p><h1>Eight rooms, <em>one garden wall.</em></h1>
<p class="lede">A conceptual plan — areas are illustrative, dimensions fictional, nothing measured. Select a number on the drawing or a chapter below. (A photoreal 3D model was judged disproportionate for a planning demo; this drawn plan with real photography carries the same decisions honestly.)</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>""" + site_plan() + """<p class="cap">FIG.02 · fictional study · static when reduced-motion is set</p></div>
<div><div class="pills" id="areaList" role="group" aria-label="Estate areas">""" + "".join(
f'<button data-a="{sid}" aria-pressed="false" type="button">{n}</button>' for sid,n,_,_,_,_ in AREAS) + """</div>
<div class="card rose-top" style="margin-top:12px"><h3 id="areaName">Select an area</h3><p id="areaDesc"></p>
<figure style="margin:12px 0"><img class="frame" id="areaImg" src="/assets/omega/damask/garden.jpg" alt="Ceremony garden — fictional study"><p class="cap">Area photograph — fictional study</p></figure>
<div class="actions"><a class="btn" id="areaLink" href="/examples/wedding-venues/garden/">Read the space page</a></div></div></div></div></div></section>
<script>(function(){
var data=""" + "{" + ",".join(f'{sid}:{{name:"{n}",sub:"{s}",cap:"{c}",href:"{h}",img:"/assets/omega/damask/{im}"}}' for sid,n,s,c,h,im in AREAS) + "}" + """;
function pick(id){var d=data[id];if(!d)return;
document.querySelectorAll('#estateSvg .hot').forEach(function(g){g.classList.toggle('on',g.dataset.a===id);});
document.querySelectorAll('#areaList [data-a]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.a===id));});
document.getElementById('areaName').textContent=d.name+' — '+d.sub;
document.getElementById('areaDesc').textContent=d.cap;
document.getElementById('areaImg').src=d.img;
document.getElementById('areaImg').alt=d.name+' — fictional study';
document.getElementById('areaLink').href=d.href;}
document.querySelectorAll('#estateSvg .hot').forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.a);});});
document.getElementById('areaList').addEventListener('click',function(e){var b=e.target.closest('button');if(b)pick(b.dataset.a);});
pick('garden');window.__explorer={pick:pick};})();</script>""")

# ---------- STUDIO ----------
page("studio","Wedding design studio",
 "Configure ceremony, reception, season, palette, florals, tables and light — the moodboard updates visibly. Save, compare and reset locally.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the studio</p><h1>Decorate <em>before it exists.</em></h1>
<p class="lede">Every choice changes the board: photographs, palette, summary. Nothing here is guaranteed available — weather, growers and vendors decide reality.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><form class="sim" id="stuForm" onsubmit="return false">
<label class="fl">Ceremony<select id="S-cer"><option value="garden">Ceremony garden</option><option value="hall">Reception hall (in the round)</option><option value="conservatory">Conservatory</option><option value="courtyard">Courtyard</option></select></label>
<label class="fl">Reception<select id="S-rec"><option value="hall">Reception hall</option><option value="garden">Garden marquee (concept)</option><option value="conservatory">Conservatory dinner</option><option value="courtyard">Courtyard long tables</option></select></label>
<label class="fl">Season<select id="S-sea"><option>Spring</option><option>Summer</option><option>Autumn</option><option>Winter</option></select></label>
<label class="fl">Palette<select id="S-pal"><option value="meadow">Meadow</option><option value="blush">Blush</option><option value="candle">Candlelight</option></select></label>
<label class="fl">Florals<select id="S-flo"><option>Garden-gathered</option><option>Sculptural modern</option><option>Candlelit classic</option></select></label>
<label class="fl">Tables<select id="S-tab"><option>Long banquets</option><option>Round tables</option><option>Mixed</option></select></label>
<label class="fl">Lighting<select id="S-lig"><option>Daylight</option><option>Golden hour</option><option>String lights</option><option>Candlelight</option></select></label>
<div class="fbtns"><button class="btn green" type="button" id="S-saveA">Save as A</button><button class="btn" type="button" id="S-saveB">Save as B</button><button class="btn line" type="button" id="S-reset">Reset</button><button class="btn line" type="button" id="S-keep">Keep for planner</button></div>
<div class="data" id="S-slots" aria-live="polite">Slots empty.</div></form>
<div><div class="grid2"><figure style="margin:0"><img class="frame" id="S-im1" src="/assets/omega/damask/garden.jpg" alt="Ceremony choice — fictional study"><p class="cap">Ceremony</p></figure>
<figure style="margin:0"><img class="frame" id="S-im2" src="/assets/omega/damask/hall.jpg" alt="Reception choice — fictional study"><p class="cap">Reception</p></figure></div>
<div id="S-sw" style="display:flex;gap:8px;margin:12px 0"></div>
<div class="data" id="S-sum" aria-live="polite"></div>
<div class="data" id="S-cmp" aria-live="polite" style="margin-top:12px"></div></div></div></div></section>""" + STUDIO_JS)

# ---------- FLOORPLAN ----------
FP_JS = r"""
<script>(function(){
var ROOM={w:30,h:20};
var items=[],seq=1,sel=null;
var TYPES={round:{n:'Round table',seats:8,w:3.2,h:3.2},long:{n:'Long table',seats:10,w:4.6,h:1.6},head:{n:'Head table',seats:6,w:4,h:1.4},dance:{n:'Dance floor',seats:0,w:6,h:6},lounge:{n:'Lounge pod',seats:6,w:3.6,h:3.6},ceremony:{n:'Ceremony block (20)',seats:20,w:8,h:3}};
function mx(){return document.getElementById('FP-room').clientWidth/ROOM.w;}
function render(){var box=document.getElementById('FP-room');box.innerHTML='';
items.forEach(function(it){var s=mx();var d=document.createElement('div');
d.className='fp-item'+(sel===it.id?' sel':'')+((it.clash)?' clash':'');
d.style.left=(it.x*s)+'px';d.style.top=(it.y*s)+'px';d.style.width=(it.w*s)+'px';d.style.height=(it.h*s)+'px';
d.textContent=TYPES[it.t].n+' · '+it.id;d.tabIndex=0;d.dataset.id=it.id;
d.setAttribute('role','button');d.setAttribute('aria-label',TYPES[it.t].n+' '+it.id+'. Arrow keys move, Delete removes.');
box.appendChild(d);});
check();}
function rect(it){return{x:it.x,y:it.y,w:it.w,h:it.h};}
function overlap(a,b){return a.x<b.x+b.w&&b.x<a.x+a.w&&a.y<b.y+b.h&&b.y<a.y+a.h;}
function check(){var i,j;for(i=0;i<items.length;i++){items[i].clash=false;}
for(i=0;i<items.length;i++){for(j=0;j<items.length;j++){if(i!==j&&overlap(rect(items[i]),rect(items[j]))){items[i].clash=true;}}}
var seats=items.reduce(function(a,it){return a+TYPES[it.t].seats;},0);
var g=+document.getElementById('FP-g').value||0;
var n=items.filter(function(it){return it.clash;}).length;
var msg='SEATS PLANNED  '+seats+'\nGUESTS  '+g+'\nUNALLOCATED  '+Math.max(0,g-seats)+'\nOVERLAPS  '+n;
msg+=(n?' — resolve clashes; real layouts need professional review':' — none detected (conceptual check only)');
msg+='\n\nConceptual only — not a fire-code, accessibility or egress review.';
document.getElementById('FP-out').textContent=msg;}
document.getElementById('FP-add').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!b.dataset.t)return;
var t=TYPES[b.dataset.t];items.push({id:'E'+(seq++),t:b.dataset.t,x:2+Math.random()*4,y:2+Math.random()*4,w:t.w,h:t.h});render();});
var room=document.getElementById('FP-room'),drag=null;
room.addEventListener('pointerdown',function(e){var d=e.target.closest('.fp-item');if(!d)return;sel=d.dataset.id;drag={id:sel,dx:e.offsetX,dy:e.offsetY};render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus();});
room.addEventListener('pointermove',function(e){if(!drag)return;var s=mx();var r=room.getBoundingClientRect();var it=items.filter(function(x){return x.id===drag.id;})[0];
it.x=Math.min(Math.max(0,(e.clientX-r.left-drag.dx)/s),ROOM.w-it.w);it.y=Math.min(Math.max(0,(e.clientY-r.top-drag.dy)/s),ROOM.h-it.h);render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus({preventScroll:true});});
addEventListener('pointerup',function(){drag=null;});
room.addEventListener('keydown',function(e){var d=e.target.closest('.fp-item');if(!d)return;var it=items.filter(function(x){return x.id===d.dataset.id;})[0];sel=it.id;
var st=0.5;if(e.key==='ArrowLeft')it.x=Math.max(0,it.x-st);else if(e.key==='ArrowRight')it.x=Math.min(ROOM.w-it.w,it.x+st);
else if(e.key==='ArrowUp')it.y=Math.max(0,it.y-st);else if(e.key==='ArrowDown')it.y=Math.min(ROOM.h-it.h,it.y+st);
else if(e.key==='Delete'||e.key==='Backspace'){items=items.filter(function(x){return x.id!==it.id;});sel=null;}
else return;e.preventDefault();render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus();});
document.getElementById('FP-g').addEventListener('input',check);
document.getElementById('FP-preset').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;items=[];seq=1;
if(b.dataset.p==='ceremony'){for(var i=0;i<5;i++)items.push({id:'E'+(seq++),t:'ceremony',x:4+i*4.6,y:4,w:4,h:3});}
if(b.dataset.p==='dinner'){for(var j=0;j<6;j++)items.push({id:'E'+(seq++),t:'long',x:3+(j%3)*9,y:4+Math.floor(j/3)*5,w:4.6,h:1.6});items.push({id:'E'+(seq++),t:'dance',x:20,y:12,w:6,h:6});}
if(b.dataset.p==='party'){items.push({id:'E'+(seq++),t:'dance',x:12,y:7,w:6,h:6});items.push({id:'E'+(seq++),t:'lounge',x:4,y:4,w:3.6,h:3.6});}
render();});
document.getElementById('FP-sum').onclick=function(){var g=+document.getElementById('FP-g').value||0;
var s='PLAN SUMMARY (conceptual)\nROOM  30 × 20 m (fictional)\nELEMENTS  '+items.map(function(it){return TYPES[it.t].n+' '+it.id+' @('+it.x.toFixed(1)+','+it.y.toFixed(1)+')';}).join(', ')+'\n'+document.getElementById('FP-out').textContent;
document.getElementById('FP-plan').textContent=s;};
document.getElementById('FP-reset').onclick=function(){items=[];seq=1;sel=null;render();document.getElementById('FP-plan').textContent='';};
check();window.__fp={items:function(){return items;},add:function(t){items.push({id:'E'+(seq++),t:t,x:2,y:2,w:TYPES[t].w,h:TYPES[t].h});render();},check:check};})();
</script>"""
page("floorplan","Seating & floor-plan designer",
 "A conceptual event-layout editor: add, drag, nudge by keyboard, count seats, detect overlaps — with honest limits stated throughout.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the plan</p><h1>Furnish the <em>fiction.</em></h1>
<p class="lede">A 30 × 20 m fictional room. Add elements, drag them or nudge with arrow keys, watch seats and overlaps update. Conceptual only — real layouts need professional review for codes, access and egress.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<div class="pills" id="FP-add" role="group" aria-label="Add elements"><button type="button" data-t="round">+ Round (8)</button><button type="button" data-t="long">+ Long (10)</button><button type="button" data-t="head">+ Head (6)</button><button type="button" data-t="dance">+ Dance floor</button><button type="button" data-t="lounge">+ Lounge (6)</button><button type="button" data-t="ceremony">+ Ceremony 20</button></div>
<div class="pills" id="FP-preset" role="group" aria-label="Presets" style="margin-top:8px"><button type="button" data-p="ceremony">Preset: ceremony</button><button type="button" data-p="dinner">Preset: dinner</button><button type="button" data-p="party">Preset: party</button></div>
<div class="floorplan" id="FP-room" role="group" aria-label="Floor plan canvas. Tab to an element, arrows move it, Delete removes it." style="margin-top:12px"></div>
<p class="cap">Drag with pointer or Tab + arrows + Delete. Overlaps flagged, never auto-fixed.</p></div>
<div><form class="sim" onsubmit="return false"><label class="fl">Guest count<input type="number" id="FP-g" value="80" min="0"></label>
<div class="data" id="FP-out" aria-live="polite"></div>
<div class="fbtns"><button class="btn green" type="button" id="FP-sum">Summarize plan</button><button class="btn line" type="button" id="FP-reset">Reset</button></div>
<div class="data" id="FP-plan" aria-live="polite" style="margin-top:12px"></div></form></div></div></div></section>""" + FP_JS)

# ---------- SEASONS ----------
SEASON_JS = r"""
<script>(function(){
var SCENES={spring:{img:'garden.jpg',t:'Spring — blossom and new green. Ceremonies outdoors; marquee on standby.',g:'brightness(1.05) saturate(1.15)'},summer:{img:'courtyard.jpg',t:'Summer — long light, late dinners. Shade sails and water stations in the plan.',g:'brightness(1.1) sepia(.12)'},autumn:{img:'exterior.jpg',t:'Autumn — amber alleys, earlier candles. Indoor contingency discussed first.',g:'sepia(.28) saturate(1.05)'},winter:{img:'hall.jpg',t:'Winter — candlelit rooms, citrus in the conservatory. Outdoor moments kept short.',g:'brightness(.92) sepia(.18)'}};
var LIGHT={daylight:{t:'Daylight — true colors, soft shadows.',f:'none'},golden:{t:'Golden hour — forty honest minutes; schedule portraits around it.',f:'sepia(.25) saturate(1.2) brightness(1.02)'},evening:{t:'Evening — string lights and candles do the styling.',f:'brightness(.82) sepia(.3)'}};
var sea='spring',lig='daylight';
function render(){var s=SCENES[sea],l=LIGHT[lig];
var im=document.getElementById('SE-im');im.src='/assets/omega/damask/'+s.img;im.style.filter=l.f==='none'?s.g:s.g+' '+l.f;
im.alt='Estate in '+sea+', '+lig+' — fictional study';
document.getElementById('SE-note').textContent=s.t+' '+l.t+' Indoor contingency always available; weather is never guaranteed.';}
document.getElementById('SE-sea').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;sea=b.dataset.s;document.querySelectorAll('#SE-sea button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});render();});
document.getElementById('SE-lig').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;lig=b.dataset.l;document.querySelectorAll('#SE-lig button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});render();});
render();window.__seasons={render:render,set:function(s,l){sea=s;lig=l;render();}};})();
</script>"""
page("seasons","Seasonal visualization",
 "One estate through four seasons and three lights — same property, honestly different moods, contingency always stated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · seasons</p><h1>One estate, <em>four weathers.</em></h1>
<p class="lede">Season and light change the scene visibly — treatments over the same fictional property. Nothing here guarantees weather, flowers or golden hour.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<figure style="margin:0"><img class="frame" id="SE-im" src="/assets/omega/damask/garden.jpg" alt="Estate in spring, daylight — fictional study"><p class="cap" id="SE-cap">Same estate, different season</p></figure>
<p class="data" id="SE-note" aria-live="polite" style="margin-top:12px"></p></div>
<div><fieldset><legend>Season</legend><div class="pills rose" id="SE-sea" role="group" aria-label="Season"><button type="button" data-s="spring" aria-pressed="true">Spring</button><button type="button" data-s="summer" aria-pressed="false">Summer</button><button type="button" data-s="autumn" aria-pressed="false">Autumn</button><button type="button" data-s="winter" aria-pressed="false">Winter</button></div></fieldset>
<fieldset style="margin-top:12px"><legend>Light</legend><div class="pills" id="SE-lig" role="group" aria-label="Light"><button type="button" data-l="daylight" aria-pressed="true">Daylight</button><button type="button" data-l="golden" aria-pressed="false">Golden hour</button><button type="button" data-l="evening" aria-pressed="false">Evening</button></div></fieldset></div></div></div></section>""" + SEASON_JS)
print("PART2 PAGES:",len(PAGES))
