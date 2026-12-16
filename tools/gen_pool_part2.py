#!/usr/bin/env python3
"""Wrenbury Pool Co. — generator part 2: interactive pages."""
from gen_pool_part1 import head, foot, page, PAGES, BASE, IMG, WATER_JS, BRAND

DISCOVERY = head("Discovery","Three questions route you to the right discipline.","/examples/pool-services/discovery/")+"""
<section class="block"><div class="wrap"><p class="kick">discovery · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">What does <em>your water</em> need?</h1>
<p class="lede">Three questions. A recommended discipline. No diagnosis, no dispatch — the desk reviews everything.</p></div></section>
<section class="block"><div class="wrap"><form class="sim" id="dq" aria-label="Discovery questionnaire">
<fieldset><legend>1 · What best describes the pool?</legend><div class="pills" id="dq-own" role="group" aria-label="Pool situation">
<button type="button" data-v="existing" aria-pressed="true">Existing pool, running</button>
<button type="button" data-v="green" aria-pressed="false">Existing pool, gone green</button>
<button type="button" data-v="tired" aria-pressed="false">Running, but tired surfaces</button>
<button type="button" data-v="none" aria-pressed="false">No pool yet — planning one</button></div></fieldset>
<fieldset><legend>2 · What matters most?</legend><div class="pills" id="dq-want" role="group" aria-label="Priority">
<button type="button" data-v="care" aria-pressed="true">Hands-off weekly care</button>
<button type="button" data-v="fix" aria-pressed="false">Fix something broken</button>
<button type="button" data-v="renew" aria-pressed="false">Renew surfaces</button>
<button type="button" data-v="build" aria-pressed="false">Design and build</button></div></fieldset>
<fieldset><legend>3 · How soon?</legend><div class="pills" id="dq-when" role="group" aria-label="Timing">
<button type="button" data-v="routine" aria-pressed="true">Routine rhythm</button>
<button type="button" data-v="season" aria-pressed="false">Before swim season</button>
<button type="button" data-v="project" aria-pressed="false">A project this year</button></div></fieldset>
<div class="fbtns"><button class="btn" type="submit">Recommend a path</button></div></form>
<div style="margin-top:18px"><div class="ticket" id="dq-out" aria-live="polite">Answer three questions, then ask for a path.</div>
<div class="actions"><a class="btn ghost" id="dq-go" href="/examples/pool-services/services/">Continue →</a></div></div></div></section>
<script>(function(){function pick(id){var el=document.getElementById(id),v='';el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;el.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false');});b.setAttribute('aria-pressed','true');});}
pick('dq-own');pick('dq-want');pick('dq-when');
function val(id){var b=document.querySelector('#'+id+' button[aria-pressed="true"]');return b?b.getAttribute('data-v'):'';}
document.getElementById('dq').addEventListener('submit',function(e){e.preventDefault();var o=val('dq-own'),w=val('dq-want'),n=val('dq-when');
var go='/examples/pool-services/services/',why='General services — the desk will narrow it further.';
if(w==='build'||o==='none'){go='/examples/pool-services/studio/';why='No pool yet → the design studio compares shells, shapes and finishes.';}
else if(w==='renew'||o==='tired'){go='/examples/pool-services/renovation/';why='Tired surfaces → renovation scopes plaster, tile, coping and deck.';}
else if(w==='fix'){go='/examples/pool-services/repairs/';why='Something broken → repairs quotes the part before touching anything.';}
else if(o==='green'){go='/examples/pool-services/water-care/';why='Green water → water care explains recovery structure (education, not dosing orders).';}
else{go='/examples/pool-services/plans/';why='Running pool, hands-off priority → a weekly care plan with a capped route.';}
document.getElementById('dq-out').textContent='PATH  '+go+'\\nWHY  '+why+'\\nWHEN  '+n+' (illustrative — the desk confirms capacity)';
document.getElementById('dq-go').setAttribute('href',go);});})();</script>"""
page("discovery","Discovery","Three questions route you to the right discipline.",DISCOVERY)

ESTIMATOR = head("Estimator","Line-item figures for repairs and renewals, built in the open.","/examples/pool-services/estimator/")+"""
<section class="block"><div class="wrap"><p class="kick">estimator · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Figures, <em>line by line.</em></h1>
<p class="lede">Tick the work, set sizes, watch the figure assemble. Illustrative rates — the desk confirms capacity before any visit.</p></div></section>
<section class="block"><div class="wrap"><div class="board"><form class="sim" id="eq" aria-label="Work estimator">
<fieldset><legend>Line items (illustrative $)</legend>
<label class="fl"><span><input type="checkbox" id="E-clean" checked> Recovery clean (green-to-clear labour)</span></label>
<label class="fl"><span><input type="checkbox" id="E-pump"> Pump replacement (unit + fit)</span></label>
<label class="fl"><span><input type="checkbox" id="E-filter"> Filter replacement (unit + fit)</span></label>
<label class="fl"><span><input type="checkbox" id="E-tile"> Waterline re-tile (per linear ft × <input type="number" id="E-tileft" value="60" min="0" style="width:90px">)</span></label>
<label class="fl"><span><input type="checkbox" id="E-plaster"> Interior resurface (per sq ft × <input type="number" id="E-plsf" value="400" min="0" style="width:90px">)</span></label>
<label class="fl"><span><input type="checkbox" id="E-deck"> Deck reseal (per sq ft × <input type="number" id="E-dksf" value="300" min="0" style="width:90px">)</span></label></fieldset>
<fieldset><legend>Route honesty</legend>
<label class="fl">Crew visits available / week<input type="number" id="E-cap" value="24" min="1"></label>
<label class="fl">Visits already promised<input type="number" id="E-used" value="19" min="0"></label></fieldset>
</form><div><div class="data" id="E-out" aria-live="polite" style="min-height:340px"></div>
<div class="actions"><a class="btn" href="/examples/pool-services/booking/">Book a survey visit</a><a class="btn ghost" href="/examples/pool-services/desk/">See the desk view</a></div></div></div></div></section>
<script>(function(){var R={clean:280,pump:1450,filter:980,tile:46,plaster:9.5,deck:3.2};
function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return '$'+Math.round(x).toLocaleString('en-US');}
function calc(){var L=[];var t=0;
if(document.getElementById('E-clean').checked){t+=R.clean;L.push('Recovery clean  '+money(R.clean));}
if(document.getElementById('E-pump').checked){t+=R.pump;L.push('Pump replacement  '+money(R.pump));}
if(document.getElementById('E-filter').checked){t+=R.filter;L.push('Filter replacement  '+money(R.filter));}
if(document.getElementById('E-tile').checked){var v=n('E-tileft')*R.tile;t+=v;L.push('Re-tile '+n('E-tileft')+' ft  '+money(v));}
if(document.getElementById('E-plaster').checked){var v2=n('E-plsf')*R.plaster;t+=v2;L.push('Resurface '+n('E-plsf')+' sqft  '+money(v2));}
if(document.getElementById('E-deck').checked){var v3=n('E-dksf')*R.deck;t+=v3;L.push('Deck reseal '+n('E-dksf')+' sqft  '+money(v3));}
var free=Math.max(0,n('E-cap')-n('E-used'));
var o=L.length?L.join('\\n'):'(no line items ticked)';o+='\\n------------------\\nFIGURE  '+money(t)+' (illustrative, parts + labour)';
o+='\\nROUTE ROOM  '+free+' visit-slot(s) free this week'+(free===0?' — WAITLIST ONLY':'');
document.getElementById('E-out').textContent=o;}
document.getElementById('eq').addEventListener('input',calc);calc();window.__wrenEst=calc;})();</script>"""
page("estimator","Estimator","Line-item figures for repairs and renewals.",ESTIMATOR)

BOOKING = head("Booking","Eligibility-checked survey visits with conflict prevention.","/examples/pool-services/booking/")+"""
<section class="block"><div class="wrap"><p class="kick">booking · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">Book a <em>survey visit.</em></h1>
<p class="lede">Surveys only — no service, no chemicals, no construction from this page. Slots are capped; booked slots stay booked; reschedules land on concrete dates.</p></div></section>
<section class="block"><div class="wrap"><div class="board"><form class="sim" id="bq" aria-label="Survey booking">
<fieldset><legend>Visit</legend>
<label class="fl">Discipline<select id="B-svc"><option value="care">Weekly care survey (45 min)</option><option value="repair">Repair diagnosis (60 min)</option><option value="renov">Renovation survey (90 min)</option><option value="build">New-build consultation (90 min)</option></select></label>
<label class="fl">Day<select id="B-day"></select></label>
<label class="fl">Slot<div class="pills" id="B-slots" role="group" aria-label="Time slots"></div></label>
<label class="fl">Name<input type="text" id="B-name" autocomplete="off" placeholder="Fictional name"></label></fieldset>
<div class="fbtns"><button class="btn" type="submit">Confirm survey</button></div></form>
<div><div class="ticket" id="B-out" aria-live="polite">Pick a discipline, day and slot.</div>
<div id="B-manage" style="margin-top:12px"></div></div></div></div></section>
<script>(function(){var K='wren-bookings-v1';var SLOTS=['08:00','09:30','11:00','13:00','14:30','16:00'];
function load(){try{return JSON.parse(localStorage.getItem(K)||'[]');}catch(e){return[];}}
function save(b){localStorage.setItem(K,JSON.stringify(b));}
function days(){var out=[],d=new Date();while(out.length<10){d.setDate(d.getDate()+1);var wd=d.getDay();if(wd!==0&&wd!==6){var y=d.getFullYear(),m=('0'+(d.getMonth()+1)).slice(-2),dd=('0'+d.getDate()).slice(-2);out.push(y+'-'+m+'-'+dd);}}return out;}
var DS=days();var daySel=document.getElementById('B-day');DS.forEach(function(d){var o=document.createElement('option');o.value=d;o.textContent=d;daySel.appendChild(o);});
function taken(svc,day,slot){return load().some(function(b){return b.svc===svc&&b.day===day&&b.slot===slot&&b.status==='booked';});}
function renderSlots(){var svc=document.getElementById('B-svc').value,day=daySel.value;var box=document.getElementById('B-slots');box.innerHTML='';
SLOTS.forEach(function(s){var b=document.createElement('button');b.type='button';b.textContent=s+(taken(svc,day,s)?' · taken':'');b.disabled=taken(svc,day,s);b.setAttribute('aria-pressed','false');
b.onclick=function(){box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false');});b.setAttribute('aria-pressed','true');};box.appendChild(b);});}
document.getElementById('B-svc').addEventListener('change',renderSlots);daySel.addEventListener('change',renderSlots);renderSlots();
function ref(){return 'WR-'+Math.random().toString(36).slice(2,7).toUpperCase();}
function nextWeekday(dstr){var d=new Date(dstr+'T12:00:00');do{d.setDate(d.getDate()+1);}while(d.getDay()===0||d.getDay()===6);var y=d.getFullYear(),m=('0'+(d.getMonth()+1)).slice(-2),dd=('0'+d.getDate()).slice(-2);return y+'-'+m+'-'+dd;}
document.getElementById('bq').addEventListener('submit',function(e){e.preventDefault();
var svc=document.getElementById('B-svc').value,day=daySel.value;
var sel=document.querySelector('#B-slots button[aria-pressed="true"]');
var name=document.getElementById('B-name').value.trim()||'Fictional Guest';
if(!sel){document.getElementById('B-out').textContent='Pick a free slot first — greyed slots are taken.';return;}
var slot=sel.textContent.slice(0,5);
if(taken(svc,day,slot)){document.getElementById('B-out').textContent='That slot just filled — pick another.';renderSlots();return;}
var all=load();var r=ref();all.push({ref:r,svc:svc,day:day,slot:slot,name:name,status:'booked'});save(all);
document.getElementById('B-out').textContent='SURVEY BOOKED  '+r+'\\n'+svc+' · '+day+' · '+slot+' · '+name+'\\nFictional — nobody will visit. Manage it below.';
renderSlots();renderManage();syncPortal();});
function renderManage(){var box=document.getElementById('B-manage');var all=load();if(!all.length){box.innerHTML='<p class="cap">No bookings yet.</p>';return;}
box.innerHTML='';all.forEach(function(b,i){var d=document.createElement('div');d.className='sclass'+(b.status!=='booked'?' full':'');
var t=document.createElement('div');t.innerHTML='<b>'+b.ref+' · '+b.svc+'</b><small>'+b.day+' · '+b.slot+' · '+b.name+' · '+b.status+'</small>';d.appendChild(t);
var a=document.createElement('div');a.style.display='flex';a.style.gap='8px';
if(b.status==='booked'){var rs=document.createElement('button');rs.className='btn';rs.style.padding='8px 12px';rs.textContent='Reschedule +7d';
rs.onclick=function(){var nd=nextWeekday(b.day);var clash=load().some(function(x){return x!==b&&x.svc===b.svc&&x.day===nd&&x.slot===b.slot&&x.status==='booked';});
if(clash){nd=nextWeekday(nd);}b.day=nd;save(load());document.getElementById('B-out').textContent='RESCHEDULED  '+b.ref+' → concrete date '+b.day+' · '+b.slot;renderSlots();renderManage();syncPortal();};
var cx=document.createElement('button');cx.className='btn ghost';cx.style.padding='8px 12px';cx.textContent='Cancel';
cx.onclick=function(){b.status='cancelled';save(load());renderSlots();renderManage();syncPortal();};a.appendChild(rs);a.appendChild(cx);}
d.appendChild(a);box.appendChild(d);});}
function syncPortal(){try{localStorage.setItem('wren-portal-sync',String(Date.now()));}catch(e){}}
renderManage();window.__wrenBooking={renderManage:renderManage};})();</script>"""
page("booking","Booking","Eligibility-checked survey visits with conflict prevention.",BOOKING)

SCHEDULE = head("Schedule","A capped weekly route with waitlists, stated honestly.","/examples/pool-services/schedule/")+"""
<section class="block"><div class="wrap"><p class="kick">schedule · fictional studio</p>
<h1 style="font-size:clamp(40px,6vw,84px)">One route, <em>24 pools.</em></h1>
<p class="lede">A deterministic fictional week: two technicians, six visit windows, four pools per window. Full windows take waitlists; nobody is double-booked.</p></div></section>
<section class="block"><div class="wrap"><div class="sched" id="SCH" aria-live="polite"></div>
<p class="cap">Deterministic demo data · reseeds identically every load · waitlists promote in order</p></div></section>
<script>(function(){var TECHS=['R. Ellery (TECH-01)','J. Okafor (TECH-02)'];var WINS=['Mon AM','Mon PM','Tue AM','Tue PM','Wed AM','Wed PM','Thu AM','Thu PM','Fri AM','Fri PM'];
var CAP=4;var K='wren-wait-v1';
function seed(s){var x=s;return function(){x=(x*1103515245+12345)%2147483648;return x/2147483648;};}
var rnd=seed(19019);var rows=[];
WINS.forEach(function(w,wi){var n=2+Math.floor(rnd()*3);if(n>CAP)n=CAP;var t=TECHS[wi%2];
var pools=[];for(var i=0;i<n;i++)pools.push('Pool '+String(wi*CAP+i+1).padStart(2,'0'));
var wl=[];try{wl=JSON.parse(localStorage.getItem(K+':'+w)||'[]');}catch(e){}
rows.push({w:w,t:t,pools:pools,wl:wl});});
var box=document.getElementById('SCH');box.innerHTML='';
rows.forEach(function(r){var d=document.createElement('div');d.className='sclass'+(r.pools.length>=CAP?' full':'');
var left=document.createElement('div');left.innerHTML='<b>'+r.w+' · '+r.t+'</b><small>'+r.pools.join(' · ')+'</small>';d.appendChild(left);
var right=document.createElement('div');right.style.display='flex';right.style.gap='8px';right.style.alignItems='center';
var sp=document.createElement('span');sp.className='spots'+(r.pools.length>=CAP-1?' low':'');sp.textContent=r.pools.length>=CAP?'FULL · waitlist '+r.wl.length:(CAP-r.pools.length)+' free';
var join=document.createElement('button');join.className='btn ghost';join.style.padding='8px 12px';
join.textContent=r.pools.length>=CAP?'Join waitlist':'Take last slot';
join.onclick=function(){var name=prompt('Fictional name for the '+(r.pools.length>=CAP?'waitlist':'slot')+':','Fictional Guest')||'Fictional Guest';
if(r.pools.length>=CAP){r.wl.push(name);}else{r.pools.push(name);}
try{localStorage.setItem(K+':'+r.w,JSON.stringify(r.wl));}catch(e){}
location.reload();};
right.appendChild(sp);right.appendChild(join);d.appendChild(right);box.appendChild(d);});})();</script>"""
page("schedule","Schedule","A capped weekly route with waitlists.",SCHEDULE)
print("PART2a PAGES:",len(PAGES))
