#!/usr/bin/env python3
"""Part 2: Sudsworth home, configurator, checklist, sweep, estimator, plans."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_cln_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__c__"]=None; del PAGES["__c__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

ROOMS=[
 ("kitchen","Kitchen","Degrease, surfaces, appliances exterior, floors"),
 ("living","Living room","Dust, vacuum, glass, tidy, floors"),
 ("bed1","Bedroom 1","Dust, vacuum, linens changed, surfaces"),
 ("bed2","Bedroom 2","Dust, vacuum, surfaces, tidy"),
 ("bath1","Bathroom 1","Scrub, fixtures, mirrors, floors"),
 ("bath2","Bathroom 2","Scrub, fixtures, mirrors, floors"),
 ("office","Home office","Dust electronics zone, vacuum, trash"),
 ("hall","Hallways","Dust, vacuum/mop, touch points"),
]
def house_svg():
    cells={"kitchen":(20,180,180,120),"living":(210,180,240,120),"bed1":(460,180,150,120),"bed2":(620,180,160,120),
     "bath1":(20,60,130,110),"bath2":(160,60,130,110),"office":(460,60,150,110),"hall":(620,60,160,110)}
    out=""
    for i,(rid,name,scope) in enumerate(ROOMS,1):
        x,y,w,h=cells[rid]
        out+=f'<g class="hot" data-r="{rid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{x+12}" y="{y+28}">{i}. {name}</text></g>'
    return f"""<svg id="houseSvg" viewBox="0 0 800 360" role="img" aria-label="Illustrated house plan with eight selectable rooms" style="width:100%;background:#fff;border:3px solid var(--ink);border-radius:20px">
<style>#houseSvg .hot rect{{fill:#fdf6e9;stroke:#20222e;stroke-width:3;cursor:pointer}}#houseSvg .hot text{{font:700 15px Arial;fill:#20222e;pointer-events:none}}#houseSvg .hot.on rect{{fill:#ffd23f}}#houseSvg .hot.sel rect{{fill:#ff6b57}}#houseSvg .hot.sel text{{fill:#fff}}</style>
<text x="400" y="30" text-anchor="middle" font-family="monospace" font-size="11" letter-spacing="3" fill="#5c5c66">FIG.01 — THE HOUSE, CONCEPTUAL</text>
<path d="M330 56 L400 18 L470 56" fill="none" stroke="#20222e" stroke-width="3"/>{out}</svg>"""

CONF_JS = r"""
<script>(function(){
var BASEP={studio:89,apartment:109,house:149,townhome:139};
var scope={kitchen:'Degrease, surfaces, appliances exterior, floors',living:'Dust, vacuum, glass, tidy, floors',bed1:'Bedroom scope: dust, vacuum, linens, surfaces',bed2:'Bedroom scope: dust, vacuum, surfaces, tidy',bath1:'Bathroom scope: scrub, fixtures, mirrors, floors',bath2:'Bathroom scope: scrub, fixtures, mirrors, floors',office:'Office scope: dust, vacuum, trash',hall:'Hall scope: dust, vacuum/mop, touch points'};
var sel={kitchen:true,living:true,bed1:true,bath1:true,bed2:false,bath2:false,office:false,hall:true};
function draw(){document.querySelectorAll('#houseSvg .hot').forEach(function(g){var on=!!sel[g.dataset.r];g.classList.toggle('sel',on);});}
function summary(){var rooms=Object.keys(sel).filter(function(k){return sel[k];});
var beds=+document.getElementById('C-beds').value||0,baths=+document.getElementById('C-baths').value||0;
var s='PROPERTY  '+document.getElementById('C-type').value+' · '+document.getElementById('C-size').value+' sq ft'
+'\nROOMS IN SCOPE  '+rooms.length+' ('+rooms.join(', ')+')'
+'\nBEDS/BATHS  '+beds+' / '+baths
+'\nSERVICE  '+document.getElementById('C-level').value+' · '+document.getElementById('C-freq').value;
document.getElementById('C-sum').textContent=s;return s;}
document.querySelectorAll('#houseSvg .hot').forEach(function(g){g.addEventListener('click',function(){var r=g.dataset.r;sel[r]=!sel[r];draw();summary();});});
['C-type','C-size','C-beds','C-baths','C-level','C-freq'].forEach(function(id){document.getElementById(id).addEventListener('change',summary);document.getElementById(id).addEventListener('input',summary);});
document.getElementById('C-scope').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;pick(b.dataset.r);});
function pick(r){document.getElementById('C-roomname').textContent=r.toUpperCase();document.getElementById('C-roomdesc').textContent=scope[r]||'';
document.querySelectorAll('#C-scope button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b2(x)));});function b2(x){return x.dataset.r===r;}
sel[r]=true;draw();summary();}
document.getElementById('C-keep').onclick=function(){try{localStorage.setItem('sw-config',JSON.stringify({sum:summary(),rooms:Object.keys(sel).filter(function(k){return sel[k];}),level:document.getElementById('C-level').value,freq:document.getElementById('C-freq').value}));}catch(e){}document.getElementById('C-kept').textContent='Configuration kept for booking (this browser only).';};
draw();summary();window.__config={summary:summary,sel:function(){return sel;},pick:pick};})();
</script>"""

# ---------- HOME ----------
page("","a good clean, guaranteed nothing*",
 "Sudsworth Cleaning Co. — a fictional feel-good cleaning brand: configure your home, sweep the dust, compare honest plans and meet the (invented) crews.",
 """<div class="marq" aria-hidden="true"><div>&nbsp;the good clean · no real bookings · the good clean · no real bookings ·&nbsp;the good clean · no real bookings · the good clean · no real bookings ·</div></div>
<section class="block"><div class="wrap"><div class="hero-grid"><div>
<p><span class="badge">*guaranteed fictional</span></p>
<h1>a good <em>clean,</em> no fine print.</h1>
<p class="lede">Sudsworth is a fictional cleaning co. with a sunshine palette and honest math: configure rooms, sweep the dust yourself, compare frequencies that actually add up. Nothing here books, bills or sends a crew anywhere real.</p>
<div class="actions"><a class="btn coral" href="/examples/cleaning/configurator/">Configure your home</a><a class="btn" href="/examples/cleaning/booking/">Book a clean</a></div>
<p class="cap">P.01 — eight rooms · one sweep · four honest frequencies</p></div>
<figure class="hero-fig"><img src="/assets/omega/sudsworth/hero-living.jpg" alt="Sunny fictional living room with butter-yellow sofa" fetchpriority="high"><p class="cap">The front room — fictional study</p></figure></div>
<canvas class="bubbles" id="bub-home" role="img" aria-label="Rising soap bubbles that pop when clicked"></canvas>
<p class="cap">Bubble field — original canvas; click to pop; still when reduced-motion is set or offscreen.</p></div></section>""" + BUBBLE_JS + """
<section class="block"><div class="wrap"><p class="kick">N°02 — pick a lane</p><h2>three ways <em>in.</em></h2>
<div class="cards3"><div><p class="no">01</p><h3>Configure</h3><p>Eight rooms, scopes, frequencies — the house responds as you pick.</p><a href="/examples/cleaning/configurator/">Open →</a></div>
<div><p class="no">02</p><h3>Sweep</h3><p>Drag the shine across one very dusty room. Oddly satisfying.</p><a href="/examples/cleaning/sweep/">Open →</a></div>
<div><p class="no">03</p><h3>Subscribe-ish</h3><p>Weekly, biweekly, every-four-weeks — with the annual math shown, not hidden.</p><a href="/examples/cleaning/plans/">Open →</a></div></div></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div class="card pop"><h3>The honest estimator</h3><p>Base, rooms, additions, frequency — one documented model, no double-counted bedrooms.</p><a class="more" href="/examples/cleaning/estimator/">Estimate a visit →</a></div>
<div class="card"><h3>The crew board</h3><p>Capacity-aware scheduling with fictional crews, turnover sprints and commercial proposals.</p><a class="more" href="/examples/cleaning/crew/">Meet the board →</a></div></div></div></section>""", BASE+"/")

# ---------- CONFIGURATOR ----------
page("configurator","Home configurator",
 "An illustrated eight-room house that responds to your picks — scopes, summary and keep-for-booking included.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the house</p><h1>Point at <em>rooms.</em></h1>
<p class="lede">Toggle rooms on the plan or in the list — the summary updates live. Scopes are illustrative; durations are examples, never promises.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>""" + house_svg() + """
<p class="cap">FIG.01 · fictional study · keyboard parity in the room list</p>
<div class="pills" id="C-scope" role="group" aria-label="Room scopes">""" + "".join(
f'<button type="button" data-r="{rid}" aria-pressed="false">{name}</button>' for rid,name,_ in ROOMS) + """</div>
<div class="card pop" style="margin-top:12px"><h3 id="C-roomname">Pick a room</h3><p id="C-roomdesc">Scopes describe example task families — never chemical instructions.</p></div></div>
<div><form class="sim" id="cfgForm" onsubmit="return false">
<label class="fl">Property<select id="C-type"><option>Apartment</option><option>House</option><option>Townhome</option><option>Studio</option></select></label>
<label class="fl">Approx size (sq ft)<input type="number" id="C-size" value="1100" min="0"></label>
<label class="fl">Bedrooms<input type="number" id="C-beds" value="2" min="0" max="8"></label>
<label class="fl">Bathrooms<input type="number" id="C-baths" value="2" min="0" max="8"></label>
<label class="fl">Service level<select id="C-level"><option>Standard</option><option>Deep</option><option>Move-in/out</option></select></label>
<label class="fl">Frequency<select id="C-freq"><option>One-time</option><option>Weekly</option><option>Every 2 weeks</option><option>Every 4 weeks</option></select></label>
<div class="ticket" id="C-sum" aria-live="polite"></div>
<div class="fbtns"><button class="btn coral" type="button" id="C-keep">Keep for booking</button></div>
<div id="C-kept" aria-live="polite" style="font-size:13px"></div></form></div></div></div></section>""" + CONF_JS)

# ---------- CHECKLIST ----------
page("checklist","Room-by-room checklist",
 "Tasks per room, two service levels, optional additions, progress states and a summary that imports into booking.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the checklist</p><h1>Every room, <em>itemized.</em></h1>
<p class="lede">Standard versus deep, task by task. Check things off, watch progress, import the result into booking. Illustrative scopes — no disinfection promises, no chemical guidance.</p>
<div class="pills" id="L-level" role="group" aria-label="Service level"><button data-l="std" aria-pressed="true">Standard</button><button data-l="deep" aria-pressed="false">Deep</button></div></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div id="L-rooms" style="display:grid;gap:10px"></div>
<div><form class="sim" onsubmit="return false"><fieldset><legend>Progress</legend>
<div class="data" id="L-out" aria-live="polite">Nothing checked yet.</div>
<div class="fbtns"><button class="btn coral" type="button" id="L-keep">Import into booking</button><button class="btn line" type="button" id="L-reset">Reset</button></div>
<div id="L-kept" aria-live="polite" style="font-size:13px"></div></fieldset></form></div></div></div></section>
<script>(function(){
var TASKS={kitchen:['Surfaces + backsplash','Sink + faucet','Appliance exteriors','Floors','Trash'],living:['Dust all surfaces','Vacuum + mop','Glass + mirrors','Tidy + cushions'],bed1:['Dust','Vacuum','Linens changed','Surfaces'],bath1:['Scrub tub/shower','Toilet + fixtures','Mirrors','Floors + trash'],office:['Dust desk zone','Vacuum','Trash + bins']};
var DEEP={kitchen:['Cabinet fronts','Grout lines'],living:['Baseboards','Blinds'],bed1:['Under-bed zone','Vents'],bath1:['Grout detail','Fan cover'],office:['Shelves detail','Light switches']};
var level='std',checked={};
function render(){var box=document.getElementById('L-rooms');box.innerHTML='';
Object.keys(TASKS).forEach(function(r){var list=TASKS[r].concat(level==='deep'?(DEEP[r]||[]):[]);
var fs='<fieldset><legend>'+r+'</legend>'+list.map(function(t){var k=r+':'+t;var on=!!checked[k];
return '<label style="display:block;font-size:13.5px;font-weight:400;text-transform:none"><input type="checkbox" data-k="'+k+'"'+(on?' checked':'')+'> '+t+'</label>';}).join('')+'</fieldset>';box.innerHTML+=fs;});
box.querySelectorAll('input').forEach(function(c){c.onchange=function(){checked[c.dataset.k]=c.checked;progress();};});progress();}
function progress(){var total=document.querySelectorAll('#L-rooms input').length;
var done=Object.keys(checked).filter(function(k){return checked[k];}).length;
document.getElementById('L-out').textContent='CHECKED  '+done+' / '+total+'\\nLEVEL  '+level+'\\n'+(done===total&&total?'Every (illustrative) box ticked. The crew still checks on arrival — in fiction.':'Scope notes travel with the booking when imported.');}
document.getElementById('L-level').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;level=b.dataset.l;
document.querySelectorAll('#L-level button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});render();});
document.getElementById('L-keep').onclick=function(){try{localStorage.setItem('sw-checklist',JSON.stringify({level:level,done:Object.keys(checked).filter(function(k){return checked[k];})}));}catch(e){}document.getElementById('L-kept').textContent='Checklist imported for booking (this browser only).';};
document.getElementById('L-reset').onclick=function(){checked={};render();document.getElementById('L-kept').textContent='';};
render();window.__check={progress:progress,counts:function(){return{total:document.querySelectorAll('#L-rooms input').length,done:Object.keys(checked).filter(function(k){return checked[k];}).length};}};})();</script>""")

# ---------- SWEEP ----------
page("sweep","The Clean Sweep",
 "One dusty room, one pointer, one very satisfying shine. A keyboard slider does the same job; reduced motion shows the split state.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the sweep</p><h1>Wipe it <em>clean.</em></h1>
<p class="lede">Drag across the room to shine it — pointer, touch or the slider below. A conceptual illustration, never customer evidence.</p></div></section>
<section class="block"><div class="wrap"><div class="sweep" id="sweepBox">
<div class="dusty"><span class="big">dusty.</span></div>
<div class="cleaned" id="sweepClean"><span class="big">gleaming.</span></div></div>
<fieldset style="margin-top:12px;max-width:780px"><legend>Keyboard shine — <span id="swVal">50%</span></legend>
<input type="range" id="swipe" min="0" max="100" value="50" aria-label="Shine amount"></fieldset>
<p class="data" id="swOut" aria-live="polite" style="max-width:780px">Shine at 50% — halfway to gleaming (conceptually).</p></div></section>
<script>(function(){var box=document.getElementById('sweepBox'),clean=document.getElementById('sweepClean');
var pct=50,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function set(p){pct=Math.max(0,Math.min(100,p));clean.style.clipPath='inset(0 0 0 '+pct+'%)';
document.getElementById('swVal').textContent=pct+'%';
document.getElementById('swipe').value=pct;
document.getElementById('swOut').textContent='Shine at '+pct+'% — '+(pct>=99?'gleaming (conceptually).':pct<=0?'fully dusty (conceptually).':'in progress.');}
function fromEvent(e){var r=box.getBoundingClientRect();var x=((e.touches?e.touches[0].clientX:e.clientX)-r.left)/r.width;set(Math.round((1-x)*100));}
var down=false;
box.addEventListener('pointerdown',function(e){down=true;fromEvent(e);});
addEventListener('pointermove',function(e){if(down)fromEvent(e);});
addEventListener('pointerup',function(){down=false;});
document.getElementById('swipe').addEventListener('input',function(e){set(+e.target.value);});
if(reduce)set(50);set(pct);window.__sweep={set:set};})();</script>""")

# ---------- ESTIMATOR ----------
page("estimator","Service price estimator",
 "One documented pricing model: base, rooms, additions, frequency — bedrooms never double-counted, fees labeled.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest numbers</p><h1>Price the <em>visit.</em></h1>
<p class="lede">Every line visible, every assumption stated. Estimates — never quotes, never promises.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" id="estForm" onsubmit="return false"><fieldset><legend>Home</legend>
<label class="fl">Property<select id="E-type"><option>Apartment</option><option>House</option><option>Townhome</option><option>Studio</option></select></label>
<label class="fl">Bedrooms (in base)<input type="number" id="E-beds" value="2" min="0" max="8"></label>
<label class="fl">Bathrooms (in base)<input type="number" id="E-baths" value="2" min="0" max="8"></label>
<label class="fl">Extra rooms beyond base<input type="number" id="E-extra" value="0" min="0" max="8"></label></fieldset>
<fieldset><legend>Service</legend>
<label class="fl">Level<select id="E-level"><option value="1">Standard</option><option value="1.5">Deep (×1.5)</option><option value="1.8">Move-in/out (×1.8)</option></select></label>
<label class="fl">Frequency<select id="E-freq"><option value="1">One-time</option><option value="0.85">Weekly (−15%)</option><option value="0.9">Every 2 weeks (−10%)</option><option value="0.95">Every 4 weeks (−5%)</option></select></label></fieldset>
<fieldset><legend>Additions (each)</legend><label style="font-size:13px"><input type="checkbox" value="35"> Inside oven +$35</label><label style="font-size:13px"><input type="checkbox" value="30"> Inside fridge +$30</label><label style="font-size:13px"><input type="checkbox" value="25"> Laundry +$25</label><label style="font-size:13px"><input type="checkbox" value="40"> Interior windows +$40</label>
<label class="fl">Example fees %<input type="number" id="E-fee" value="0" min="0" max="30"></label></fieldset></form>
<div><div class="data" id="E-out" aria-live="polite" style="min-height:280px"></div>
<p class="cap">Base covers 2 bed + 2 bath; extra rooms itemized. Model: base $109 by property, $18/room, level multiplier, frequency factor.</p></div></div></div></section>
<script>(function(){var BASEP={Studio:89,Apartment:109,House:149,Townhome:139};
function n(id){return parseFloat(document.getElementById(id).value)||0;}
function calc(){var base=BASEP[document.getElementById('E-type').value]||109;
var rooms=Math.max(0,(n('E-beds')-2))+Math.max(0,(n('E-baths')-2))+n('E-extra');
var roomCharge=rooms*18,lvl=parseFloat(document.getElementById('E-level').value)||1,fq=parseFloat(document.getElementById('E-freq').value)||1;
var adds=0;document.querySelectorAll('#estForm input[type=checkbox]:checked').forEach(function(c){adds+=+c.value;});
var sub=(base+roomCharge)*lvl+adds,dur=Math.round(90+rooms*20+(lvl-1)*60+adds*0.5);
var fee=sub*n('E-fee')/100,tot=sub+fee;
var freq=document.getElementById('E-freq').selectedOptions[0].text;
var o='BASE  $'+base+' ('+document.getElementById('E-type').value+', incl. 2 bed + 2 bath)'
+'\\nEXTRA ROOMS  '+rooms+' × $18 = $'+roomCharge+' (only beyond base — never double-counted)'
+'\\nLEVEL ×'+lvl+' · FREQUENCY '+freq
+'\\nADDITIONS  $'+adds+'\\nFEES (example)  $'+Math.round(fee)
+'\\nVISIT TOTAL  $'+Math.round(tot)+' · ~'+dur+' min (illustrative)'
+'\\nMONTHLY ('+freq+')  $'+Math.round(tot*(fq<1?(fq===0.85?4.33:fq===0.9?2.17:1.08):1));
document.getElementById('E-out').textContent=o;return{tot:tot,dur:dur};}
['E-type','E-beds','E-baths','E-extra','E-level','E-freq','E-fee'].forEach(function(id){document.getElementById(id).addEventListener('change',calc);document.getElementById(id).addEventListener('input',calc);});
document.querySelectorAll('#estForm input[type=checkbox]').forEach(function(c){c.addEventListener('change',calc);});
calc();window.__est=calc;})();</script>""")

# ---------- PLANS ----------
page("plans","Recurring plan designer",
 "One-time, weekly, biweekly, every-four-weeks — with the annual visit counts done right (52 / 26 / 13), pause/skip/cancel modeled.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · honest frequencies</p><h1>Every week <em>means week.</em></h1>
<p class="lede">26 biweekly visits are not two per calendar month — the math below refuses to blur them. Pause, skip and cancel behave like they should.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2">
<form class="sim" onsubmit="return false"><fieldset><legend>Plan</legend>
<label class="fl">Per-visit price (illustrative)<input type="number" id="P-price" value="149" min="0"></label>
<label class="fl">Frequency<select id="P-freq"><option value="1">One-time</option><option value="52">Weekly (52/yr)</option><option value="26">Every 2 weeks (26/yr)</option><option value="13">Every 4 weeks (13/yr)</option></select></label>
<label class="fl">Simulation<select id="P-sim"><option value="active">Active</option><option value="paused">Paused 1 month</option><option value="skip">Skip 2 visits/yr</option><option value="cancel">Cancelled after 6 mo</option></select></label></fieldset>
<div class="data" id="P-out" aria-live="polite"></div></form>
<div class="card pop"><h3>Why 13, not 12</h3><p>Every-four-weeks divides the year, not the month: 52 ÷ 4 = 13 visits. Calendar-monthly would be 12 — a different promise. This page never confuses them, and neither do the invoices in fiction.</p><p class="cap">No dark patterns: cancel lives here, next to join.</p></div></div></div></section>
<script>(function(){function n(id){return parseFloat(document.getElementById(id).value)||0;}
function calc(){var price=n('P-price'),per=+document.getElementById('P-freq').value,sim=document.getElementById('P-sim').value;
var visits=per,note='full year';
if(sim==='paused'&&per>1){visits=Math.max(0,per-Math.round(per/12));note='paused one month';}
if(sim==='skip'&&per>1){visits=Math.max(0,per-2);note='2 visits skipped';}
if(sim==='cancel'){visits=per>1?Math.round(per/2):1;note='cancelled halfway — no fee, no guilt (fiction)';}
var monthly=visits*price/12;
document.getElementById('P-out').textContent='VISITS/YR  '+visits+' ('+note+')\\nPER VISIT  $'+price+'\\nMONTHLY EQUIVALENT  $'+Math.round(monthly)+'\\nANNUAL  $'+Math.round(visits*price)+'\\n\\nFrequencies: weekly 52 · biweekly 26 · 4-weekly 13 — counted, not rounded.';return{visits:visits,monthly:monthly};}
['P-price','P-freq','P-sim'].forEach(function(id){document.getElementById(id).addEventListener('change',calc);document.getElementById(id).addEventListener('input',calc);});
calc();window.__plans=calc;})();</script>""")
print("PART2 PAGES:",len(PAGES))
