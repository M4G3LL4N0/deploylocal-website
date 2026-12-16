#!/usr/bin/env python3
"""Wrenbury Pool Co. — generator part 2b: plans, portal, lab, studio."""
from gen_pool_part2 import head, foot, page, PAGES, BASE, IMG, BRAND

PLANS = head("Care plans","Weekly, fortnightly or monthly rhythms — capacity stated next to every plan.","/examples/pool-services/plans/")+"""
<section class="block"><div class="wrap"><p class="kick">plans · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Three <em>rhythms.</em></h1>
<p class="lede">52, 26 or 13 visits a year. Each plan names its route room — when the route is full, the plan waits.</p></div></section>
<section class="block"><div class="wrap"><div class="lanes" id="PLN">
<div><p class="no">PLAN 52 · WEEKLY</p><h3>Still Water Weekly</h3><p>52 visits a year. Skim, brush, chemistry log, equipment glance, photographed every time.</p><p style="font-family:monospace">$289 / mo · 6 route seats left</p><p class="cap">Best for: tree cover, heavy use</p><p><button class="btn" data-plan="weekly">Choose weekly</button></p></div>
<div><p class="no">PLAN 26 · FORTNIGHTLY</p><h3>Fortnight Keeper</h3><p>26 visits a year. Full chemistry log each visit; owner skims between.</p><p style="font-family:monospace">$169 / mo · 4 route seats left</p><p class="cap">Best for: screened pools, steady hands</p><p><button class="btn" data-plan="fortnightly">Choose fortnightly</button></p></div>
<div><p class="no">PLAN 13 · MONTHLY</p><h3>Seasonal Watch</h3><p>13 visits a year. Equipment-first inspection with chemistry log; off-season rhythm.</p><p style="font-family:monospace">$99 / mo · 9 route seats left</p><p class="cap">Best for: covered pools, winter calm</p><p><button class="btn" data-plan="monthly">Choose monthly</button></p></div></div>
<div style="margin-top:18px"><div class="ticket" id="PLN-out" aria-live="polite">No plan chosen yet (fictional).</div>
<div class="actions"><a class="btn ghost" href="/examples/pool-services/portal/">Open the owner portal</a><a class="btn ghost" href="/examples/pool-services/calculator/">Check the studio math</a></div></div></div></section>
<script>(function(){var K='wren-plan-v1';function cur(){try{return localStorage.getItem(K)||'';}catch(e){return'';}}
function paint(){var c=cur();document.getElementById('PLN-out').textContent=c?'CURRENT PLAN  '+c.toUpperCase()+' (fictional — synced to portal)':'No plan chosen yet (fictional).';}
document.getElementById('PLN').addEventListener('click',function(e){var b=e.target.closest('button[data-plan]');if(!b)return;
try{localStorage.setItem(K,b.getAttribute('data-plan'));}catch(err){}
try{localStorage.setItem('wren-portal-sync',String(Date.now()));}catch(err2){}
paint();});paint();})();</script>"""
page("plans","Care plans","Weekly, fortnightly or monthly rhythms.",PLANS)

PORTAL = head("Owner portal","Visits, plan and log in one place — synced locally, sent nowhere.","/examples/pool-services/portal/")+"""
<section class="block"><div class="wrap"><p class="kick">portal · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Your pool, <em>on paper.</em></h1>
<p class="lede">Everything this demo knows about your fictional pool: plan, survey bookings, visit log. Stored in this browser only.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<div class="card teal-top"><h3>Care plan</h3><div class="ticket" id="P-plan" aria-live="polite">—</div>
<div class="actions"><a class="btn ghost" href="/examples/pool-services/plans/">Change plan</a></div></div>
<div class="card teal-top"><h3>Survey bookings</h3><div id="P-books" aria-live="polite"></div></div></div>
<div class="card teal-top" style="margin-top:16px"><h3>Visit log (invented)</h3><div class="data" id="P-log">Wk 47 · skim + brush · pH band OK · filter 12 psi · photo filed
Wk 46 · skim + vacuum check · alkalinity band OK · baskets empty
Wk 45 · brush + backwash demo · heater glance · photo filed</div>
<p class="cap">Fictional log lines — structure is real, readings are invented.</p></div></div></section>
<script>(function(){function books(){try{return JSON.parse(localStorage.getItem('wren-bookings-v1')||'[]');}catch(e){return[];}}
function save(b){localStorage.setItem('wren-bookings-v1',JSON.stringify(b));}
function nextWeekday(dstr){var d=new Date(dstr+'T12:00:00');do{d.setDate(d.getDate()+1);}while(d.getDay()===0||d.getDay()===6);var y=d.getFullYear(),m=('0'+(d.getMonth()+1)).slice(-2),dd=('0'+d.getDate()).slice(-2);return y+'-'+m+'-'+dd;}
function paint(){var p='';try{p=localStorage.getItem('wren-plan-v1')||'';}catch(e){}
document.getElementById('P-plan').textContent=p?('PLAN  '+p.toUpperCase()+' — fictional, local only'):'No plan chosen (fictional).';
var box=document.getElementById('P-books');box.innerHTML='';var all=books();
if(!all.length){box.innerHTML='<p class="cap">No survey bookings yet.</p>';return;}
all.forEach(function(b){var d=document.createElement('div');d.className='sclass'+(b.status!=='booked'?' full':'');
var t=document.createElement('div');t.innerHTML='<b>'+b.ref+' · '+b.svc+'</b><small>'+b.day+' · '+b.slot+' · '+b.status+'</small>';d.appendChild(t);
var a=document.createElement('div');a.style.display='flex';a.style.gap='8px';
if(b.status==='booked'){var rs=document.createElement('button');rs.className='btn';rs.style.padding='8px 12px';rs.textContent='Reschedule +7d';
rs.onclick=function(){var nd=nextWeekday(b.day);b.day=nd;save(all);paint();};
var cx=document.createElement('button');cx.className='btn ghost';cx.style.padding='8px 12px';cx.textContent='Cancel';
cx.onclick=function(){b.status='cancelled';save(all);paint();};a.appendChild(rs);a.appendChild(cx);}
d.appendChild(a);box.appendChild(d);});}
window.addEventListener('storage',function(e){if(e.key==='wren-portal-sync'||e.key==='wren-plan-v1'||e.key==='wren-bookings-v1')paint();});
paint();})();</script>"""
page("portal","Owner portal","Visits, plan and log in one locally-synced place.",PORTAL)

LAB = head("Water lab","Turnover and balance, visualised with invented readings.","/examples/pool-services/lab/")+"""
<section class="block"><div class="wrap"><p class="kick">lab · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">The water <em>lab.</em></h1>
<p class="lede">Two teaching models with invented numbers: turnover time and balance bands. Education only — never dosing orders for a real pool.</p></div></section>
<section class="block"><div class="wrap"><h2>Turnover, honestly</h2>
<p style="max-width:70ch">A pool stays clear when its whole volume passes through the filter often enough. Move the sliders; the math is real, the pool is invented.</p>
<div class="board"><form class="sim" id="lq" aria-label="Turnover model">
<label class="fl">Volume (gallons)<input type="number" id="L-gal" value="18000" min="1000" step="500"></label>
<label class="fl">Pump flow (GPM)<input type="number" id="L-gpm" value="45" min="5"></label>
<label class="fl">Run hours / day<input type="number" id="L-hrs" value="8" min="1" max="24"></label></form>
<div><canvas class="vector" id="L-cv" role="img" aria-label="Circulation diagram: pool, pump, filter loop"></canvas>
<div class="data" id="L-out" aria-live="polite" style="margin-top:12px"></div></div></div></div></section>
<section class="block"><div class="wrap"><h2>Balance bands</h2>
<p style="max-width:70ch">Educational bands, not targets for your water. A qualified technician with your actual readings decides everything.</p>
<div class="board"><form class="sim" id="lb" aria-label="Balance band visualiser">
<label class="fl">pH reading<input type="number" id="B-ph" value="7.4" step="0.1" min="6" max="9"></label>
<label class="fl">Total alkalinity (ppm)<input type="number" id="B-alk" value="100" min="0" max="300"></label>
<label class="fl">Free chlorine (ppm)<input type="number" id="B-chl" value="2" step="0.5" min="0" max="10"></label></form>
<div><div class="data" id="B-out" aria-live="polite" style="min-height:220px"></div>
<p class="cap">Bands shown: pH 7.2–7.8 · alkalinity 80–120 ppm · chlorine 1–3 ppm (educational context only).</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function turn(){var gal=n('L-gal'),gpm=n('L-gpm'),hrs=n('L-hrs');var toH=gal/Math.max(1,gpm)/60;var turns=hrs/Math.max(.01,toH);
document.getElementById('L-out').textContent='VOLUME  '+gal+' gal @ '+gpm+' GPM\\nTURNOVER  1× every '+toH.toFixed(1)+' h\\nRUN  '+hrs+' h/day → '+turns.toFixed(1)+' turnovers/day'+(turns>=1?' (meets the 1×/day teaching rule)':' (BELOW the 1×/day teaching rule — illustrative)');
var cv=document.getElementById('L-cv');if(cv){var c=cv.getContext('2d');var r=cv.getBoundingClientRect();cv.width=r.width;cv.height=r.height;
c.fillStyle='#e2efea';c.fillRect(0,0,r.width,r.height);c.strokeStyle='#0a5c5b';c.lineWidth=3;
c.strokeRect(20,60,120,110);c.strokeRect(r.width-140,60,120,110);c.beginPath();c.moveTo(140,90);c.lineTo(r.width-140,90);c.moveTo(r.width-20,140);c.lineTo(20,140);c.stroke();
c.fillStyle='#0a5c5b';c.font='12px monospace';c.fillText('POOL',46,120);c.fillText('FILTER',r.width-118,120);c.fillText(Math.round(turns*10)/10+'×/day',r.width/2-30,80);}}
['L-gal','L-gpm','L-hrs'].forEach(function(id){document.getElementById(id).addEventListener('input',turn);});turn();
function band(v,lo,hi){return v>=lo&&v<=hi?'IN BAND':'OUT OF BAND (ask a technician — not this page)';}
function bal(){var ph=n('B-ph'),alk=n('B-alk'),chl=n('B-chl');
document.getElementById('B-out').textContent='pH '+ph+'  →  '+band(ph,7.2,7.8)+'\\nALKALINITY '+alk+' ppm  →  '+band(alk,80,120)+'\\nCHLORINE '+chl+' ppm  →  '+band(chl,1,3)+'\\n— educational context only; real dosing needs real tests by qualified hands.';}
['B-ph','B-alk','B-chl'].forEach(function(id){document.getElementById(id).addEventListener('input',bal);});bal();})();</script>"""
page("lab","Water lab","Turnover and balance visualised with invented readings.",LAB)

STUDIO = head("Design studio","Shells, shapes, finishes, coping — compared side by side.","/examples/pool-services/studio/")+"""
<section class="block"><div class="wrap"><p class="kick">studio · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Draw the pool <em>before</em> digging.</h1>
<p class="lede">Four choices, one plan view, honest ranges. The 3D configurator builds on this — the estimator prices it.</p>
<figure style="margin:28px 0"><img class="frame" loading="lazy" src="/assets/omega/wrenbury/shelf.jpg" alt="Baja shelf study"><p class="cap">Study — shallow shelf, in-water loungers</p></figure></div></section>
<section class="block"><div class="wrap"><div class="board"><form class="sim" id="sq" aria-label="Design studio">
<fieldset><legend>Shell</legend><div class="pills" id="S-shell" role="group" aria-label="Shell">
<button type="button" data-v="gunite" aria-pressed="true">Gunite · any shape</button>
<button type="button" data-v="fibreglass" aria-pressed="false">Fibreglass · fast</button>
<button type="button" data-v="vinyl" aria-pressed="false">Vinyl · budget</button></div></fieldset>
<fieldset><legend>Shape</legend><div class="pills" id="S-shape" role="group" aria-label="Shape">
<button type="button" data-v="rect" aria-pressed="true">Rectangular</button>
<button type="button" data-v="free" aria-pressed="false">Freeform</button>
<button type="button" data-v="plunge" aria-pressed="false">Plunge + spa</button></div></fieldset>
<fieldset><legend>Interior</legend><div class="pills" id="S-fin" role="group" aria-label="Interior finish">
<button type="button" data-v="plaster" aria-pressed="true">Plaster</button>
<button type="button" data-v="pebble" aria-pressed="false">Pebble</button>
<button type="button" data-v="quartz" aria-pressed="false">Quartz</button></div></fieldset>
<fieldset><legend>Coping</legend><div class="pills" id="S-cop" role="group" aria-label="Coping">
<button type="button" data-v="limestone" aria-pressed="true">Limestone</button>
<button type="button" data-v="travertine" aria-pressed="false">Travertine</button>
<button type="button" data-v="slate" aria-pressed="false">Slate</button></div></fieldset></form>
<div><svg id="S-plan" viewBox="0 0 400 260" role="img" aria-label="Pool plan diagram" style="width:100%;background:#fffdf6;border:1px solid #d9cfb6"></svg>
<div class="data" id="S-out" aria-live="polite" style="margin-top:12px;min-height:190px"></div>
<div class="actions"><a class="btn" href="/examples/pool-services/configurator/">Open in 3D configurator</a></div></div></div></div></section>
<script>(function(){var R={gunite:['Gunite shell','any shape, longest build, 45–60k illustrative'],fibreglass:['Fibreglass shell','factory shell, fastest set, 35–50k illustrative'],vinyl:['Vinyl shell','liner interior, budget entry, 28–42k illustrative']};
var SH={rect:'Rectangular plan',free:'Freeform plan',plunge:'Plunge + attached spa'};
var F={plaster:'Plaster · 7–10 yr refinishing horizon',pebble:'Pebble · textured, 12–18 yr horizon',quartz:'Quartz · smooth, 10–15 yr horizon'};
var C={limestone:'Limestone coping',travertine:'Travertine coping',slate:'Slate coping'};
function pick(id){var el=document.getElementById(id);el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;el.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false');});b.setAttribute('aria-pressed','true');draw();});}
['S-shell','S-shape','S-fin','S-cop'].forEach(pick);
function val(id){return document.querySelector('#'+id+' button[aria-pressed="true"]').getAttribute('data-v');}
function draw(){var sh=val('S-shell'),sp=val('S-shape'),fi=val('S-fin'),co=val('S-cop');
var svg=document.getElementById('S-plan');var inner='';
inner+='<rect x="60" y="30" width="280" height="170" fill="#e2efea" stroke="#122b30" stroke-width="2"/>';
if(sp==='free'){inner='<ellipse cx="200" cy="115" rx="140" ry="85" fill="#e2efea" stroke="#122b30" stroke-width="2"/>';}
if(sp==='plunge'){inner+='<rect x="250" y="150" width="90" height="50" fill="#cfe4da" stroke="#a8823f" stroke-width="2"/>';}
if(fi==='pebble'){for(var i=0;i<24;i++){inner+='<circle cx="'+(80+((i*47)%240))+'" cy="'+(50+((i*31)%130))+'" r="2.4" fill="#0a5c5b" opacity=".5"/>';}}
inner+='<text x="200" y="220" text-anchor="middle" font-family="monospace" font-size="11" fill="#5f6e6f">'+SH[sp]+' · '+fi+' · '+co+'</text>';
svg.innerHTML=inner;
document.getElementById('S-out').textContent=R[sh][0].toUpperCase()+' — '+R[sh][1]+'\\nSHAPE  '+SH[sp]+'\\nFINISH  '+F[fi]+'\\nCOPING  '+C[co]+'\\n— illustrative ranges; soil, access and permits decide the real figure.';}
draw();window.__wrenStudio=draw;})();</script>"""
page("studio","Design studio","Shells, shapes, finishes compared side by side.",STUDIO)
print("PART2b PAGES:",len(PAGES))
