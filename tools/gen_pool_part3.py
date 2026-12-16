#!/usr/bin/env python3
"""Wrenbury Pool Co. — generator part 3: desk, calculator, configurator, checklist, sweep, concepts, index, showcase."""
import os, re
from gen_pool_part2b import head, foot, page, PAGES, BASE, IMG, BRAND
from gen_pool_part1 import WATER_JS, ROOT

DESK = head("Service desk","The guarded operations view: routes, bookings, capacity, day-close.","/examples/pool-services/desk/")+"""
<section class="block"><div class="wrap"><p class="kick">desk · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">The service <em>desk.</em></h1>
<p class="lede">Staff view, fictionally guarded. Routes, survey bookings, plan counts and a day-close log — one screen, local data only.</p></div></section>
<section class="block" id="gate"><div class="wrap"><form class="sim" id="gatef" aria-label="Staff gate" style="max-width:520px">
<p style="margin:0">Demonstration gate. The fictional staff code is <b>1901</b> — printed here because nothing here is real.</p>
<label class="fl">Staff code<input type="text" id="gatecode" inputmode="numeric" autocomplete="off" placeholder="····"></label>
<div class="fbtns"><button class="btn" type="submit">Unlock the desk</button></div></form></div></section>
<section class="block" id="ops" hidden><div class="wrap">
<h2>Today's route board</h2><div class="sched" id="D-route"></div>
<h2 style="margin-top:44px">Survey queue (from booking)</h2><div class="sched" id="D-books"></div>
<h2 style="margin-top:44px">Capacity</h2><div class="board">
<div class="card teal-top"><h3>Route room</h3><div class="data" id="D-cap" aria-live="polite"></div></div>
<div class="card teal-top"><h3>Day-close</h3><div class="fbtns"><button class="btn" id="D-close" type="button">Run day-close</button></div>
<div class="data" id="D-log" aria-live="polite" style="margin-top:12px">Day-close not run yet.</div></div></div>
<p class="cap" style="margin-top:16px">Guarded in fiction only — the gate demonstrates role separation, not security.</p></div></section>
<script>(function(){document.getElementById('gatef').addEventListener('submit',function(e){e.preventDefault();
var v=document.getElementById('gatecode').value.trim();
if(v!=='1901'){document.getElementById('gatecode').setAttribute('aria-invalid','true');return;}
document.getElementById('gate').hidden=true;document.getElementById('ops').hidden=false;paint();});
function books(){try{return JSON.parse(localStorage.getItem('wren-bookings-v1')||'[]');}catch(e){return[];}}
function paint(){var WINS=['Mon AM','Mon PM','Tue AM','Tue PM','Wed AM','Wed PM','Thu AM','Thu PM','Fri AM','Fri PM'];
var seed=function(s){var x=s;return function(){x=(x*1103515245+12345)%2147483648;return x/2147483648;};};
var rnd=seed(19019);var rb=document.getElementById('D-route');rb.innerHTML='';
WINS.forEach(function(w){var n=2+Math.floor(rnd()*3);if(n>4)n=4;var d=document.createElement('div');d.className='sclass'+(n>=4?' full':'');
d.innerHTML='<div><b>'+w+'</b><small>'+n+' / 4 pools promised</small></div><div><span class="spots'+(n>=3?' low':'')+'">'+(n>=4?'FULL':(4-n)+' free')+'</span></div>';rb.appendChild(d);});
var bb=document.getElementById('D-books');bb.innerHTML='';var all=books();
if(!all.length)bb.innerHTML='<p class="cap">No surveys booked — the queue is empty.</p>';
all.forEach(function(b){var d=document.createElement('div');d.className='sclass'+(b.status!=='booked'?' full':'');
d.innerHTML='<div><b>'+b.ref+' · '+b.svc+'</b><small>'+b.day+' · '+b.slot+' · '+b.name+' · '+b.status+'</small></div>';bb.appendChild(d);});
var active=all.filter(function(b){return b.status==='booked';}).length;
var plan='none';try{plan=localStorage.getItem('wren-plan-v1')||'none';}catch(e){}
document.getElementById('D-cap').textContent='SURVEY QUEUE  '+active+' active\\nCURRENT PLAN  '+plan+'\\nROUTE SEATS  24 total · fictional load 19/24';
document.getElementById('D-close').onclick=function(){var t=new Date().toISOString().slice(0,16).replace('T',' ');
document.getElementById('D-log').textContent='DAY-CLOSE '+t+'\\nSurveys active: '+active+'\\nRoute load: 19/24 (fictional)\\nLog lines filed locally. Nothing sent anywhere.';};}
window.__wrenDesk=paint;})();</script>"""
page("desk","Service desk","Guarded operations view: routes, queue, capacity.",DESK)

CALC = head("Calculator","Route economics with churned cohorts and capped seats.","/examples/pool-services/calculator/")+"""
<section class="block"><div class="wrap"><p class="kick">calculator · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Honest <em>math.</em></h1>
<p class="lede">Surveys become plans; plans churn; routes cap. Every assumption editable, every result illustrative — never a promise.</p></div></section>
<section class="block"><div class="wrap"><div class="board">
<form class="sim" id="cq" aria-label="Route economics">
<fieldset><legend>Funnel</legend>
<label class="fl">Survey inquiries / mo<input type="number" id="C-inq" value="40" min="0"></label>
<label class="fl">Survey close %<input type="number" id="C-cl" value="35" min="0" max="100"></label>
<label class="fl">Plan mix fee $/mo (blended)<input type="number" id="C-fee" value="189" min="0"></label>
<label class="fl">Monthly retention %<input type="number" id="C-ret" value="96" min="0" max="100"></label></fieldset>
<fieldset><legend>Capacity</legend>
<label class="fl">Plans today<input type="number" id="C-cur" value="61" min="0"></label>
<label class="fl">Route seats (max plans)<input type="number" id="C-max" value="96" min="1"></label>
<label class="fl">Gross margin %<input type="number" id="C-mar" value="55" min="0" max="100"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / mo<input type="number" id="C-adm" value="10" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="180" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="4000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="320" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:380px"></div>
<p class="cap">Booked ≠ collected. Visits inside plans earn no extra revenue. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'-':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var intro=n('C-inq')*n('C-cl')/100;
var room=Math.max(0,n('C-max')-n('C-cur')),addM=Math.min(intro,room);
var churn=n('C-ret')/100,steady=addM/(Math.max(0.001,1-churn));
var mrr=steady*n('C-fee'),runRate=mrr*12;
var firstYr=0;for(var mch=1;mch<=12;mch++){firstYr+=addM*Math.pow(churn,mch-1)*n('C-fee');}
var visits=steady*4.33,cap=n('C-max')*4.33;
var contrib=mrr*n('C-mar')/100;
var benefit=contrib+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='SURVEYS CLOSED  '+intro.toFixed(1)+' / mo → NEW PLANS '+intro.toFixed(1)+' → ADDED (capped) '+addM.toFixed(1)
+'\\nSTEADY COHORT  '+steady.toFixed(1)+' (retention '+n('C-ret')+'% applied monthly)'
+'\\nMRR  '+money(mrr)+' · RUN RATE  '+money(runRate)+' / yr'
+'\\nFIRST-YEAR COHORT  '+money(firstYr)+' (churned month by month)'
+'\\nVISIT LOAD  '+visits.toFixed(0)+' visits/mo vs route room '+cap.toFixed(0)+(visits>cap?' — OVER CAPACITY (hire or waitlist)':' — within capacity')
+'\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'— no positive benefit')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{intro:intro,addM:addM,benefit:benefit,pay:pay,firstYr:firstYr};}
['C-inq','C-cl','C-fee','C-ret','C-cur','C-max','C-mar','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__wrenCalc=calc;})();</script>"""
page("calculator","Calculator","Route economics with churned cohorts.",CALC)

CONFIG = head("3D configurator","Orbit a living pool study: shape, finish, coping, sun.","/examples/pool-services/configurator/",
'<script src="/examples/pool-services/assets/pool-gl.js" defer></script>')+"""
<section class="block"><div class="wrap"><p class="kick">configurator · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">A pool you can <em>orbit.</em></h1>
<p class="lede">Original raw-WebGL study — zero dependencies. Drag to orbit, scroll to zoom, arrow keys work, <kbd>0</kbd> resets. Reduced-motion users get a single still frame.</p></div></section>
<section class="block"><div class="wrap"><div class="board">
<div><canvas id="GL" style="width:100%;height:420px;display:block;background:#efe8d8;border:1px solid #d9cfb6" role="img" aria-label="Interactive 3D pool study. Drag to orbit; arrow keys rotate; zero resets."></canvas>
<div id="GL-fallback" hidden><svg viewBox="0 0 400 260" role="img" aria-label="Static pool plan fallback" style="width:100%;background:#fffdf6;border:1px solid #d9cfb6"><rect x="60" y="30" width="280" height="170" fill="#e2efea" stroke="#122b30" stroke-width="2"/><text x="200" y="240" text-anchor="middle" font-family="monospace" font-size="11" fill="#5f6e6f">STATIC PLAN — WebGL unavailable</text></svg>
<p class="cap">WebGL unavailable — static plan shown. Nothing is lost: the studio page holds the same choices.</p></div>
<p class="cap">Procedural geometry · 3 palettes · sun control · annotations below · pauses offscreen</p></div>
<form class="sim" id="gq" aria-label="Configurator controls">
<fieldset><legend>Water finish</legend><div class="pills" id="G-fin" role="group" aria-label="Finish">
<button type="button" data-v="plaster" aria-pressed="true">Plaster</button>
<button type="button" data-v="pebble" aria-pressed="false">Pebble</button>
<button type="button" data-v="quartz" aria-pressed="false">Quartz</button></div></fieldset>
<fieldset><legend>Coping</legend><div class="pills" id="G-cop" role="group" aria-label="Coping">
<button type="button" data-v="limestone" aria-pressed="true">Limestone</button>
<button type="button" data-v="travertine" aria-pressed="false">Travertine</button>
<button type="button" data-v="slate" aria-pressed="false">Slate</button></div></fieldset>
<fieldset><legend>Spa + sun</legend>
<div class="pills" id="G-spa" role="group" aria-label="Spa"><button type="button" data-v="on" aria-pressed="true">Spa on</button><button type="button" data-v="off" aria-pressed="false">Spa off</button></div>
<label class="fl" style="margin-top:10px">Sun<input type="range" id="G-sun" min="60" max="120" value="100"></label></fieldset>
<div class="fbtns"><button class="btn ghost" id="G-reset" type="button">Reset view</button></div></form></div>
<div class="data" id="G-out" aria-live="polite" style="margin-top:14px">FIG. W-01 — STILL-WATER STUDY · orbit for structure, palettes for mood.</div>
<h2 style="margin-top:44px">Annotations</h2>
<div class="lanes"><div><p class="no">W-01</p><h3>Basin</h3><p>Sloped procedural floor — shallow shelf falling to the deep end. Depth is suggested, never surveyed.</p></div>
<div><p class="no">W-02</p><h3>Water</h3><p>Animated sine field, three finish palettes. Motion pauses offscreen and respects reduced-motion.</p></div>
<div><p class="no">W-03</p><h3>Deck + spa</h3><p>Coping palettes edge the deck; the raised spa toggles with its own water sheet.</p></div></div></div></section>
<script>(function(){var api=null;function init(){try{return window.WrenPoolGL(document.getElementById('GL'),{});}catch(e){if(window.console)console.warn('pool-gl init:',String(e).slice(0,120));return null;}}
api=init();
if(!api){window.addEventListener('load',function(){if(api)return;api=init();window.__wrenGL=api||null;
if(api){document.getElementById('GL').hidden=false;document.getElementById('GL-fallback').hidden=true;wire();note();}});}
if(!api){document.getElementById('GL').hidden=true;document.getElementById('GL-fallback').hidden=false;}
window.__wrenGL=api||null;
function pick(id,fn){var el=document.getElementById(id);el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;el.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false');});b.setAttribute('aria-pressed','true');fn(b.getAttribute('data-v'));note();});}
function v(id){return document.querySelector('#'+id+' button[aria-pressed="true"]').getAttribute('data-v');}
function note(){document.getElementById('G-out').textContent='FIG. W-01 — '+v('G-fin').toUpperCase()+' water · '+v('G-cop').toUpperCase()+' coping · spa '+v('G-spa').toUpperCase()+' · sun '+document.getElementById('G-sun').value+'% (fictional study)';}
function wire(){if(!api||wire.done)return;wire.done=true;
pick('G-fin',function(x){api.set('finish',x);});pick('G-cop',function(x){api.set('coping',x);});
pick('G-spa',function(x){api.set('spa',x==='on');});
document.getElementById('G-sun').addEventListener('input',function(e){api.set('sun',e.target.value/100);note();});
document.getElementById('G-reset').onclick=function(){api.reset();note();};}
if(api){wire();}
else{pick('G-fin',function(x){if(api)api.set('finish',x);});pick('G-cop',function(x){if(api)api.set('coping',x);});
pick('G-spa',function(x){if(api)api.set('spa',x==='on');});
document.getElementById('G-sun').addEventListener('input',function(){note();if(api)api.set('sun',document.getElementById('G-sun').value/100);});
document.getElementById('G-reset').onclick=function(){if(api)api.reset();note();};}
note();})();</script>"""
page("configurator","3D configurator","Orbit a living pool study in raw WebGL.",CONFIG)

CHECK = head("Inspection checklist","The 24-point visit record, ticked in the open.","/examples/pool-services/checklist/")+"""
<section class="block"><div class="wrap"><p class="kick">checklist · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Twenty-four <em>checks.</em></h1>
<p class="lede">What a fictional weekly visit records. Tick through — progress persists in this browser, and the summary reads like a filed visit.</p></div></section>
<section class="block"><div class="wrap"><div class="board"><form class="sim" id="kq" aria-label="Inspection checklist">
<fieldset><legend>Water (6)</legend><div id="K-water"></div></fieldset>
<fieldset><legend>Equipment (6)</legend><div id="K-eq"></div></fieldset>
<fieldset><legend>Structure (6)</legend><div id="K-st"></div></fieldset>
<fieldset><legend>Safety (6)</legend><div id="K-sa"></div></fieldset></form>
<div><div class="data" id="K-out" aria-live="polite" style="min-height:300px"></div>
<div class="actions"><a class="btn ghost" href="/examples/pool-services/portal/">File to the portal (demo)</a></div></div></div></div></section>
<script>(function(){var K='wren-check-v1';
var G={water:['Skim surface','Brush walls','Test bands (education)','Log reading','Check clarity','Note odour'],
eq:['Pump sound','Filter pressure','Heater glance','Chlorinator level','Timer setting','Valve positions'],
st:['Waterline tile','Coping joints','Deck drains','Cover mechanism','Spa spillway','Steps + rails'],
sa:['Gate latch','Alarm test (demo)','Depth markers','Rescue hook present','Light function','Chemical storage locked']};
function load(){try{return JSON.parse(localStorage.getItem(K)||'{}');}catch(e){return{};}}
function save(s){localStorage.setItem(K,JSON.stringify(s));}
var st=load();var form=document.getElementById('kq');
Object.keys(G).forEach(function(g){var box=document.getElementById('K-'+g);G[g].forEach(function(label,i){var id=g+'-'+i;
var l=document.createElement('label');l.className='fl';l.style.textTransform='none';
var c=document.createElement('input');c.type='checkbox';c.checked=!!st[id];
c.onchange=function(){st[id]=c.checked;save(st);paint();};
var s=document.createElement('span');s.textContent=label;l.appendChild(c);l.appendChild(s);box.appendChild(l);});});
function paint(){var ids=[];Object.keys(G).forEach(function(g){G[g].forEach(function(_,i){ids.push(g+'-'+i);});});
var done=ids.filter(function(id){return st[id];}).length;
document.getElementById('K-out').textContent='VISIT RECORD (fictional)\\nChecked '+done+' / 24 ('+Math.round(done/24*100)+'%)'+(done===24?'\\nCOMPLETE — filed locally. The portal pretends to receive it.':'\\n'+(24-done)+' remaining — nothing is filed until 24/24.');}
paint();})();</script>"""
page("checklist","Inspection checklist","The 24-point visit record.",CHECK)

SWEEP = head("Seasonal sweep","Open in spring, close in winter — in the right order.","/examples/pool-services/sweep/")+"""
<section class="block"><div class="wrap"><p class="kick">sweep · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">The seasonal <em>sweep.</em></h1>
<p class="lede">Two ordered rituals. Steps unlock in sequence — water work never precedes safety work, in fiction or otherwise.</p>
<figure style="margin:28px 0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/cover.jpg" alt="Safety cover study"><p class="cap">Study — cover half-drawn, off-season calm</p></figure></div></section>
<section class="block"><div class="wrap"><div class="pills" role="group" aria-label="Season">
<button type="button" id="SW-o" aria-pressed="true">Spring opening</button>
<button type="button" id="SW-c" aria-pressed="false">Winter closing</button></div>
<div class="sched" id="SW-list" style="margin-top:16px" aria-live="polite"></div>
<div class="data" id="SW-out" aria-live="polite" style="margin-top:14px"></div></div></section>
<script>(function(){var OPEN=['Remove + store cover','Raise water to mid-skimmer','Prime pump, start filtration','Test bands (education only)','Brush + vacuum first pass','Inspect heater + lights','Confirm gate + alarm','Log opening readings'];
var SHUT=['Balance bands before rest','Lower water below returns','Blow + cap lines (pro demo)','Drain equipment fully','Fit freeze plugs','Draw safety cover','Lock chemical store','Log closing readings'];
var K='wren-sweep-v1';function load(){try{return JSON.parse(localStorage.getItem(K)||'{"o":[],"c":[]}');}catch(e){return{o:[],c:[]};}}
var st=load();var mode='o';
function paint(){var steps=mode==='o'?OPEN:SHUT;var done=st[mode];var box=document.getElementById('SW-list');box.innerHTML='';
steps.forEach(function(label,i){var d=document.createElement('div');d.className='sclass';
var locked=i>done.length;d.classList.toggle('full',locked);
var t=document.createElement('div');t.innerHTML='<b>Step '+(i+1)+' · '+label+'</b><small>'+(i<done.length?'done':(i===done.length?'ready':'locked — finish step '+i+' first'))+'</small>';d.appendChild(t);
var b=document.createElement('button');b.className='btn'+(i<done.length?' ghost':'');b.style.padding='8px 12px';
b.textContent=i<done.length?'Untick':'Mark done';b.disabled=locked;
b.onclick=function(){if(i<done.length){st[mode]=done.slice(0,i);}else{st[mode]=done.concat([label]);}
localStorage.setItem(K,JSON.stringify(st));paint();};
d.appendChild(b);box.appendChild(d);});
document.getElementById('SW-out').textContent=(mode==='o'?'SPRING OPENING  ':'WINTER CLOSING  ')+st[mode].length+' / '+steps.length+' steps (fictional — persists locally)';}
document.getElementById('SW-o').onclick=function(){mode='o';this.setAttribute('aria-pressed','true');document.getElementById('SW-c').setAttribute('aria-pressed','false');paint();};
document.getElementById('SW-c').onclick=function(){mode='c';this.setAttribute('aria-pressed','true');document.getElementById('SW-o').setAttribute('aria-pressed','false');paint();};
paint();})();</script>"""
page("sweep","Seasonal sweep","Open in spring, close in winter, in order.",SWEEP)

CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — Still Water | Wrenbury</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f6f2e8;color:#122b30;font-family:Georgia,serif}.dis{background:#122b30;color:#e9e2cf;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:18px 5%;display:flex;justify-content:space-between;font-family:monospace;font-size:11px;letter-spacing:.2em}.hero{padding:60px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1.02;font-weight:400;margin:0}h1 em{color:#0a5c5b}.fig{background:#fffdf6;border:1px solid #d9cfb6;padding:24px;font-family:monospace;font-size:13px;line-height:2.2;color:#0a5c5b}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 5% 60px}article{background:#fffdf6;border:1px solid #d9cfb6;border-top:4px solid #0a5c5b;padding:24px;font-family:-apple-system,sans-serif;font-size:14px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT A — STILL WATER · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>WRENBURY — CONCEPT A</b><span>limestone · teal · brass</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#0a5c5b">CONCEPT A / STILL WATER</p><h1>Still water, <em>honestly kept.</em></h1><p>Limestone calm, morning light, chemistry before promises. Provisional flagship — founder decides.</p></div>
<div class="fig">FIG. A-01 — DAWN BASIN<br>LIGHT BEFORE CHEMISTRY<br>ORDER IS THE AESTHETIC</div></section>
<section class="ed"><article><h3>01 / Limestone</h3><p>Pale rooms, generous air.</p></article><article><h3>02 / Teal</h3><p>Water does the colour.</p></article><article><h3>03 / Brass</h3><p>Details, sparingly.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — Night Swim | Wrenbury</title>
<style>*{box-sizing:border-box}body{margin:0;background:#0c1e22;color:#e9e2cf;font-family:Georgia,serif;min-height:100vh}.dis{background:#a8823f;color:#0c1e22;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px;font-weight:700}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:11px;letter-spacing:.2em;font-family:monospace}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1.02;font-weight:400;margin:0}h1 em{color:#7fd1c8}.plate{border:1px solid #a8823f;background:#122b30;padding:26px;font-family:monospace;font-size:13px;line-height:2;color:#7fd1c8}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{border:1px solid #2b454b;background:#122b30;padding:24px;font-family:-apple-system,sans-serif;font-size:14px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — NIGHT SWIM · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>WRENBURY — CONCEPT B</b><span>dusk · lamplight · deep teal</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px;font-family:monospace">CONCEPT B / NIGHT SWIM</p><h1>Swim <em>after dark.</em></h1><p>Underwater light, warm sconces, deep water. Preserved — founder decides.</p></div><div class="plate">PLATE B-01 — NOCTURNE<br>LIGHT AS FURNITURE<br>DARKNESS, DESIGNED</div></section>
<section class="ed"><article><h3>01 / Dusk</h3><p>Water glows; walls warm.</p></article><article><h3>02 / Brass</h3><p>Lamplight, not daylight.</p></article><article><h3>03 / Quiet</h3><p>The same order, later.</p></article></section></body></html>"""

INDEX = head("Wrenbury Pool Co.","A fictional pool studio: care, repairs, renovation, construction — logged, quoted and capped.","/examples/pool-services/")+"""
<section class="block" style="padding-top:0"><div class="wrap"><div class="hero-grid">
<div><p class="kick">N°19 · fictional pool studio</p>
<h1>Still water, <em>honestly kept.</em></h1>
<p class="lede">Weekly care, sharp repairs, patient renovation, deliberate construction — a fictional studio where every visit is dated, every figure is line-itemed, and every route has a cap.</p>
<div class="actions"><a class="btn" href="/examples/pool-services/discovery/">Find your path</a><a class="btn ghost" href="/examples/pool-services/studio/">Draw a pool</a><a class="btn ghost" href="/examples/pool-services/schedule/">See the route</a></div></div>
<figure class="hero-fig"><img src="/assets/omega/wrenbury/hero-dawn.jpg" alt="Limestone pool at dawn — fictional study"><p class="cap">Study 01 — dawn basin · commissioned imagery</p></figure></div></div></section>
<section class="block"><div class="wrap"><canvas class="vector" id="water-cv" role="img" aria-label="Procedural still-water study: slow caustic lines on deep teal"></canvas>
<p class="cap">Signature — procedural water · canvas 2D · pauses offscreen · still frame under reduced-motion</p></div></section>
<section class="block"><div class="wrap"><p class="kick">four disciplines</p><h2>One studio, <em>four crafts.</em></h2>
<div class="lanes"><div><p class="no">01</p><h3>Weekly care</h3><p>Dated visits, logged readings, photographed pools. Capped routes, honest rhythms.</p><p><a href="/examples/pool-services/maintenance/">Maintenance →</a></p></div>
<div><p class="no">02</p><h3>Repairs</h3><p>Quoted before touched. Pumps, filters, heaters, lights, automation.</p><p><a href="/examples/pool-services/repairs/">Repairs →</a></p></div>
<div><p class="no">03</p><h3>Renovation</h3><p>Resurface, retile, recoping. Phased work in the right order.</p><p><a href="/examples/pool-services/renovation/">Renovation →</a></p></div>
<div><p class="no">04</p><h3>Construction</h3><p>Gunite, fibreglass, vinyl — drawn first, permitted, then dug.</p><p><a href="/examples/pool-services/construction/">Construction →</a></p></div></div></div></section>
<section class="block"><div class="wrap"><p class="kick">the campaign</p><h2>One estate, <em>four lights.</em></h2>
<p class="lede">Twelve commissioned frames study the same fictional limestone pool — dawn, midday, detail, dusk. No stock, no transformations.</p>
<div class="grid2" style="margin-top:20px">
<figure style="margin:0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/courtyard.jpg" alt="Courtyard pool at midday"><p class="cap">Study 02 — midday courtyard</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/spillover.jpg" alt="Spa spillover"><p class="cap">Study 03 — spa spillover</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/coping.jpg" alt="Coping edge macro"><p class="cap">Study 04 — coping edge</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/nocturne.jpg" alt="Pool at dusk"><p class="cap">Study 05 — nocturne</p></figure></div>
<div class="actions"><a class="btn ghost" href="/examples/pool-services/gallery/">Full gallery</a></div></div></section>
<section class="block"><div class="wrap"><p class="kick">signatures</p><h2>Draw it, test it, <em>book it.</em></h2>
<div class="grid2"><div class="card teal-top"><h3>Design studio + 3D</h3><p>Shells, shapes, finishes — then orbit the study in raw WebGL.</p><p><a class="more" href="/examples/pool-services/configurator/">Open configurator →</a></p></div>
<div class="card teal-top"><h3>Water lab</h3><p>Turnover math and balance bands with invented readings.</p><p><a class="more" href="/examples/pool-services/lab/">Open lab →</a></p></div>
<div class="card teal-top"><h3>Capped schedule</h3><p>One route, 24 pools, waitlists that promote fairly.</p><p><a class="more" href="/examples/pool-services/schedule/">Open schedule →</a></p></div>
<div class="card teal-top"><h3>Survey booking</h3><p>Conflict-proof slots, concrete-date rescheduling, local portal.</p><p><a class="more" href="/examples/pool-services/booking/">Open booking →</a></p></div></div></div></section>
<section class="block"><div class="wrap"><p class="kick">rhythms + books</p><h2>Plans with room, <em>books with guards.</em></h2>
<div class="grid2"><div class="card teal-top"><h3>Care plans</h3><p>52, 26 or 13 visits a year — each naming its route room.</p><p><a class="more" href="/examples/pool-services/plans/">Compare plans →</a></p></div>
<div class="card teal-top"><h3>Desk + calculator</h3><p>Guarded operations and churned-cohort economics, stated openly.</p><p><a class="more" href="/examples/pool-services/desk/">Open desk →</a></p></div></div></div></section>
""" + WATER_JS
page("","Wrenbury Pool Co.","A fictional pool studio: care, repairs, renovation, construction.",INDEX)

SHOWCASE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#122b30"><meta name="description" content="Wrenbury Pool Co. — fictional pool studio: design studio, water lab, 3D configurator, capped schedule, honest plans, guarded desk, cohort economics."><title>Pool Services Website Concept — Wrenbury Pool Co. | DeployLocal</title><link rel="canonical" href="https://www.deploylocal.app/industries/pool-services/"><link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="/styles.css">
<style>
:root{--show-ink:#122b30;--show-teal:#0a5c5b;--show-brass:#a8823f}.showcase{max-width:1380px;margin:auto;padding:48px clamp(18px,5vw,76px) 80px}.crumb{font-size:11px;color:#687269;margin:0 0 22px}.show-hero{display:grid;grid-template-columns:1fr .78fr;gap:36px;align-items:center;padding:clamp(26px,5vw,62px);background:#122b30;color:#f6f2e8}.show-hero .eyebrow{display:inline-block;color:#122b30;background:#e9e2cf;font-family:monospace;font-size:11px;letter-spacing:.22em;padding:6px 12px}.show-hero h1{font-family:Georgia,serif;font-weight:400;font-size:clamp(42px,6.7vw,78px);line-height:1.02;margin:18px 0}.show-hero h1 span{font-style:italic;color:#7fd1c8}.show-hero p{font-size:14px;line-height:1.8;color:#b9c4c2;max-width:660px}.hero-graphic{min-height:220px;display:grid;place-items:center}.graphic-card{width:min(100%,360px);padding:22px;background:#f6f2e8;color:#122b30;border-top:6px solid #a8823f}.graphic-card b{display:block;font-family:monospace;font-size:11px;letter-spacing:.2em;color:#0a5c5b}.graphic-card span{display:block;font-family:Georgia,serif;font-size:clamp(21px,3vw,34px);line-height:1.15;margin-top:16px}.actions{display:flex;gap:9px;flex-wrap:wrap;margin-top:22px}.actions a{display:inline-flex;align-items:center;min-height:45px;padding:12px 15px;background:#0a5c5b;color:#fff;font-size:11px;font-weight:800;text-decoration:none}.actions a.secondary{background:transparent;color:#fff;border:1px solid #ffffff66}.concept-warning{font-size:10px;color:#8b9a9b;margin-top:17px}.details-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0 45px}.detail{padding:22px;background:white;border:1px solid #e1e6df;border-top:5px solid #0a5c5b}.detail small{font-size:9px;letter-spacing:.13em;text-transform:uppercase;color:#5f6b60;font-weight:800}.detail h2{font-size:19px;margin:10px 0;font-family:Georgia,serif;font-weight:400}.detail p{font-size:11px;color:#68736a;line-height:1.7;margin:0}.preview-heading{display:flex;justify-content:space-between;align-items:end;gap:16px;margin:52px 0 14px}.preview-heading h2{font-size:clamp(28px,4.2vw,44px);margin:5px 0;font-family:Georgia,serif;font-weight:400}.preview-heading p{color:#4a5568;font-size:11px;max-width:390px}.switcher{display:flex;gap:7px;margin-bottom:12px}.switcher button{border:1px solid #122b30;padding:10px 13px;background:#fff;cursor:pointer;font-weight:700;font-size:10px}.switcher button[aria-pressed=true]{background:#122b30;color:#fff}.live-frame{height:760px;background:white;border:1px solid #122b30;overflow:hidden}.live-frame.mobile{width:min(100%,430px);height:860px;padding:8px;background:#122b30;margin:auto}.live-frame[hidden]{display:none}.live-frame iframe{width:100%;height:100%;border:0}.walkthrough{display:grid;grid-template-columns:.8fr 1.2fr;gap:22px;align-items:start;margin:22px 0 52px}.walk-steps{display:grid;gap:8px}.walk-steps button{text-align:left;border:1px solid #122b30;background:#fff;padding:14px;cursor:pointer;font-size:11px;font-weight:700}.walk-steps button[aria-pressed=true]{background:#122b30;color:#fff}.walk-result{padding:25px;background:#122b30;color:#cfe4da;min-height:150px;font-size:13px;line-height:1.8}.measurement{background:#eef3ec;border:1px solid #122b30;padding:21px;margin:28px 0 46px}.measurement p{margin:0;color:#3c3c48;font-size:12px;line-height:1.7}.concepts{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0 45px}.concept-card{border:1px solid #122b30;background:#fff;padding:22px}.concept-card.dark{background:#122b30;color:#f6f2e8}.concept-card h3{margin:8px 0;font-family:Georgia,serif;font-weight:400}.concept-card p{font-size:12px;line-height:1.7}.faq{max-width:850px;margin:35px auto}.faq details{background:#fff;border-bottom:1px solid #e1e6df;padding:16px}.faq summary{cursor:pointer;font-weight:700;font-size:12px}.faq details p{font-size:11px;line-height:1.7;color:#68736a}@media(max-width:760px){.showcase{padding:35px 5% 60px}.show-hero{grid-template-columns:1fr}.details-grid{grid-template-columns:1fr 1fr}.preview-heading{display:block}.walkthrough{grid-template-columns:1fr}.concepts{grid-template-columns:1fr}.live-frame{height:650px}}@media(max-width:450px){.details-grid{grid-template-columns:1fr}}@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;transition:none!important;animation:none!important}}</style>
<meta property="og:type" content="website"><meta property="og:title" content="Wrenbury Pool Co. — Pool Services Concept (DeployLocal)">
<style id="omega-a11y">.preview-heading .eyebrow,.section>.eyebrow{color:#0a5c5b!important}.detail small{color:#4a5568!important}.crumb,.crumb a{color:#4a5568!important}</style><meta property="og:description" content="Fictional pool studio with design studio, water lab, 3D configurator, capped schedule and honest plans."></head><body><header class="nav"><a class="brand" href="/"><span class="brand-icon">D<span>.</span></span><span>deploy<span class="brand-local">local</span></span></a><nav id="primary-navigation"><a href="/portfolio/">All concepts</a><a href="/automation-lab/">Automation Lab</a><a href="/pricing/">Pricing</a><a href="/help/">Help</a></nav><a class="button button-small" href="/#contact">Get a free plan</a><button class="menu-toggle" aria-label="Open menu" aria-controls="primary-navigation" aria-expanded="false"><span>☰</span></button></header><main class="showcase"><p class="crumb"><a href="/">DeployLocal</a> / <a href="/portfolio/">Portfolio</a> / Pool services</p><section class="show-hero"><div><div class="eyebrow">POOL SERVICES · COMPLETE CONCEPT · 019</div><h1>still water, <span>honestly kept.</span></h1><p>A fictional pool studio with a calm identity and guarded operations: a design studio comparing shells and finishes, a water lab with invented readings, a raw-WebGL 3D configurator, a capped weekly route with waitlists, conflict-proof survey booking with concrete-date rescheduling, an owner portal in sync, a guarded service desk and churned-cohort economics. Nothing visits, diagnoses or builds anything real.</p><div class="actions"><a href="/examples/pool-services/" target="_blank" rel="noopener">Open the working site in a new tab</a><a class="secondary" href="/#contact">Discuss your website</a></div><p class="concept-warning">FICTIONAL CONCEPT · Wrenbury is a real Cheshire village name; no pool-services company of that name was found in review, and none is claimed · all pools, visits, readings and figures are invented studies.</p></div><div class="hero-graphic"><div class="graphic-card"><b>SIGNATURE · STILL WATER</b><span>Draw it, test it, book it — then prove the math.</span></div></div></section><section class="details-grid"><article class="detail"><small>01 · Customer experience</small><h2>Configure, learn, book</h2><p>Discovery routing, plan comparison with stated route room, conflict-proof survey booking, a portal that stays in sync.</p></article><article class="detail"><small>02 · Signature interactions</small><h2>Water, in two media</h2><p>A canvas caustics study plus a raw-WebGL pool you can orbit — palettes, sun, spa, annotations, keyboard parity, still-frame fallback.</p></article><article class="detail"><small>03 · Studio operations</small><h2>Quoted work, capped routes</h2><p>Line-item estimator, 24-point checklist, seasonal sweep, guarded desk with transition discipline and churned-cohort economics.</p></article></section><div class="preview-heading"><div><div class="eyebrow">Actual demonstration site</div><h2>Explore the complete experience.</h2></div><p>This preview loads the working fictional site itself. Use the device controls; then open the standalone example for interactions.</p></div><div class="switcher" role="group" aria-label="Preview size"><button type="button" data-preview="desktop" aria-pressed="true">Desktop preview</button><button type="button" data-preview="mobile" aria-pressed="false">Mobile preview</button></div><div class="live-frame" data-frame="desktop"><iframe src="/examples/pool-services/" title="Desktop preview: Wrenbury Pool Co." loading="lazy"></iframe></div><div class="live-frame mobile" data-frame="mobile" hidden><iframe src="/examples/pool-services/" title="Mobile preview: Wrenbury Pool Co." loading="lazy"></iframe></div><section class="preview-heading"><div><div class="eyebrow">Studio walkthrough</div><h2>Follow one pool owner.</h2></div><p>Six stops from discovery to economics. Workflow concepts only — not promised revenue.</p></section><section class="walkthrough"><div class="walk-steps" role="group" aria-label="Workflow steps"><button type="button" aria-pressed="true" data-step="1">1. Studio + lab</button><button type="button" aria-pressed="false" data-step="2">2. Schedule + booking</button><button type="button" aria-pressed="false" data-step="3">3. Plans + portal</button><button type="button" aria-pressed="false" data-step="4">4. Checklist + sweep</button><button type="button" aria-pressed="false" data-step="5">5. Desk</button><button type="button" aria-pressed="false" data-step="6">6. Honest economics</button></div><div class="walk-result" aria-live="polite" data-result>Shell, shape, finish and coping compared side by side, then orbited in raw WebGL; a water lab teaching turnover and balance bands with invented readings.</div></section><section class="concepts"><div class="concept-card"><small style="font-family:monospace;letter-spacing:.2em;color:#0a5c5b">CONCEPT A · PROVISIONAL FLAGSHIP</small><h3>Still Water</h3><p>Limestone calm, morning light, chemistry before promises. Founder retains choice.</p><a href="/examples/pool-services/concepts/still-water.html">Render Concept A →</a></div><div class="concept-card dark"><small style="font-family:monospace;letter-spacing:.2em;color:#d9a960">CONCEPT B · PRESERVED</small><h3>Night Swim</h3><p>Dusk water, lamplight, deep teal. Preserved alternative.</p><a href="/examples/pool-services/concepts/night-swim.html">Render Concept B →</a></div></section><section class="measurement"><h3>Measure the business case before automating</h3><p><b>Useful operating measures for pool services:</b> survey-to-plan rate · plan retention (monthly) · route utilisation · visit load vs seats · plan-fee yield. The calculator separates surveys, capped adds, steady cohort, visits (included, never double-counted) and honest payback.</p></section><section class="faq"><details><summary>Is Wrenbury a real pool company?</summary><p>No. A fictional demonstration — the name echoes a Cheshire village, and no pool-services company of that name was found in review. No visits, bookings or construction are real.</p></details><details><summary>Does the site diagnose my water?</summary><p>No. Balance bands are educational context with invented numbers. Real dosing needs real tests by qualified hands.</p></details><details><summary>Can I book or buy through the demos?</summary><p>No. Surveys, waitlists, plans and figures are simulated locally to demonstrate workflows. Real pools need real studios.</p></details><details><summary>Was the 3D built on the architecture pavilion?</summary><p>Techniques were studied from it at a distance; pool-gl.js is independently written for pools, and the architecture module is untouched.</p></details></section><section class="section" style="padding:40px 0 5px"><div class="eyebrow">Your business, your workflow</div><h2>Let's make the next step clearer.</h2><p>Start with a free conversation about what customers need and where your team loses time.</p><a class="button button-light" href="/#contact">Plan a website for my business</a></section></main><footer><a href="/">DeployLocal</a> · <a href="/portfolio/">All examples</a> · <a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></footer><script src="/script.js" defer></script><script>const frames=[...document.querySelectorAll('[data-frame]')],pbuttons=[...document.querySelectorAll('[data-preview]')];pbuttons.forEach(b=>b.addEventListener('click',()=>{pbuttons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));frames.forEach(f=>f.hidden=f.dataset.frame!==b.dataset.preview)}));const copy=[`Shell, shape, finish and coping compared side by side, then orbited in raw WebGL; a water lab teaching turnover and balance bands with invented readings.`,`A deterministic weekly route with capacities and waitlists that promote, plus conflict-proof survey booking with concrete-date rescheduling.`,`Plan comparison with stated route room plus an owner portal synced with booking and a fictional visit log.`,`A 24-point inspection checklist with a filed-visit summary plus an ordered seasonal sweep for opening and closing.`,`A guarded service desk: route board, survey queue, capacity readout and a day-close log — local data only.`,`Survey-to-plan funnel with churned cohort accumulation, visit-load checks and honest payback.`];document.querySelectorAll('[data-step]').forEach((b,i)=>b.addEventListener('click',()=>{document.querySelectorAll('[data-step]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));document.querySelector('[data-result]').textContent=copy[i]}));</script></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
import gen_pool_part1 as P1
open(ROOT+"/assets/wrenbury.css","w").write(P1.CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect x="4" y="4" width="32" height="32" fill="none" stroke="#122b30" stroke-width="2"/><path d="M8 24 q4 -4 8 0 t8 0 t8 0" fill="none" stroke="#0a5c5b" stroke-width="2"/><path d="M8 29 q4 -4 8 0 t8 0 t8 0" fill="none" stroke="#a8823f" stroke-width="2"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    doc=(body+P1.foot()) if body.lstrip().startswith("<!doctype") else (P1.head(title,desc,canon)+body+P1.foot())
    open(os.path.join(d,"index.html"),"w").write(doc)
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/still-water.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/night-swim.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/still-water.html"); routes.append(BASE+"/concepts/night-swim.html")
open("/tmp/pool_routes.txt","w").write(",".join(routes))
print("PAGES:",len(PAGES),"ROUTES:",len(routes))

# showcase
open(os.path.expanduser("~/deploylocal-muse-worktree/site-source/industries/pool-services/index.html"),"w").write(SHOWCASE)
print("SHOWCASE WRITTEN")

# sitemap: insert new example urls after the pool-services example index entry
sm=os.path.expanduser("~/deploylocal-muse-worktree/site-source/sitemap.xml")
xml=open(sm).read()
anchor='<url><loc>https://www.deploylocal.app/examples/pool-services/</loc></url>'
add=''.join(f'<url><loc>https://www.deploylocal.app{e}/</loc></url>' if e.endswith('/') else f'<url><loc>https://www.deploylocal.app{e}</loc></url>' for e in routes if e!='/examples/pool-services/')
if anchor in xml and add not in xml:
    xml=xml.replace(anchor,anchor+add)
    open(sm,"w").write(xml)
    print("SITEMAP +",len(routes)-1)
else:
    print("SITEMAP SKIP")
