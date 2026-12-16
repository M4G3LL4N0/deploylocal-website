#!/usr/bin/env python3
"""Part 3: Sudsworth booking, portal, crew, calculator + concepts + showcase + write."""
import os
def load(p):
    import re
    s = open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_cln_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_cln_part2.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

BOOK_JS = r"""
<script>(function(){
var CREWS=['Squad Sun (Maya + Jo)','Squad Pop (Rio + Sam)','Squad Fizz (Al + Kit)'];
var DUR={Standard:120,Deep:210,'Move-in/out':240};
var BUF=30;
function seed(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return function(){h=(h*1103515245+12345)>>>0;return h/4294967296;};}
function days(){var out=[],d=new Date();for(var i=1;i<=14;i++)out.push(new Date(d.getTime()+i*864e5));return out;}
function slotsFor(day,crew,dur,freq){var r=seed(day+crew);var wins=dur>180?['08:00–12:00','13:00–17:00']:['08:00–10:00','10:00–12:00','13:00–15:00','15:00–17:00'];
return wins.filter(function(){return r()>0.35;});}
function books(){try{return JSON.parse(localStorage.getItem('sw-bookings')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('sw-bookings',JSON.stringify(t));}catch(e){}}
var state={level:'Standard',date:'',win:'',crew:'',freq:'One-time',cfg:null};
function dur(){var d=DUR[state.level]||120;try{var c=JSON.parse(localStorage.getItem('sw-config')||'null');if(c&&c.rooms)d+=Math.max(0,c.rooms.length-5)*15;}catch(e){}return d;}
function occurrences(){var n=state.freq==='Weekly'?4:state.freq==='Every 2 weeks'?2:state.freq==='Every 4 weeks'?1:1;
var out=[],d=new Date(state.date);var step=state.freq==='Weekly'?7:state.freq==='Every 2 weeks'?14:state.freq==='Every 4 weeks'?28:0;
for(var i=0;i<n;i++){var t=new Date(d.getTime()+i*step*864e5);out.push(t.toDateString());}return out;}
function clash(day,win,crew,ref){return books().some(function(b){return b.crew===crew&&b.win===win&&(b.day===day||(b.occ||[]).indexOf(day)>=0)&&b.ref!==ref;});}
function renderDays(){var s=document.getElementById('B-day');s.innerHTML=days().map(function(d){return '<option value="'+d.toDateString()+'">'+d.toDateString()+'</option>';}).join('');state.date=s.value;}
function renderWins(){var box=document.getElementById('B-wins');var d=dur();
var html=CREWS.map(function(c){var sl=slotsFor(state.date,c,d).filter(function(w){return !clash(state.date,w,c);});
return '<fieldset><legend>'+c+' · ~'+d+' min + '+BUF+' travel</legend><div class="pills" data-c="'+c+'">'+(sl.length?sl.map(function(w){return '<button type="button" data-w="'+w+'">'+w+'</button>';}).join(''):'<span class="cap">Full — try another day.</span>')+'</div></fieldset>';}).join('');
box.innerHTML=html;
box.querySelectorAll('button').forEach(function(b){b.onclick=function(){state.win=b.dataset.w;state.crew=b.closest('fieldset').querySelector('.pills').dataset.c;
box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});review();};});
if(state.win){var k=box.querySelector('button[data-w="'+state.win+'"]');if(k&&k.closest('fieldset').querySelector('.pills').dataset.c===state.crew)k.setAttribute('aria-pressed','true');else{state.win='';state.crew='';}review();}}
function review(){var occ=occurrences();
var bad=occ.filter(function(d){return clash(d,state.win,state.crew);});
var s='SERVICE  '+state.level+' (~'+dur()+' min)\nDAY  '+state.date+'\nWINDOW  '+(state.win||'— pick —')+'\nCREW  '+(state.crew||'—')+'\nFREQUENCY  '+state.freq;
if(state.freq!=='One-time')s+='\nCHECKED OCCURRENCES  '+occ.length+(bad.length?'\nCONFLICT on '+bad.join(', ')+' — pick another window':'\nno conflicts across modeled occurrences');
s+='\nZONE  '+document.getElementById('B-zone').value+'\n\nSynthetic — nothing is booked, routed or sent.';
document.getElementById('B-sum').textContent=s;}
function init(){
try{var c=JSON.parse(localStorage.getItem('sw-config')||'null');if(c){state.cfg=c;state.level=c.level||'Standard';document.getElementById('B-level').value=state.level;document.getElementById('B-cfg').textContent='Imported configuration: '+c.sum.split('\n').slice(0,2).join(' · ');}}catch(e){}
document.getElementById('B-level').onchange=function(e){state.level=e.target.value;state.win='';state.crew='';renderWins();};
document.getElementById('B-freq').onchange=function(e){state.freq=e.target.value;renderWins();};
document.getElementById('B-day').onchange=function(e){state.date=e.target.value;state.win='';state.crew='';renderWins();};
document.getElementById('B-zone').onchange=review;
document.getElementById('B-confirm').onclick=function(){
if(!state.win){document.getElementById('B-done').innerHTML='<div class="alert-note">Pick a crew window first.</div>';return;}
var occ=occurrences();var bad=occ.filter(function(d){return clash(d,state.win,state.crew);});
if(bad.length){document.getElementById('B-done').innerHTML='<div class="alert-note">Conflict on '+bad.join(', ')+' (simulation) — pick another window.</div>';renderWins();return;}
var ref='SW-'+(1000+Math.floor(Math.random()*9000));
var b=books();b.push({ref:ref,level:state.level,day:state.date,win:state.win,crew:state.crew,freq:state.freq,occ:occ,zone:document.getElementById('B-zone').value,st:'Scheduled'});saveB(b);
document.getElementById('B-done').innerHTML='<div class="alert-ok">Synthetic confirmation <b>'+ref+'</b> — '+state.level+', '+state.date+' '+state.win+' ('+state.crew+'). Nothing charged or sent. <button class="btn line" type="button" id="B-cancel">Cancel</button> <button class="btn line" type="button" id="B-resched">Reschedule +7d</button></div>';
document.getElementById('B-cancel').onclick=function(){saveB(books().filter(function(x){return x.ref!==ref;}));document.getElementById('B-done').innerHTML='<div class="alert-note">Booking '+ref+' cancelled (simulation).</div>';renderWins();};
document.getElementById('B-resched').onclick=function(){var bs=books();var r=bs.filter(function(x){return x.ref===ref;})[0];var nd=new Date(new Date(r.day).getTime()+7*864e5).toDateString();r.day=nd;r.st='Rescheduled';saveB(bs);document.getElementById('B-done').innerHTML='<div class="alert-ok">Moved to '+nd+' (simulation).</div>';};
review();};
document.getElementById('B-reset').onclick=function(){state={level:'Standard',date:document.getElementById('B-day').value,win:'',crew:'',freq:'One-time',cfg:state.cfg};document.getElementById('B-level').value='Standard';document.getElementById('B-freq').value='One-time';document.getElementById('B-done').innerHTML='';renderWins();};
renderDays();renderWins();
window.__book={state:function(){return state;},books:books,clash:clash,occurrences:occurrences};}
init();})();
</script>"""
page("booking","Capacity-aware booking",
 "Crew-checked windows, travel buffers, recurring-occurrence conflict checks, reschedule, cancel, reset — synthetic throughout.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · booking</p><h1>Claim a <em>window.</em></h1>
<p class="lede">Three fictional crews, deterministic availability, durations plus travel buffers. Recurring bookings check every modeled occurrence — not just the first.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><form class="sim" id="bookForm" onsubmit="return false">
<div class="data" id="B-cfg" aria-live="polite">No imported configuration (configure a home first, optional).</div>
<label class="fl">Service level<select id="B-level"><option>Standard</option><option>Deep</option><option>Move-in/out</option></select></label>
<label class="fl">Frequency<select id="B-freq"><option>One-time</option><option>Weekly</option><option>Every 2 weeks</option><option>Every 4 weeks</option></select></label>
<label class="fl">Zone<select id="B-zone"><option>Zone 1 · Riverside</option><option>Zone 2 · Hilltop</option><option>Zone 3 · Old Town</option></select></label>
<label class="fl">Day<select id="B-day"></select></label>
<div class="ticket" id="B-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn coral" type="button" id="B-confirm">Confirm synthetic booking</button><button class="btn line" type="button" id="B-reset">Reset</button></div>
<div id="B-done" aria-live="polite"></div></form>
<div><h2>Crew windows</h2><div id="B-wins" style="display:grid;gap:10px"></div>
<p class="cap">Taken windows never render. Re-verified at confirm — no double-booking.</p></div></div></div></section>""" + BOOK_JS)

# ---------- PORTAL ----------
page("portal","Customer portal (simulation)",
 "Upcoming visits, scope, crew, schedule, history and support — synced with booking, local-only, never a secure portal.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · your visits</p><h1>Hello, <em>fictional you.</em></h1>
<p class="lede">A predefined example customer plus your own bookings, read from the same local state as booking and the crew board. Demonstration only — no accounts, no authentication.</p></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Upcoming</h2><div id="U-list" style="display:grid;gap:10px"></div></div>
<div><h2>History & support</h2><div id="U-hist" style="display:grid;gap:10px"></div>
<form class="sim" id="supForm" onsubmit="return false" style="margin-top:12px"><fieldset><legend>Example support request</legend>
<label class="fl">Topic<select id="U-topic"><option>Reschedule question</option><option>Scope question</option><option>Supplies note</option></select></label>
<label class="fl">Message<input type="text" id="U-msg" maxlength="120" placeholder="e.g. gate code changed (fictional)"></label>
<div class="fbtns"><button class="btn coral" type="button" id="U-send">File request (local)</button></div>
<div id="U-sent" aria-live="polite" style="font-size:13px"></div></fieldset></form></div></div></div></section>
<script>(function(){
function books(){try{return JSON.parse(localStorage.getItem('sw-bookings')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('sw-bookings',JSON.stringify(t));}catch(e){}}
function render(){var b=books();var box=document.getElementById('U-list');
var demo=[{ref:'SW-0001',level:'Standard',day:'(example Friday)',win:'10:00–12:00',crew:'Squad Sun (Maya + Jo)',freq:'Every 2 weeks',st:'Scheduled'}];
var all=demo.concat(b);
box.innerHTML=all.map(function(r){return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+' · '+r.level+'</h3><p>'+r.day+' '+r.win+'<br>'+r.crew+'<br>'+r.freq+' · '+r.st+'</p>'+(r.ref==='SW-0001'?'':'<div class="fbtns"><button class="btn line" type="button" data-cx>Cancel</button></div>')+'</div>';}).join('');
box.querySelectorAll('[data-cx]').forEach(function(x){x.onclick=function(){var ref=x.closest('.card').dataset.ref;saveB(books().filter(function(b){return b.ref!==ref;}));render();};});
var h=document.getElementById('U-hist');
h.innerHTML='<div class="card"><h3>SW-0098 · Deep</h3><p>Completed (example) · checklist 24/24 · crew note: “baseboards loved” (fictional).</p></div><div class="card"><h3>SW-0091 · Standard</h3><p>Completed (example) · rescheduled once, no fee (fiction).</p></div>';}
document.getElementById('U-send').onclick=function(){var m=document.getElementById('U-msg').value||'(no message)';
document.getElementById('U-sent').textContent='Filed locally: '+document.getElementById('U-topic').value+' — “'+m+'”. Nobody receives it.';};
render();window.__portal={render:render};})();</script>""")

# ---------- CREW ----------
CREW_JS = r"""
<script>(function(){
var STAGES=['New','Reviewed','Scheduled','Crew assigned','En route','In progress','Quality review','Completed','Follow-up'];
var CREWS=['Squad Sun','Squad Pop','Squad Fizz'];
function books(){try{return JSON.parse(localStorage.getItem('sw-bookings')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('sw-bookings',JSON.stringify(t));}catch(e){}}
function seed(){var b=books();if(b.length)return;
b.push({ref:'SW-3101',level:'Deep',day:new Date(Date.now()+864e5).toDateString(),win:'08:00–12:00',crew:'Squad Sun',freq:'One-time',zone:'Zone 1',st:'Reviewed'});
b.push({ref:'SW-3102',level:'',day:'',win:'',crew:'',freq:'One-time',zone:'',st:'New'});
b.push({ref:'SW-3103',level:'Standard',day:new Date(Date.now()+2*864e5).toDateString(),win:'13:00–15:00',crew:'Squad Pop',freq:'Every 2 weeks',zone:'Zone 2',st:'Scheduled'});saveB(b);}
function render(){var b=books();var box=document.getElementById('W-board');
if(!b.length){box.innerHTML='<div class="card"><h3>Quiet board</h3><p>Book a clean or seed the example day. Missing level, day or crew is flagged, never assumed.</p></div>';return;}
box.innerHTML=b.map(function(r){var miss=[];if(!r.level)miss.push('level');if(!r.day)miss.push('day');if(!r.crew)miss.push('crew');
return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+' · '+(r.level||'unspecified')+'</h3><p>'+(r.day||'day missing')+' '+(r.win||'')+'<br>'+(r.crew||'<b style="color:#c2432f">crew missing</b>')+' · '+(r.freq||'One-time')+(miss.length?'<br><b style="color:#c2432f">Missing: '+miss.join(', ')+'</b>':'')+'<br><span class="cap">Stage: '+r.st+'</span></p>'
+'<label class="fl">Crew<select data-cr>'+CREWS.map(function(c){return '<option'+(c===(r.crew||'').split(' ')[0]+' '+(r.crew||'').split(' ')[1]||c===r.crew?'':'')+'>'+c+'</option>';}).join('')+'</select></label>'
+'<label class="fl">Stage<select data-st>'+STAGES.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-cancel>Cancel</button></div></div>';}).join('');
box.querySelectorAll('.card').forEach(function(c){var ref=c.dataset.ref;
function get(){return books().filter(function(x){return x.ref===ref;})[0];}
c.querySelector('[data-st]').onchange=function(e){var bs=books();get2(bs,ref).st=e.target.value;saveB(bs);render();};
function get2(t,rf){return t.filter(function(x){return x.ref===rf;})[0];}
c.querySelector('[data-cr]').onchange=function(e){var bks=books();var r=bks.filter(function(x){return x.ref===ref;})[0];
var conflict=bks.some(function(x){return x.ref!==ref&&x.crew===e.target.value&&x.day===r.day&&x.win===r.win;});
if(conflict){e.target.value=r.crew||'';alert('Crew conflict prevented (simulation): that crew is booked in this window.');return;}
r.crew=e.target.value;saveB(bks);render();};
c.querySelector('[data-cancel]').onclick=function(){saveB(books().filter(function(x){return x.ref!==ref;}));render();};});}
document.getElementById('W-seed').onclick=function(){seed();render();};
document.getElementById('W-reset').onclick=function(){saveB([]);render();renderTurn();};
function turnover(){var co=document.getElementById('T-out').value||'11:00',ci=document.getElementById('T-in').value||'15:00';
function mins(s){var p=s.split(':');return(+p[0])*60+(+p[1]);}
var gap=mins(ci)-mins(co);var need=180;
var s='CHECKOUT  '+co+' · CHECK-IN  '+ci+'\nWINDOW  '+gap+' min · NEEDED ~'+need+' min (clean + linen + restock + inspect)'
+'\nSTATUS  '+(gap>=need?'workable — assign a crew':'TOO TIGHT — escalate: decline, split crew (fiction), or move check-in')+'\n\nTurnover checklist: rooms → linen → restock → observations → sign-off (simulated below).';
document.getElementById('T-sum').textContent=s;return{gap:gap,ok:gap>=need};}
['T-out','T-in'].forEach(function(id){document.getElementById(id).addEventListener('change',turnover);});
turnover();
document.getElementById('T-run').onclick=function(){var t=turnover();
var items=['Rooms per checklist','Linen replaced (fiction)','Restock complete','Observations noted','Sign-off recorded'];
document.getElementById('T-list').innerHTML=items.map(function(x){return '<div class="card"><h3>'+x+'</h3><p>'+(t.ok?'Ready to tick on arrival.':'Blocked until the window is resolved.')+'</p></div>';}).join('');};
function renderTurn(){document.getElementById('T-list').innerHTML='<p class="cap">Run the window check first.</p>';}
function proposal(){var s='PROPOSAL BRIEF (synthetic)\nCATEGORY  '+document.getElementById('P-cat').value+'\nAREA  '+document.getElementById('P-area').value+' sq ft\nVISITS/WK  '+document.getElementById('P-vis').value+'\nSCOPE  '+document.getElementById('P-scope').value+'\nWINDOW  '+document.getElementById('P-win').value+'\n\nRecurring agreement, priced per visit; binding quotes happen in person, in writing.';
document.getElementById('P-out').textContent=s;}
['P-cat','P-area','P-vis','P-scope','P-win'].forEach(function(id){document.getElementById(id).addEventListener('change',proposal);document.getElementById(id).addEventListener('input',proposal);});
proposal();render();renderTurn();window.__crew={render:render,books:books,turnover:turnover};})();
</script>"""
page("crew","Crew management",
 "The business side: staged jobs, crew assignment with conflict prevention, turnover sprints, commercial proposals — all simulated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the board</p><h1>Three squads, <em>one board.</em></h1>
<p class="lede">Bookings land here as staged jobs. Assign crews without double-booking them, run turnover windows, draft commercial briefs. Deterministic fiction throughout.</p>
<div class="fbtns"><button class="btn" type="button" id="W-seed">Seed example day</button><button class="btn line" type="button" id="W-reset">Reset board</button></div></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Jobs</h2><div id="W-board" style="display:grid;gap:10px"></div></div>
<div><h2>Turnover sprint</h2><form class="sim" onsubmit="return false"><fieldset><legend>Same-day window</legend>
<label class="fl">Checkout<input type="text" id="T-out" value="11:00"></label>
<label class="fl">Next check-in<input type="text" id="T-in" value="15:00"></label>
<div class="data" id="T-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn coral" type="button" id="T-run">Run turnover plan</button></div>
<div id="T-list" style="display:grid;gap:8px;margin-top:10px"></div></fieldset>
<fieldset style="margin-top:12px"><legend>Commercial proposal (synthetic)</legend>
<label class="fl">Category<select id="P-cat"><option>Office</option><option>Retail</option><option>Clinic waiting (non-clinical areas only)</option></select></label>
<label class="fl">Floor area (sq ft)<input type="number" id="P-area" value="3000" min="0"></label>
<label class="fl">Visits / week<input type="number" id="P-vis" value="3" min="0"></label>
<label class="fl">Scope<select id="P-scope"><option>Common areas + restrooms</option><option>Full floors</option><option>Trash + floors only</option></select></label>
<label class="fl">Window<select id="P-win"><option>Evenings</option><option>Early mornings</option><option>Weekends</option></select></label>
<div class="data" id="P-out" aria-live="polite"></div></fieldset></form></div></div></div></section>""" + CREW_JS)

# ---------- CALCULATOR ----------
page("calculator","Business-value calculator",
 "One-time visits plus a retained recurring cohort sharing one crew pool — with travel buffers, churn and honest margins.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count crews, <em>not clicks.</em></h1>
<p class="lede">Recurring customers accumulate and churn; visits share crew hours with one-time jobs. Margins carry labor, supplies and travel — never double-charged.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="90" min="0"></label>
<label class="fl">Inquiry → booking %<input type="number" id="C-c1" value="42" min="0" max="100"></label>
<label class="fl">Completion %<input type="number" id="C-c3" value="92" min="0" max="100"></label></fieldset>
<fieldset><legend>One-time</legend>
<label class="fl">Average one-time value $<input type="number" id="C-ov" value="165" min="0"></label>
<label class="fl">One-time margin %<input type="number" id="C-om" value="52" min="0" max="100"></label></fieldset>
<fieldset><legend>Recurring cohort</legend>
<label class="fl">Enrollment % of completed<input type="number" id="C-en" value="35" min="0" max="100"></label>
<label class="fl">Avg recurring visit $<input type="number" id="C-rv" value="135" min="0"></label>
<label class="fl">Recurring margin %<input type="number" id="C-rm" value="58" min="0" max="100"></label>
<label class="fl">Visits / customer / month<input type="number" id="C-vm" value="2.17" min="0" max="5" step="0.01"></label>
<label class="fl">Monthly churn %<input type="number" id="C-ch" value="6" min="0" max="100"></label></fieldset>
<fieldset><legend>Capacity</legend>
<label class="fl">Available crew hours / month<input type="number" id="C-ah" value="380" min="0"></label>
<label class="fl">Occupied crew hours<input type="number" id="C-oh" value="230" min="0"></label>
<label class="fl">Avg visit duration (hrs)<input type="number" id="C-du" value="2.5" min="0" step="0.1"></label>
<label class="fl">Travel + admin buffer (hrs)<input type="number" id="C-tr" value="0.75" min="0" step="0.05"></label>
<label class="fl">Commercial opportunity $/mo<input type="number" id="C-co" value="1200" min="0"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="12" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="180" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="3500" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="300" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:340px"></div>
<p class="cap">Booked ≠ completed ≠ collected. Recovered admin hours are hours, not cash. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var done=n('C-inq')*n('C-c1')/100*n('C-c3')/100;
var one=done*(1-n('C-en')/100),enr=done*n('C-en')/100;
var steady=enr/(Math.max(0.001,n('C-ch')/100)),visits=steady*n('C-vm');
var perVisit=n('C-du')+n('C-tr'),freeHrs=Math.max(0,n('C-ah')-n('C-oh'));
var hoursNeeded=one*perVisit+visits*perVisit,scale=hoursNeeded>freeHrs&&hoursNeeded>0?freeHrs/hoursNeeded:1;
one*=scale;visits*=scale;
var rev1=one*n('C-ov'),revR=visits*n('C-rv');
var contrib=rev1*n('C-om')/100+revR*n('C-rm')/100+n('C-co');
var benefit=contrib+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var firstYr=0;for(var mch=1;mch<=12;mch++){var coh=enr*Math.pow(1-n('C-ch')/100,mch-1)*n('C-vm');firstYr+=coh*n('C-rv')*n('C-rm')/100;}
var o='COMPLETED ONE-TIME  '+one.toFixed(1)+' / mo  · ENROLLED '+enr.toFixed(1)+' → STEADY COHORT '+steady.toFixed(1)+' customers'
+'\\nRECURRING VISITS  '+visits.toFixed(1)+' / mo ('+n('C-vm')+' visits/customer — explicit frequency)'
+'\\nHOURS  needed '+(one*perVisit+visits*perVisit).toFixed(1)+' vs free '+freeHrs+' → scale '+(scale*100).toFixed(0)+'% (one-time + recurring share one pool)'
+'\\nREVENUE  one-time '+money(rev1)+' + recurring '+money(revR)
+'\\nCONTRIBUTION  '+money(contrib)+' (margins carry labor/supplies/travel; + commercial '+money(n('C-co'))+')'
+'\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nFIRST-YEAR COHORT  '+money(firstYr)+' (churned month by month)'
+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'— no positive benefit')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{one:one,visits:visits,benefit:benefit,pay:pay,firstYr:firstYr};}
['C-inq','C-c1','C-c3','C-ov','C-om','C-en','C-rv','C-rm','C-vm','C-ch','C-ah','C-oh','C-du','C-tr','C-co','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — The Good Clean | Sudsworth</title>
<style>*{box-sizing:border-box}body{margin:0;background:#fdf6e9;color:#20222e;font-family:Arial,sans-serif}.dis{background:#20222e;color:#ffe9a8;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.18em;padding:8px}.dis b{color:#ff6b57}header{padding:18px 5%;display:flex;justify-content:space-between;background:#ffd23f;border-bottom:3px solid #20222e;font-weight:800}.hero{padding:60px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}h1{font-size:clamp(56px,10vw,130px);line-height:.95;margin:0;letter-spacing:-.02em}h1 span{background:#2b3fe0;color:#fff;border-radius:16px;padding:0 14px}.fig{background:#fff;border:3px solid #20222e;border-radius:24px;padding:24px;font-family:monospace;font-size:13px;line-height:2.2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 5% 60px}article{border:2px solid #20222e;border-radius:20px;padding:24px;background:#fff}article:nth-child(1){background:#fff8dd}article:nth-child(2){background:#eef0ff}article:nth-child(3){background:#ffe9e4}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT A — THE GOOD CLEAN · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>sudsworth — CONCEPT A</b><span>butter · ultramarine · coral</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.22em;font-size:11px">CONCEPT A / THE GOOD CLEAN</p><h1>good <span>clean</span> fun.</h1><p>Butter yellow, ultramarine blocks, coral stickers, bubble-blob friends. Provisional flagship — founder decides.</p></div>
<div class="fig">FIG. A-01 — SUD THE BLOB<br>(●)(●) EYES · WAVY ARMS<BR>FRIEND, NOT MASCOT-COMPLEX</div></section>
<section class="ed"><article><h3>01 / Butter</h3><p>Sunshine surfaces, sticker badges.</p></article><article><h3>02 / Blocks</h3><p>Ultramarine panels, coral CTAs.</p></article><article><h3>03 / Bubbles</h3><p>Pop-able canvas fields.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — Fresh Space | Sudsworth</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f2f5f3;color:#232a28;font-family:Helvetica,Arial,sans-serif;min-height:100vh}.dis{background:#232a28;color:#cfe8d4;text-align:center;font-size:11px;letter-spacing:.18em;padding:8px}header{padding:18px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.12em}header b{letter-spacing:.02em}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,104px);line-height:1.02;font-weight:300;margin:0}h1 b{font-weight:700;color:#3d7a5c}.fig{border:1px solid #232a28;background:#fff;border-radius:28px;padding:26px;font-size:13px;line-height:2.2;color:#5a6a62}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{background:#fff;border:1px solid #dfe7e2;border-radius:20px;padding:24px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — FRESH SPACE · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>sudsworth — CONCEPT B</b><span>mint · porcelain · calm</span></header>
<section class="hero"><div><p style="letter-spacing:.24em;font-size:11px">CONCEPT B / FRESH SPACE</p><h1>Simply <b>kept.</b></h1><p>Mint calm, porcelain surfaces, lavender whispers, charcoal type. Preserved — founder decides.</p></div><div class="fig">FIG. B-01 — QUIET GRID<br>MODULAR CALM<br>NOTHING SHOUTS</div></section>
<section class="ed"><article><h3>01 / Mint</h3><p>Cool, clean, breathable.</p></article><article><h3>02 / Grid</h3><p>Modular spatial order.</p></article><article><h3>03 / Calm</h3><p>Motion barely whispers.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/suds.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="#ffd23f"/><circle cx="20" cy="22" r="13" fill="#2b3fe0"/><circle cx="15" cy="18" r="4" fill="#fff"/><circle cx="26" cy="15" r="2.5" fill="#ffd23f"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/good-clean.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/fresh-space.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/good-clean.html"); routes.append(BASE+"/concepts/fresh-space.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/cln_routes.txt","w").write(",".join(routes))
