#!/usr/bin/env python3
"""Part 2: OUTPUT home, facility, lab, discovery, trainers, schedule."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_fit_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__f__"]=None; del PAGES["__f__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

ZONES=[
 ("strength","Strength Bay","Racks, bars, platforms","#/examples/fitness/strength/","dumbbells.jpg"),
 ("functional","Functional Rig","Rings, ropes, sleds","#/examples/fitness/functional/","rig.jpg"),
 ("conditioning","Engine Room","Rowers, bikes, ski ergs","#/examples/fitness/conditioning/","rower.jpg"),
 ("classes","Class Arena","Capped rosters, loud music","#/examples/fitness/group/","class.jpg"),
 ("mobility","Mobility Loft","Mats, bands, quiet","#/examples/fitness/mobility/","mobility.jpg"),
 ("recovery","Recovery Den","Boots, stretch, shake","#/examples/fitness/portal/","recovery.jpg"),
 ("reception","Front Desk","Check-in, shakes, towels","#/examples/fitness/about/","interior.jpg"),
]
def gym_svg():
    cells={"strength":(20,120,220,180),"functional":(250,120,220,180),"conditioning":(480,120,180,180),
     "classes":(670,120,110,180),"mobility":(20,310,180,60),"recovery":(210,310,180,60),"reception":(590,310,190,60)}
    out=""
    for i,(zid,name,eq,href,img) in enumerate(ZONES,1):
        x,y,w,h=cells[zid]
        out+=f'<g class="hot" data-z="{zid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{x+12}" y="{y+26}">{i}. {name}</text></g>'
    return f"""<svg id="gymSvg" viewBox="0 0 800 400" role="img" aria-label="Illustrated facility plan with seven selectable zones" style="width:100%;background:#17181e;border:1px solid var(--line)">
<style>#gymSvg .hot rect{{fill:#1b1d24;stroke:#8b8d96;stroke-width:2;cursor:pointer}}#gymSvg .hot text{{font:700 14px Arial;fill:#cfd0d8;pointer-events:none}}#gymSvg .hot.on rect{{fill:#c6f02e;stroke:#c6f02e}}#gymSvg .hot.on text{{fill:#101114}}</style>
<text x="400" y="30" text-anchor="middle" font-family="monospace" font-size="11" letter-spacing="3" fill="#8b8d96">FIG.01 — THE FLOOR, CONCEPTUAL · NOT TO SCALE</text>
{out}</svg>"""

TRAINERS=[
 ("TRN-01","Dana Cole","Strength · beginners","strength,beginners","Mon/Tue/Thu","STR-07:00"),
 ("TRN-02","Marcus Webb","Conditioning · engine room","conditioning","Mon/Wed/Fri","MET-06:30"),
 ("TRN-03","Priya Nair","Group fire · small groups","group,smallgroup","Tue/Thu/Sat","PWR-18:00"),
 ("TRN-04","Tomás Rivera","Mobility · recovery","mobility","Mon–Fri","FLOW-12:15"),
 ("TRN-05","Jess Park","Cycling · rhythm rides","cycling","Wed/Fri/Sun","RIDE-17:30"),
 ("TRN-06","Sam Okafor","General coaching · all levels","coaching,beginners","Tue–Sat","PT desk"),
]
PROGRAMS=[
 ("Foundations","beginner","General fitness","3×/wk · 45 min · coached floor","all"),
 ("Barbell Club","strength","Strength","4×/wk · 75 min · racks","all"),
 ("Engine Room","conditioning","Conditioning","3×/wk · 50 min · ergs","all"),
 ("Power Hour","group","Group training","5×/wk · 60 min · capped 14","group"),
 ("Rhythm Ride","cycling","Group training","4×/wk · 45 min · bikes","group"),
 ("Move Well","mobility","Mobility","daily · 30 min · loft","all"),
 ("1-on-1","coaching","Personal coaching","by appointment · 60 min","coach"),
 ("Squad of Four","smallgroup","Group training","3×/wk · 60 min · capped 4","group"),
]
CLASSES=[
 ("STR-07:00","Mon",420,60,"strength","TRN-01","Strength Bay",16),
 ("MET-06:30","Mon",390,45,"conditioning","TRN-02","Engine Room",20),
 ("PWR-18:00","Mon",1080,60,"group","TRN-03","Class Arena",14),
 ("FLOW-12:15","Mon",735,30,"mobility","TRN-04","Mobility Loft",18),
 ("RIDE-17:30","Mon",1050,45,"cycling","TRN-05","Engine Room",24),
 ("STR-07:00","Wed",420,60,"strength","TRN-01","Strength Bay",16),
 ("PWR-18:00","Wed",1080,60,"group","TRN-03","Class Arena",14),
 ("RIDE-17:30","Wed",1050,45,"cycling","TRN-05","Engine Room",24),
 ("MET-06:30","Fri",390,45,"conditioning","TRN-02","Engine Room",20),
 ("FLOW-12:15","Fri",735,30,"mobility","TRN-04","Mobility Loft",18),
 ("PWR-09:00","Sat",540,60,"group","TRN-03","Class Arena",14),
 ("RIDE-10:00","Sun",600,45,"cycling","TRN-05","Engine Room",24),
]

# ---------- HOME ----------
page("","train loud, recover louder",
 "OUTPUT Athletics — a fictional athletic club with a kinetic identity: facility explorer, movement lab, capped classes, honest memberships and coach-led everything.",
 """<section class="block"><div class="wrap"><div class="hero-grid"><div>
<p class="kick">rep 01 — the club issue · fictional gym</p>
<h1>sweat is <em>data.</em></h1>
<p class="lede">OUTPUT is a fictional athletics club with a loud identity and honest operations: capped classes, coached floors, membership math that adds up. Nothing here books, bills or trains anyone real.</p>
<div class="actions"><a class="btn" href="/examples/fitness/schedule/">See the schedule</a><a class="btn ghost" href="/examples/fitness/discovery/">Find your program</a></div>
<p class="cap">R.01 — seven zones · six coaches · capped everything</p></div>
<figure class="hero-fig"><img src="/assets/omega/output/hero-lift.jpg" alt="Fictional athlete barbell squat in a dark gym" fetchpriority="high"><p class="cap">Under the bar — fictional study</p></figure></div>
<canvas class="vector" id="vec-home" role="img" aria-label="Animated velocity vector field"></canvas>
<p class="cap">Velocity field — original canvas; still when reduced-motion is set or offscreen.</p></div></section>""" + VECTOR_JS + """
<section class="block"><div class="wrap"><p class="kick">pick a lane</p><h2>three ways <em>in.</em></h2>
<div class="lanes"><div><p class="no">01</p><h3>Explore the floor</h3><p>Seven zones, equipment lists, etiquette. The plan responds.</p><a href="/examples/fitness/facility/">Open →</a></div>
<div><p class="no">02</p><h3>Join a class</h3><p>Capped rosters, waitlists that promote, conflicts prevented.</p><a href="/examples/fitness/schedule/">Open →</a></div>
<div><p class="no">03</p><h3>Meet a coach</h3><p>Six fictional obsessions, one shared schedule, zero credential theater.</p><a href="/examples/fitness/trainers/">Open →</a></div></div></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div class="card lime-top"><h3>The membership designer</h3><p>Compare open, group, all-access and coaching — pause and cancel live next to join.</p><a class="more" href="/examples/fitness/membership/">Design yours →</a></div>
<div class="card"><h3>The honest calculator</h3><p>Inquiries to members to retained cohort — with capacity caps and churn stated.</p><a class="more" href="/examples/fitness/calculator/">Open the calculator →</a></div></div></div></section>""", BASE+"/")

# ---------- FACILITY ----------
page("facility","Facility explorer",
 "Seven selectable zones on an illustrated plan — equipment, etiquette and photographs. Conceptual, never measured.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the floor</p><h1>Seven zones, <em>zero guesswork.</em></h1>
<p class="lede">An illustrated plan (a strong isometric alternative where flat plans decide better than 3D — disclosed honestly). Select a zone number or name.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>""" + gym_svg() + """
<p class="cap">FIG.01 · fictional study · keyboard parity in the zone list</p></div>
<div><div class="pills" id="zoneList" role="group" aria-label="Facility zones">""" + "".join(
f'<button data-z="{z}" aria-pressed="false" type="button">{n}</button>' for z,n,_,_,_ in ZONES) + """</div>
<div class="card lime-top" style="margin-top:12px"><h3 id="zoneName">Select a zone</h3><p id="zoneDesc"></p>
<figure style="margin:12px 0"><img class="frame" id="zoneImg" src="/assets/omega/output/rig.jpg" alt="Zone photograph — fictional study"><p class="cap">Zone photograph — fictional study</p></figure>
<div class="actions"><a class="btn" id="zoneLink" href="/examples/fitness/strength/">Read more</a></div></div></div></div></div></section>
<script>(function(){var data=""" + "{" + ",".join(f'{z}:{{name:"{n}",desc:"{e}",href:"{h}",img:"/assets/omega/output/{im}"}}' for z,n,e,h,im in ZONES) + "}" + """;
function pick(z){var d=data[z];if(!d)return;
document.querySelectorAll('#gymSvg .hot').forEach(function(g){g.classList.toggle('on',g.dataset.z===z);});
document.querySelectorAll('#zoneList [data-z]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.z===z));});
document.getElementById('zoneName').textContent=d.name;
document.getElementById('zoneDesc').textContent=d.desc;
document.getElementById('zoneImg').src=d.img;
document.getElementById('zoneLink').href=d.href;}
document.querySelectorAll('#gymSvg .hot').forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.z);});});
document.getElementById('zoneList').addEventListener('click',function(e){var b=e.target.closest('button');if(b)pick(b.dataset.z);});
pick('strength');window.__facility={pick:pick};})();</script>""")

# ---------- LAB ----------
page("lab","Movement laboratory",
 "An educational squat-cycle abstraction with tempo control, joint readouts and plane views — labeled illustration, never biomechanics.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the lab</p><h1>One rep, <em>examined.</em></h1>
<p class="lede">A stick figure, a sine wave, three planes. Educational abstraction — no diagnosis, no prescription, no unsafe instruction.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>
<canvas id="labCv" width="520" height="380" style="width:100%;background:#0c0d12;border:1px solid var(--line)" role="img" aria-label="Animated stick-figure squat cycle"></canvas>
<fieldset style="margin-top:12px"><legend>Tempo</legend><div class="pills" id="labTempo" role="group" aria-label="Tempo"><button data-t="1" aria-pressed="true">Full speed</button><button data-t="0.25" aria-pressed="false">Quarter speed</button><button data-t="0" aria-pressed="false">Paused</button></div></fieldset>
<fieldset style="margin-top:12px"><legend>Plane</legend><div class="pills" id="labPlane" role="group" aria-label="Movement plane"><button data-p="sagittal" aria-pressed="true">Sagittal</button><button data-p="frontal" aria-pressed="false">Frontal</button><button data-p="transverse" aria-pressed="false">Transverse</button></div></fieldset>
<div class="fbtns"><button class="btn line" type="button" id="labReset">Reset cycle</button></div></div>
<div><h2>What you are <em>seeing.</em></h2><p style="max-width:60ch">Hip and knee angles driven by one phase variable — down, pause, up. Planes change the schematic, not the body.</p>
<div class="data" id="labOut" aria-live="polite"></div>
<p class="cap">Illustrative angles — not measured, not normative, not medical.</p></div></div></div></section>
<script>(function(){var cv=document.getElementById('labCv'),ctx=cv.getContext('2d');
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var ph=0,tempo=reduce?0:1,plane='sagittal';
function frame(dt){ph+=dt*1.4*tempo;
var depth=(Math.sin(ph)+1)/2,knee=170-80*depth,hip=175-85*depth;
ctx.clearRect(0,0,520,380);ctx.strokeStyle='#2a2d36';ctx.lineWidth=1;
for(var gx=20;gx<520;gx+=26){ctx.beginPath();ctx.moveTo(gx,0);ctx.lineTo(gx,380);ctx.stroke();}
var cx=260,gy=320,thigh=90,shin=90,torso=110;
function pt(x,y,a,l){return[x+Math.cos(a)*l,y-Math.sin(a)*l];}
ctx.lineWidth=7;ctx.lineCap='round';
if(plane==='sagittal'){
var ka=[cx,gy-20],kr=(-90-depth*70)*Math.PI/180;
var hipP=pt(ka[0],ka[1],Math.PI/2+(1-depth)*.5,thigh);
var sho=pt(hipP[0],hipP[1],Math.PI/2.3,torso);
var ank=pt(ka[0],ka[1],-Math.PI/2,shin);
ctx.strokeStyle='#c6f02e';ctx.beginPath();ctx.moveTo(ka[0],ka[1]);ctx.lineTo(hipP[0],hipP[1]);ctx.lineTo(sho[0],sho[1]);ctx.stroke();
ctx.strokeStyle='#f4f3ec';ctx.beginPath();ctx.moveTo(ka[0],ka[1]);ctx.lineTo(ank[0],ank[1]);ctx.stroke();
ctx.fillStyle='#ff6b57';[ka,hipP,sho,ank].forEach(function(p){ctx.beginPath();ctx.arc(p[0],p[1],8,0,7);ctx.fill();});
ctx.fillStyle='#8b8d96';ctx.font='12px monospace';ctx.fillText('KNEE ~'+Math.round(knee)+'° (illustrative)',20,30);ctx.fillText('HIP ~'+Math.round(hip)+'° (illustrative)',20,50);
}else{
ctx.strokeStyle='#c6f02e';ctx.beginPath();ctx.arc(cx,190,60+40*depth,0,7);ctx.stroke();
ctx.fillStyle='#f4f3ec';ctx.beginPath();ctx.arc(cx,190,10,0,7);ctx.fill();
ctx.fillStyle='#8b8d96';ctx.font='12px monospace';ctx.fillText(plane.toUpperCase()+' VIEW — schematic only',20,30);
}
document.getElementById('labOut').textContent='PHASE  '+Math.round((ph*180/Math.PI)%360)+'°\\nKNEE ~'+Math.round(knee)+'° · HIP ~'+Math.round(hip)+'° (illustrative)\\nTEMPO  '+(tempo===0?'paused':tempo+'×')+' · PLANE  '+plane;}
var last=null;function loop(t){if(last==null)last=t;var dt=Math.min((t-last)/1000,.05);last=t;frame(dt);requestAnimationFrame(loop);}
requestAnimationFrame(loop);
document.getElementById('labTempo').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;tempo=+b.dataset.t;
document.querySelectorAll('#labTempo button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
document.getElementById('labPlane').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;plane=b.dataset.p;
document.querySelectorAll('#labPlane button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});});
document.getElementById('labReset').onclick=function(){ph=0;};
window.__lab={frame:frame,set:function(t,p){tempo=t;plane=p;},get:function(){return{tempo:tempo,plane:plane,ph:ph};}};})();</script>""")

# ---------- DISCOVERY ----------
page("discovery","Program discovery",
 "Browse by goal, format, duration and level — preferences, never assessment. No intensity, calorie or outcome promises.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · discovery</p><h1>Browse, <em>don't test.</em></h1>
<p class="lede">Filters return matching fictional programs with session shapes and availability. Training decisions belong with qualified coaches.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><form class="sim" id="disForm" onsubmit="return false">
<label class="fl">Goal<select id="F-goal"><option value="">Any</option><option>strength</option><option>conditioning</option><option>group</option><option>coaching</option><option>mobility</option><option>beginner</option></select></label>
<label class="fl">Format<select id="F-fmt"><option value="">Any</option><option>General fitness</option><option>Group training</option><option>Personal coaching</option></select></label>
<label class="fl">Level<select id="F-lvl"><option value="">Any</option><option>all</option><option>group</option><option>coach</option></select></label></form>
<div><div id="disList" style="display:grid;gap:10px">""" + "".join(
f'<div class="card" data-g="{g}" data-f="{d}" data-l="{ml}"><h3>{n}</h3><p>{d} · {sched} · {ml}</p></div>'
for n,g,d,sched,ml in [("Foundations","beginner","General fitness","3×/wk · 45 min","all"),("Barbell Club","strength","General fitness","4×/wk · 75 min","all"),("Engine Room","conditioning","General fitness","3×/wk · 50 min","all"),("Power Hour","group","Group training","5×/wk · 60 min","group"),("Rhythm Ride","group","Group training","4×/wk · 45 min","group"),("Move Well","mobility","General fitness","daily · 30 min","all"),("1-on-1","coaching","Personal coaching","by appt · 60 min","coach"),("Squad of Four","group","Group training","3×/wk · 60 min","group")] ) + """</div>
<p class="cap" id="disCount" aria-live="polite"></p></div></div></div></section>
<script>(function(){function apply(){var g=document.getElementById('F-goal').value,f=document.getElementById('F-fmt').value,l=document.getElementById('F-lvl').value;var n=0;
document.querySelectorAll('#disList .card').forEach(function(c){var ok=(!g||c.dataset.g===g)&&(!f||c.dataset.f===f)&&(!l||c.dataset.l===l);c.style.display=ok?'':'none';if(ok)n++;});
document.getElementById('disCount').textContent=n+' program(s) match — browsing only.';}
['F-goal','F-fmt','F-lvl'].forEach(function(id){document.getElementById(id).addEventListener('change',apply);});
apply();window.__discover={apply:apply};})();</script>""")

# ---------- TRAINERS ----------
page("trainers","Trainer directory",
 "Six fictional coaches — interests, schedules, classes. Personas with persistent IDs, never resumes.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the coaches (all fictional)</p><h1>Pick an <em>obsession.</em></h1>
<p class="lede">Interests and class associations only — no certifications, achievements or testimonials. TRN-01…TRN-06 run through schedule, booking and desk.</p>
<div class="pills" id="trnF" role="group" aria-label="Filter trainers"><button data-f="all" aria-pressed="true">Everyone</button><button data-f="strength" aria-pressed="false">Strength</button><button data-f="conditioning" aria-pressed="false">Conditioning</button><button data-f="group" aria-pressed="false">Group</button><button data-f="mobility" aria-pressed="false">Mobility</button><button data-f="beginners" aria-pressed="false">Beginners</button><button data-f="coaching" aria-pressed="false">Coaching</button></div></div></section>
<section class="block"><div class="wrap"><div class="lanes" id="trnGrid">""" + "".join(
f"""<div data-tags="{tags}"><p class="no">{sid} · {days}</p><h3>{n}</h3><p>{sp}.</p><p class="cap">Teaches {cls} · fictional persona</p><div class="actions" style="margin-top:6px"><a class="btn ghost" href="{BASE}/schedule/">Classes</a><a class="btn ghost" href="{BASE}/booking/?coach={sid}">Inquire</a></div></div>"""
for sid,n,sp,tags,days,cls in TRAINERS) + """</div></div></section>
<script>(function(){document.getElementById('trnF').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.dataset.f;
document.querySelectorAll('#trnF button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
document.querySelectorAll('#trnGrid>div').forEach(function(d){d.style.display=(f==='all'||d.dataset.tags.indexOf(f)>=0)?'':'none';});});
var q=(location.search.match(/coach=(TRN-\\d\\d)/)||[])[1];
window.__trainers={filter:function(f){document.querySelector('[data-f="'+f+'"]').click();}};})();</script>""")

ROOMS=[
 ("kitchen","Kitchen"),
 ("living","Living room"),
 ("bed1","Bedroom 1"),
 ("bed2","Bedroom 2"),
 ("bath1","Bathroom 1"),
 ("bath2","Bathroom 2"),
 ("office","Home office"),
 ("hall","Hallways"),
]
def house_svg():
    cells={"kitchen":(20,180,180,120),"living":(210,180,240,120),"bed1":(460,180,150,120),"bed2":(620,180,160,120),
     "bath1":(20,60,130,110),"bath2":(160,60,130,110),"office":(460,60,150,110),"hall":(620,60,160,110)}
    out=""
    for i,(rid,name) in enumerate(ROOMS,1):
        x,y,w,h=cells[rid]
        out+=f'<g class="hot" data-r="{rid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{x+12}" y="{y+26}">{i}. {name}</text></g>'
    return f"""<svg id="houseSvg" viewBox="0 0 800 360" role="img" aria-label="Illustrated house plan with eight selectable rooms" style="width:100%;background:#fff;border:3px solid var(--ink);border-radius:20px">
<style>#houseSvg .hot rect{{fill:#fdf6e9;stroke:#20222e;stroke-width:3;cursor:pointer}}#houseSvg .hot text{{font:700 15px Arial;fill:#20222e;pointer-events:none}}#houseSvg .hot.on rect{{fill:#ffd23f}}#houseSvg .hot.sel rect{{fill:#ff6b57}}#houseSvg .hot.sel text{{fill:#fff}}</style>
<text x="400" y="30" text-anchor="middle" font-family="monospace" font-size="11" letter-spacing="3" fill="#5c5c66">FIG.01 — THE HOUSE, CONCEPTUAL</text>
<path d="M330 56 L400 18 L470 56" fill="none" stroke="#20222e" stroke-width="3"/>{out}</svg>"""

# ---------- CONFIGURATOR ----------
CONF_JS = r"""
<script>(function(){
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
document.querySelectorAll('#C-scope button').forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.r===r));});
sel[r]=true;draw();summary();}
document.getElementById('C-keep').onclick=function(){try{localStorage.setItem('sw-config',JSON.stringify({sum:summary(),rooms:Object.keys(sel).filter(function(k){return sel[k];}),level:document.getElementById('C-level').value,freq:document.getElementById('C-freq').value}));}catch(e){}document.getElementById('C-kept').textContent='Configuration kept for booking (this browser only).';};
draw();summary();window.__config={summary:summary,sel:function(){return sel;},pick:pick};})();
</script>"""
page("configurator","Home configurator",
 "An illustrated eight-room house that responds to your picks — scopes, summary and keep-for-booking included.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the house</p><h1>Point at <em>rooms.</em></h1>
<p class="lede">Toggle rooms on the plan or in the list — the summary updates live. Scopes are illustrative; durations are examples, never promises.</p></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div>""" + house_svg() + """
<p class="cap">FIG.01 · fictional study · keyboard parity in the room list</p>
<div class="pills" id="C-scope" role="group" aria-label="Room scopes"><button type="button" data-r="kitchen" aria-pressed="false">Kitchen</button><button type="button" data-r="living" aria-pressed="false">Living room</button><button type="button" data-r="bed1" aria-pressed="false">Bedroom 1</button><button type="button" data-r="bed2" aria-pressed="false">Bedroom 2</button><button type="button" data-r="bath1" aria-pressed="false">Bathroom 1</button><button type="button" data-r="bath2" aria-pressed="false">Bathroom 2</button><button type="button" data-r="office" aria-pressed="false">Home office</button><button type="button" data-r="hall" aria-pressed="false">Hallways</button></div>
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
function set(p){p=Math.round(p);if(p>96)p=100;if(p<4)p=0;pct=Math.max(0,Math.min(100,p));clean.style.clipPath='inset(0 0 0 '+pct+'%)';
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


# ---------- SCHEDULE ----------
SCHED_ARR = "[" + ",".join('{id:"%s",day:"%s",t:%s,dur:%s,cat:"%s",tr:"%s",zone:"%s",cap:%s}' % (i,d,t,du,c,tr,z,cap) for i,d,t,du,c,tr,z,cap in CLASSES) + "];"
page("schedule","Class schedule",
 "A deterministic weekly template with capacities, waitlists and conflict prevention — fictional inventory, honest mechanics.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the week</p><h1>Capped, <em>always.</em></h1>
<p class="lede">Every class states trainer, zone, duration, capacity and remaining spaces. Overlaps blocked, waitlists promoted, cancellations released.</p>
<div class="pills" id="schDay" role="group" aria-label="Day filter"><button data-d="all" aria-pressed="true">All week</button><button data-d="Mon" aria-pressed="false">Mon</button><button data-d="Wed" aria-pressed="false">Wed</button><button data-d="Fri" aria-pressed="false">Fri</button><button data-d="Sat" aria-pressed="false">Sat</button><button data-d="Sun" aria-pressed="false">Sun</button></div></div></section>
<section class="block"><div class="wrap"><div class="sched" id="schList"></div>
<p class="cap">Deterministic fictional inventory · remaining spaces computed from local bookings</p>
<div class="actions"><a class="btn" href="/examples/fitness/booking/">Book from this schedule</a></div></div></section>
<script>(function(){
var CL=""" + SCHED_ARR + """;
function fmt(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0');}
function books(){try{return JSON.parse(localStorage.getItem('of-bookings')||'[]');}catch(e){return[];}}
function render(day){var box=document.getElementById('schList');box.innerHTML='';
CL.filter(function(c){return day==='all'||c.day===day;}).forEach(function(c){
var n=books().filter(function(b){return b.classId===c.id&&b.st!=='Cancelled';}).length;
var left=c.cap-n,full=left<=0;
var w=books().filter(function(b){return (b.wait||[]).indexOf(c.id)>=0;}).length;
box.innerHTML+='<div class="sclass'+(full?' full':'')+'"><div><b>'+c.id+' · '+c.cat+'</b><small>'+c.day+' '+fmt(c.t)+' · '+c.dur+' min · '+c.tr+' · '+c.zone+' · eligibility: open+</small></div><div class="spots'+(left<=3&&!full?' low':'')+'">'+(full?'FULL':' '+left+' left')+(w?' · waitlist '+w:'')+'</div></div>';});}
document.getElementById('schDay').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
document.querySelectorAll('#schDay button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});render(b.dataset.d);});
render('all');window.__sched={classes:function(){return CL;},books:books,render:render};})();</script>""")
print("PART2 PAGES:",len(PAGES))
