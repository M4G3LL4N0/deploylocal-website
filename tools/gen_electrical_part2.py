#!/usr/bin/env python3
"""Part 2: signature pages + write all files + registry updates."""
import os, re, json, hashlib
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_electrical_part1.py")).read().replace(
 'PAGES[""] = (', 'PAGES["__home__"] = ('))

BASE, BRAND, DISC, CSS, BOLT, NAV = BASE, BRAND, DISC, CSS, BOLT, NAV
# (exec already defined head/foot/hero_std/net_block/NET_JS/page/PAGES)

# ---------- LIGHTING STUDIO ----------
page("lighting", "Architectural lighting studio",
 "A conceptual lighting visualizer: rooms, color temperature, layers and dimming — illustrative, not a measured simulation.",
 hero_std("Signature · lighting studio", "See the room <span class=\"thin\">before a wire runs.</span>",
  "Pick a space, set the temperature, layer ambient, accent and task light, then drag the dimmer. The scene is a conceptual illustration — brightness and color here suggest mood, never measured lux.",
  "Try the EV explorer", BASE+"/ev/", "Full energy explorer", BASE+"/explorer/") + """
<section class="block"><div class="wrap"><div class="grid2">
<div><div class="scene" id="scene" role="img" aria-label="Conceptual lighting visualization that changes with the selected room, temperature, layers and dimmer">
<div class="room" id="roomLayer"></div>
<div class="room" id="glowLayer"></div>
<div class="lbl" id="sceneLbl">Living space · warm · ambient + accent</div></div>
<p style="font-size:12px;color:var(--mut)">Conceptual design visualization. Not a photometric simulation; real lighting design needs on-site measurement.</p></div>
<div><form class="sim" id="studioForm" onsubmit="return false">
<fieldset><legend>Space</legend><div class="pill-group" role="group" aria-label="Room" id="roomBtns">
<button type="button" data-room="living" aria-pressed="true">Living space</button><button type="button" data-room="kitchen" aria-pressed="false">Kitchen</button><button type="button" data-room="outdoor" aria-pressed="false">Outdoor patio</button><button type="button" data-room="commercial" aria-pressed="false">Commercial interior</button></div></fieldset>
<fieldset><legend>Color temperature</legend><div class="pill-group" role="group" aria-label="Temperature" id="tempBtns">
<button type="button" data-temp="warm" aria-pressed="true">Warm 2700K</button><button type="button" data-temp="neutral" aria-pressed="false">Neutral 3500K</button><button type="button" data-temp="cool" aria-pressed="false">Cool 5000K</button></div></fieldset>
<fieldset><legend>Layers</legend><div class="pill-group" id="layerBtns">
<button type="button" data-layer="ambient" aria-pressed="true">Ambient</button><button type="button" data-layer="accent" aria-pressed="true">Accent</button><button type="button" data-layer="task" aria-pressed="false">Task</button></div></fieldset>
<fieldset><legend>Dimmer — <span id="dimVal">80%</span></legend>
<input type="range" id="dimmer" min="5" max="100" value="80" aria-label="Example dimming level"></fieldset>
<div class="data" id="studioOut" aria-live="polite"></div></form></div></div></div></section>
<script>(function(){var room='living',temp='warm',layers={ambient:true,accent:true,task:false},dim=80;
var bases={living:['#2a2118','#171310'],kitchen:['#20262e','#12161b'],outdoor:['#0e1a24','#070b10'],commercial:['#23262b','#141619']};
var temps={warm:['#ffb46b','#ff8a3c'],neutral:['#ffd9a8','#e8b06a'],cool:['#cfe6ff','#8fb8e8']};
function render(){var b=bases[room],t=temps[temp],d=dim/100;
var on=[];if(layers.ambient)on.push('ambient');if(layers.accent)on.push('accent');if(layers.task)on.push('task');
var glow='radial-gradient(500px 260px at 30% 20%, '+t[0]+Math.round(40+140*d).toString(16).padStart(2,'0')+', transparent 70%)';
if(layers.accent)glow+=', radial-gradient(300px 200px at 72% 60%, '+t[1]+'55, transparent 70%)';
if(layers.task)glow+=', radial-gradient(220px 160px at 50% 75%, #ffffff'+Math.round(30+120*d).toString(16).padStart(2,'0')+', transparent 70%)';
document.getElementById('roomLayer').style.background='linear-gradient(180deg,'+b[0]+','+b[1]+')';
var gl=document.getElementById('glowLayer');gl.style.background=glow;gl.style.opacity=(.25+.75*d).toFixed(2);
document.getElementById('sceneLbl').textContent=room.charAt(0).toUpperCase()+room.slice(1)+' · '+temp+' · '+(on.join(' + ')||'all off')+' · dim '+dim+'%';
document.getElementById('dimVal').textContent=dim+'%';
document.getElementById('studioOut').textContent='SCENE '+room.toUpperCase()+' / '+temp.toUpperCase()+' / layers: '+(on.join(', ')||'none')+' / dim '+dim+'% — illustrative only.';}
function group(id,fn){document.getElementById(id).addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;fn(b);render();});}
group('roomBtns',function(b){room=b.dataset.room;var bs=document.querySelectorAll('#roomBtns button');bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
group('tempBtns',function(b){temp=b.dataset.temp;var bs=document.querySelectorAll('#tempBtns button');bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
group('layerBtns',function(b){var l=b.dataset.layer;layers[l]=!layers[l];b.setAttribute('aria-pressed',String(layers[l]));});
document.getElementById('dimmer').addEventListener('input',function(e){dim=+e.target.value;render();});
render();})();</script>""")

# ---------- EV ----------
page("ev", "EV charging explorer",
 "Charging categories, home vs commercial considerations, and an editable energy-time-cost estimator with explicit assumptions.",
 hero_std("Signature · EV educator", "Charge at home. <span class=\"thin\">Bill with eyes open.</span>",
  "Level 1 trickle, Level 2 daily driver, DC fast for road trips — plus a transparent estimator. Enter your driving, your rate and your charger; the math shows every step. Never a circuit size or breaker answer: that needs a licensed assessment.",
  "Estimate my charging", "#estimator", "Panel & capacity", BASE+"/panels/") + """
<section class="block"><div class="wrap"><p class="eyebrow">Categories</p><h2>Three speeds, three jobs.</h2>
<div class="grid3">
<div class="card"><h3>Level 1 · 120V</h3><p>An ordinary outlet pace: a few miles of range per hour. Fine for short commutes and plug-in hybrids; no new circuit concept here.</p></div>
<div class="card"><h3>Level 2 · 240V</h3><p>The home and workplace standard: a full overnight refill for most drivers. Requires a dedicated circuit planned by a professional.</p></div>
<div class="card"><h3>DC fast</h3><p>Road-trip infrastructure, not a home project. Commercial sites plan these with utility coordination.</p></div></div>
<table class="spec" style="margin-top:18px" aria-label="Residential versus commercial considerations"><tr><th>Consideration</th><th>Home</th><th>Commercial / fleet</th></tr>
<tr><td>Load planning</td><td>Panel capacity vs overnight window</td><td>Multiple ports, load management, demand charges</td></tr>
<tr><td>Access</td><td>Garage or driveway, cable reach</td><td>Striping, ADA routes, lighting, networking</td></tr>
<tr><td>Billing</td><td>Household rate, time-of-use options</td><td>Cost recovery, driver billing, maintenance</td></tr></table></div></section>
<section class="block" id="estimator"><div class="wrap"><p class="eyebrow">Editable estimator</p><h2>Your miles, your rate, your charger.</h2>
<div class="grid2"><form class="sim" id="evForm" onsubmit="return false">
<label class="fl">Miles driven per day<input type="number" id="E-miles" value="40" min="0" max="500"></label>
<label class="fl">Vehicle efficiency (miles per kWh)<input type="number" id="E-eff" value="3.4" min="0.5" max="8" step="0.1"></label>
<label class="fl">Charger power (kW)<input type="number" id="E-kw" value="7.7" min="0.5" max="350" step="0.1"></label>
<label class="fl">Electricity rate ($/kWh)<input type="number" id="E-rate" value="0.16" min="0" max="2" step="0.01"></label>
<label class="fl">Charging losses (%)<input type="number" id="E-loss" value="10" min="0" max="50"></label>
<label class="fl">Gasoline comparison: car (mpg, 0 to skip)<input type="number" id="E-mpg" value="28" min="0" max="200"></label>
<label class="fl">Gasoline price ($/gal)<input type="number" id="E-gas" value="3.40" min="0" max="15" step="0.01"></label>
<div class="data" id="E-out" aria-live="polite"></div>
<p style="font-size:12px;color:var(--mut)">Accounts for charging losses; zero and empty inputs are treated as 0 and shown honestly. Educational illustration — not an installation specification.</p></form>
<div><h3>How the math works</h3><p style="color:var(--mut);font-size:14.5px">Energy at the wheels = miles ÷ efficiency. Energy from the wall adds losses: ÷ (1 − loss). Time = wall energy ÷ charger power. Cost = wall energy × rate. Monthly figures assume 30.4 days. Gasoline comparison divides the same miles by mpg.</p>
<div class="card"><h3>Installation still needs a human</h3><p>Circuit size, breaker, wire, permits and eligibility are determined on site by a licensed electrician — never by this estimator.</p><a class="more" href="/examples/electrical/planner/">Check EV readiness in the planner →</a></div></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function calc(){var mi=n('E-miles'),ef=n('E-eff')||0,kw=n('E-kw')||0,rate=n('E-rate'),loss=n('E-loss')/100,mpg=n('E-mpg'),gas=n('E-gas');
var out=document.getElementById('E-out');if(mi<=0||ef<=0){out.textContent='Enter miles and a positive efficiency to estimate.';return;}
var wheel=mi/ef,wall=wheel/((1-loss)||1),time=kw>0?wall/kw:Infinity,cost=wall*rate,month=cost*30.4;
var s='WALL ENERGY  '+wall.toFixed(2)+' kWh/day  (wheels '+wheel.toFixed(2)+' + '+n('E-loss').toFixed(0)+'% loss)\\nCHARGE TIME  '+(isFinite(time)?time.toFixed(1)+' h':'— (charger power 0)')+'  @ '+kw+' kW\\nCOST  $'+cost.toFixed(2)+'/day  ·  ≈ $'+month.toFixed(0)+'/mo  @ $'+rate.toFixed(2)+'/kWh';
if(mpg>0&&gas>0){var gc=(mi/mpg)*gas;s+='\\nGASOLINE SAME MILES  $'+gc.toFixed(2)+'/day  ·  fuel saving ≈ $'+Math.max(0,gc-cost).toFixed(2)+'/day (illustrative)';} 
out.textContent=s;}['E-miles','E-eff','E-kw','E-rate','E-loss','E-mpg','E-gas'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});calc();window.__evCalc=calc;})();</script>""")

# ---------- EXPLORER ----------
page("explorer", "Living Energy Network explorer",
 "The full interactive energy visualization: selectable nodes, illustrative daily load shapes and seasonal sketches with text alternatives.",
 hero_std("Signature · full explorer", "The whole house, <span class=\"thin\">one diagram.</span>",
  "Eight conceptual nodes with animated pathways, plain-language notes, an illustrative 24-hour load sketch and seasonal guidance. Nothing here sizes equipment or guides installation.",
  "Back to home network", BASE+"/#network", "Lighting studio", BASE+"/lighting/") + net_block()+NET_JS + """
<section class="block"><div class="wrap">
<div class="grid2" style="margin-top:16px"><div class="card"><h3>Read it as text</h3>
<table class="spec"><tr><th>Node</th><th>What it means here</th></tr>
<tr><td>Supply</td><td>Utility service entry (concept)</td></tr><tr><td>Panel</td><td>Distribution and protection (concept)</td></tr>
<tr><td>Lighting</td><td>Ambient, accent, task layers</td></tr><tr><td>Appliances</td><td>Dedicated-circuit loads</td></tr>
<tr><td>HVAC</td><td>Heating and cooling loads</td></tr><tr><td>EV</td><td>Overnight charging load</td></tr><tr><td>Battery</td><td>Stored-energy buffer</td></tr><tr><td>Solar</td><td>Optional daytime generation</td></tr></table></div>
<div><fieldset style="background:#fff"><legend>Illustrative day shape</legend>
<div class="pill-group" id="shapeBtns" role="group" aria-label="Household scenario"><button type="button" data-sh="family" aria-pressed="true">Family home</button><button type="button" data-sh="remote" aria-pressed="false">Remote worker</button><button type="button" data-sh="evnight" aria-pressed="false">EV overnight</button></div>
<canvas id="shapeCv" width="600" height="220" style="width:100%;height:220px" role="img" aria-label="Illustrative 24-hour relative load curve"></canvas>
<p class="net-note" id="shapeNote" aria-live="polite" style="color:var(--mut)"></p></fieldset></div></div></div></section>
<script>(function(){var cv=document.getElementById('shapeCv');if(!cv)return;var ctx=cv.getContext('2d');
var shapes={family:[.3,.25,.25,.3,.5,.7,.6,.5,.4,.35,.35,.4,.45,.4,.4,.45,.6,.9,1,.85,.7,.55,.45,.35],
remote:[.3,.25,.25,.3,.45,.6,.65,.6,.55,.55,.55,.55,.55,.5,.5,.5,.55,.7,.85,.8,.65,.5,.4,.32],
evnight:[.9,.9,.85,.8,.5,.5,.45,.4,.35,.35,.35,.4,.45,.4,.4,.45,.6,.8,.9,.85,.9,.95,.95,.92]};
var cur='family',notes={family:'Family home: twin peaks — morning rush and evening cooking, cooling and laundry.',remote:'Remote worker: elevated midday plateau from office equipment and cooling.',evnight:'EV overnight: a scheduled charging block fills the night valley — timing set by the owner, capacity by a professional.'};
function draw(){ctx.clearRect(0,0,600,220);ctx.strokeStyle='#dde4ec';for(var h=0;h<=4;h++){ctx.beginPath();ctx.moveTo(0,20+h*45);ctx.lineTo(600,20+h*45);ctx.stroke();}
var s=shapes[cur];ctx.beginPath();s.forEach(function(v,i){var x=20+i*(560/23),y=200-v*170;i?ctx.lineTo(x,y):ctx.moveTo(x,y);});
ctx.strokeStyle='#2f7bff';ctx.lineWidth=3;ctx.stroke();ctx.lineTo(580,200);ctx.lineTo(20,200);ctx.closePath();ctx.fillStyle='#2f7bff22';ctx.fill();
ctx.fillStyle='#5b6b80';ctx.font='12px monospace';ctx.fillText('00',20,215);ctx.fillText('06',170,215);ctx.fillText('12',300,215);ctx.fillText('18',430,215);ctx.fillText('24',560,215);
document.getElementById('shapeNote').textContent=notes[cur]+' Relative shapes only — no kW values, no sizing.';}
document.getElementById('shapeBtns').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;cur=b.dataset.sh;document.querySelectorAll('#shapeBtns button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});draw();});
draw();})();</script>""")

# ---------- PLANNER ----------
page("planner", "Electrical service planner",
 "A guided intake with conservative safety escalation: smoke, fire, sparking and shock route to emergency guidance first.",
 hero_std("Signature · guided intake", "Answer a few. <span class=\"thin\">Route it right.</span>",
  "Residential or commercial, category, details, timing — then a reviewable synthetic request. Safety first: danger signs escalate immediately and this page never diagnoses or dispatches.",
  "See the dispatch side", BASE+"/dispatch/", "Read the FAQ", BASE+"/faq/") + """
<section class="block"><div class="wrap"><form class="sim" id="planForm" onsubmit="return false" style="max-width:820px">
<div class="stepdots" aria-hidden="true"><span class="on" id="d1"></span><span id="d2"></span><span id="d3"></span><span id="d4"></span></div>
<fieldset data-ps="1"><legend>Step 1 — Safety check</legend>
<label class="fl">Any of these right now? (check all that apply)</label>
<div class="pill-group" id="safeBtns" role="group" aria-label="Danger signs">
<button type="button" data-safe="smoke" aria-pressed="false">Smoke or burning smell</button><button type="button" data-safe="fire" aria-pressed="false">Flames or scorching</button><button type="button" data-safe="spark" aria-pressed="false">Sparking or arcing</button><button type="button" data-safe="shock" aria-pressed="false">Shock or tingle</button><button type="button" data-safe="none" aria-pressed="true">None of these</button></div>
<div id="safeAlert" style="margin-top:12px"></div>
<div class="fbtns"><button class="btn dark" type="button" data-go="2">Continue</button></div></fieldset>
<fieldset data-ps="2" hidden><legend>Step 2 — Property & category</legend>
<label class="fl">Property<select id="P-prop"><option value="">Choose…</option><option>Single-family home</option><option>Apartment / condo</option><option>Small business / retail</option><option>Office / facility</option></select></label>
<label class="fl">Category<select id="P-cat"><option value="">Choose…</option><option>Panel upgrade inquiry</option><option>Lighting (indoor / outdoor)</option><option>EV charging inquiry</option><option>Backup power / storage</option><option>Renovation wiring</option><option>Something not working</option><option>General question</option></select></label>
<div class="fbtns"><button class="btn line" type="button" data-go="1">Back</button><button class="btn dark" type="button" data-go="3">Continue</button></div></fieldset>
<fieldset data-ps="3" hidden><legend>Step 3 — Details</legend>
<label class="fl">Tell us a little more (plain words)<input type="text" id="P-detail" maxlength="140" placeholder="e.g. two rooms flicker when the AC starts"></label>
<label class="fl">Example timing preference<select id="P-when"><option>Flexible — planning ahead</option><option>Within two weeks (example)</option><option>As soon as possible (example)</option></select></label>
<div class="fbtns"><button class="btn line" type="button" data-go="2">Back</button><button class="btn dark" type="button" data-go="4">Review</button></div></fieldset>
<fieldset data-ps="4" hidden><legend>Step 4 — Review & file (local simulation)</legend>
<div class="ticket" id="P-sum" aria-live="polite">Nothing to review yet.</div>
<div class="fbtns"><button class="btn line" type="button" data-go="3">Back</button><button class="btn" type="button" id="P-file">File synthetic request</button></div>
<div id="P-filed" style="margin-top:10px" aria-live="polite"></div></fieldset></form></div></section>
<script>(function(){var safe={};var fsm={prop:'',cat:''};
function show(n){document.querySelectorAll('#planForm fieldset').forEach(function(f){f.hidden=f.dataset.ps!=String(n);});
['d1','d2','d3','d4'].forEach(function(id,i){document.getElementById(id).className=i<n?'on':'';});}
document.querySelectorAll('#planForm [data-go]').forEach(function(b){b.addEventListener('click',function(){
var to=+b.dataset.go;
if(to===3&&(!document.getElementById('P-prop').value||!document.getElementById('P-cat').value)){document.getElementById('P-sum').textContent='Choose a property and a category first.';show(2);return;}
if(to===4){var s='PROPERTY  '+document.getElementById('P-prop').value+'\\nCATEGORY  '+document.getElementById('P-cat').value+'\\nDETAIL    '+(document.getElementById('P-detail').value||'—')+'\\nTIMING    '+document.getElementById('P-when').value+'\\nSAFETY    '+(Object.keys(safe).filter(function(k){return safe[k]&&k!=='none';}).join(', ')||'none reported')+'\\n\\nSynthetic — nothing is sent, booked or dispatched.';
document.getElementById('P-sum').textContent=s;}
show(to);});});
document.getElementById('safeBtns').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var k=b.dataset.safe;
if(k==='none'){safe={none:true};}else{safe[k]=!safe[k];safe.none=false;if(!Object.keys(safe).some(function(x){return safe[x]&&x!=='none';}))safe={none:true};}
document.querySelectorAll('#safeBtns button').forEach(function(x){var on=x.dataset.safe==='none'?!!safe.none:!!safe[x.dataset.safe];x.setAttribute('aria-pressed',String(on));});
var danger=Object.keys(safe).filter(function(x){return safe[x]&&x!=='none';});
document.getElementById('safeAlert').innerHTML=danger.length?'<div class="alert-danger" role="alert"><b>Put safety first — do not investigate.</b><br>· Fire or smoke: leave the area and call <b>911</b>.<br>· Wires down or burning smell at equipment: call the utility emergency line.<br>· Do not touch panels, breakers, cords or water near electricity.<br>This page cannot diagnose anything and never dispatches help — contact emergency services directly.</div>':'';});
document.getElementById('P-file').addEventListener('click',function(){var raw=(document.getElementById('P-prop').value+document.getElementById('P-cat').value+document.getElementById('P-detail').value).split('').reduce(function(a,c){return(a*33+c.charCodeAt(0))>>>0;},7);
document.getElementById('P-filed').innerHTML='<div class="alert-ok">Filed locally as synthetic request <b>AF-'+String(raw%9000+1000)+'</b>. A real studio would reply within one business day (example). Nothing was sent anywhere.</div>';});
window.__planShow=show;})();</script>""")

# ---------- DISPATCH ----------
page("dispatch", "Dispatch workspace simulation",
 "Both sides of the counter: a customer concierge that builds synthetic requests and a business desk that reviews, assigns and advances them.",
 hero_std("Signature · automation", "One request, <span class=\"thin\">both sides.</span>",
  "Left: the customer concierge. Right: the business desk with review, assignment and seven status transitions. Deterministic fictional data; reset any time.",
  "Open the calculator", BASE+"/calculator/", "Service process", BASE+"/process/") + """
<section class="block"><div class="wrap"><div class="board">
<form class="sim" id="cxForm" onsubmit="return false"><fieldset><legend>Customer concierge (simulation)</legend>
<label class="fl">Property<select id="D-prop"><option value="">Choose…</option><option>Single-family home</option><option>Apartment / condo</option><option>Small business</option><option>Office / facility</option></select></label>
<label class="fl">Category<select id="D-cat"><option value="">Choose…</option><option>Panel / capacity</option><option>Lighting</option><option>EV charging</option><option>Backup / storage</option><option>Repair — not urgent</option><option>Renovation</option><option>Maintenance visit</option></select></label>
<label class="fl">Example timing<select id="D-when"><option>Flexible</option><option>Within two weeks</option><option>As soon as possible</option></select></label>
<label class="fl">Note (optional, fictional)<input type="text" id="D-note" maxlength="120" placeholder="e.g. kitchen dimmer buzzes"></label>
<div class="fbtns"><button class="btn dark" type="button" id="D-send">Submit synthetic request</button></div>
<div id="D-err" aria-live="polite" style="font-size:13px;color:#7a1d1d"></div></fieldset></form>
<div><fieldset style="background:#fff"><legend>Business desk (simulation)</legend>
<div class="fbtns"><button class="btn line" type="button" id="D-seed">Load 3 example requests</button><button class="btn line" type="button" id="D-reset">Reset board</button></div>
<div id="D-board" style="display:grid;gap:10px;margin-top:12px" aria-live="polite"><p style="color:var(--mut);font-size:14px">Board is empty — submit a request or load examples.</p></div></fieldset></div></div></div></section>
<script>(function(){var reqs=[],seq=1040;var staff=['R. Alvarez (residential lead)','J. Okafor (commercial lead)','T. Nguyen (lighting)','Unassigned'];
var stages=['new','reviewed','consultation requested','assigned','assessment','estimate','follow-up','closed'];
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function render(){var b=document.getElementById('D-board');if(!reqs.length){b.innerHTML='<p style="color:var(--mut);font-size:14px">Board is empty — submit a request or load examples.</p>';return;}
b.innerHTML=reqs.map(function(r){var missing=[];if(!r.prop)missing.push('property');if(!r.cat)missing.push('category');
var urgent=(r.when==='As soon as possible')?' <b style="color:#d64545">[ADMIN: soon — human triage]</b>':'';
return '<div class="card" data-id="'+r.id+'"><h3>'+r.id+' · '+esc(r.cat||'unspecified')+'</h3><p>'+esc(r.prop||'—')+' · '+esc(r.when)+' · '+(r.note?esc(r.note):'no note')+urgent+(missing.length?'<br><b style="color:#b26a00">Missing: '+missing.join(', ')+'</b>':'')+'</p>'
+'<label class="fl">Status<select data-st>'+stages.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<label class="fl">Assignee<select data-as>'+staff.map(function(s){return '<option'+(s===r.as?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label></div>';}).join('');
b.querySelectorAll('.card').forEach(function(c){var id=c.dataset.id;var r=reqs.filter(function(x){return x.id===id;})[0];
c.querySelector('[data-st]').addEventListener('change',function(e){r.st=e.target.value;});
c.querySelector('[data-as]').addEventListener('change',function(e){r.as=e.target.value;});});}
document.getElementById('D-send').addEventListener('click',function(){var p=document.getElementById('D-prop').value,c=document.getElementById('D-cat').value;
if(!p||!c){document.getElementById('D-err').textContent='Choose a property and a category — the desk flags anything missing.';}
else{document.getElementById('D-err').textContent='';}
reqs.unshift({id:'AF-'+(seq++),prop:p,cat:c,when:document.getElementById('D-when').value,note:document.getElementById('D-note').value,st:'new',as:'Unassigned'});render();});
document.getElementById('D-seed').addEventListener('click',function(){reqs=[{id:'AF-'+(seq++),prop:'Single-family home',cat:'EV charging',when:'Flexible',note:'garage, 40 mi/day',st:'reviewed',as:staff[0]},{id:'AF-'+(seq++),prop:'',cat:'Lighting',when:'Within two weeks',note:'',st:'new',as:'Unassigned'},{id:'AF-'+(seq++),prop:'Small business',cat:'Backup / storage',when:'As soon as possible',note:'server closet rides through?',st:'new',as:'Unassigned'}].concat(reqs);render();});
document.getElementById('D-reset').addEventListener('click',function(){reqs=[];render();});
window.__dispatch={render:render,get:function(){return reqs;},seed:function(){document.getElementById('D-seed').click();}};})();</script>""")

# ---------- CALCULATOR ----------
page("calculator", "Business-value calculator",
 "An editable, capacity-constrained financial model: revenue, contribution, EV subset math, payback — no guaranteed outcomes.",
 hero_std("Signature · honest economics", "Count the jobs <span class=\"thin\">you can staff.</span>",
  "Extra inquiries in, capacity-capped completed jobs out. EV charging is a subset of the mix — never double-counted. Recovered admin time is shown as hours, not phantom cash.",
  "How we work", BASE+"/process/", "Dispatch simulation", BASE+"/dispatch/") + """
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="60" min="0"></label>
<label class="fl">Inquiry → consultation %<input type="number" id="C-c1" value="45" min="0" max="100"></label>
<label class="fl">Consultation → job %<input type="number" id="C-c2" value="55" min="0" max="100"></label>
<label class="fl">Job completion %<input type="number" id="C-c3" value="92" min="0" max="100"></label>
<label class="fl">Technician capacity (jobs / month)<input type="number" id="C-cap" value="18" min="0"></label></fieldset>
<fieldset><legend>Mix & value (EV is a subset)</legend>
<label class="fl">Residential share of non-EV jobs %<input type="number" id="C-res" value="70" min="0" max="100"></label>
<label class="fl">Average residential job $<input type="number" id="C-rv" value="1450" min="0"></label>
<label class="fl">Average commercial project $<input type="number" id="C-cv" value="6800" min="0"></label>
<label class="fl">Residential contribution margin %<input type="number" id="C-rm" value="42" min="0" max="100"></label>
<label class="fl">Commercial contribution margin %<input type="number" id="C-cm" value="36" min="0" max="100"></label>
<label class="fl">EV share of completed jobs %<input type="number" id="C-ev" value="25" min="0" max="100"></label>
<label class="fl">Average EV job $<input type="number" id="C-evv" value="1950" min="0"></label></fieldset>
<fieldset><legend>Costs & extras</legend>
<label class="fl">Recurring maintenance attach %<input type="number" id="C-mnt" value="15" min="0" max="100"></label>
<label class="fl">Maintenance value $/yr per attached job<input type="number" id="C-mntv" value="240" min="0"></label>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="10" min="0"></label>
<label class="fl">Setup cost (one-time $)<input type="number" id="C-setup" value="4000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="350" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:300px"></div>
<p style="font-size:12px;color:var(--mut)">Signed project value vs collected cash: completion % separates the two. Recovered admin hours are reported as hours only. Illustrative — no outcome is guaranteed.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var j=n('C-inq')*n('C-c1')/100*n('C-c2')/100,comp=j*n('C-c3')/100,done=Math.min(comp,n('C-cap'));
var ev=done*n('C-ev')/100,rest=done-ev,res=rest*n('C-res')/100,com=rest-res;
var rev=ev*n('C-evv')+res*n('C-rv')+com*n('C-cv');
var contrib=ev*n('C-evv')*.4+res*n('C-rv')*n('C-rm')/100+com*n('C-cv')*n('C-cm')/100;
var mntOpp=done*n('C-mnt')/100*n('C-mntv')/12,benefit=contrib-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='COMPLETED (capacity-capped)  '+done.toFixed(1)+' / mo  (pipeline '+comp.toFixed(1)+', cap '+n('C-cap')+')'
+'\\nEV SUBSET  '+ev.toFixed(1)+' jobs @ '+money(n('C-evv'))+'  ·  res '+res.toFixed(1)+' · com '+com.toFixed(1)
+'\\nINCREMENTAL REVENUE  '+money(rev)+' / mo\\nCONTRIBUTION  '+money(contrib)+' / mo  (blended EV margin 40% illustrative)'
+'\\nRECURRING OPPORTUNITY  '+money(mntOpp)+' / mo equivalent\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nANNUAL SCENARIOS  conservative '+money(benefit*12*.8)+' · base '+money(benefit*12)+' · optimistic '+money(benefit*12*1.2)
+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'— (no positive benefit)')+'\\nADMIN TIME RECOVERED  '+n('C-adm')+' h/mo (hours, not cash)';
document.getElementById('C-out').textContent=o;return{done:done,rev:rev,benefit:benefit,pay:pay};}
['C-inq','C-c1','C-c2','C-c3','C-cap','C-res','C-rv','C-cv','C-rm','C-cm','C-ev','C-evv','C-mnt','C-mntv','C-adm','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- PROJECTS STUDY ----------
STUDIES = [
 ("Maple-row duplex (fictional)","Panel + lighting","A 1960s duplex with a full panel, flickering shared circuits and a dark stairwell.","Capacity survey, phased panel replacement, stairwell and porch lighting on one new circuit.","Labeled schedule, documented test log, maintenance cadence for two units."),
 ("Corner bakery (fictional)","Commercial retrofit","Ovens added faster than circuits: tripping mornings and hot display lighting.","After-hours lighting retrofit to warm dimmable downlights; dedicated oven homeruns; maintenance agreement.","Morning output steady; lighting scenes for day vs evening trade."),
 ("Cul-de-sac EV household (fictional)","EV readiness","40 miles a day, a full 100A panel and a detached garage.","Load review, overnight charging plan, garage subpanel pathway, surge protection.","One overnight routine; estimator math filed with the owner."),
 ("Courtyard offices (fictional)","Tenant improvement","Three tenants, one mysterious panel schedule, buzzing conference dimmers.","Schedule forensics, dimmer-to-LED matching, zoned after-hours lighting.","Readable schedule on the door; no more mystery breaker 14."),
 ("Desert patio home (fictional)","Outdoor + backup","Great patio, glary floods, and a server closet that feared monsoon outages.","Shielded downlights, warm path markers, closet UPS plus portable-generator inlet (professionally installed).","Patio gathers people; closet rides through short outages."),
 (" maker studio (fictional)","Smart + efficiency","Kilns, compressors and a rack of gear on good intentions.","Dedicated equipment circuits, network drops, monitored surge protection, efficiency baseline from bills.","Equipment isolated; monitoring alerts before failures.")] 
page("projects/study", "Individual project studies",
 "Six fictional studies with scope, constraints and outcomes — illustrative range, no real clients or addresses.",
 hero_std("Portfolio · studies", "Six fictions, <span class=\"thin\">real questions.</span>",
  "Each study names the constraint that shaped it. Original conceptual illustrations; no photographs of real work are presented.",
  "All projects", BASE+"/projects/", "Start your planner", BASE+"/planner/") + """
<section class="block"><div class="wrap">""" + "".join(
 f'<div class="card" style="margin-bottom:14px"><h3>{t} · {k}</h3><p><b>Constraint.</b> {c}</p><p><b>Scope.</b> {s}</p><p><b>Left behind.</b> {o}</p><p style="font-size:11.5px;color:var(--mut)">Fictional study — original illustration, no real address or client.</p></div>'
 for t,k,c,s,o in STUDIES) + "</div></section>")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow"><title>Concept A — Current Intelligence | Arcford Electric</title>
<style>*{box-sizing:border-box}body{margin:0;background:#0b0e13;color:#e9f1fc;font-family:system-ui,sans-serif}
.dis{background:#000;color:#c8f04a;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:1px solid #263244}
.hero{padding:70px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;background:radial-gradient(800px 400px at 80% 0%,#1d3a6e,transparent)}
h1{font-size:clamp(44px,7vw,96px);line-height:.95;text-transform:uppercase;letter-spacing:-.01em}h1 span{color:#c8f04a}
canvas{width:100%;height:300px;background:#080b10;border:1px solid #263244;border-radius:8px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:40px 5%}article{background:#131a24;border-top:3px solid #2f7bff;padding:22px}
@media(max-width:800px){.hero{grid-template-columns:1fr}.grid{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT A — CURRENT INTELLIGENCE · PROVISIONAL FLAGSHIP · FICTIONAL</div>
<header><b>ARCFORD ⌁ CONCEPT A</b><span>Graphite · volt blue · lime signal</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;color:#7dd3fc">CONCEPT A / CURRENT INTELLIGENCE</p>
<h1>Power,<br>made <span>legible.</span></h1><p style="color:#9fb2cc">Asymmetric technical storytelling: ink surfaces, electric pathways, spec-sheet honesty. Preserved choice — founder decides.</p></div>
<canvas id="c" aria-label="Animated energy pathways concept"></canvas></section>
<section class="grid"><article><h3>Network hero</h3><p>Animated conceptual pathways, selectable nodes.</p></article><article><h3>Spec sheets</h3><p>Tables and readouts in monospace.</p></article><article><h3>Lime signal</h3><p>One loud accent, used sparingly.</p></article></section>
<script>(function(){var c=document.getElementById('c'),x=c.getContext('2d');c.width=600;c.height=300;var t=0;
function d(){t+=.02;x.clearRect(0,0,600,300);for(var i=0;i<4;i++){x.strokeStyle='#22334d';x.lineWidth=2;x.beginPath();x.moveTo(20,60+i*60);x.lineTo(580,60+i*60);x.stroke();
var p=(t+i*.25)%1;x.fillStyle='#c8f04a';x.beginPath();x.arc(20+p*560,60+i*60,5,0,7);x.fill();}requestAnimationFrame(d);}d();})();</script></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow"><title>Concept B — Power by Design | Arcford Electric</title>
<style>*{box-sizing:border-box}body{margin:0;background:#fafaf7;color:#1a1a18;font-family:Georgia,serif}
.dis{background:#1a1a18;color:#f5c518;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:2px solid #1a1a18;font-family:Helvetica,Arial,sans-serif}
.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;background:#fff;border-bottom:2px solid #1a1a18}
h1{font-size:clamp(40px,6vw,84px);line-height:1;font-weight:400}h1 em{background:#f5c518;font-style:normal;padding:0 12px}
.rule{height:8px;background:repeating-linear-gradient(90deg,#1a1a18 0 40px,#f5c518 40px 80px)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0;padding:0 5% 40px}article{border:1px solid #1a1a18;padding:22px;background:#fff;font-family:Helvetica,Arial,sans-serif}
@media(max-width:800px){.hero{grid-template-columns:1fr}.grid{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — POWER BY DESIGN · PRESERVED ALTERNATIVE · FICTIONAL</div>
<header><b>ARCFORD — CONCEPT B</b><span>White · signal yellow · Swiss grid</span></header>
<div class="rule"></div>
<section class="hero"><div><p style="font-family:Helvetica;letter-spacing:.3em;font-size:11px">CONCEPT B / POWER BY DESIGN</p>
<h1>Power, <em>by design.</em></h1><p>Architectural white, signal yellow, precision drawings, geometric editorial order, restrained motion. Preserved — founder decides.</p></div>
<div><svg viewBox="0 0 400 300" style="width:100%;border:2px solid #1a1a18"><rect width="400" height="300" fill="#fff"/><g fill="#ffffff" stroke="#1a1a18" stroke-width="2"><rect x="40" y="40" width="120" height="90"/><rect x="200" y="40" width="160" height="90"/><rect x="40" y="160" width="320" height="100"/><line x1="100" y1="40" x2="100" y2="20"/><line x1="280" y1="40" x2="280" y2="20"/></g><rect x="40" y="20" width="60" height="14" fill="#f5c518"/><rect x="240" y="20" width="80" height="14" fill="#f5c518"/><text x="40" y="285" font-family="monospace" font-size="12">FIG. B-01 — PANEL ELEVATION (CONCEPTUAL)</text></svg></div></section>
<div class="rule"></div>
<section class="grid"><article><h3>01 / Drawings</h3><p>Precision linework, figured plates.</p></article><article><h3>02 / Grid</h3><p>Swiss editorial order, generous white.</p></article><article><h3>03 / Restraint</h3><p>Motion earns its place or ships without it.</p></article></section></body></html>"""

# ---------- WRITE FILES ----------
os.makedirs(ROOT, exist_ok=True)
os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/arcford.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect x="2" y="2" width="36" height="36" rx="8" fill="#2f7bff"/><path d="M22 6 11 22h7l-2 12 12-16h-7l4-12z" fill="#c8f04a"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d = ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d, exist_ok=True)
    html = head(title,desc,canon)+body+foot()
    open(os.path.join(d,"index.html"),"w").write(html)
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/current-intelligence.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/power-by-design.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/current-intelligence.html")
routes.append(BASE+"/concepts/power-by-design.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/elec_routes.txt","w").write(",".join(routes))
