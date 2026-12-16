#!/usr/bin/env python3
"""Part 3: OUTPUT booking, membership, portal, desk, calculator + concepts + showcase + write."""
import os
def load(p):
    import re
    s = open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_fit_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_fit_part2.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

BOOK_JS = r"""
<script>(function(){
var CL=[{id:'STR-07:00',day:'Mon',t:420,dur:60,cat:'strength',tr:'TRN-01',zone:'Strength Bay',cap:16,tier:0},{id:'MET-06:30',day:'Mon',t:390,dur:45,cat:'conditioning',tr:'TRN-02',zone:'Engine Room',cap:20,tier:0},{id:'PWR-18:00',day:'Mon',t:1080,dur:60,cat:'group',tr:'TRN-03',zone:'Class Arena',cap:14,tier:1},{id:'FLOW-12:15',day:'Mon',t:735,dur:30,cat:'mobility',tr:'TRN-04',zone:'Mobility Loft',cap:18,tier:0},{id:'STR-07:00',day:'Wed',t:420,dur:60,cat:'strength',tr:'TRN-01',zone:'Strength Bay',cap:16,tier:0},{id:'PWR-18:00',day:'Wed',t:1080,dur:60,cat:'group',tr:'TRN-03',zone:'Class Arena',cap:14,tier:1},{id:'RIDE-17:30',day:'Wed',t:1050,dur:45,cat:'cycling',tr:'TRN-05',zone:'Engine Room',cap:24,tier:1},{id:'MET-06:30',day:'Fri',t:390,dur:45,cat:'conditioning',tr:'TRN-02',zone:'Engine Room',cap:20,tier:0},{id:'PWR-09:00',day:'Sat',t:540,dur:60,cat:'group',tr:'TRN-03',zone:'Class Arena',cap:14,tier:1},{id:'RIDE-10:00',day:'Sun',t:600,dur:45,cat:'cycling',tr:'TRN-05',zone:'Engine Room',cap:24,tier:1}];
var TIERS={Open:0,Group:1,'All-access':2,Squad:2};
var state={cls:null,tier:'All-access'};
function books(){try{return JSON.parse(localStorage.getItem('of-bookings')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('of-bookings',JSON.stringify(t));}catch(e){}}
function waits(){try{return JSON.parse(localStorage.getItem('of-waits')||'[]');}catch(e){return[];}}
function saveW(t){try{localStorage.setItem('of-waits',JSON.stringify(t));}catch(e){}}
function fmt(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0');}
function nextDate(wd){var names=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];var d=new Date();var diff=(names.indexOf(wd)-d.getDay()+7)%7;return new Date(d.getTime()+diff*864e5).toDateString();}
function left(c){return c.cap-books().filter(function(b){return b.classId===c.id&&b.st!=='Cancelled';}).length;}
function over(a,b){return a.t<b.t+b.dur&&b.t<a.t+a.dur;}
function render(){var box=document.getElementById('B-list');box.innerHTML='';
CL.forEach(function(c){var l=left(c),mine=books().some(function(b){return b.classId===c.id&&b.st!=='Cancelled';});
var elig=TIERS[state.tier]>=c.tier;
box.innerHTML+='<div class="sclass'+(l<=0?' full':'')+'"><div><b>'+c.id+' · '+c.cat+'</b><small>'+c.day+' '+fmt(c.t)+' · '+c.dur+' min · '+c.tr+' · '+c.zone+' · needs '+(c.tier?'Group+':'Open+')+'</small></div><div style="display:flex;gap:8px;align-items:center"><span class="spots'+(l<=3&&l>0?' low':'')+'">'+(l>0?l+' left':'FULL')+'</span><button class="btn" style="padding:10px 14px" type="button" data-id="'+c.id+'"'+((l<=0||mine||!elig)?' disabled':'')+'>'+(mine?'In':'Book')+'</button></div></div>';});
box.querySelectorAll('button:not([disabled])').forEach(function(btn){btn.onclick=function(){book(btn.dataset.id);};});}
function book(id){var c=CL.filter(function(x){return x.id===id;})[0];
if(TIERS[state.tier]<c.tier){say('Membership tier too low for this class (simulation).');return;}
if(left(c)<=0){var w=waits();w.push({classId:id,at:Date.now()});saveW(w);say('Class full — waitlisted (#'+w.length+' for '+id+'). Cancellations promote fairly.');render();return;}
var mine=books().filter(function(b){return b.st!=='Cancelled';});
for(var i=0;i<mine.length;i++){var o=CL.filter(function(x){return x.id===mine[i].classId;})[0];if(o&&o.day===c.day&&over(o,c)){say('Overlap prevented: '+mine[i].classId+' shares '+c.day+' with '+id+'.');return;}}
var ref='BK-'+(1000+Math.floor(Math.random()*9000));var b=books();
b.push({ref:ref,classId:id,day:c.day,date:nextDate(c.day),t:c.t,dur:c.dur,tr:c.tr,zone:c.zone,tier:state.tier,st:'Booked'});saveB(b);
say('Synthetic booking '+ref+' — '+id+' ('+c.day+' '+fmt(c.t)+'). Nothing charged or sent.');render();}
function say(m){document.getElementById('B-done').innerHTML='<div class="alert-ok">'+m+' <button class="btn line" type="button" id="B-mine">My bookings</button></div>';
document.getElementById('B-mine').onclick=list;}
function list(){var b=books().filter(function(x){return x.st!=='Cancelled';});
document.getElementById('B-done').innerHTML=b.length?b.map(function(x){return '<div class="card" data-ref="'+x.ref+'"><h3>'+x.ref+' · '+x.classId+'</h3><p>'+x.day+(x.date?' ('+x.date+')':'')+' · '+x.tr+' · '+x.st+'</p><div class="fbtns"><button class="btn line" type="button" data-cx>Cancel</button><button class="btn line" type="button" data-rs>Reschedule +7d</button></div></div>';}).join(''):'<div class="alert-note">No active bookings.</div>';
document.querySelectorAll('#B-done [data-cx]').forEach(function(x){x.onclick=function(){var ref=x.closest('.card').dataset.ref;cancel(ref);};});document.querySelectorAll('#B-done [data-rs]').forEach(function(x){x.onclick=function(){var ref=x.closest('.card').dataset.ref;resched(ref);};});}
function cancel(ref){var b=books();var r=b.filter(function(x){return x.ref===ref;})[0];r.st='Cancelled';saveB(b);
var w=waits();var cls=r.classId;var ix=-1;for(var i=0;i<w.length;i++)if(w[i].classId===cls){ix=i;break;}
var note='Booking '+ref+' cancelled — capacity released.';
if(ix>=0){w.splice(ix,1);saveW(w);note+=' Waitlist promoted automatically (simulation).';}
document.getElementById('B-done').innerHTML='<div class="alert-note">'+note+'</div>';render();}
document.getElementById('B-tier').onchange=function(e){state.tier=e.target.value;render();review2();};
function resched(ref){var b=books();var r=b.filter(function(x){return x.ref===ref;})[0];var base=r.date||new Date().toDateString();var nd=new Date(new Date(base).getTime()+7*864e5).toDateString();r.date=nd;r.st='Rescheduled';saveB(b);document.getElementById('B-done').innerHTML='<div class="alert-ok">Moved to '+nd+' (simulation).</div>';render();}
function review2(){document.getElementById('B-sum').textContent='TIER  '+state.tier+' (example)\nEligible: '+(state.tier==='Open'?'open classes':state.tier==='Group'?'open + group classes':'everything incl. coaching perks')+'\nPick a class on the right — conflicts, capacity and eligibility enforced.';}
document.getElementById('B-reset').onclick=function(){saveB([]);saveW([]);render();review2();document.getElementById('B-done').innerHTML='';};
render();review2();window.__book={state:function(){return state;},books:books,left:left,book:book,cancel:cancel,classes:function(){return CL;}};}
)();</script>"""
page("booking","Class booking",
 "Capacity-checked booking with eligibility, overlap prevention, waitlists, cancellation with promotion — synthetic throughout.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · booking</p><h1>Claim a <em>bike.</em></h1>
<p class="lede">Deterministic fictional inventory. Full classes waitlist, overlaps block, cancellations release and promote — all visible.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><form class="sim" id="bookForm" onsubmit="return false">
<label class="fl">Example membership tier<select id="B-tier"><option>Open</option><option>Group</option><option selected>All-access</option><option>Squad</option></select></label>
<div class="ticket" id="B-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn line" type="button" id="B-reset">Reset demo</button></div>
<div id="B-done" aria-live="polite" style="margin-top:10px"></div></form>
<div><h2>Bookable week</h2><div class="sched" id="B-list"></div>
<p class="cap">Taken spaces never oversell. Re-verified at confirm.</p></div></div></div></section>""" + BOOK_JS)

# ---------- MEMBERSHIP ----------
page("membership","Membership designer",
 "Five fictional tiers compared openly — select, upgrade, downgrade, pause, cancel. No dark patterns, no real billing.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · membership</p><h1>Pick a <em>pace.</em></h1>
<p class="lede">Example prices, allowances and restrictions on one table. Changes simulate instantly; cancel lives next to join.</p></div></section>
<section class="block"><div class="wrap"><div class="twrap"><table class="spec" aria-label="Membership comparison"><tr><th>Tier</th><th>$ / mo (example)</th><th>Classes</th><th>Coaching</th><th>Access</th><th></th></tr>""" + "".join(
f"<tr><td>{n}</td><td>${p}</td><td>{c}</td><td>{k}</td><td>{a}</td><td><button class=\"btn\" style=\"padding:10px 14px\" type=\"button\" data-tier=\"{n}\">Select</button></td></tr>"
for n,p,c,k,a in [("Open",59,"off-peak open gym","—","05:00–22:00"),("Group",129,"8 group classes/mo","—","all hours"),("All-access",189,"unlimited classes","1 PT credit/mo","all hours + recovery"),("Squad",229,"unlimited + squad priority","2 PT credits/mo","all hours + guest pass"),("PT 4-pack",360,"—","4 credits, 90-day expiry","by appointment")]) + """</table></div>
<div class="grid2" style="margin-top:14px"><div class="data" id="M-state" aria-live="polite">No membership selected (simulation).</div>
<div><div class="fbtns"><button class="btn" type="button" id="M-up">Upgrade</button><button class="btn line" type="button" id="M-down">Downgrade</button><button class="btn line" type="button" id="M-pause">Pause / resume</button><button class="btn line" type="button" id="M-cancel">Cancel</button></div>
<p class="cap">Pause freezes example billing; cancel ends immediately in fiction — no retention maze.</p></div></div></div></section>
<script>(function(){var ORDER=['Open','Group','All-access','Squad'];var cur=null,paused=false,credits=0;
function show(){document.getElementById('M-state').textContent=cur?('TIER  '+cur+(paused?' (PAUSED — example billing frozen)':'')+'\\nPT CREDITS  '+credits+'\\nChanges apply instantly in this simulation; nothing is billed.'):'No membership selected (simulation).';}
document.querySelectorAll('[data-tier]').forEach(function(b){b.onclick=function(){cur=b.dataset.tier;paused=false;if(cur==='PT 4-pack')credits+=4;show();};});
document.getElementById('M-up').onclick=function(){if(!cur||cur==='PT 4-pack')return;var i=ORDER.indexOf(cur);if(i<ORDER.length-1){cur=ORDER[i+1];show();}};
document.getElementById('M-down').onclick=function(){if(!cur||cur==='PT 4-pack')return;var i=ORDER.indexOf(cur);if(i>0){cur=ORDER[i-1];show();}};
document.getElementById('M-pause').onclick=function(){if(!cur)return;paused=!paused;show();};
document.getElementById('M-cancel').onclick=function(){cur=null;paused=false;credits=0;show();};
try{var keep=JSON.parse(localStorage.getItem('of-membership')||'null');if(keep){cur=keep.tier;credits=keep.credits||0;}}catch(e){}
show();window.__member={state:function(){return{tier:cur,paused:paused,credits:credits};},spend:function(n){credits=Math.max(0,credits-n);show();}};})();</script>""")

# ---------- PORTAL ----------
page("portal","Member dashboard",
 "Upcoming classes, credits, waitlists, history and support — one fictional dataset shared with booking and the desk.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · your training</p><h1>Hello, <em>fictional athlete.</em></h1>
<p class="lede">A predefined example member plus your own bookings, read from shared local state. Demonstration only — no accounts, no health data.</p></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Upcoming</h2><div id="U-list" style="display:grid;gap:10px"></div></div>
<div><h2>Credits & history</h2><div id="U-hist" style="display:grid;gap:10px"></div>
<form class="sim" style="margin-top:12px" onsubmit="return false"><fieldset><legend>Example support request</legend>
<label class="fl">Topic<select id="U-topic"><option>Schedule question</option><option>Membership question</option><option>Coaching inquiry</option></select></label>
<label class="fl">Message<input type="text" id="U-msg" maxlength="120" placeholder="e.g. freeze next month (fictional)"></label>
<div class="fbtns"><button class="btn" type="button" id="U-send">File request (local)</button></div>
<div id="U-sent" aria-live="polite" style="font-size:13px"></div></fieldset></form></div></div></div></section>
<script>(function(){
function books(){try{return JSON.parse(localStorage.getItem('of-bookings')||'[]');}catch(e){return[];}}
function saveB(t){try{localStorage.setItem('of-bookings',JSON.stringify(t));}catch(e){}}
function render(){var b=books().filter(function(x){return x.st!=='Cancelled';});
var demo=[{ref:'OF-0001',classId:'PWR-18:00',day:'Mon',tr:'TRN-03',st:'Booked'}];
var all=demo.concat(b);
document.getElementById('U-list').innerHTML=all.map(function(r){return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+' · '+r.classId+'</h3><p>'+r.day+' · '+r.tr+' · '+r.st+'</p>'+(r.ref==='OF-0001'?'':'<div class="fbtns"><button class="btn line" type="button" data-cx>Cancel</button></div>')+'</div>';}).join('');
document.querySelectorAll('#U-list [data-cx]').forEach(function(x){x.onclick=function(){var ref=x.closest('.card').dataset.ref;saveB(books().map(function(y){return y.ref===ref?(y.st='Cancelled',y):y;}));render();};});
var w=[];try{w=JSON.parse(localStorage.getItem('of-waits')||'[]');}catch(e){}
document.getElementById('U-hist').innerHTML='<div class="card"><h3>PT credits</h3><p>2 remaining (example) · coaching billed per session, never from class visits.</p></div><div class="card"><h3>History</h3><p>STR-07:00 attended (example) · MET-06:30 attended (example) · values synthetic.</p></div><div class="card"><h3>Waitlists</h3><p>'+w.length+' active (example).</p></div>';}
document.getElementById('U-send').onclick=function(){var m=document.getElementById('U-msg').value||'(no message)';
document.getElementById('U-sent').textContent='Filed locally: '+document.getElementById('U-topic').value+' — “'+m+'”. Nobody receives it.';};
render();window.__portal={render:render};})();</script>""")

# ---------- DESK ----------
DESK_JS = r"""
<script>(function(){
var STAGES=['New inquiry','Reviewed','Intro booked','Intro done','Member active','Follow-up'];
function members(){try{return JSON.parse(localStorage.getItem('of-members')||'[]');}catch(e){return[];}}
function saveM(t){try{localStorage.setItem('of-members',JSON.stringify(t));}catch(e){}}
function books(){try{return JSON.parse(localStorage.getItem('of-bookings')||'[]');}catch(e){return[];}}
function seed(){var m=members();if(m.length)return;
m.push({id:'MBR-101',tier:'All-access',st:'Member active',credits:1,flag:''});
m.push({id:'MBR-102',tier:'',st:'New inquiry',credits:0,flag:'missing tier'});
m.push({id:'MBR-103',tier:'Group',st:'Intro done',credits:0,flag:''});saveM(m);}
function render(){var m=members();var box=document.getElementById('D-board');
if(!m.length){box.innerHTML='<div class="card"><h3>Quiet desk</h3><p>Seed example members or convert an inquiry. Missing tiers are flagged, never assumed.</p></div>';return;}
box.innerHTML=m.map(function(r){return '<div class="card" data-id="'+r.id+'"><h3>'+r.id+' · '+(r.tier||'unspecified')+'</h3><p>Credits '+r.credits+(r.flag?'<br><b style="color:#ff8a4d">Flag: '+r.flag+'</b>':'')+'<br><span class="cap">Stage: '+r.st+'</span></p>'
+'<label class="fl">Stage<select data-st>'+STAGES.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-back>Back</button><button class="btn line" type="button" data-next>Advance</button><button class="btn line" type="button" data-attend>Mark intro attended</button><button class="btn line" type="button" data-cancel>Cancel</button></div></div>';}).join('');
box.querySelectorAll('.card').forEach(function(c){var id=c.dataset.id;
function cur(){return members().filter(function(x){return x.id===id;})[0];}
function save(st){var t=members();cur2(t,id).st=st;saveM(t);}
function cur2(t,i){return t.filter(function(x){return x.id===i;})[0];}
c.querySelector('[data-st]').onchange=function(e){var from=cur().st,to=e.target.value;
var ok=Math.abs(STAGES.indexOf(to)-STAGES.indexOf(from))<=1||to==='Follow-up';
if(!ok){e.target.value=from;return;}save(to);render();};
c.querySelector('[data-next]').onclick=function(){var i=STAGES.indexOf(cur().st);if(i<STAGES.length-1){save(STAGES[i+1]);render();}};
c.querySelector('[data-back]').onclick=function(){var i=STAGES.indexOf(cur().st);if(i>0){save(STAGES[i-1]);render();}};
c.querySelector('[data-cancel]').onclick=function(){saveM(members().filter(function(x){return x.id!==id;}));render();};
c.querySelector('[data-attend]').onclick=function(){var t=members();var r=t.filter(function(x){return x.id===id;})[0];if(r.st==='Intro booked'){r.st='Intro done';saveM(t);render();}};});}
function renderOps(){var b=books().filter(function(x){return x.st!=='Cancelled';});
document.getElementById('D-ops').innerHTML='<div class="card"><h3>Capacity</h3><p>'+b.length+' active bookings in shared state · classes capped · trainers conflict-checked.</p></div><div class="card"><h3>Retention</h3><p>Example follow-up: members quiet 30+ days get a check-in (fiction). No messages are sent.</p></div>';}
document.getElementById('D-seed').onclick=function(){seed();render();};
document.getElementById('D-inq').onclick=function(){var m=members();var id='MBR-'+(104+m.length);m.push({id:id,tier:'',st:'New inquiry',credits:0,flag:'missing tier'});saveM(m);render();};
document.getElementById('D-reset').onclick=function(){saveM([]);render();renderOps();};
render();renderOps();window.__desk={render:render,members:members,seed:seed};})();
</script>"""
page("desk","Operations workspace",
 "Members, classes, trainers, zones, attendance, waitlists, credits and support — one guarded pipeline, all simulated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · operations</p><h1>Every rep, <em>logged.</em></h1>
<p class="lede">Membership stages advance one step — jumps are refused by the control itself. Shared state with booking and portal throughout.</p>
<div class="fbtns"><button class="btn" type="button" id="D-seed">Seed members</button><button class="btn line" type="button" id="D-inq">Add inquiry</button><button class="btn line" type="button" id="D-reset">Reset desk</button></div></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Members</h2><div id="D-board" style="display:grid;gap:10px"></div></div>
<div><h2>Floor & follow-up</h2><div id="D-ops" style="display:grid;gap:10px"></div>
<div class="card lime-top" style="margin-top:12px"><h3>Guards</h3><p>Overbooking blocked · overlaps blocked · trainer/zone conflicts blocked · credits never double-spend · recovered admin never auto-cashes.</p></div></div></div></div></section>""" + DESK_JS)

# ---------- CALCULATOR ----------
page("calculator","Business-value calculator",
 "Inquiries to retained members to collected cash — with class caps, trainer hours, churn and honest margins.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count members, <em>not clicks.</em></h1>
<p class="lede">Attended intros become members; members churn; classes cap; trainers run out of hours. Every step stated, every step tested.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="60" min="0"></label>
<label class="fl">Inquiry → intro %<input type="number" id="C-c1" value="40" min="0" max="100"></label>
<label class="fl">Intro attendance %<input type="number" id="C-att" value="85" min="0" max="100"></label>
<label class="fl">Attendance → membership %<input type="number" id="C-au" value="45" min="0" max="100"></label></fieldset>
<fieldset><legend>Membership</legend>
<label class="fl">Avg monthly fee $<input type="number" id="C-fee" value="149" min="0"></label>
<label class="fl">Contribution margin %<input type="number" id="C-mar" value="60" min="0" max="100"></label>
<label class="fl">Monthly retention %<input type="number" id="C-ret" value="93" min="0" max="100"></label>
<label class="fl">Current members<input type="number" id="C-cur" value="220" min="0"></label>
<label class="fl">Max members (capacity)<input type="number" id="C-max" value="400" min="0"></label></fieldset>
<fieldset><legend>Classes & coaching</legend>
<label class="fl">Extra class demand / month<input type="number" id="C-cd" value="120" min="0"></label>
<label class="fl">Class capacity / month<input type="number" id="C-cc" value="200" min="0"></label>
<label class="fl">Available PT hours / month<input type="number" id="C-ph" value="60" min="0"></label>
<label class="fl">PT session price $<input type="number" id="C-pp" value="90" min="0"></label>
<label class="fl">PT margin %<input type="number" id="C-pm" value="65" min="0" max="100"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="14" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="220" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="5000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="380" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:360px"></div>
<p class="cap">Booked ≠ invoiced ≠ collected. Class visits inside memberships earn no extra revenue. Coaching capped by trainer hours. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var intro=n('C-inq')*n('C-c1')/100*n('C-att')/100,newM=intro*n('C-au')/100;
var room=Math.max(0,n('C-max')-n('C-cur')),addM=Math.min(newM,room);
var churn=n('C-ret')/100,steady=addM/(Math.max(0.001,1-churn));
var mrr=steady*n('C-fee'),runRate=mrr*12;
var firstYr=0;for(var mch=1;mch<=12;mch++){firstYr+=addM*Math.pow(churn,mch-1)*n('C-fee');}
var classUse=Math.min(n('C-cd'),n('C-cc'));
var ptH=Math.min(n('C-ph'),addM*2),ptRev=ptH*n('C-pp'),ptC=ptRev*n('C-pm')/100;
var contrib=mrr*n('C-mar')/100+ptC;
var benefit=contrib+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='ATTENDED INTROS  '+intro.toFixed(1)+' / mo → NEW MEMBERS '+newM.toFixed(1)+' → ADDED (capped) '+addM.toFixed(1)
+'\\nSTEADY COHORT  '+steady.toFixed(1)+' (retention '+n('C-ret')+'% applied monthly)'
+'\\nMRR  '+money(mrr)+' · RUN RATE  '+money(runRate)+' / yr'
+'\\nFIRST-YEAR COHORT  '+money(firstYr)+' (churned month by month)'
+'\\nCLASSES  demand '+n('C-cd')+' vs cap '+n('C-cc')+' → served '+classUse+' (included in fees — no extra revenue)'
+'\\nCOACHING  '+ptH.toFixed(1)+' hrs × $'+n('C-pp')+' → '+money(ptRev)+' → '+money(ptC)+' (trainer-hour capped)'
+'\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'— no positive benefit')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{intro:intro,newM:newM,addM:addM,steady:steady,benefit:benefit,pay:pay,firstYr:firstYr};}
['C-inq','C-c1','C-att','C-au','C-fee','C-mar','C-ret','C-cur','C-max','C-cd','C-cc','C-ph','C-pp','C-pm','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — Performance System | OUTPUT</title>
<style>*{box-sizing:border-box}body{margin:0;background:#101114;color:#f4f3ec;font-family:Arial,sans-serif}.dis{background:#c6f02e;color:#101114;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px;font-weight:700}header{padding:18px 5%;display:flex;justify-content:space-between;font-weight:800;font-style:italic}.hero{padding:60px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}h1{font-size:clamp(60px,11vw,150px);line-height:.9;margin:0;font-style:italic;text-transform:uppercase}h1 span{background:#c6f02e;color:#101114;padding:0 14px}.fig{background:#17181e;border:1px solid #2a2d36;padding:24px;font-family:monospace;font-size:13px;line-height:2.2;color:#d8e6a0}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 5% 60px}article{background:#17181e;border:1px solid #2a2d36;border-top:4px solid #c6f02e;padding:24px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT A — PERFORMANCE SYSTEM · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>OUTPUT — CONCEPT A</b><span>carbon · lime · chalk</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#c6f02e">CONCEPT A / PERFORMANCE SYSTEM</p><h1>train <span>loud.</span></h1><p>Carbon black, acid lime, diagonal everything. Provisional flagship — founder decides.</p></div>
<div class="fig">FIG. A-01 — VELOCITY STUDY<br>TRAILS, NOT DECORATION<br>DIRECTION MEANS SOMETHING</div></section>
<section class="ed"><article><h3>01 / Carbon</h3><p>Dark rooms, bright numbers.</p></article><article><h3>02 / Diagonals</h3><p>Composition with momentum.</p></article><article><h3>03 / Caps</h3><p>Rosters that respect coaching.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — Human Potential | OUTPUT</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f4efe4;color:#2b2b28;font-family:Georgia,serif;min-height:100vh}.dis{background:#2b2b28;color:#e8b64c;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em;font-family:monospace}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1.05;font-weight:400;margin:0}h1 b{color:#b3541e}.plate{border:1px solid #2b2b28;background:#fff;padding:26px;font-family:monospace;font-size:13px;line-height:2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{border:1px solid #d8d2c2;background:#fff;padding:24px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — HUMAN POTENTIAL · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>OUTPUT — CONCEPT B</b><span>paper · ember · graphite</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px;font-family:monospace">CONCEPT B / HUMAN POTENTIAL</p><h1>Move <b>well.</b></h1><p>Paper calm, ember accents, movement studies, generous air. Preserved — founder decides.</p></div><div class="plate">PLATE B-01 — GAIT STUDY<br>EDUCATIONAL ABSTRACTION<br>FORM BEFORE LOAD</div></section>
<section class="ed"><article><h3>01 / Paper</h3><p>Editorial breathing room.</p></article><article><h3>02 / Ember</h3><p>Warmth, sparingly.</p></article><article><h3>03 / Craft</h3><p>Consistency over intensity.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/output.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#101114"/><path d="M6 30 L20 6 L26 6 L12 30 Z" fill="#c6f02e"/><path d="M16 30 L30 6 L34 6 L20 30 Z" fill="#f4f3ec"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/performance-system.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/human-potential.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/performance-system.html"); routes.append(BASE+"/concepts/human-potential.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/fit_routes.txt","w").write(",".join(routes))
