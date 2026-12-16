#!/usr/bin/env python3
"""Part 4: Strandline booking, desk, membership, calculator + concepts + showcase + write + registries."""
import os, json
def load(p):
    import re
    s=open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_hair_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_hair_part2.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_hair_part3.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

BOOK_JS = r"""
<script>(function(){
var SVC=[
{n:'Signature cut',p:85,m:60,sty:['STY-01','STY-03','STY-04']},
{n:'Restyle / transformation',p:120,m:90,sty:['STY-01','STY-02','STY-04']},
{n:'Single-process color',p:140,m:120,sty:['STY-02','STY-05']},
{n:'Balayage / lived-in blond',p:240,m:180,sty:['STY-02','STY-05']},
{n:'Gloss / toner refresh',p:75,m:45,sty:['STY-02','STY-05','STY-04']},
{n:'Texture / curl shaping',p:95,m:75,sty:['STY-03']},
{n:'Treatment ritual',p:60,m:40,sty:['STY-01','STY-02','STY-03','STY-04','STY-05']},
{n:'Occasion styling',p:110,m:60,sty:['STY-04','STY-01']},
{n:'Fringe trim',p:15,m:15,sty:['STY-01','STY-05']}];
var ADD=[{n:'Finish style',p:25,m:15},{n:'Treatment ritual',p:60,m:40},{n:'Gloss refresh',p:75,m:45}];
var DAYS=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
function seed(str){var h=0;for(var i=0;i<str.length;i++)h=(h*31+str.charCodeAt(i))>>>0;return function(){h=(h*1103515245+12345)>>>0;return h/4294967296;};}
function dayList(){var out=[],d=new Date();for(var i=1;i<=14;i++){var t=new Date(d.getTime()+i*864e5);out.push(t);}return out;}
function fmtD(d){return DAYS[d.getDay()]+' '+(d.getMonth()+1)+'/'+d.getDate();}
function daysOK(sty,d){var map={'STY-01':[2,3,4,5,6],'STY-02':[3,4,5,6,0],'STY-03':[2,3,4,5],'STY-04':[4,5,6,0],'STY-05':[1,2,3,4,5]};return map[sty].includes(d.getDay());}
function slots(dateStr,sty,dur){var rnd=seed(dateStr+sty);var out=[];for(var m=9*60;m+dur<=18*60;m+=15){if(rnd()<0.28)continue;var hh=String(Math.floor(m/60)),mm=String(m%60).padStart(2,'0');out.push(hh+':'+mm);}return out;}
function taken(){try{return JSON.parse(localStorage.getItem('sl-taken')||'[]');}catch(e){return [];}}
function saveTaken(t){try{localStorage.setItem('sl-taken',JSON.stringify(t));}catch(e){}}
var state={svc:0,sty:'',date:'',slot:'',adds:[]};
function renderSty(){var s=SVC[state.svc];var sel=document.getElementById('B-sty');sel.innerHTML='<option value="">No preference</option>'+s.sty.map(function(id){return '<option value="'+id+'">'+id+'</option>';}).join('');}
function renderDays(){var ds=dayList();var sel=document.getElementById('B-day');sel.innerHTML=ds.map(function(d){return '<option value="'+d.toDateString()+'">'+fmtD(d)+'</option>';}).join('');state.date=sel.value;}
function renderSlots(){var box=document.getElementById('B-slots');var dur=SVC[state.svc].m+state.adds.reduce(function(a,i){return a+ADD[i].m;},0);
var stys=state.sty?[state.sty]:SVC[state.svc].sty;var html='';
stys.forEach(function(st){if(!daysOK(st,new Date(state.date))){html+='<p class="cap">'+st+' — not in this (fictional) day</p>';return;}
var tk=taken().filter(function(t){return t.d===state.date&&t.s===st;}).map(function(t){return t.t;});
var sl=slots(state.date,st,dur).filter(function(t){return !tk.includes(t);});
html+='<fieldset><legend>'+st+' · '+dur+' min</legend><div class="pills" data-st="'+st+'">'+(sl.length?sl.slice(0,16).map(function(t){return '<button type="button" data-t="'+t+'">'+t+'</button>';}).join(''):'<span class="cap">No open slots — try another day (illustrative scarcity is real here, not pressure).</span>')+'</div></fieldset>';});
box.innerHTML=html;
box.querySelectorAll('button').forEach(function(b){b.onclick=function(){state.slot=b.dataset.t;state.sty=b.closest('fieldset').querySelector('.pills').dataset.st;
box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});review();};});
if(state.slot){var keep=box.querySelector('button[data-t="'+state.slot+'"]');if(keep){keep.setAttribute('aria-pressed','true');}else{state.slot='';}review();}}
function totals(){var s=SVC[state.svc];var p=s.p,m=s.m;state.adds.forEach(function(i){p+=ADD[i].p;m+=ADD[i].m;});return{p:p,m:m};}
function review(){var t=totals();document.getElementById('B-sum').textContent='SERVICE  '+SVC[state.svc].n+'\nSTYLIST  '+(state.sty||'first available (fictional)')+'\nDAY  '+state.date+'\nTIME  '+(state.slot||'— pick a slot above —')+'\nDURATION  '+t.m+' min · TOTAL  $'+t.p+' (illustrative)\n\nSynthetic — nothing is booked, charged or sent.';}
function init(){var svc=document.getElementById('B-svc');svc.innerHTML=SVC.map(function(s,i){return '<option value="'+i+'">'+s.n+' — '+s.m+' min · $'+s.p+'</option>';}).join('');
svc.onchange=function(){state.svc=+svc.value;state.slot='';renderSty();renderSlots();review();};
document.getElementById('B-sty').onchange=function(e){state.sty=e.target.value;state.slot='';renderSlots();review();};
document.getElementById('B-day').onchange=function(e){state.date=e.target.value;state.slot='';renderSlots();review();};
document.querySelectorAll('#B-adds input').forEach(function(c){c.onchange=function(){state.adds=[...document.querySelectorAll('#B-adds input:checked')].map(function(x){return +x.value;});renderSlots();};});
document.getElementById('B-confirm').onclick=function(){if(!state.slot){document.getElementById('B-done').innerHTML='<div class="alert-note">Pick a time slot first — the desk prevents double-booking, so taken times never appear.</div>';return;}
var tk=taken();if(tk.some(function(t){return t.d===state.date&&t.s===state.sty&&t.t===state.slot;})){document.getElementById('B-done').innerHTML='<div class="alert-note">That slot just filled (simulated conflict) — pick another time.</div>';renderSlots();return;}
var ref='SL-'+(1000+Math.floor(seed(state.date+state.slot+state.sty)()*9000));var t=totals();
tk.push({d:state.date,s:state.sty||SVC[state.svc].sty[0],t:state.slot,ref:ref,svc:SVC[state.svc].n,p:t.p,m:t.m,st:'Requested'});saveTaken(tk);
document.getElementById('B-done').innerHTML='<div class="alert-ok">Synthetic confirmation <b>'+ref+'</b> — '+SVC[state.svc].n+', '+state.date+' '+state.slot+' ('+(state.sty||'first available')+'), $'+t.p+'. Nothing was charged or sent. <button class="btn line" type="button" id="B-cancel">Cancel this booking</button></div>';
document.getElementById('B-cancel').onclick=function(){saveTaken(taken().filter(function(t){return t.ref!==ref;}));document.getElementById('B-done').innerHTML='<div class="alert-note">Booking '+ref+' cancelled (simulation). The slot is open again.</div>';renderSlots();};review();};
document.getElementById('B-reset').onclick=function(){state={svc:0,sty:'',date:document.getElementById('B-day').value,slot:'',adds:[]};document.querySelectorAll('#B-adds input').forEach(function(x){x.checked=false;});svc.value='0';renderSty();renderSlots();review();document.getElementById('B-done').innerHTML='';};
var q=(location.search.match(/sty=(STY-\d\d)/)||[])[1];renderSty();renderDays();if(q){state.sty=q;document.getElementById('B-sty').value=q;}renderSlots();review();
window.__book={state:function(){return state;},slots:slots,taken:taken,SVC:SVC};}
init();})();
</script>"""

page("booking","Appointment engine","Service, stylist, day and duration-aware time selection with conflict prevention and synthetic confirmation.",
f"""<section class="spread"><div class="wrap"><p class="kick">Signature · the appointment engine</p><h1>Take a <em>chair.</em></h1>
<p class="lede">Deterministic fictional availability for the next 14 days. Duration-aware slots, stylist days, conflict prevention, review and synthetic confirmation with cancellation. No payment, no data leaves the page.</p></div></section>
<section class="spread"><div class="wrap"><div class="ed2"><form class="sim" id="bookForm" onsubmit="return false">
<label class="fl">Service<select id="B-svc"></select></label>
<label class="fl">Stylist<select id="B-sty"></select></label>
<label class="fl">Day<select id="B-day"></select></label>
<fieldset id="B-adds"><legend>Illustrative additions</legend><label style="font-size:13px"><input type="checkbox" value="0"> Finish style +$25 · 15 min</label><label style="font-size:13px"><input type="checkbox" value="1"> Treatment ritual +$60 · 40 min</label><label style="font-size:13px"><input type="checkbox" value="2"> Gloss refresh +$75 · 45 min</label></fieldset>
<div class="ticket" id="B-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn verm" type="button" id="B-confirm">Confirm synthetic booking</button><button class="btn line" type="button" id="B-reset">Reset</button></div>
<div id="B-done" aria-live="polite"></div></form>
<div><h2>Open slots</h2><div id="B-slots" style="display:grid;gap:12px"></div>
<p class="cap">Taken times never render — double-booking is prevented, not warned about. Stylist days are fictional (e.g. STY-03 Tue–Fri).</p></div></div></div></section>{BOOK_JS}""")

# ---------- DESK ----------
page("desk","Salon operations desk","The business side: day schedule, seven-stage pipeline, waitlist, cancellations, rebooking and reset — all simulated.",
"""<section class="spread"><div class="wrap"><p class="kick">Signature · operations (simulation)</p><h1>One counter, <em>two sides.</em></h1>
<p class="lede">Bookings confirmed in the engine appear here (same fictional system). Advance statuses, manage the waitlist, cancel and rebook — then reset the day.</p>
<div class="fbtns"><button class="btn" id="K-seed">Load example day</button><button class="btn line" id="K-reset">Reset desk</button></div></div></section>
<section class="spread"><div class="wrap"><div class="board"><div><h2>Today's book</h2><div id="K-board" style="display:grid;gap:10px"></div></div>
<div><h2>Waitlist (fictional)</h2><form class="sim" id="K-wl" onsubmit="return false"><label class="fl">Name (fictional)<input type="text" id="K-wn" maxlength="40" placeholder="e.g. Alex Rivera"></label>
<label class="fl">Preference<select id="K-wp"><option>Any chair, any time</option><option>STY-02 color</option><option>Saturday morning</option></select></label>
<div class="fbtns"><button class="btn verm" type="button" id="K-wadd">Add to waitlist</button></div></form><div id="K-wlist" style="display:grid;gap:8px;margin-top:12px"></div></div></div></div></section>
<script>(function(){var stages=['Requested','Reviewed','Confirmed simulation','Checked in simulation','In service simulation','Completed simulation','Follow-up'];
function all(){var t=[];try{t=JSON.parse(localStorage.getItem('sl-taken')||'[]');}catch(e){}return t;}
function save(t){try{localStorage.setItem('sl-taken',JSON.stringify(t));}catch(e){}}
function seed(){var t=all();if(t.length)return;var ds=new Date(Date.now()+864e5).toDateString();
t.push({d:ds,s:'STY-01',t:'09:00',ref:'SL-1101',svc:'Signature cut',p:85,m:60,st:'Confirmed simulation'});
t.push({d:ds,s:'',t:'',ref:'SL-1102',svc:'Balayage / lived-in blond',p:240,m:180,st:'Requested'});
t.push({d:ds,s:'STY-03',t:'13:00',ref:'SL-1103',svc:'Texture / curl shaping',p:95,m:75,st:'Reviewed'});save(t);}
function render(){var t=all();var b=document.getElementById('K-board');
if(!t.length){b.innerHTML='<div class="card"><h3>Empty book</h3><p>Confirm a booking in the engine or load the example day. Missing service, stylist or time is flagged, never assumed.</p></div>';return;}
b.innerHTML=t.map(function(r){var miss=[];if(!r.svc)miss.push('service');if(!r.s)miss.push('stylist');if(!r.t)miss.push('time');
return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+' · '+r.svc+'</h3><p>'+(r.s||'<b style="color:#9c260c">stylist missing</b>')+' · '+(r.d||'day missing')+' '+(r.t||'')+' · $'+r.p+' · '+r.m+' min'+(miss.length?'<br><b style="color:#9c260c">Missing: '+miss.join(', ')+'</b>':'')+'</p>'
+'<label class="fl">Status<select data-st>'+stages.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-cancel>Cancel</button><button class="btn line" type="button" data-rebook>Rebook prep</button></div></div>';}).join('');
b.querySelectorAll('.card').forEach(function(c){var ref=c.dataset.ref;
c.querySelector('[data-st]').onchange=function(e){var t=all();t.filter(function(x){return x.ref===ref;})[0].st=e.target.value;save(t);};
c.querySelector('[data-cancel]').onclick=function(){save(all().filter(function(x){return x.ref!==ref;}));render();};
c.querySelector('[data-rebook]').onclick=function(){var t=all();var r=t.filter(function(x){return x.ref===ref;})[0];r.st='Follow-up';save(t);render();};});}
var wl=[];function renderWl(){var d=document.getElementById('K-wlist');d.innerHTML=wl.length?wl.map(function(w,i){return '<div class="card"><h3>'+w.n+'</h3><p>'+w.p+'</p><div class="fbtns"><button class="btn line" type="button" data-i="'+i+'">Seat (removes)</button></div></div>';}).join(''):'<p class="cap">Waitlist empty.</p>';
d.querySelectorAll('button').forEach(function(b){b.onclick=function(){wl.splice(+b.dataset.i,1);renderWl();};});}
document.getElementById('K-seed').onclick=function(){seed();render();};
document.getElementById('K-reset').onclick=function(){save([]);wl=[];render();renderWl();};
document.getElementById('K-wadd').onclick=function(){var n=document.getElementById('K-wn').value||'Unnamed guest (fictional)';wl.unshift({n:n,p:document.getElementById('K-wp').value});renderWl();};
render();renderWl();window.__desk={render:render,all:all,seed:seed};})();</script>""")

# ---------- MEMBERSHIP ----------
page("membership","Membership & maintenance","Illustrative maintenance rhythms, a rebooking planner and fictional loyalty — no pressure, no subscriptions.",
"""<section class="spread"><div class="wrap"><p class="kick">Membership · fictional rhythms</p><h1>Keep it <em>honest.</em></h1>
<p class="lede">Maintenance only when wanted. Three illustrative rhythms, a visits-per-year planner and a fictional loyalty stamp — no subscriptions, no scarcity, no charges.</p></div></section>
<section class="spread"><div class="wrap"><div class="ed3">
<div><p class="no">Rhythm 01</p><h3>Cut quarterly</h3><p>Four precision cuts a year with fringe trims between. For shapes that grow out gracefully.</p></div>
<div><p class="no">Rhythm 02</p><h3>Color maintained</h3><p>Two full color visits plus gloss refreshes — tone kept true without over-processing.</p></div>
<div><p class="no">Rhythm 03</p><h3>Texture seasonal</h3><p>Seasonal shaping with treatment rituals; routine tuned to weather and length.</p></div></div></div></section>
<section class="spread"><div class="wrap"><div class="ed2"><form class="sim" onsubmit="return false"><fieldset><legend>Rebooking planner (illustrative)</legend>
<label class="fl">Visits per year<input type="number" id="M-n" value="4" min="0" max="24"></label>
<label class="fl">Illustrative average visit $<input type="number" id="M-v" value="110" min="0"></label>
<div class="data" id="M-out" aria-live="polite"></div></fieldset></form>
<div class="card verm-top"><h3>Fictional loyalty</h3><p>Every fourth fictional visit earns a finish style on the house — tracked on a paper-style card in the page. Illustrative only; nothing enrolls you anywhere.</p><div class="pills" id="M-stamps" role="group" aria-label="Loyalty stamps"><button aria-pressed="false">1</button><button aria-pressed="false">2</button><button aria-pressed="false">3</button><button aria-pressed="false">4 ♥</button></div><p class="cap" id="M-note">Tap visits as they (don't) happen.</p></div></div></div></section>
<script>(function(){function calc(){var n=+document.getElementById('M-n').value||0,v=+document.getElementById('M-v').value||0;
document.getElementById('M-out').textContent='VISITS/YR  '+n+'\\nILLUSTRATIVE SPEND  $'+(n*v)+' / yr  ($'+(v)+' × '+n+')\\nRHYTHM  '+(n===0?'no routine — entirely fine':n<=2?'low maintenance':n<=6?'steady rhythm':'atelier regular (fictional)');}
document.getElementById('M-n').oninput=calc;document.getElementById('M-v').oninput=calc;calc();
document.getElementById('M-stamps').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var on=b.getAttribute('aria-pressed')==='true';b.setAttribute('aria-pressed',String(!on));
var n=document.querySelectorAll('#M-stamps button[aria-pressed="true"]').length;
document.getElementById('M-note').textContent=n>=4?'Four stamps — a fictional finish style is yours. Nothing to redeem, nowhere to redeem it.':n+' stamp(s) — fictional card, page only.';});})();</script>""")

# ---------- CALCULATOR ----------
page("calculator","Salon business-value calculator","Capacity-capped, attendance-honest salon economics with rebooking and product math shown openly.",
"""<section class="spread"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count chairs, <em>not clicks.</em></h1>
<p class="lede">Extra demand means nothing without hours to seat it. This model caps completions by stylist capacity, counts only attended visits as revenue and keeps repeat visits from doubling the base.</p></div></section>
<section class="spread"><div class="wrap"><div class="ed2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="80" min="0"></label>
<label class="fl">Inquiry → booking %<input type="number" id="C-c1" value="40" min="0" max="100"></label>
<label class="fl">Appointment attendance %<input type="number" id="C-att" value="88" min="0" max="100"></label>
<label class="fl">Average completed visit $<input type="number" id="C-val" value="110" min="0"></label>
<label class="fl">Service contribution margin %<input type="number" id="C-mar" value="55" min="0" max="100"></label></fieldset>
<fieldset><legend>Capacity</legend>
<label class="fl">Available stylist hours / month<input type="number" id="C-ah" value="120" min="0"></label>
<label class="fl">Already occupied hours / month<input type="number" id="C-oh" value="70" min="0"></label>
<label class="fl">Average service duration (min)<input type="number" id="C-dur" value="60" min="1"></label></fieldset>
<fieldset><legend>Repeat & product</legend>
<label class="fl">Rebooking opportunities % of completed<input type="number" id="C-re" value="30" min="0" max="100"></label>
<label class="fl">Return rate %<input type="number" id="C-rr" value="60" min="0" max="100"></label>
<label class="fl">Average return visit $<input type="number" id="C-rv" value="95" min="0"></label>
<label class="fl">Product attach %<input type="number" id="C-pa" value="20" min="0" max="100"></label>
<label class="fl">Product contribution $ per attach<input type="number" id="C-pc" value="12" min="0"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="12" min="0"></label>
<label class="fl">Actual avoidable expenses $/mo<input type="number" id="C-av" value="150" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="3000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="280" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:340px"></div>
<p class="cap">Booked ≠ collected: attendance separates them. Recovered admin hours are hours, not cash. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var booked=n('C-inq')*n('C-c1')/100,att=booked*n('C-att')/100;
var freeHrs=Math.max(0,n('C-ah')-n('C-oh')),capSlots=n('C-dur')>0?freeHrs*60/n('C-dur'):0;
var done=Math.min(att,capSlots);
var rev=done*n('C-val'),contrib=rev*n('C-mar')/100;
var rebook=done*n('C-re')/100*n('C-rr')/100,revR=rebook*n('C-rv'),contribR=revR*n('C-mar')/100;
var prod=done*n('C-pa')/100*n('C-pc');
var benefit=contrib+contribR+prod+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='BOOKED  '+booked.toFixed(1)+' / mo  → ATTENDED '+att.toFixed(1)+' (no-shows excluded)'
+'\\nCAPACITY  '+freeHrs+' free hrs → '+capSlots.toFixed(1)+' sittings → COMPLETED '+done.toFixed(1)+' / mo'
+'\\nSERVICE REVENUE  '+money(rev)+' · CONTRIBUTION '+money(contrib)
+'\\nREPEAT (subset, not double-counted)  '+rebook.toFixed(1)+' returns → '+money(revR)+' → '+money(contribR)
+'\\nPRODUCT  '+money(prod)+' / mo\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nDAILY  '+money(benefit/30)+' · ANNUAL  conservative '+money(benefit*12*.8)+' · base '+money(benefit*12)+' · optimistic '+money(benefit*12*1.2)
+'\\nBREAK-EVEN  '+(benefit>0?money(n('C-mo'))+' covered + setup in '+pay.toFixed(1)+' mo':'— no positive benefit')+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'—')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{booked:booked,done:done,benefit:benefit,pay:pay};}
['C-inq','C-c1','C-att','C-val','C-mar','C-ah','C-oh','C-dur','C-re','C-rr','C-rv','C-pa','C-pc','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — The Editorial | Strandline</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f5efe3;color:#16130e;font-family:Georgia,serif}.dis{background:#16130e;color:#e9e0cd;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px}.dis b{color:#ff5a2a}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:2px solid #16130e;font-family:monospace;font-size:12px}.hero{padding:60px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:end}h1{font-size:clamp(56px,10vw,140px);line-height:.9;text-transform:uppercase;margin:0}h1 em{color:#c93312}.frame{border:2px solid #16130e;width:100%}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:2px solid #16130e;margin:0 5% 60px}article{padding:24px;border-right:1px solid #16130e;background:#fffdf6}article:last-child{border:0}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}article{border-right:0;border-bottom:1px solid #16130e}}</style></head><body>
<div class="dis">CONCEPT A — THE EDITORIAL · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>STRANDLINE — CONCEPT A</b><span>paper · ink · vermilion</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#c93312">CONCEPT A / THE EDITORIAL</p><h1>Hair,<br><em>edited.</em></h1><p>Magazine spreads, oversized serif, asymmetric crops, vermilion reserved for the moments that matter. Provisional flagship — founder decides.</p></div>
<div><div style="background:#16130e;color:#f5efe3;font-family:monospace;padding:20px;font-size:13px;line-height:2">FIG. A-01 — COVER STUDY<br>———————<br>ARCHED NO / SHARP CROP YES<br>VERMILION ≤ 10% OF FRAME</div></div></section>
<section class="ed"><article><h3>01 / Oversize</h3><p>Headlines at poster scale; never clipped, never timid.</p></article><article><h3>02 / Asymmetry</h3><p>Offset grids, folio furniture, ruled doubles.</p></article><article><h3>03 / Restraint</h3><p>One accent. Photography does the talking.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — Future Form | Strandline</title>
<style>*{box-sizing:border-box}body{margin:0;background:linear-gradient(160deg,#e8e4ef,#cfc9dd 60%,#2b2b30);color:#232228;font-family:Helvetica,Arial,sans-serif;min-height:100vh}.dis{background:#232228;color:#cfc9dd;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1;font-weight:200;margin:0}h1 b{background:linear-gradient(90deg,#8f8b9c,#f4f2f8,#8f8b9c);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:800}.orb{width:min(100%,420px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f4f2f8,#b9b3c9 45%,#6f6a7d 75%,#2b2b30);box-shadow:0 30px 80px #2b2b3055;margin:auto}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{background:#ffffff88;backdrop-filter:blur(8px);border:1px solid #ffffffaa;padding:24px;border-radius:14px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — FUTURE FORM · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>STRANDLINE — CONCEPT B</b><span>chrome · lilac · graphite</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px">CONCEPT B / FUTURE FORM</p><h1>Sculpted <b>light.</b></h1><p>Brushed chrome, soft lilac, sculptural hair, restrained futurism. Preserved — founder decides.</p></div><div class="orb" role="img" aria-label="Conceptual chrome orb suggesting sculptural hair form"></div></section>
<section class="ed"><article><h3>01 / Chrome</h3><p>Metallic gradients, soft reflections.</p></article><article><h3>02 / Sculpture</h3><p>Hair as form, light as material.</p></article><article><h3>03 / Calm tech</h3><p>Motion earns its place or ships without it.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/strandline.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#16130e"/><text x="20" y="29" font-family="Georgia" font-size="24" font-weight="bold" text-anchor="middle" fill="#f5efe3">S</text><rect x="8" y="32" width="24" height="3" fill="#c93312"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/the-editorial.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/future-form.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/the-editorial.html"); routes.append(BASE+"/concepts/future-form.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/hair_routes.txt","w").write(",".join(routes))
