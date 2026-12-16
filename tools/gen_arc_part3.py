#!/usr/bin/env python3
"""Part 3: Maquette drawings, materials, explorer, daylight, process, consultation, desk, calculator + concepts + showcase + write."""
import os
def load(p):
    import re
    s = open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_arc_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_arc_part2.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

# ---------- DRAWINGS ----------
page("drawings","Drawings archive",
 "Plans, sections and axonometrics as original linework studies — conceptual, never construction documents.",
 """<section class="block"><div class="wrap"><p class="kick">Archive · linework</p><h1>Drawn, <em>not rendered.</em></h1>
<p class="lede">Original SVG studies: plan, section, axonometric. Drawings that think — dimensions fictional, ideas genuine.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<figure style="margin:0"><svg viewBox="0 0 300 220" style="width:100%;background:#fff;border:3px solid var(--ink)" role="img" aria-label="Conceptual plan study"><rect x="30" y="30" width="240" height="160" fill="none" stroke="#111110" stroke-width="3"/><rect x="120" y="30" width="60" height="60" fill="none" stroke="#111110" stroke-width="2"/><line x1="30" y1="110" x2="270" y2="110" stroke="#d94f1e" stroke-width="2"/><text x="150" y="205" text-anchor="middle" font-family="monospace" font-size="10">PLAN N°1 — CONCEPTUAL</text></svg><p class="cap">Plan — fictional study</p></figure>
<figure style="margin:0"><svg viewBox="0 0 300 220" style="width:100%;background:#fff;border:3px solid var(--ink)" role="img" aria-label="Conceptual section study"><path d="M30 180 L30 90 L120 90 L120 50 L200 50 L200 90 L270 90 L270 180 Z" fill="none" stroke="#111110" stroke-width="3"/><line x1="30" y1="140" x2="270" y2="140" stroke="#d94f1e" stroke-width="2"/><text x="150" y="205" text-anchor="middle" font-family="monospace" font-size="10">SECTION N°1 — CONCEPTUAL</text></svg><p class="cap">Section — fictional study</p></figure></div>
<figure style="margin:24px 0 0"><img class="frame" loading="lazy" src="/assets/omega/maquette/drawings.jpg" alt="Drawing wall study — fictional"><p class="cap">The wall — fictional study</p></figure></div></section>""")

# ---------- MATERIALS ----------
page("materials","Materials laboratory",
 "Eight materials, three lights, one live model skin — appearances compared honestly, never specified here.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · matter</p><h1>Touch with <em>eyes.</em></h1>
<p class="lede">Concrete, timber, stone, brick, glass, steel, aluminum, ceramic — studied in photographs and on the live model. Appearances inspire; specification needs professionals.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<figure style="margin:0"><img class="frame" id="MAT-im" loading="lazy" src="/assets/omega/maquette/material.jpg" alt="Material study — fictional"><p class="cap" id="MAT-cap">Board-formed concrete — fictional study</p></figure>
<div class="pills acc" id="MAT-list" role="group" aria-label="Materials"><button type="button" data-m="concrete" aria-pressed="true">Concrete</button><button type="button" data-m="timber" aria-pressed="false">Timber</button><button type="button" data-m="stone" aria-pressed="false">Stone</button><button type="button" data-m="glass" aria-pressed="false">Glass</button></div></div>
<div><h2>What changes <em>with light.</em></h2><p style="max-width:60ch">Morning rakes, noon flattens, dusk gilds. The daylight lab moves the actual sun; this page changes the subject. No structural, fire, environmental or durability claims — ever.</p>
<div class="data" id="MAT-note" aria-live="polite">MATERIAL — board-formed concrete: honest when detailed, thirsty when not.</div>
<div class="actions"><a class="btn acc" href="/examples/architecture/models/">Switch skins on the model</a></div></div></div></div></section>
<script>(function(){var N={concrete:['material.jpg','Board-formed concrete — fictional study','MATERIAL — board-formed concrete: honest when detailed, thirsty when not.'],timber:['timber.jpg','Timber atrium — fictional study','MATERIAL — timber: warm, structural where engineered, specified by others.'],stone:['courtyard.jpg','Stone court — fictional study','MATERIAL — stone: mass with memory; weight needs engineers.'],glass:['pavilion.jpg','Glass room — fictional study','MATERIAL — glass: view and glare in one sheet; orientation decides.']};
document.getElementById('MAT-list').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var d=N[b.dataset.m];
document.getElementById('MAT-im').src='/assets/omega/maquette/'+d[0];
document.getElementById('MAT-im').alt=d[1];document.getElementById('MAT-cap').textContent=d[1];
document.getElementById('MAT-note').textContent=d[2];
document.querySelectorAll('#MAT-list button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
window.__mats={show:function(k){document.querySelector('[data-m="'+k+'"]').click();}};})();</script>""")

# ---------- EXPLORER (spatial designer) ----------
SPAT_JS = r"""
<script>(function(){
var ZONES={living:{n:'Living',a:24,c:'#d94f1e'},work:{n:'Work',a:18,c:'#1e3fae'},court:{n:'Court',a:30,c:'#2f7a3c'},circ:{n:'Circulation',a:12,c:'#8b8b86'},public:{n:'Public',a:20,c:'#b98a3c'},private:{n:'Private',a:14,c:'#6b4a8a'}};
var items=[],seq=1,sel=null;
function render(){var box=document.getElementById('SP-room');box.innerHTML='';
items.forEach(function(it){var s=box.clientWidth/40;var d=document.createElement('div');
d.className='fpz';d.style.cssText='position:absolute;left:'+(it.x*s)+'px;top:'+(it.y*s)+'px;width:'+(it.w*s)+'px;height:'+(it.h*s)+'px;border:2px solid #111110;background:'+ZONES[it.z].c+'33;'+(sel===it.id?';box-shadow:0 0 0 3px #d94f1e':'')+(it.clash?';outline:3px solid #b3261e':'');
d.textContent=ZONES[it.z].n+' '+it.id;d.tabIndex=0;d.dataset.id=it.id;
d.setAttribute('role','button');d.setAttribute('aria-label',ZONES[it.z].n+' zone '+it.id+'. Arrows move, Delete removes.');
box.appendChild(d);});check();}
function ov(a,b){return a.x<b.x+b.w&&b.x<a.x+a.w&&a.y<b.y+b.h&&b.y<a.y+a.h;}
function check(){for(var i=0;i<items.length;i++){items[i].clash=false;for(var j=0;j<items.length;j++)if(i!==j&&ov(items[i],items[j]))items[i].clash=true;}
var area=items.reduce(function(s,it){return s+it.w*it.h;},0);
var g=+document.getElementById('SP-site').value||0;
var n=items.filter(function(it){return it.clash;}).length;
document.getElementById('SP-out').textContent='ZONES  '+items.length+'\nAREA PLANNED  '+Math.round(area)+' m² of '+g+' m² site\nOVERLAPS  '+n+(n?' — resolve; real plans need professional review':' — none (conceptual)')+'\n\nConceptual only — no zoning, code or compliance claims.';}
document.getElementById('SP-add').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!b.dataset.z)return;
items.push({id:'Z'+(seq++),z:b.dataset.z,x:2+Math.random()*3,y:2+Math.random()*3,w:6,h:5});render();});
var room=document.getElementById('SP-room'),drag=null;
room.addEventListener('pointerdown',function(e){var d=e.target.closest('.fpz');if(!d)return;sel=d.dataset.id;drag={id:sel,dx:e.offsetX,dy:e.offsetY};render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus();});
room.addEventListener('pointermove',function(e){if(!drag)return;var s=room.clientWidth/40;var r=room.getBoundingClientRect();var it=items.filter(function(x){return x.id===drag.id;})[0];
it.x=Math.min(Math.max(0,(e.clientX-r.left-drag.dx)/s),40-it.w);it.y=Math.min(Math.max(0,(e.clientY-r.top-drag.dy)/s),25-it.h);render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus({preventScroll:true});});
addEventListener('pointerup',function(){drag=null;});
room.addEventListener('keydown',function(e){var d=e.target.closest('.fpz');if(!d)return;var it=items.filter(function(x){return x.id===d.dataset.id;})[0];sel=it.id;
if(e.key==='ArrowLeft')it.x=Math.max(0,it.x-1);else if(e.key==='ArrowRight')it.x=Math.min(40-it.w,it.x+1);
else if(e.key==='ArrowUp')it.y=Math.max(0,it.y-1);else if(e.key==='ArrowDown')it.y=Math.min(25-it.h,it.y+1);
else if(e.key==='Delete'||e.key==='Backspace'){items=items.filter(function(x){return x.id!==it.id;});sel=null;}
else return;e.preventDefault();render();var el=room.querySelector('[data-id="'+sel+'"]');if(el)el.focus();});
document.getElementById('SP-site').addEventListener('input',check);
document.getElementById('SP-preset').onclick=function(){items=[{id:'Z'+(seq++),z:'living',x:2,y:2,w:10,h:8},{id:'Z'+(seq++),z:'court',x:14,y:2,w:10,h:8},{id:'Z'+(seq++),z:'work',x:2,y:12,w:8,h:6}];render();};
document.getElementById('SP-sum').onclick=function(){document.getElementById('SP-plan').textContent='PLAN (conceptual)\n'+items.map(function(it){return ZONES[it.z].n+' '+it.id+' @('+it.x.toFixed(0)+','+it.y.toFixed(0)+') '+it.w+'×'+it.h+'m';}).join('\n')+'\n'+document.getElementById('SP-out').textContent;};
document.getElementById('SP-reset').onclick=function(){items=[];sel=null;render();document.getElementById('SP-plan').textContent='';};
check();window.__spat={items:function(){return items;},check:check};})();
</script>"""
page("explorer","Spatial design explorer",
 "A conceptual zone editor on a 40 × 25 m grid: add, move, area-math, overlap flags — keyboard accessible, code-free claims.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the plan</p><h1>Zone it <em>loosely.</em></h1>
<p class="lede">Living, work, court, circulation, public, private — massing ideas at diagram scale. Areas computed, overlaps flagged, nothing construction-ready.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<div class="pills" id="SP-add" role="group" aria-label="Add zones"><button type="button" data-z="living">+ Living</button><button type="button" data-z="work">+ Work</button><button type="button" data-z="court">+ Court</button><button type="button" data-z="circ">+ Circulation</button><button type="button" data-z="public">+ Public</button><button type="button" data-z="private">+ Private</button></div>
<div class="fbtns"><button class="btn line" type="button" id="SP-preset">Preset: court house</button></div>
<div id="SP-room" role="group" aria-label="Spatial grid. Tab to a zone, arrows move it, Delete removes it." style="position:relative;border:3px solid var(--ink);background:#fff;height:340px;overflow:hidden;margin-top:12px"></div>
<p class="cap">Drag, arrows, Delete. Overlaps flagged, never auto-fixed.</p></div>
<div><form class="sim" onsubmit="return false"><label class="fl">Site (m², fictional)<input type="number" id="SP-site" value="800" min="0"></label>
<div class="data" id="SP-out" aria-live="polite"></div>
<div class="fbtns"><button class="btn acc" type="button" id="SP-sum">Summarize</button><button class="btn line" type="button" id="SP-reset">Reset</button></div>
<div class="data" id="SP-plan" aria-live="polite" style="margin-top:12px"></div></form></div></div></div></section>""" + SPAT_JS)

# ---------- DAYLIGHT ----------
page("daylight","Daylight & shadow laboratory",
 "Sun angle across the live model plus a computed sun-path study: shadows from math, never painted. Conceptual only.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the sun</p><h1>Shadows, <em>scheduled.</em></h1>
<p class="lede">Move the sun over the Court House, or compute shadow length from elevation below. Illustrative solar geometry — not validated performance data.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<canvas class="glview" id="GLV2" style="height:320px" role="img" aria-label="Second live view of the pavilion for sun study"></canvas>
<div class="gl-fallback" id="GLF2"><p>WebGL unavailable — the sun-path study below carries the lesson.</p></div>
<fieldset style="margin-top:12px"><legend>Sun angle — <span id="DL-v">35°</span></legend><input type="range" id="DL-sun" min="5" max="175" value="35" aria-label="Sun angle" style="width:100%"></fieldset>
<div class="fbtns"><button class="btn line" type="button" id="DL-dawn">Dawn</button><button class="btn line" type="button" id="DL-noon">Noon</button><button class="btn line" type="button" id="DL-dusk">Dusk</button></div></div>
<div><h2>Shadow <em>math.</em></h2><p style="max-width:60ch">A 4 m wall casts shadow length L = 4 / tan(elevation). Move the angle; the number follows.</p>
<div class="data" id="DL-out" aria-live="polite"></div>
<p class="cap">Assumptions: flat ground, clear sky, conceptual wall. Not a solar study.</p></div></div></div></section>
<script src="/examples/architecture/assets/atrium.js"></script>
<script>(function(){var M=null;
if(typeof AtriumGL!=='undefined'){try{M=new AtriumGL(document.getElementById('GLV2'),{fallback:document.getElementById('GLF2')});}catch(e){M=null;}}
function sun(a){if(M&&M.ready)M.setSun(a);var el=4/Math.tan(a*Math.PI/180);
document.getElementById('DL-v').textContent=a+'°';
document.getElementById('DL-out').textContent='ELEVATION  '+a+'°\\nSHADOW OF 4 M WALL  '+(isFinite(el)?el.toFixed(1)+' m':'— (sun at horizon)')+'\\nMORNING  long, east · NOON  short · DUSK  long, west';}
document.getElementById('DL-sun').addEventListener('input',function(e){sun(+e.target.value);});
document.getElementById('DL-dawn').onclick=function(){document.getElementById('DL-sun').value=12;sun(12);};
document.getElementById('DL-noon').onclick=function(){document.getElementById('DL-sun').value=88;sun(88);};
document.getElementById('DL-dusk').onclick=function(){document.getElementById('DL-sun').value=168;sun(168);};
sun(35);window.__daylight={sun:sun,model:function(){return M;}};})();</script>""")

# ---------- PROCESS ----------
page("process","Design process",
 "From first sketch to fictional documentation: how the studio thinks, in order, with reviews that can still change things.",
 """<section class="block"><div class="wrap"><p class="kick">Process · five moves</p><h1>Sketch, <em>model, doubt.</em></h1><p class="lede">Concept, massing, section, material, documentation — each move ends in a review, each review can still redirect the project.</p></div></section>
<section class="block"><div class="wrap"><div class="exhibit"><div><p class="pno">01</p><h3>Concept</h3><p>Parti, massing model, three sentences. Killed often, mourned briefly.</p></div><div><p class="pno">02</p><h3>Section</h3><p>Cut the building until it confesses. Light enters here.</p></div><div><p class="pno">03</p><h3>Material</h3><p>One palette, three lights, no substitutions without grief.</p></div></div>
<div class="exhibit" style="margin-top:14px"><div><p class="pno">04</p><h3>Documentation</h3><p>Drawings that a builder could love. Fictional builders, real care.</p></div><div><p class="pno">05</p><h3>Review</h3><p>Pin-up, red pen, silence, revision. The desk simulates the paperwork.</p></div><div><p class="pno">→</p><h3>Practice</h3><p>See the management demo for milestones, reviews and checklists.</p><a href="/examples/architecture/desk/">Open →</a></div></div></div></section>""")

# ---------- CONSULTATION ----------
CONS_JS = r"""
<script>(function(){
var order=['type','site','scale','spaces','material','budget','time','contact'];
var state={step:0};
function val(id){var el=document.getElementById(id);return el?(el.value||'').trim():'';}
function show(i){state.step=i;document.querySelectorAll('#coForm fieldset[data-cs]').forEach(function(f){f.hidden=+f.dataset.cs!==i+1;});}
document.querySelectorAll('#coForm [data-go]').forEach(function(b){b.onclick=function(){var to=+b.dataset.go;
if(to===state.step+2){var need={1:'K-type',2:'K-site',3:'K-scale'}[state.step+1];if(need&&!val(need)){document.getElementById('K-warn').textContent='That step needs an answer first.';return;}document.getElementById('K-warn').textContent='';}
if(to===9){var d={type:val('K-type'),site:val('K-site'),scale:val('K-scale'),spaces:val('K-spaces'),material:val('K-mat'),budget:val('K-bud'),time:val('K-time'),contact:val('K-con')};
if(!d.type||!d.site||!d.scale){document.getElementById('K-warn').textContent='Type, site and scale are required.';show(0);return;}
try{var sp=JSON.parse(localStorage.getItem('mq-spatial')||'null');}catch(e){var sp=null;}
try{var imp=[];document.querySelectorAll('#coForm input[name="K-int"]:checked').forEach(function(x){imp.push(x.value);});}catch(e){var imp=[];}
var s='DESIGN BRIEF (synthetic, nonbinding)\nTYPE  '+d.type+'\nSITE  '+d.site+'\nSCALE  '+d.scale+'\nSPACES  '+d.spaces+'\nMATERIAL  '+d.material+'\nBUDGET  '+d.budget+'\nTIMELINE  '+d.time+'\nINTERESTS  '+(imp.join(', ')||'—')+'\nCONTACT PREF  '+d.contact+(sp?'\nSPATIAL  '+sp:'')+'\n\nFeasibility, compliance and engineering are NOT determined here.';
document.getElementById('K-sum').textContent=s;}
show(to-1);};});
document.getElementById('K-file').onclick=function(){var raw=document.getElementById('K-sum').textContent;
if(!raw||raw.length<40){document.getElementById('K-filed').innerHTML='<div class="alert-note">Review the brief first.</div>';return;}
var ref='MQ-'+(1000+Math.floor(Math.random()*9000));
try{var bs=JSON.parse(localStorage.getItem('mq-briefs')||'[]');var d={type:val('K-type'),vision:val('K-site')+' / '+val('K-scale')};bs.push({ref:ref,at:new Date().toDateString(),vision:d.vision,st:'New inquiry'});localStorage.setItem('mq-briefs',JSON.stringify(bs));}catch(e){}
document.getElementById('K-filed').innerHTML='<div class="alert-ok">Synthetic brief <b>'+ref+'</b> filed locally — the desk can see it. <button class="btn line" type="button" id="K-cancel">Withdraw</button> <button class="btn line" type="button" id="K-reset">Start over</button></div>';
document.getElementById('K-cancel').onclick=function(){try{var x=JSON.parse(localStorage.getItem('mq-briefs')||'[]');localStorage.setItem('mq-briefs',JSON.stringify(x.filter(function(b){return b.ref!==ref;})));}catch(e){}document.getElementById('K-filed').innerHTML='<div class="alert-note">Brief '+ref+' withdrawn (simulation).</div>';};
document.getElementById('K-reset').onclick=function(){show(0);document.getElementById('K-sum').textContent='';document.getElementById('K-filed').innerHTML='';};};
show(0);window.__consult={show:show};})();
</script>"""
page("consultation","Design consultation planner",
 "Eight chapters to one synthetic brief — with spatial imports, validation, review and withdrawal. Nothing binding, ever.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · intake</p><h1>Brief the <em>fiction.</em></h1>
<p class="lede">Type, site, scale, spaces, material, budget, timeline, contact preference — then a reviewable brief. Import your spatial plan when saved.</p></div></section>
<section class="block"><div class="wrap"><form class="sim" id="coForm" onsubmit="return false" style="max-width:860px">
<fieldset data-cs="1"><legend>1 — Type</legend><label class="fl">Project<select id="K-type"><option value="">Choose…</option><option>Dwelling</option><option>Workplace</option><option>Cultural room</option><option>Reuse study</option></select></label><div class="fbtns"><button class="btn acc" type="button" data-go="2">Continue</button></div></fieldset>
<fieldset data-cs="2" hidden><legend>2 — Site</legend><label class="fl">Conditions<input type="text" id="K-site" maxlength="80" placeholder="e.g. flat half-acre, one oak (fictional)"></label><div class="fbtns"><button class="btn line" type="button" data-go="1">Back</button><button class="btn acc" type="button" data-go="3">Continue</button></div></fieldset>
<fieldset data-cs="3" hidden><legend>3 — Scale</legend><label class="fl">Size<select id="K-scale"><option value="">Choose…</option><option>Under 200 m²</option><option>200–800 m²</option><option>Over 800 m²</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="2">Back</button><button class="btn acc" type="button" data-go="4">Continue</button></div></fieldset>
<fieldset data-cs="4" hidden><legend>4 — Spaces</legend><label class="fl">Desired spaces<input type="text" id="K-spaces" maxlength="120" placeholder="e.g. court, studio, two quiet rooms"></label><div class="fbtns"><button class="btn line" type="button" data-go="3">Back</button><button class="btn acc" type="button" data-go="5">Continue</button></div></fieldset>
<fieldset data-cs="5" hidden><legend>5 — Material</legend><label class="fl">Preference<select id="K-mat"><option>Concrete</option><option>Timber</option><option>Stone</option><option>Undecided</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="4">Back</button><button class="btn acc" type="button" data-go="6">Continue</button></div></fieldset>
<fieldset data-cs="6" hidden><legend>6 — Budget</legend><label class="fl">Band<select id="K-bud"><option>Illustrative bands only</option><option>Modest</option><option>Comfortable</option><option>Ambitious (example)</option></select></label><div style="font-size:13px">Interests:<label><input type="checkbox" name="K-int" value="daylight"> daylight</label> <label><input type="checkbox" name="K-int" value="court"> court</label> <label><input type="checkbox" name="K-int" value="reuse"> reuse</label></div><div class="fbtns"><button class="btn line" type="button" data-go="5">Back</button><button class="btn acc" type="button" data-go="7">Continue</button></div></fieldset>
<fieldset data-cs="7" hidden><legend>7 — Timeline</legend><label class="fl">Preference<select id="K-time"><option>Exploring (example)</option><option>This year (example)</option><option>Long horizon</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="6">Back</button><button class="btn acc" type="button" data-go="8">Continue</button></div></fieldset>
<fieldset data-cs="8" hidden><legend>8 — Contact</legend><label class="fl">Preference<select id="K-con"><option>Email (example)</option><option>Call (example)</option><option>Studio visit (example)</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="7">Back</button><button class="btn acc" type="button" data-go="9">Review brief</button></div></fieldset>
<fieldset data-cs="9" hidden><legend>9 — Review</legend><div class="ticket" id="K-sum" aria-live="polite">Nothing to review yet.</div><div class="fbtns"><button class="btn line" type="button" data-go="8">Back</button><button class="btn" type="button" id="K-file">File synthetic brief</button></div><div id="K-filed" aria-live="polite" style="margin-top:10px"></div></fieldset>
<div id="K-warn" aria-live="polite" style="color:#6b4400;font-size:13px"></div></form></div></section>""" + CONS_JS)

# ---------- DESK ----------
DESK_JS = r"""
<script>(function(){
var STAGES=['New inquiry','Reviewed','Discovery','Scope prep','Proposal','Concept','Development','Review','Documentation','Follow-up'];
function briefs(){try{return JSON.parse(localStorage.getItem('mq-briefs')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('mq-briefs',JSON.stringify(t));}catch(e){}}
function seed(){var b=briefs();if(b.length)return;
b.push({ref:'MQ-2101',at:new Date().toDateString(),vision:'court dwelling / 200–800 m²',st:'Scope prep'});
b.push({ref:'MQ-2102',at:new Date().toDateString(),vision:'',st:'New inquiry'});saveB(b);}
function staffFor(ref){var s=0;for(var i=0;i<ref.length;i++)s+=ref.charCodeAt(i);return ['A. Partner (design)','J. Architect','T. Visualizer'][s%3];}
function render(){var b=briefs();var box=document.getElementById('D-board');
if(!b.length){box.innerHTML='<div class="card"><h3>Quiet studio</h3><p>File consultation briefs — they arrive here. Missing vision is flagged, never assumed.</p></div>';return;}
box.innerHTML=b.map(function(r){var miss=!r.vision?'<br><b style="color:#a83608">Missing: vision detail</b>':'';
return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+'</h3><p>'+(r.vision||'unspecified')+' · '+r.at+miss+'<br><span class="cap">Stage: '+r.st+' · '+staffFor(r.ref)+'</span></p>'
+'<label class="fl">Stage<select data-st>'+STAGES.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-back>Back</button><button class="btn line" type="button" data-next>Advance</button><button class="btn line" type="button" data-cancel>Cancel</button></div>'
+'<div class="cap">Milestones: brief → scope → proposal → concept → development → review → docs</div></div>';}).join('');
box.querySelectorAll('.card').forEach(function(c){var ref=c.dataset.ref;
function cur(){var f=briefs().filter(function(x){return x.ref===ref;})[0];return f?f.st:'New inquiry';}
function save(st){var t=briefs();t.filter(function(x){return x.ref===ref;})[0].st=st;saveB(t);}
c.querySelector('[data-st]').onchange=function(e){save(e.target.value);render();};
c.querySelector('[data-next]').onclick=function(){var i=STAGES.indexOf(cur());if(i<STAGES.length-1){save(STAGES[i+1]);render();}};
c.querySelector('[data-back]').onclick=function(){var i=STAGES.indexOf(cur());if(i>0){save(STAGES[i-1]);render();}};
c.querySelector('[data-cancel]').onclick=function(){saveB(briefs().filter(function(x){return x.ref!==ref;}));render();};});}
document.getElementById('D-seed').onclick=function(){seed();render();};
document.getElementById('D-reset').onclick=function(){saveB([]);render();};
render();window.__desk={render:render,briefs:briefs,seed:seed};})();
</script>"""
page("desk","Practice management",
 "The business side: briefs move through ten stages with staff, milestones and honest empty states — all simulated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the studio desk</p><h1>Every brief, <em>staged.</em></h1>
<p class="lede">Consultation briefs land here. Advance or return one stage at a time — invalid jumps don't exist because the buttons don't offer them.</p>
<div class="fbtns"><button class="btn" type="button" id="D-seed">Load example pipeline</button><button class="btn line" type="button" id="D-reset">Reset desk</button></div></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Pipeline</h2><div id="D-board" style="display:grid;gap:10px"></div></div>
<div><h2>Deliverables (example)</h2><div class="card acc-top"><h3>What each stage makes</h3><table class="spec"><tr><th>Stage</th><th>Example output</th></tr><tr><td>Concept</td><td>Massing model + parti</td></tr><tr><td>Development</td><td>Sections + palette</td></tr><tr><td>Documentation</td><td>Drawing set (fictional)</td></tr></table><p style="margin-top:10px;font-size:13px">Revisions tracked per review; documents checklisted, never binding here.</p></div></div></div></div></section>""" + DESK_JS)

# ---------- CALCULATOR ----------
page("calculator","Practice-value calculator",
 "Fee-based, duration-aware practice economics: engagements, earned fees, capacity and payback — stated plainly.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count fees, <em>not floor area.</em></h1>
<p class="lede">Architecture earns fees, not construction value. This model caps starts by team hours, spreads fees across durations and keeps deposits separate from cash.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="12" min="0"></label>
<label class="fl">Inquiry → consultation %<input type="number" id="C-c1" value="50" min="0" max="100"></label>
<label class="fl">Attendance %<input type="number" id="C-att" value="90" min="0" max="100"></label>
<label class="fl">Consultation → engagement %<input type="number" id="C-au" value="40" min="0" max="100"></label></fieldset>
<fieldset><legend>Fees & mix</legend>
<label class="fl">Residential share %<input type="number" id="C-res" value="60" min="0" max="100"></label>
<label class="fl">Avg residential fee $<input type="number" id="C-rf" value="45000" min="0"></label>
<label class="fl">Avg commercial fee $<input type="number" id="C-cf" value="120000" min="0"></label>
<label class="fl">Avg project duration (mo)<input type="number" id="C-dur" value="9" min="1"></label>
<label class="fl">Contribution margin %<input type="number" id="C-mar" value="45" min="0" max="100"></label></fieldset>
<fieldset><legend>Capacity</legend>
<label class="fl">Available team hours / month<input type="number" id="C-ah" value="480" min="0"></label>
<label class="fl">Committed team hours<input type="number" id="C-oh" value="300" min="0"></label>
<label class="fl">Avg hours per project<input type="number" id="C-hp" value="120" min="0"></label>
<label class="fl">Project starts / month cap<input type="number" id="C-cap" value="3" min="0"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="10" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="400" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="8000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="450" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:340px"></div>
<p class="cap">Signed ≠ earned ≠ billed ≠ collected. Recovered admin hours are hours, not cash. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var cons=n('C-inq')*n('C-c1')/100*n('C-att')/100,eng=cons*n('C-au')/100;
var fee=n('C-res')/100*n('C-rf')+(1-n('C-res')/100)*n('C-cf');
var freeH=Math.max(0,n('C-ah')-n('C-oh')),byH=n('C-hp')>0?freeH/n('C-hp'):0;
var starts=Math.min(eng,byH,n('C-cap'));
var signed=starts*fee,earned=starts*fee/Math.max(1,n('C-dur')),contrib=earned*n('C-mar')/100;
var firstYr=0;for(var mch=1;mch<=12;mch++){firstYr+=starts*fee/Math.max(1,n('C-dur'))*n('C-mar')/100;}
var benefit=contrib+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='ATTENDED  '+cons.toFixed(1)+' / mo → ENGAGEMENTS '+eng.toFixed(2)
+'\\nCAPACITY  '+freeH+' free hrs / '+n('C-hp')+'h = '+byH.toFixed(1)+' · cap '+n('C-cap')+' → STARTS '+starts.toFixed(2)+' / mo'
+'\\nSIGNED FEES  '+money(signed)+' (blended fee '+money(fee)+', NOT construction value)'
+'\\nEARNED/MO  '+money(earned)+' (spread over '+n('C-dur')+' mo durations, overlapping)'
+'\\nCONTRIBUTION  '+money(contrib)+' @ '+n('C-mar')+'%'
+'\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nFIRST-YEAR SCENARIO  '+money(firstYr)
+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'— no positive benefit')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{cons:cons,eng:eng,starts:starts,benefit:benefit,pay:pay,firstYr:firstYr};}
['C-inq','C-c1','C-att','C-au','C-res','C-rf','C-cf','C-dur','C-mar','C-ah','C-oh','C-hp','C-cap','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — Spatial Manifesto | Maquette</title>
<style>*{box-sizing:border-box}body{margin:0;background:#faf9f6;color:#111110;font-family:Helvetica,Arial,sans-serif}.dis{background:#111110;color:#e8e4d8;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.24em;padding:8px}.dis b{color:#ff7a3c}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:3px solid #111110;font-size:13px;font-weight:700}.hero{padding:70px 5%;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:end}h1{font-size:clamp(60px,11vw,160px);line-height:.9;margin:0;letter-spacing:-.03em}h1 span{color:#d94f1e}.fig{border:3px solid #111110;background:#fff;padding:24px;font-family:monospace;font-size:13px;line-height:2.2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:3px solid #111110;margin:0 5% 60px}article{padding:26px;border-right:1px solid #d8d5cc;background:#fff}article:last-child{border:0}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}article{border-right:0;border-bottom:1px solid #d8d5cc}}</style></head><body>
<div class="dis">CONCEPT A — SPATIAL MANIFESTO · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>MAQUETTE — CONCEPT A</b><span>white · concrete · black</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#a83608">CONCEPT A / SPATIAL MANIFESTO</p><h1>SPACE<br><span>ARGUED.</span></h1><p>Exhibition grids, monumental type, museum calm. Provisional flagship — founder decides.</p></div>
<div class="fig">FIG. A-01 — MASSING STUDY<br>PLINTH / BARS / ROOF<br>ARGUMENT IN THREE PARTS</div></section>
<section class="ed"><article><h3>01 / White</h3><p>Gallery surfaces, deep blacks.</p></article><article><h3>02 / Grid</h3><p>Experimental, never rigid.</p></article><article><h3>03 / Mass</h3><p>Sculptural models, annotated.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — The Drawing Room | Maquette</title>
<style>*{box-sizing:border-box}body{margin:0;background:#1e3fae;color:#e8ecff;font-family:Helvetica,Arial,sans-serif;min-height:100vh}.dis{background:#10194a;color:#e8ecff;text-align:center;font-size:11px;letter-spacing:.24em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em;font-family:monospace}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1;font-weight:200;margin:0}h1 b{color:#ff6a3c}.plate{border:2px solid #e8ecff;background:transparent;padding:26px;font-family:monospace;font-size:13px;line-height:2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{border:1px solid #e8ecff55;padding:24px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — THE DRAWING ROOM · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>MAQUETTE — CONCEPT B</b><span>cobalt · tracing · vermilion</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px;font-family:monospace">CONCEPT B / THE DRAWING ROOM</p><h1>Drawn, <b>computed.</b></h1><p>Blueprint cobalt, axonometric linework, vermilion notes. Preserved — founder decides.</p></div><div class="plate">PLATE B-01 — AXONOMETRIC<br>PARALLEL TRUTH<br>RESEARCH, NOT RENDER</div></section>
<section class="ed"><article><h3>01 / Cobalt</h3><p>Blueprint field, white line.</p></article><article><h3>02 / Axon</h3><p>Parallel projection pride.</p></article><article><h3>03 / Lab</h3><p>Research compositions.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/maquette.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect x="6" y="6" width="28" height="28" fill="none" stroke="#111110" stroke-width="3"/><rect x="14" y="14" width="12" height="12" fill="#d94f1e"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/spatial-manifesto.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/drawing-room.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/spatial-manifesto.html"); routes.append(BASE+"/concepts/drawing-room.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/arc_routes.txt","w").write(",".join(routes))
