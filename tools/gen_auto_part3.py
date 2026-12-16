#!/usr/bin/env python3
"""Part 3: Bore & Stroke appointment, estimate, management, calculator + concepts + showcase + write."""
import os
def load(p):
    import re
    s = open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_auto_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_auto_part2.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

APPT_JS = r"""
<script>(function(){
var SVC=[{n:'Maintenance visit',m:60},{n:'Brake inspection',m:60},{n:'Diagnostic visit',m:90},{n:'Pre-purchase inspection',m:120},{n:'Repair (estimate first)',m:90},{n:'Tires / alignment',m:90},{n:'AC performance check',m:60}];
var state={svc:0,date:'',slot:'',danger:false};
function days(){var out=[],d=new Date();for(var i=1;i<=14;i++){out.push(new Date(d.getTime()+i*864e5));}return out;}
function slots(ds,dur){var seed=0;for(var i=0;i<ds.length;i++)seed=(seed*31+ds.charCodeAt(i))>>>0;
var out=[];for(var m=8*60;m+dur<=17*60;m+=30){seed=(seed*1103515245+12345)>>>0;if(seed%100<30)continue;
out.push(String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0'));return out;}}
function taken(){try{return JSON.parse(localStorage.getItem('bs-taken')||'[]');}catch(e){return[];}}
function save(t){try{localStorage.setItem('bs-taken',JSON.stringify(t));}catch(e){}}
function renderDays(){var sel=document.getElementById('A-day');sel.innerHTML=days().map(function(d){return '<option value="'+d.toDateString()+'">'+d.toDateString()+'</option>';}).join('');state.date=sel.value;}
function renderSlots(){var box=document.getElementById('A-slots');var dur=SVC[state.svc].m;
var tk=taken().filter(function(t){return t.d===state.date;}).map(function(t){return t.t;});
var sl=slots(state.date,dur).filter(function(t){return tk.indexOf(t)<0;});
box.innerHTML='<fieldset><legend>Open times · '+dur+' min</legend><div class="pills">'+(sl.length?sl.slice(0,12).map(function(t){return '<button type="button" data-t="'+t+'">'+t+'</button>';}).join(''):'<span class="cap">No open times — try another day.</span>')+'</div></fieldset>';
box.querySelectorAll('button').forEach(function(b){b.onclick=function(){state.slot=b.dataset.t;
box.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});review();};});
if(state.slot){var k=box.querySelector('button[data-t="'+state.slot+'"]');if(k)k.setAttribute('aria-pressed','true');else state.slot='';}review();}
function review(){var s='SERVICE  '+SVC[state.svc].n+'\nDAY  '+state.date+'\nTIME  '+(state.slot||'— pick a time —')+'\n';
s+='VEHICLE  '+(document.getElementById('A-veh').value||'—')+'\nCONCERN  '+(document.getElementById('A-con').value||'—')+'\nDROP-OFF  '+document.getElementById('A-drop').value+' · TRANSPORT  '+document.getElementById('A-tran').value+'\n';
if(state.danger)s+='SAFETY FLAG — see guidance above. No diagnosis is made here.\n';
s+='\nSynthetic — nothing is booked, dispatched or sent.';
document.getElementById('A-sum').textContent=s;}
function init(){
var svc=document.getElementById('A-svc');svc.innerHTML=SVC.map(function(s,i){return '<option value="'+i+'">'+s.n+' — '+s.m+' min</option>';}).join('');
svc.onchange=function(){state.svc=+svc.value;state.slot='';renderSlots();};
document.getElementById('A-day').onchange=function(e){state.date=e.target.value;state.slot='';renderSlots();};
['A-veh','A-con','A-drop','A-tran'].forEach(function(id){document.getElementById(id).addEventListener('input',review);});
document.getElementById('A-safe').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
if(b.dataset.k==='none'){state.danger=false;}else{state.danger=!state.danger;}
document.querySelectorAll('#A-safe button').forEach(function(x){var on=x.dataset.k==='none'?!state.danger:x.dataset.k!=='none'&&state.danger;x.setAttribute('aria-pressed',String(on));});
document.getElementById('A-alert').innerHTML=state.danger?'<div class="alert-danger" role="alert"><b>Do not keep driving a vehicle you suspect is unsafe.</b><br>· Smoke or fire: stop safely, shut down, call <b>911</b>.<br>· Brake failure, steering loss, major leak: stop safely and call for professional help / towing.<br>· This page never diagnoses faults and never clears a vehicle as safe to drive.</div>':'';
review();});
document.getElementById('A-confirm').onclick=function(){
if(!state.slot){document.getElementById('A-done').innerHTML='<div class="alert-note">Pick a time first.</div>';return;}
if(!document.getElementById('A-veh').value||!document.getElementById('A-con').value){document.getElementById('A-done').innerHTML='<div class="alert-note">Add the fictional vehicle and a short concern description — the desk flags anything missing.</div>';}
var tk=taken();if(tk.some(function(t){return t.d===state.date&&t.t===state.slot;})){document.getElementById('A-done').innerHTML='<div class="alert-note">That time just filled (simulation) — pick another.</div>';renderSlots();return;}
var ref='RO-'+(1000+Math.floor(Math.random()*9000));var dur=SVC[state.svc].m;
tk.push({d:state.date,t:state.slot,ref:ref,svc:SVC[state.svc].n,veh:document.getElementById('A-veh').value||'unspecified',con:document.getElementById('A-con').value||'—',st:'New',danger:state.danger});save(tk);
document.getElementById('A-done').innerHTML='<div class="alert-ok">Synthetic request <b>'+ref+'</b> filed locally. A real shop would confirm by phone (example). Nothing was sent. <button class="btn line" type="button" id="A-cancel">Cancel request</button></div>';
document.getElementById('A-cancel').onclick=function(){save(taken().filter(function(t){return t.ref!==ref;}));document.getElementById('A-done').innerHTML='<div class="alert-note">Request '+ref+' cancelled (simulation).</div>';renderSlots();};review();};
document.getElementById('A-reset').onclick=function(){state={svc:0,date:document.getElementById('A-day').value,slot:'',danger:false};svc.value='0';document.getElementById('A-veh').value='';document.getElementById('A-con').value='';document.getElementById('A-done').innerHTML='';document.getElementById('A-alert').innerHTML='';document.querySelectorAll('#A-safe button').forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.k==='none'));});renderSlots();};
renderDays();renderSlots();
window.__appt={state:function(){return state;},slots:slots,taken:taken};}
init();})();
</script>"""

page("appointment","Service appointment planner",
 "A guided intake with conservative safety escalation for smoke, fire, brake failure or steering loss — synthetic from end to end.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · intake</p><h1>Describe it <em>plainly.</em></h1>
<p class="lede">Vehicle, service, concern, day, time, drop-off — then review and a synthetic request with cancellation. Danger signs escalate immediately; this page never diagnoses and never clears a vehicle as safe.</p></div></section>
<section class="block"><div class="wrap"><form class="sim" id="apForm" onsubmit="return false">
<fieldset><legend>Step 1 — Safety check</legend><div class="pills" id="A-safe" role="group" aria-label="Danger signs">
<button type="button" data-k="smoke" aria-pressed="false">Smoke / fire / burning smell</button><button type="button" data-k="brake" aria-pressed="false">Brake failure signs</button><button type="button" data-k="steer" aria-pressed="false">Steering loss / looseness</button><button type="button" data-k="none" aria-pressed="true">None of these</button></div>
<div id="A-alert" style="margin-top:12px"></div></fieldset>
<fieldset><legend>Step 2 — Vehicle & service</legend>
<label class="fl">Fictional vehicle<input type="text" id="A-veh" maxlength="60" placeholder="e.g. 2018 midsize sedan (fictional)"></label>
<label class="fl">Service<select id="A-svc"></select></label>
<label class="fl">Concern in plain words<input type="text" id="A-con" maxlength="140" placeholder="e.g. squeal when braking cold"></label>
<label class="fl">Drop-off<select id="A-drop"><option>Drop off morning</option><option>Wait on site (example)</option><option>Afternoon drop</option></select></label>
<label class="fl">Transport preference<select id="A-tran"><option>Ride / shuttle (example)</option><option>Loaner inquiry (example)</option><option>Arrange own transport</option></select></label></fieldset>
<fieldset><legend>Step 3 — Day & time</legend><label class="fl">Day<select id="A-day"></select></label>
<div id="A-slots" style="display:grid;gap:10px"></div></fieldset>
<div class="ticket" id="A-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn org" type="button" id="A-confirm">File synthetic request</button><button class="btn line" type="button" id="A-reset">Reset</button></div>
<div id="A-done" aria-live="polite"></div></form></div></section>""" + APPT_JS)

# ---------- ESTIMATE ----------
EST_JS = r"""
<script>(function(){
var LINES=[{op:'Front pad replacement (example)',p:120,l:180},{op:'Rotor resurface-or-replace allowance',p:140,l:120},{op:'Brake fluid service',p:40,l:60},{op:'Cabin filter',p:25,l:15},{op:'Diagnostic labor (1 hr)',p:0,l:150}];
var FEE=18;
function row(i,st,price,lab){return {i:i,st:st,price:price,lab:lab};}
var sel=LINES.map(function(_,i){return true;});
function render(){var box=document.getElementById('E-lines');
box.innerHTML=LINES.map(function(L,i){var on=sel[i];
return '<div class="card" data-i="'+i+'"><h3>'+L.op+'</h3><p>Parts $'+L.p+' · Labor $'+L.l+'</p><div class="fbtns"><button class="btn line" type="button" data-a="'+(on?'decline':'approve')+'">'+(on?'Decline this line':'Approve this line')+'</button></div></div>';}).join('');
box.querySelectorAll('button').forEach(function(b){b.onclick=function(){var i=+b.closest('.card').dataset.i;sel[i]=!sel[i];render();};});
var t=totals();
document.getElementById('E-sum').textContent='APPROVED LINES  '+t.n+' / '+LINES.length+'\nPARTS  $'+t.p+'\nLABOR  $'+t.l+'\nSHOP FEE  $'+FEE+'\nTOTAL (illustrative)  $'+(t.p+t.l+FEE)+'\n\nAuthorizing here is fictional — no contract, no charge.';
document.getElementById('E-state').textContent='Estimate state: '+t.state;}
function totals(){var p=0,l=0,n=0;LINES.forEach(function(L,i){if(sel[i]){p+=L.p;l+=L.l;n++;}});
var state=n===LINES.length?'fully approved':n===0?'all declined':'partially approved ('+n+' of '+LINES.length+')';
return{p:p,l:l,n:n,state:state};}
document.getElementById('E-auth').onclick=function(){var t=totals();
try{var es=JSON.parse(localStorage.getItem('bs-est')||'[]');es.push({ref:'ES-'+Date.now()%100000,lines:t.n,total:t.p+t.l+FEE,state:t.state,at:new Date().toDateString()});localStorage.setItem('bs-est',JSON.stringify(es));}catch(e){}
document.getElementById('E-done').innerHTML='<div class="alert-ok">Recorded as <b>'+t.state+'</b> (simulation). The desk reads the same record. <button class="btn line" type="button" id="E-reset2">Start over</button></div>';
document.getElementById('E-reset2').onclick=function(){sel=LINES.map(function(){return true;});render();document.getElementById('E-done').innerHTML='';};};
document.getElementById('E-reset').onclick=function(){sel=LINES.map(function(){return true;});render();document.getElementById('E-done').innerHTML='';};
render();window.__est={totals:totals,sel:function(){return sel;}};})();
</script>"""
page("estimate","Transparent estimate review",
 "Deterministic fictional line items with separable parts and labor, approve-or-decline controls, reconciling totals and a human-review state.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the estimate</p><h1>Every line, <em>your call.</em></h1>
<p class="lede">Example operations with illustrative parts and labor. Approve all, some or none; the total always reconciles; authorization stays fictional. No pressure tactics, no binding anything.</p></div></section>
<section class="block"><div class="wrap"><div class="sysgrid"><div><div id="E-lines" style="display:grid;gap:10px"></div>
<div class="fbtns"><button class="btn org" type="button" id="E-auth">Record authorization state</button><button class="btn line" type="button" id="E-reset">Reset lines</button></div>
<div id="E-done" aria-live="polite" style="margin-top:10px"></div></div>
<div><div class="data" id="E-sum" aria-live="polite"></div>
<p class="cap" id="E-state" style="margin-top:10px"></p>
<p style="font-size:14px;color:#4a4436">Example prices are fictional and illustrative — never quotes. Declined lines simply stay out of the total; the desk sees the same record.</p></div></div></div></section>""" + EST_JS)

# ---------- MANAGEMENT ----------
MGT_JS = r"""
<script>(function(){
var STAGES=['New','Reviewed','Scheduled','Checked in','Inspection','Estimate','Authorized','In repair','Quality review','Pickup ready','Completed'];
function all(){try{return JSON.parse(localStorage.getItem('bs-taken')||'[]');}catch(e){return[];}}
function save(t){try{localStorage.setItem('bs-taken',JSON.stringify(t));}catch(e){}}
function ests(){try{return JSON.parse(localStorage.getItem('bs-est')||'[]');}catch(e){return[];}}
function seed(){var t=all();if(t.length)return;var ds=new Date(Date.now()+864e5).toDateString();
t.push({d:ds,t:'08:00',ref:'RO-2101',svc:'Brake inspection',veh:'2018 sedan (fictional)',con:'squeal when cold',st:'Inspection'});
t.push({d:ds,t:'',ref:'RO-2102',svc:'',veh:'',con:'',st:'New'});
t.push({d:ds,t:'10:30',ref:'RO-2103',svc:'Diagnostic visit',veh:'2016 wagon (fictional)',con:'light on, runs fine',st:'Reviewed'});save(t);}
function render(){var t=all();var b=document.getElementById('G-board');
if(!t.length){b.innerHTML='<div class="card"><h3>Empty rack</h3><p>File an appointment or load the example day. Missing service, vehicle or time is flagged, never assumed.</p></div>';return;}
b.innerHTML=t.map(function(r){var miss=[];if(!r.svc)miss.push('service');if(!r.veh)miss.push('vehicle');if(!r.t)miss.push('time');
var adv=r.st==='New'?'needs advisor review':r.st==='Estimate'?'awaiting customer decision':r.st==='Authorized'?'cleared for repair':'in flow';
return '<div class="card" data-ref="'+r.ref+'"><h3>'+r.ref+' · '+(r.svc||'unspecified')+'</h3><p>'+(r.veh||'<b style="color:#a53f0e">vehicle missing</b>')+' · '+(r.d||'')+' '+(r.t||'')+(miss.length?'<br><b style="color:#a53f0e">Missing: '+miss.join(', ')+'</b>':'')+'<br><span class="cap">Status: '+r.st+' · '+adv+'</span></p>'
+'<label class="fl">Stage<select data-st>'+STAGES.map(function(s){return '<option'+(s===r.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-cancel>Cancel</button><button class="btn line" type="button" data-next>Advance</button></div></div>';}).join('');
b.querySelectorAll('.card').forEach(function(c){var ref=c.dataset.ref;
function get(){return all().filter(function(x){return x.ref===ref;})[0];}
c.querySelector('[data-st]').onchange=function(e){var t=all();get2(t,ref).st=e.target.value;save(t);render();};
function get2(t,rf){return t.filter(function(x){return x.ref===rf;})[0];}
c.querySelector('[data-cancel]').onclick=function(){save(all().filter(function(x){return x.ref!==ref;}));render();};
c.querySelector('[data-next]').onclick=function(){var t=all();var r=t.filter(function(x){return x.ref===ref;})[0];var i=STAGES.indexOf(r.st);if(i<STAGES.length-1){r.st=STAGES[i+1];save(t);render();}};});}
function renderEst(){var d=document.getElementById('G-ests');var e=ests();
d.innerHTML=e.length?e.map(function(x){return '<div class="card"><h3>'+x.ref+' · $'+x.total+'</h3><p>'+x.lines+' lines · '+x.state+' · '+x.at+'</p></div>';}).join(''):'<p class="cap">No estimate records yet — record one on the estimate page.</p>';}
document.getElementById('G-seed').onclick=function(){seed();render();};
document.getElementById('G-reset').onclick=function(){save([]);try{localStorage.removeItem('bs-est');}catch(e){}render();renderEst();};
render();renderEst();window.__desk={render:render,all:all,seed:seed};})();
</script>"""
page("management","Repair management demonstration",
 "The business side: advisor review, staged repair orders, estimate records, missing-information flags, shared local state with intake — all simulated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the garage desk</p><h1>One rack, <em>two sides.</em></h1>
<p class="lede">Intake requests land here as staged repair orders; estimate authorizations land as records. Advance valid stages only, cancel, reset — the rack is honest about what is missing.</p>
<div class="fbtns"><button class="btn" type="button" id="G-seed">Load example day</button><button class="btn line" type="button" id="G-reset">Reset garage</button></div></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Repair orders</h2><div id="G-board" style="display:grid;gap:10px"></div></div>
<div><h2>Estimate records</h2><div id="G-ests" style="display:grid;gap:8px"></div>
<div class="card org-top" style="margin-top:12px"><h3>Timeline, per order</h3><p>Each order moves New → Reviewed → Scheduled → Checked in → Inspection → Estimate → Authorized → In repair → Quality review → Pickup ready → Completed. Stages advance one step; nothing jumps, nothing goes backward silently.</p></div></div></div></div></section>""" + MGT_JS)

# ---------- CALCULATOR ----------
page("calculator","Shop business-value calculator",
 "Capacity-capped, authorization-honest shop economics: estimates, authorized work, completed invoices and collected cash stay separate.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count bays, <em>not clicks.</em></h1>
<p class="lede">Extra inquiries mean nothing without labor hours to seat them. This model caps completions by technician hours and bays, authorizes only a share of inspections, and keeps repeat visits inside capacity.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="70" min="0"></label>
<label class="fl">Inquiry → appointment %<input type="number" id="C-c1" value="45" min="0" max="100"></label>
<label class="fl">Attendance %<input type="number" id="C-att" value="90" min="0" max="100"></label>
<label class="fl">Inspection → authorized %<input type="number" id="C-au" value="65" min="0" max="100"></label></fieldset>
<fieldset><legend>Repair order mix</legend>
<label class="fl">Average RO value $<input type="number" id="C-val" value="485" min="0"></label>
<label class="fl">Parts share of RO %<input type="number" id="C-ps" value="45" min="0" max="100"></label>
<label class="fl">Parts margin %<input type="number" id="C-pm" value="38" min="0" max="100"></label>
<label class="fl">Labor margin %<input type="number" id="C-lm" value="62" min="0" max="100"></label>
<label class="fl">Avg labor hours per RO<input type="number" id="C-lh" value="2.2" min="0" step="0.1"></label></fieldset>
<fieldset><legend>Capacity</legend>
<label class="fl">Available tech hours / month<input type="number" id="C-ah" value="320" min="0"></label>
<label class="fl">Already occupied tech hours<input type="number" id="C-oh" value="200" min="0"></label>
<label class="fl">Bay capacity (ROs / month)<input type="number" id="C-bay" value="60" min="0"></label></fieldset>
<fieldset><legend>Repeat & costs</legend>
<label class="fl">Repeat-service share of completed %<input type="number" id="C-re" value="25" min="0" max="100"></label>
<label class="fl">Repeat RO value $<input type="number" id="C-rv" value="180" min="0"></label>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="14" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="200" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="4500" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="320" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:340px"></div>
<p class="cap">Estimates ≠ authorized ≠ invoiced ≠ collected. Recovered admin hours are hours, not cash. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var appt=n('C-inq')*n('C-c1')/100* n('C-att')/100,auth=appt*n('C-au')/100;
var freeHrs=Math.max(0,n('C-ah')-n('C-oh')),byHrs=n('C-lh')>0?freeHrs/n('C-lh'):0;
var done=Math.min(auth,byHrs,n('C-bay'));
var rev=done*n('C-val'),parts=rev*n('C-ps')/100,labor=rev-parts;
var contrib=parts*n('C-pm')/100+labor*n('C-lm')/100;
var rep=Math.min(done*n('C-re')/100,Math.max(0,byHrs-done)),repRev=rep*n('C-rv'),repC=repRev*.5;
var benefit=contrib+repC+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var o='ATTENDED  '+appt.toFixed(1)+' / mo → AUTHORIZED '+auth.toFixed(1)+' (declined work excluded)'
+'\\nCAPACITY  '+freeHrs+' free hrs / '+n('C-lh')+'h per RO = '+byHrs.toFixed(1)+' · bays '+n('C-bay')+' → COMPLETED '+done.toFixed(1)+' / mo'
+'\\nRO REVENUE  '+money(rev)+' (parts '+money(parts)+' + labor '+money(labor)+', counted once)'
+'\\nCONTRIBUTION  '+money(contrib)+' (parts '+n('C-pm')+'% + labor '+n('C-lm')+'%)'
+'\\nREPEAT (in-capacity subset)  '+rep.toFixed(1)+' → '+money(repRev)+' → '+money(repC)
+'\\nMONTHLY BENEFIT  '+money(benefit)+' / mo  (after '+money(n('C-mo'))+' service)'
+'\\nDAILY  '+money(benefit/30)+' · ANNUAL  conservative '+money(benefit*12*.8)+' · base '+money(benefit*12)+' · optimistic '+money(benefit*12*1.2)
+'\\nBREAK-EVEN  '+(benefit>0?money(n('C-mo'))+' covered + setup in '+pay.toFixed(1)+' mo':'— no positive benefit')+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' months':'—')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{done:done,benefit:benefit,pay:pay,auth:auth};}
['C-inq','C-c1','C-att','C-au','C-val','C-ps','C-pm','C-lm','C-lh','C-ah','C-oh','C-bay','C-re','C-rv','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — Mechanical Intelligence | Bore & Stroke</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f4f1ea;color:#23211c;font-family:Arial,sans-serif}.dis{background:#23211c;color:#e8e2cc;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px}.dis b{color:#ff8a4d}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:3px solid #23211c;font-family:monospace;font-size:12px}.hero{padding:60px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}h1{font-family:"Arial Narrow",Arial;font-size:clamp(52px,9vw,120px);line-height:.95;text-transform:uppercase;margin:0}h1 span{color:#d9531a}.fig{border:3px solid #23211c;background:#fffdf7;padding:24px;font-family:monospace;font-size:13px;line-height:2.2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:2px solid #23211c;margin:0 5% 60px}article{padding:24px;border-right:1px solid #23211c;background:#fffdf7}article:last-child{border:0}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}article{border-right:0;border-bottom:1px solid #23211c}}</style></head><body>
<div class="dis">CONCEPT A — MECHANICAL INTELLIGENCE · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>BORE &amp; STROKE — CONCEPT A</b><span>paper · graphite · signal orange</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#a53f0e">CONCEPT A / MECHANICAL INTELLIGENCE</p><h1>Torque you <span>can read.</span></h1><p>Technical-publication clarity: annotation systems, exploded studies, asymmetric spreads, precision grids. Provisional flagship — founder decides.</p></div>
<div class="fig">FIG. A-01 — ANNOTATED BAY<br>① LIFT, 2-POST (FICTIONAL)<br>② DIAGNOSTIC STATION<br>③ TORQUE, NOT PROMISES</div></section>
<section class="ed"><article><h3>01 / Annotate</h3><p>Leader lines, numbered callouts, honest labels.</p></article><article><h3>02 / Separate</h3><p>Exploded states that teach assembly.</p></article><article><h3>03 / Reconcile</h3><p>Estimates where every line adds up.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — Precision Works | Bore & Stroke</title>
<style>*{box-sizing:border-box}body{margin:0;background:linear-gradient(160deg,#dfe3e6,#aeb6bb 55%,#2b2f33);color:#1d2124;font-family:Helvetica,Arial,sans-serif;min-height:100vh}.dis{background:#1d2124;color:#c8cfd4;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1;font-weight:200;margin:0}h1 b{color:#0b4ea2}.plate{border:2px solid #1d2124;background:#f2f4f5;padding:26px;font-family:monospace;font-size:13px;line-height:2}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{background:#ffffff99;border:1px solid #ffffffaa;padding:24px;border-radius:10px}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — PRECISION WORKS · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>BORE &amp; STROKE — CONCEPT B</b><span>aluminum · cobalt · charcoal</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px">CONCEPT B / PRECISION WORKS</p><h1>Craft, <b>documented.</b></h1><p>Documentary workshop photography, equipment editorials, refined technical labels. Preserved — founder decides.</p></div><div class="plate">PLATE B-01 — LIFT STUDY<br>2-POST · 9000 LB (FICTIONAL)<br>CAPABILITY, NOT ADJECTIVES</div></section>
<section class="ed"><article><h3>01 / Equipment</h3><p>Tooling shown, not claimed.</p></article><article><h3>02 / Material</h3><p>Machined studies, honest finishes.</p></article><article><h3>03 / Calm</h3><p>Industrial motion, restrained.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/bore.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16" fill="none" stroke="#23211c" stroke-width="3"/><circle cx="20" cy="20" r="5" fill="#d9531a"/><path d="M20 4v8M20 28v8M4 20h8M28 20h8" stroke="#23211c" stroke-width="3"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/mechanical-intelligence.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/precision-works.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/mechanical-intelligence.html"); routes.append(BASE+"/concepts/precision-works.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/auto_routes.txt","w").write(",".join(routes))
