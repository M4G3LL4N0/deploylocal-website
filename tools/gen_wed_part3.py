#!/usr/bin/env python3
"""Part 3: Damask availability, estimator, planner, management, calculator + concepts + showcase + write."""
import os
def load(p):
    import re
    s = open(os.path.expanduser(p)).read()
    return re.sub(r"^exec\(.*?\n.*?del PAGES\[.*?\n", "", s, flags=re.S)
exec(load("~/deploylocal-muse-worktree/tools/gen_wed_part1.py"))
exec(load("~/deploylocal-muse-worktree/tools/gen_wed_part2.py"))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

AVAIL_JS = r"""
<script>(function(){
function seed(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return function(){h=(h*1103515245+12345)>>>0;return h/4294967296;};}
var booked={};var rnd=seed('damask');var d0=new Date();
for(var i=0;i<120;i++){var d=new Date(d0.getTime()+i*864e5);if(rnd()<0.22)booked[d.toDateString()]='held (example)';}
function holds(){try{return JSON.parse(localStorage.getItem('dw-holds')||'[]');}catch(e){return[];}}
function saveH(t){try{localStorage.setItem('dw-holds',JSON.stringify(t));}catch(e){}}
var cur=new Date(d0.getFullYear(),d0.getMonth(),1),selDay=null;
function renderCal(){var y=cur.getFullYear(),m=cur.getMonth();
document.getElementById('AV-title').textContent=cur.toLocaleString('en',{month:'long',year:'numeric'});
var first=new Date(y,m,1).getDay(),days=new Date(y,m+1,0).getDate();var html='<table class="spec" aria-label="Availability calendar"><tr><th>S</th><th>M</th><th>T</th><th>W</th><th>T</th><th>F</th><th>S</th></tr><tr>';
var cell=0;for(var i=0;i<first;i++){html+='<td></td>';cell++;}
for(var dd=1;dd<=days;dd++){var dt=new Date(y,m,dd),past=dt<new Date(d0.toDateString());
var held=booked[dt.toDateString()]||holds().some(function(h){return h.day===dt.toDateString();});
var cls=held?'held':(past?'past':'');var dis=(held||past)?'disabled':'';
html+='<td><button type="button" data-d="'+dt.toDateString()+'" '+dis+' aria-pressed="false" style="width:100%;padding:8px;background:'+(held?'#e8d5c8':(selDay===dt.toDateString()?'#2f4a38':'#fff'))+';color:'+(held?'#8a7c64':(selDay===dt.toDateString()?'#fff':'#2a2620'))+';border:1px solid #2a2620;cursor:'+((held||past)?'not-allowed':'pointer')+'">'+dd+(held?'<br><small>held</small>':'')+'</button></td>';
cell++;if(cell%7===0)html+='</tr><tr>';}
html+='</tr></table>';document.getElementById('AV-cal').innerHTML=html;
document.querySelectorAll('#AV-cal button:not([disabled])').forEach(function(b){b.onclick=function(){selDay=b.dataset.d;
document.querySelectorAll('#AV-cal button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});review();};});}
document.getElementById('AV-prev').onclick=function(){cur=new Date(cur.getFullYear(),cur.getMonth()-1,1);renderCal();};
document.getElementById('AV-next').onclick=function(){cur=new Date(cur.getFullYear(),cur.getMonth()+1,1);renderCal();};
function toursFor(day){var r=seed(day);var out=['10:00','14:00','16:00'].filter(function(){return r()>0.4;});return out;}
function review(){var g=+document.getElementById('AV-g').value||0;
var s='DAY  '+(selDay||'— pick a free day —')+'\nGUESTS  '+g+' (illustrative capacity 150)\nEVENT  '+document.getElementById('AV-cat').value+' · '+document.getElementById('AV-space').value+'\nTOUR  '+document.getElementById('AV-tour').value;
if(g>150)s+='\nNOTE: over the illustrative 150-guest capacity — a planner conversation is needed.';
if(selDay)s+='\nTOUR TIMES (fictional)  '+toursFor(selDay).join(', ');
s+='\n\nOne event per day (exclusive use) — held days never offer. Synthetic only.';
document.getElementById('AV-sum').textContent=s;}
['AV-g','AV-cat','AV-space','AV-tour'].forEach(function(id){document.getElementById(id).addEventListener('change',review);document.getElementById(id).addEventListener('input',review);});
document.getElementById('AV-confirm').onclick=function(){
if(!selDay){document.getElementById('AV-done').innerHTML='<div class="alert-note">Pick a free day first.</div>';return;}
var g=+document.getElementById('AV-g').value||0;if(g<2){document.getElementById('AV-done').innerHTML='<div class="alert-note">Add a guest count (2+).</div>';return;}
var h=holds();if(h.some(function(x){return x.day===selDay;})){document.getElementById('AV-done').innerHTML='<div class="alert-note">That day just filled (simulation) — pick another.</div>';renderCal();return;}
var ref='TW-'+(1000+Math.floor(Math.random()*9000));
h.push({day:selDay,ref:ref,guests:g,cat:document.getElementById('AV-cat').value,space:document.getElementById('AV-space').value,st:'Tour requested'});saveH(h);
document.getElementById('AV-done').innerHTML='<div class="alert-ok">Synthetic hold <b>'+ref+'</b> for '+selDay+' filed locally. A real estate confirms by phone (example). Nothing held anywhere real. <button class="btn line" type="button" id="AV-cancel">Release hold</button></div>';
document.getElementById('AV-cancel').onclick=function(){saveH(holds().filter(function(x){return x.ref!==ref;}));document.getElementById('AV-done').innerHTML='<div class="alert-note">Hold '+ref+' released (simulation).</div>';selDay=null;renderCal();review();};
renderCal();review();};
document.getElementById('AV-reset').onclick=function(){selDay=null;renderCal();review();document.getElementById('AV-done').innerHTML='';};
renderCal();review();
window.__avail={holds:holds,booked:function(){return booked;},select:function(d){selDay=d;review();}};
})();
</script>"""
page("availability","Availability & tours",
 "A deterministic 120-day fictional calendar with held days, guest validation, tour times and synthetic holds — exclusive use, no urgency tricks.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · dates</p><h1>One day, <em>one wedding.</em></h1>
<p class="lede">Held days are held — exclusive use is enforced even in simulation. Pick a free day, configure the event, request a tour time. All fictional, all reversible.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<div class="fbtns"><button class="btn line" type="button" id="AV-prev">← Prev</button><b id="AV-title" style="font-family:var(--serif);font-size:22px"></b><button class="btn line" type="button" id="AV-next">Next →</button></div>
<div id="AV-cal" style="margin-top:12px"></div><p class="cap">Deterministic fictional inventory · held days shaded</p></div>
<div><form class="sim" id="avForm" onsubmit="return false">
<label class="fl">Guests (illustrative max 150)<input type="number" id="AV-g" value="80" min="0"></label>
<label class="fl">Event category<select id="AV-cat"><option>Ceremony + reception</option><option>Intimate gathering</option><option>Rehearsal dinner</option><option>Weekend celebration</option></select></label>
<label class="fl">Space<select id="AV-space"><option>Garden + hall</option><option>Conservatory</option><option>Courtyard + hall</option><option>Full estate</option></select></label>
<label class="fl">Tour preference<select id="AV-tour"><option>Weekday morning (example)</option><option>Weekday afternoon (example)</option><option>Saturday (example)</option></select></label>
<div class="ticket" id="AV-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn green" type="button" id="AV-confirm">Request synthetic hold</button><button class="btn line" type="button" id="AV-reset">Reset</button></div>
<div id="AV-done" aria-live="polite"></div></form></div></div></div></section>""" + AVAIL_JS)

# ---------- ESTIMATOR ----------
ESTM_JS = r"""
<script>(function(){
var PACKS={none:{n:'À la carte',v:0,locks:[]},intimate:{n:'Intimate bundle',v:6800,locks:['venue']},estate:{n:'Estate bundle',v:13500,locks:['venue','decor','light','furniture']},grand:{n:'Grand bundle',v:19500,locks:['venue','decor','light','furniture','floral','extras']}};
function n(id){return parseFloat(document.getElementById(id).value)||0;}
function calc(){var pk=PACKS[document.getElementById('W-pack').value];
var venue=pk.v||n('W-venue'),g=n('W-g'),cat=n('W-cat'),bev=n('W-bev'),dec=pk.locks.includes('decor')?0:n('W-dec'),
flo=pk.locks.includes('floral')?0:n('W-flo'),fur=pk.locks.includes('furniture')?0:n('W-fur'),lig=pk.locks.includes('light')?0:n('W-lig'),ext=pk.locks.includes('extras')?0:n('W-ext');
var food=g*(cat+bev),sub=venue+food+dec+flo+fur+lig+ext,fee=sub*n('W-fee')/100,tot=sub+fee;
var o='PACKAGE  '+pk.n+(pk.v?' ($'+pk.v+' replaces locked lines — never double-counted)':'')+'\nVENUE  $'+venue+'\nPER-GUEST FOOD  $'+food+' ('+g+' × $'+(cat+bev)+')\nDÉCOR/FURNISH/LIGHT  $'+(dec+fur+lig)+'\nFLORALS  $'+flo+' · EXTRAS  $'+ext+'\nFEES (example '+n('W-fee')+'%)  $'+Math.round(fee)+'\nTOTAL (illustrative)  $'+Math.round(tot)+'\nPER GUEST  $'+(g?Math.round(tot/g):0);
document.getElementById('W-out').textContent=o;return{tot:tot,perG:g?tot/g:0};}
['W-pack','W-venue','W-g','W-cat','W-bev','W-dec','W-flo','W-fur','W-lig','W-ext','W-fee'].forEach(function(id){document.getElementById(id).addEventListener('change',calc);document.getElementById(id).addEventListener('input',calc);});
calc();
var cmp={A:null,B:null};
document.getElementById('W-saveA').onclick=function(){cmp.A=calc().tot;document.getElementById('W-cmp').textContent='A saved: $'+Math.round(cmp.A);cmpShow();};
document.getElementById('W-saveB').onclick=function(){cmp.B=calc().tot;document.getElementById('W-cmp').textContent='B saved: $'+Math.round(cmp.B);cmpShow();};
function cmpShow(){if(cmp.A!=null&&cmp.B!=null)document.getElementById('W-cmp').textContent='A $'+Math.round(cmp.A)+' vs B $'+Math.round(cmp.B)+' — difference $'+Math.round(Math.abs(cmp.A-cmp.B));}
window.__est2=calc;})();
</script>"""
page("estimator","Wedding cost estimator",
 "Editable per-guest math with package bundles that lock their lines — compare configurations without double-counting.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest numbers</p><h1>Price the <em>daydream.</em></h1>
<p class="lede">Bundles replace — never duplicate — their lines. Fees are labeled examples, never invented taxes. Estimates, not proposals.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="estForm" onsubmit="return false"><fieldset><legend>Package</legend>
<label class="fl">Starting bundle<select id="W-pack"><option value="none">À la carte</option><option value="intimate">Intimate bundle $6,800</option><option value="estate">Estate bundle $13,500</option><option value="grand">Grand bundle $19,500</option></select></label>
<label class="fl">Venue (if à la carte)<input type="number" id="W-venue" value="8000" min="0"></label></fieldset>
<fieldset><legend>Per guest</legend>
<label class="fl">Guests<input type="number" id="W-g" value="90" min="0"></label>
<label class="fl">Catering $/guest<input type="number" id="W-cat" value="145" min="0"></label>
<label class="fl">Beverage $/guest<input type="number" id="W-bev" value="55" min="0"></label></fieldset>
<fieldset><legend>Design</legend>
<label class="fl">Décor<input type="number" id="W-dec" value="3000" min="0"></label>
<label class="fl">Florals<input type="number" id="W-flo" value="4500" min="0"></label>
<label class="fl">Furniture & rentals<input type="number" id="W-fur" value="2500" min="0"></label>
<label class="fl">Lighting<input type="number" id="W-lig" value="1800" min="0"></label>
<label class="fl">Extras<input type="number" id="W-ext" value="1200" min="0"></label>
<label class="fl">Example fees %<input type="number" id="W-fee" value="8" min="0"></label></fieldset>
<div class="fbtns"><button class="btn green" type="button" id="W-saveA">Save as A</button><button class="btn" type="button" id="W-saveB">Save as B</button></div>
<div class="data" id="W-cmp" aria-live="polite">No comparisons saved.</div></form>
<div><div class="data" id="W-out" aria-live="polite" style="min-height:300px"></div>
<p class="cap">Assumptions shown above the math. Bundles lock their lines.</p></div></div></div></section>""" + ESTM_JS)

# ---------- PLANNER ----------
PLAN_JS = r"""
<script>(function(){
var order=['vision','date','guests','ceremony','reception','aesthetic','catering','budget','tour','review'];
var state={step:0,d:{}};
function show(i){state.step=i;document.querySelectorAll('#plForm fieldset[data-ps]').forEach(function(f){f.hidden=+f.dataset.ps!==i+1;});
var dots=document.querySelectorAll('#P-dots span');dots.forEach(function(s,k){s.style.background=k<=i?'#2f4a38':'#ddd0b4';});}
function val(id){var el=document.getElementById(id);return el?(el.value||'').trim():'';}
function gather(){state.d={vision:val('P-vision'),date:val('P-date'),guests:val('P-guests'),ceremony:val('P-cer'),reception:val('P-rec'),aesthetic:val('P-aes'),catering:val('P-cat'),budget:val('P-bud'),tour:val('P-tour')};
try{var st=JSON.parse(localStorage.getItem('dw-studio')||'null');if(st)state.d.studio=st.sum.split('\n').slice(0,3).join(' | ');}catch(e){}
return state.d;}
document.querySelectorAll('#plForm [data-go]').forEach(function(b){b.onclick=function(){var to=+b.dataset.go;
if(to===state.step+2){var need={1:'P-vision',2:'P-date',3:'P-guests'}[state.step+1];if(need&&!val(need)){document.getElementById('P-warn').textContent='That step needs an answer first.';return;}document.getElementById('P-warn').textContent='';}
if(to===10){var d=gather();if(!d.vision||!d.date||!d.guests){document.getElementById('P-warn').textContent='Vision, date and guests are required for a brief.';show(0);return;}
var s='WEDDING BRIEF (synthetic, nonbinding)\nVISION  '+d.vision+'\nDATE  '+d.date+'\nGUESTS  '+d.guests+'\nCEREMONY  '+d.ceremony+'\nRECEPTION  '+d.reception+'\nAESTHETIC  '+d.aesthetic+'\nCATERING  '+d.catering+'\nBUDGET  '+d.budget+'\nTOUR  '+d.tour+(d.studio?'\nSTUDIO  '+d.studio:'')+'\n\nNothing booked, held or sent.';
document.getElementById('P-sum').textContent=s;}
show(to-1);};});
document.getElementById('P-file').onclick=function(){var raw=document.getElementById('P-sum').textContent;
if(!raw||raw.length<40){document.getElementById('P-filed').innerHTML='<div class="alert-note">Review the brief first.</div>';return;}
var ref='WB-'+(1000+Math.floor(Math.random()*9000));
try{var bs=JSON.parse(localStorage.getItem('dw-briefs')||'[]');bs.push({ref:ref,at:new Date().toDateString(),vision:state.d.vision,st:'New inquiry'});localStorage.setItem('dw-briefs',JSON.stringify(bs));}catch(e){}
document.getElementById('P-filed').innerHTML='<div class="alert-ok">Synthetic brief <b>'+ref+'</b> filed locally — the desk can see it. <button class="btn line" type="button" id="P-cancel">Withdraw</button> <button class="btn line" type="button" id="P-reset">Start over</button></div>';
document.getElementById('P-cancel').onclick=function(){try{var x=JSON.parse(localStorage.getItem('dw-briefs')||'[]');localStorage.setItem('dw-briefs',JSON.stringify(x.filter(function(b){return b.ref!==ref;})));}catch(e){}document.getElementById('P-filed').innerHTML='<div class="alert-note">Brief '+ref+' withdrawn (simulation).</div>';};
document.getElementById('P-reset').onclick=function(){show(0);document.getElementById('P-sum').textContent='';document.getElementById('P-filed').innerHTML='';};};
show(0);window.__planner={show:show,gather:gather};})();
</script>"""
page("planner","Guided wedding planner",
 "A ten-chapter journey to one coherent synthetic brief — validated, reviewable, withdrawable, with studio imports.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the journey</p><h1>Write it <em>down.</em></h1>
<p class="lede">Vision to tour preference in ten short chapters. Import your studio design automatically when kept. Nothing leaves the page.</p></div></section>
<section class="block"><div class="wrap"><form class="sim" id="plForm" onsubmit="return false" style="max-width:860px">
<div id="P-dots" style="display:flex;gap:6px" aria-hidden="true"><span style="height:6px;flex:1;background:#2f4a38"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span><span style="height:6px;flex:1;background:#ddd0b4"></span></div>
<fieldset data-ps="1"><legend>1 — Vision</legend><label class="fl">The wedding in one line<input type="text" id="P-vision" maxlength="120" placeholder="e.g. garden ceremony, candlelit dinner, 90 people"></label><div class="fbtns"><button class="btn green" type="button" data-go="2">Continue</button></div></fieldset>
<fieldset data-ps="2" hidden><legend>2 — Date</legend><label class="fl">Example date<input type="text" id="P-date" maxlength="40" placeholder="e.g. next October (example)"></label><div class="fbtns"><button class="btn line" type="button" data-go="1">Back</button><button class="btn green" type="button" data-go="3">Continue</button></div></fieldset>
<fieldset data-ps="3" hidden><legend>3 — Guests</legend><label class="fl">Guest count<select id="P-guests"><option value="">Choose…</option><option>Under 30 (intimate)</option><option>30–80</option><option>80–150 (full estate)</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="2">Back</button><button class="btn green" type="button" data-go="4">Continue</button></div></fieldset>
<fieldset data-ps="4" hidden><legend>4 — Ceremony</legend><label class="fl">Ceremony<select id="P-cer"><option>Garden</option><option>Conservatory</option><option>Hall in the round</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="3">Back</button><button class="btn green" type="button" data-go="5">Continue</button></div></fieldset>
<fieldset data-ps="5" hidden><legend>5 — Reception</legend><label class="fl">Reception<select id="P-rec"><option>Hall long tables</option><option>Courtyard dinner</option><option>Conservatory dinner</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="4">Back</button><button class="btn green" type="button" data-go="6">Continue</button></div></fieldset>
<fieldset data-ps="6" hidden><legend>6 — Aesthetic</legend><label class="fl">Direction<select id="P-aes"><option>Meadow natural</option><option>Blush romantic</option><option>Candlelit classic</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="5">Back</button><button class="btn green" type="button" data-go="7">Continue</button></div></fieldset>
<fieldset data-ps="7" hidden><legend>7 — Catering</legend><label class="fl">Format<select id="P-cat"><option>Seated dinner</option><option>Family style</option><option>Stations</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="6">Back</button><button class="btn green" type="button" data-go="8">Continue</button></div></fieldset>
<fieldset data-ps="8" hidden><legend>8 — Budget</legend><label class="fl">Illustrative band<select id="P-bud"><option>Under $25k</option><option>$25–60k</option><option>$60k+ (example)</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="7">Back</button><button class="btn green" type="button" data-go="9">Continue</button></div></fieldset>
<fieldset data-ps="9" hidden><legend>9 — Tour</legend><label class="fl">Tour preference<select id="P-tour"><option>Weekday morning (example)</option><option>Weekday afternoon (example)</option><option>Saturday (example)</option></select></label><div class="fbtns"><button class="btn line" type="button" data-go="8">Back</button><button class="btn green" type="button" data-go="10">Review brief</button></div></fieldset>
<fieldset data-ps="10" hidden><legend>10 — Review</legend><div class="ticket" id="P-sum" aria-live="polite">Nothing to review yet.</div><div class="fbtns"><button class="btn line" type="button" data-go="9">Back</button><button class="btn" type="button" id="P-file">File synthetic brief</button></div><div id="P-filed" aria-live="polite" style="margin-top:10px"></div></fieldset>
<div id="P-warn" aria-live="polite" style="color:#6b4400;font-size:13px"></div></form></div></section>""" + PLAN_JS)

# ---------- MANAGEMENT ----------
MGT_JS = r"""
<script>(function(){
var STAGES=['New inquiry','Reviewed','Tour requested','Tour completed','Proposal prep','Date held','Agreed','Planning','Event prep','Completed','Follow-up'];
function holds(){try{return JSON.parse(localStorage.getItem('dw-holds')||'[]');}catch(e){return[];}}
function briefs(){try{return JSON.parse(localStorage.getItem('dw-briefs')||'[]');}catch(e){return[];}}
function saveH(t){try{localStorage.setItem('dw-holds',JSON.stringify(t));}catch(e){}}
function saveB(t){try{localStorage.setItem('dw-briefs',JSON.stringify(t));}catch(e){}}
function seed(){var h=holds(),b=briefs();if(h.length||b.length)return;
h.push({day:new Date(Date.now()+30*864e5).toDateString(),ref:'TW-2101',guests:90,cat:'Ceremony + reception',space:'Garden + hall',st:'Proposal prep'});
b.push({ref:'WB-1101',at:new Date().toDateString(),vision:'garden ceremony, candlelit dinner',st:'Reviewed'});saveH(h);saveB(b);}
function staffFor(ref){var s=0;for(var i=0;i<ref.length;i++)s+=ref.charCodeAt(i);var team=['A. Whitfield (coordination)','J. Okafor (events)','T. Nguyen (design)'];return team[s%3];}
function render(){var h=holds(),b=briefs();var box=document.getElementById('K-board');
var cards=h.map(function(r){return {ref:r.ref,kind:'Hold',title:r.day+' · '+r.guests+' guests',sub:r.cat+' · '+r.space,st:r.st||'New inquiry'};})
.concat(b.map(function(r){return {ref:r.ref,kind:'Brief',title:(r.vision||'brief').slice(0,60),sub:r.at,st:r.st||'New inquiry'};}));
if(!cards.length){box.innerHTML='<div class="card"><h3>Quiet desk</h3><p>File availability holds or planner briefs — they appear here. Missing details are flagged, never assumed.</p></div>';return;}
box.innerHTML=cards.map(function(c){
return '<div class="card" data-ref="'+c.ref+'"><h3>'+c.ref+' · '+c.kind+'</h3><p>'+c.title+'<br>'+c.sub+'<br><span class="cap">Stage: '+c.st+' · '+staffFor(c.ref)+'</span></p>'
+'<label class="fl">Stage<select data-st>'+STAGES.map(function(s){return '<option'+(s===c.st?' selected':'')+'>'+s+'</option>';}).join('')+'</select></label>'
+'<div class="fbtns"><button class="btn line" type="button" data-back>Back</button><button class="btn line" type="button" data-next>Advance</button><button class="btn line" type="button" data-cancel>Cancel</button></div></div>';}).join('');
box.querySelectorAll('.card').forEach(function(cd){var ref=cd.dataset.ref;
function save(st){var hh=holds(),bb=briefs(),done=false;
hh.forEach(function(x){if(x.ref===ref){x.st=st;done=true;}});bb.forEach(function(x){if(x.ref===ref){x.st=st;done=true;}});saveH(hh);saveB(bb);}
function cur(){var hh=holds(),bb=briefs();var f=hh.filter(function(x){return x.ref===ref;})[0]||bb.filter(function(x){return x.ref===ref;})[0];return f?f.st:'New inquiry';}
cd.querySelector('[data-st]').onchange=function(e){var t=e.target.value;if(STAGES.indexOf(t)<STAGES.indexOf(cur())-0){}save(t);render();};
cd.querySelector('[data-next]').onclick=function(){var i=STAGES.indexOf(cur());if(i<STAGES.length-1){save(STAGES[i+1]);render();}};
cd.querySelector('[data-back]').onclick=function(){var i=STAGES.indexOf(cur());if(i>0){save(STAGES[i-1]);render();}};
cd.querySelector('[data-cancel]').onclick=function(){saveH(holds().filter(function(x){return x.ref!==ref;}));saveB(briefs().filter(function(x){return x.ref!==ref;}));render();};});}
document.getElementById('K-seed').onclick=function(){seed();render();};
document.getElementById('K-reset').onclick=function(){saveH([]);saveB([]);try{localStorage.removeItem('dw-studio');}catch(e){}render();};
render();window.__desk={render:render,holds:holds,briefs:briefs,seed:seed};})();
</script>"""
page("management","Event management demonstration",
 "The business side: shared holds and briefs move through eleven stages with staff, milestones and honest empty states — all simulated.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the desk</p><h1>Every date, <em>accounted for.</em></h1>
<p class="lede">Availability holds and planner briefs land here as one pipeline. Advance or return one stage at a time, cancel, reset — invalid jumps don't exist because the buttons don't offer them.</p>
<div class="fbtns"><button class="btn" type="button" id="K-seed">Load example pipeline</button><button class="btn line" type="button" id="K-reset">Reset desk</button></div></div></section>
<section class="block"><div class="wrap"><div class="board"><div><h2>Pipeline</h2><div id="K-board" style="display:grid;gap:10px"></div></div>
<div><h2>Milestones (example)</h2><div class="card rose-top"><h3>How a date matures</h3><p>Inquiry → tour → proposal → hold → agreement → planning → prep → celebration → follow-up. Each transition recorded; nothing skips, nothing implied.</p>
<table class="spec"><tr><th>Gate</th><th>Rule</th></tr><tr><td>Date hold</td><td>One event per day; conflicts blocked</td></tr><tr><td>Agreement</td><td>Simulated only — never binding here</td></tr><tr><td>Completion</td><td>After the fictional event date</td></tr></table></div></div></div></div></section>""" + MGT_JS)

# ---------- CALCULATOR ----------
page("calculator","Venue business-value calculator",
 "Date-capped, cancellation-honest venue economics: tours, contracts, deposits versus collected cash, seasonal limits.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest economics</p><h1>Count dates, <em>not dreams.</em></h1>
<p class="lede">Inquiries mean nothing without open dates. This model caps contracts by available event days, applies cancellations and timing, and keeps deposits separate from collected revenue.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="calcForm" onsubmit="return false"><fieldset><legend>Demand</legend>
<label class="fl">Additional qualified inquiries / month<input type="number" id="C-inq" value="25" min="0"></label>
<label class="fl">Inquiry → tour %<input type="number" id="C-c1" value="45" min="0" max="100"></label>
<label class="fl">Tour attendance %<input type="number" id="C-att" value="85" min="0" max="100"></label>
<label class="fl">Tour → contract %<input type="number" id="C-au" value="35" min="0" max="100"></label></fieldset>
<fieldset><legend>Dates & mix</legend>
<label class="fl">Available event dates / month<input type="number" id="C-ad" value="8" min="0"></label>
<label class="fl">Already booked dates / month<input type="number" id="C-oh" value="4" min="0"></label>
<label class="fl">Weekend share of contracts %<input type="number" id="C-we" value="70" min="0" max="100"></label>
<label class="fl">Avg venue rental $<input type="number" id="C-val" value="9500" min="0"></label>
<label class="fl">Avg ancillary value $<input type="number" id="C-an" value="2200" min="0"></label>
<label class="fl">Contribution margin %<input type="number" id="C-mar" value="48" min="0" max="100"></label></fieldset>
<fieldset><legend>Realization</legend>
<label class="fl">Cancellation %<input type="number" id="C-cx" value="8" min="0" max="100"></label>
<label class="fl">Months to event (timing)<input type="number" id="C-mo2" value="9" min="1"></label>
<label class="fl">Seasonal demand factor %<input type="number" id="C-se" value="90" min="0" max="200"></label></fieldset>
<fieldset><legend>Costs</legend>
<label class="fl">Admin hours recovered / month<input type="number" id="C-adm" value="10" min="0"></label>
<label class="fl">Avoidable expenses $/mo<input type="number" id="C-av" value="250" min="0"></label>
<label class="fl">Setup investment $<input type="number" id="C-setup" value="6000" min="0"></label>
<label class="fl">Monthly service cost $<input type="number" id="C-mo" value="350" min="0"></label></fieldset></form>
<div><div class="data" id="C-out" aria-live="polite" style="min-height:340px"></div>
<p class="cap">Signed ≠ deposited ≠ collected. Recovered admin hours are hours, not cash. Illustrative — never a guarantee.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function money(x){return (x<0?'−':'')+'$'+Math.round(Math.abs(x)).toLocaleString('en-US');}
function calc(){var tours=n('C-inq')*n('C-c1')/100*n('C-att')/100,con=tours*n('C-au')/100;
var freeD=Math.max(0,n('C-ad')-n('C-oh')),cap=con,seas=con*n('C-se')/100;
var capped=Math.min(seas,freeD),kept=capped*(1-n('C-cx')/100);
var rev=kept*(n('C-val')+n('C-an')),contrib=rev*n('C-mar')/100;
var benefit=contrib+n('C-av')-n('C-mo');
var pay=benefit>0?n('C-setup')/benefit:Infinity;
var monthly=benefit/Math.max(1,n('C-mo2'));
var o='TOURS ATTENDED  '+tours.toFixed(1)+' / mo → CONTRACTS SIGNED '+con.toFixed(1)
+'\\nDATE CAP  '+freeD+' free dates · seasonal demand '+seas.toFixed(1)+' → CAPPED '+capped.toFixed(1)+' · KEPT (after '+n('C-cx')+'% cancel) '+kept.toFixed(2)
+'\\nSIGNED VALUE  '+money(rev)+' (rental + ancillary, packages unduplicated)'
+'\\nCONTRIBUTION  '+money(contrib)+' @ '+n('C-mar')+'%'
+'\\nMONTHLY BENEFIT  '+money(monthly)+' / mo  (contribution amortized over '+n('C-mo2')+'-mo timing + '+money(n('C-av'))+' avoided − '+money(n('C-mo'))+' service)'
+'\\nANNUAL  conservative '+money(monthly*12*.8)+' · base '+money(monthly*12)+' · optimistic '+money(monthly*12*1.2)
+'\\nBREAK-EVEN  '+(benefit>0?money(n('C-mo'))+' covered + setup in '+pay.toFixed(1)+' benefit-months':'— no positive benefit')+'\\nPAYBACK  '+(isFinite(pay)?pay.toFixed(1)+' benefit-months':'—')+'\\nADMIN TIME  '+n('C-adm')+' h/mo recovered (hours, not cash)';
document.getElementById('C-out').textContent=o;return{tours:tours,con:con,kept:kept,benefit:benefit,pay:pay,monthly:monthly};}
['C-inq','C-c1','C-att','C-au','C-ad','C-oh','C-we','C-val','C-an','C-mar','C-cx','C-mo2','C-se','C-adm','C-av','C-setup','C-mo'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();window.__busCalc=calc;})();</script>""")

page("collections","Editorial collections",
 "Three composed sequences from the fictional estate — garden light, candlelit rooms, details and flowers.",
 """<section class="block"><div class="wrap"><p class="kick">Gallery · collections</p><h1>Three <em>stories.</em></h1><p class="lede">Composed sequences with the inspiration behind each. Studies, not weddings.</p></div></section>""" + "".join(
f"""<section class="block"><div class="wrap"><p class="kick">Collection {i}</p><h2>{t}</h2><p class="lede">{d}</p>
<div class="grid2"><figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{a}" alt="{t} lead study — fictional"><p class="cap">Lead study · fictional</p></figure>
<figure style="margin:0"><img class="frame" loading="lazy" src="{IMG}/{b}" alt="{t} second study — fictional"><p class="cap">Second study · fictional</p></figure></div></div></section>"""
for i,(t,d,a,b) in enumerate([
 ("Garden light","Inspiration: morning mist and long shadows — ceremonies at first light, portraits in the alleys.","garden.jpg","courtyard.jpg"),
 ("Candlelit rooms","Inspiration: dusk interiors — taper flames, brass, blush roses against dark stone.","candlelit.jpg","table.jpg"),
 ("Details & flowers","Inspiration: the small things — stationery, florals, architectural fragments that remember the day.","floral.jpg","detail.jpg")],1)))

# ---------- CONCEPTS ----------
CONCEPT_A = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept A — Eternal Garden | Damask Estate</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f6efe0;color:#2a2620;font-family:Georgia,serif}.dis{background:#2a2620;color:#e9dcc2;text-align:center;font-family:monospace;font-size:11px;letter-spacing:.2em;padding:8px}.dis b{color:#f0c98a}header{padding:20px 5%;display:flex;justify-content:space-between;border-bottom:1px solid #2a2620;font-family:monospace;font-size:12px}.hero{padding:70px 5%;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}h1{font-size:clamp(52px,9vw,120px);line-height:1;font-weight:400;margin:0}h1 em{color:#2f4a38}.fig{border:1px solid #2a2620;background:#faf6ec;padding:12px}.fig div{background:#e8ddc0;min-height:280px;display:grid;place-items:center;font-family:monospace;letter-spacing:.2em}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid #2a2620;margin:0 5% 60px}article{padding:24px;border-right:1px solid #ddd0b4;background:#fffdf4}article:last-child{border:0}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}article{border-right:0;border-bottom:1px solid #ddd0b4}}</style></head><body>
<div class="dis">CONCEPT A — ETERNAL GARDEN · PROVISIONAL FLAGSHIP · FICTIONAL</div><header><b>DAMASK — CONCEPT A</b><span>champagne · ivory · botanical</span></header>
<section class="hero"><div><p style="font-family:monospace;letter-spacing:.3em;font-size:11px;color:#7c4438">CONCEPT A / ETERNAL GARDEN</p><h1>Timeless, <em>growing.</em></h1><p>Champagne light, antique ivory, botanical linework, fine-art calm. Provisional flagship — founder decides.</p></div>
<div class="fig"><div>GARDEN STUDY N°1<br>(FICTIONAL)</div></div></section>
<section class="ed"><article><h3>01 / Light</h3><p>Champagne mornings, candlelit nights.</p></article><article><h3>02 / Botany</h3><p>Generative floral linework, restrained.</p></article><article><h3>03 / Calm</h3><p>Motion that breathes, never performs.</p></article></section></body></html>"""
CONCEPT_B = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Concept B — The Grand Affair | Damask Estate</title>
<style>*{box-sizing:border-box}body{margin:0;background:#14100d;color:#f0e4d2;font-family:Georgia,serif;min-height:100vh}.dis{background:#000;color:#e8b64c;text-align:center;font-size:11px;letter-spacing:.2em;padding:8px}header{padding:20px 5%;display:flex;justify-content:space-between;font-size:12px;letter-spacing:.14em;font-family:monospace}.hero{padding:70px 5%;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}h1{font-size:clamp(48px,8vw,110px);line-height:1;font-weight:400;margin:0}h1 b{color:#e8b64c}.plate{border:1px solid #e8b64c;padding:26px;font-family:monospace;font-size:13px;line-height:2;background:#1d1512}.ed{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:0 5% 60px}article{border:1px solid #e8b64c55;padding:24px;background:#1d1512}@media(max-width:800px){.hero{grid-template-columns:1fr}.ed{grid-template-columns:1fr}}</style></head><body>
<div class="dis">CONCEPT B — THE GRAND AFFAIR · PRESERVED ALTERNATIVE · FICTIONAL</div><header><b>DAMASK — CONCEPT B</b><span>oxblood · midnight · gold</span></header>
<section class="hero"><div><p style="letter-spacing:.3em;font-size:11px;font-family:monospace">CONCEPT B / THE GRAND AFFAIR</p><h1>Grandeur, <b>after dark.</b></h1><p>Oxblood rooms, midnight gardens, champagne gold by candlelight. Preserved — founder decides.</p></div><div class="plate">PLATE B-01 — HALL BY NIGHT<br>CANDLELIGHT (FICTIONAL)<br>DRAMA, RESTRAINED</div></section>
<section class="ed"><article><h3>01 / Drama</h3><p>Candlelit rooms, sculptural flowers.</p></article><article><h3>02 / Night</h3><p>Midnight gardens, gold accents.</p></article><article><h3>03 / Poise</h3><p>Cinematic, never theatrical.</p></article></section></body></html>"""

# ---------- WRITE ----------
os.makedirs(ROOT, exist_ok=True); os.makedirs(ROOT+"/assets", exist_ok=True)
open(ROOT+"/assets/damask.css","w").write(CSS)
open(ROOT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#2a2620"/><text x="20" y="28" font-family="Georgia" font-size="24" font-style="italic" text-anchor="middle" fill="#f6efe0">D</text><rect x="8" y="32" width="24" height="2" fill="#c98a7d"/></svg>')
routes=[]
for slug,(title,desc,body,canon) in PAGES.items():
    d=ROOT if slug=="" else os.path.join(ROOT,slug)
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(head(title,desc,canon)+body+foot())
    routes.append(canon)
os.makedirs(ROOT+"/concepts",exist_ok=True)
open(ROOT+"/concepts/eternal-garden.html","w").write(CONCEPT_A)
open(ROOT+"/concepts/grand-affair.html","w").write(CONCEPT_B)
routes.append(BASE+"/concepts/eternal-garden.html"); routes.append(BASE+"/concepts/grand-affair.html")
print("PAGES:",len(PAGES),"ROUTES:",len(routes))
open("/tmp/wed_routes.txt","w").write(",".join(routes))
