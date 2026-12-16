#!/usr/bin/env python3
"""Part 2: Bore & Stroke home, explorer, assembly, motion, inspection, planner."""
import os
exec(open(os.path.expanduser("~/deploylocal-muse-worktree/tools/gen_auto_part1.py")).read().replace(
 'PAGES={}', 'PAGES={}; PAGES["__h__"]=None; del PAGES["__h__"]'))
BASE, BRAND, CSS, IMG = BASE, BRAND, CSS, IMG

SYSTEMS=[
 ("engine","Engine","Front bay","Combustion, air, fuel and spark — symptoms documented, causes tested on the vehicle.",(610,225,"/examples/auto-repair/engine/")),
 ("transmission","Transmission","Center tunnel","Shifting behavior and fluid condition — assessed on the hoist, never from text.",(470,272,"/examples/auto-repair/transmission/")),
 ("brakes","Braking","Front wheel","Pads, rotors, fluid, lines — measured against specification, reported in three states.",(648,292,"/examples/auto-repair/brakes/")),
 ("suspension","Suspension","Rear wheel","Shocks, bushings, joints — play and leakage checked, comfort and control explained.",(168,290,"/examples/auto-repair/suspension/")),
 ("steering","Steering","Front axle","Rack, tie rods, alignment — looseness is priority language, always.",(560,258,"/examples/auto-repair/suspension/")),
 ("cooling","Cooling","Nose","Radiator, hoses, thermostat — overheating means stop safely and shut down.",(700,238,"/examples/auto-repair/cooling/")),
 ("electrical","Electrical","Mid body","Battery, charging, starting — tested with equipment, never guessed from clicks.",(400,196,"/examples/auto-repair/electrical/")),
 ("drivetrain","Drivetrain","Underbody","Axles, joints, differentials — noise and vibration traced on the road and the rack.",(330,272,"/examples/auto-repair/transmission/")),
 ("wheels","Wheels & tires","Rear wheel","Tread, pressure, age, alignment — the only contact patches you own.",(120,292,"/examples/auto-repair/tires/")),
 ("climate","Climate","Cabin","Compressor, pressures, cabin filter — licensed refrigerant work, performance-tested.",(330,180,"/examples/auto-repair/climate/")),
]
def car_svg():
    dots=""
    for i,(sid,name,zone,desc,(x,y,href)) in enumerate(SYSTEMS,1):
        dots+=f'<g class="hot" data-s="{sid}"><circle cx="{x}" cy="{y}" r="13"/><text x="{x}" y="{y+5}">{i}</text></g>'
    return f"""<svg id="carSvg" viewBox="0 0 800 360" role="img" aria-label="Simplified conceptual side view of a generic sedan with ten numbered explorable systems" style="width:100%;background:var(--card);border:2px solid var(--ink)">
<style>#carSvg .hot circle{{fill:#fff;stroke:#23211c;stroke-width:2.5;cursor:pointer}}#carSvg .hot text{{text-anchor:middle;font:700 13px monospace;fill:#23211c;pointer-events:none}}#carSvg .hot.on circle{{fill:#d9531a;stroke:#23211c}}#carSvg .hot.on text{{fill:#fff}}#carSvg .hot:focus{{outline:none}}#carSvg .hot:focus circle{{stroke:#d9531a;stroke-width:4}}</style>
<line x1="20" y1="318" x2="780" y2="318" stroke="#23211c" stroke-width="3"/>
<path d="M70 300 L80 240 L150 232 L210 170 L330 158 L470 160 L560 205 L700 215 L730 250 L735 300 Z" fill="#f4f1ea" stroke="#23211c" stroke-width="3"/>
<path d="M225 172 L320 162 L455 164 L535 202 L225 202 Z" fill="#dfe4e2" stroke="#23211c" stroke-width="2.5"/>
<line x1="340" y1="162" x2="340" y2="202" stroke="#23211c" stroke-width="2"/>
<circle cx="170" cy="298" r="42" fill="#23211c"/><circle cx="170" cy="298" r="20" fill="#f4f1ea" stroke="#d9531a" stroke-width="3"/>
<circle cx="630" cy="298" r="42" fill="#23211c"/><circle cx="630" cy="298" r="20" fill="#f4f1ea" stroke="#d9531a" stroke-width="3"/>
<rect x="700" y="232" width="26" height="12" fill="#d9531a" stroke="#23211c" stroke-width="2"/>
<rect x="72" y="252" width="14" height="12" fill="#23211c"/>
<text x="400" y="345" text-anchor="middle" font-family="monospace" font-size="11" letter-spacing="3" fill="#5c665f">FIG.01 — GENERIC SEDAN, SIMPLIFIED · NOT A REPAIR REFERENCE</text>
{dots}</svg>"""

GEAR_JS = r"""
<script>(function(){var cv=document.getElementById('gear-cv');if(!cv)return;var ctx=cv.getContext('2d');
var W,H,dpr=Math.min(devicePixelRatio||1,2);function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}size();addEventListener('resize',size);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;var t=0,run=!reduce;
function gear(cx,cy,r,teeth,ang,col){ctx.save();ctx.translate(cx,cy);ctx.rotate(ang);ctx.beginPath();ctx.fillStyle='#35322a';ctx.strokeStyle=col;ctx.lineWidth=3;
for(var i=0;i<teeth;i++){var a=i/teeth*Math.PI*2;var x1=Math.cos(a)*r,y1=Math.sin(a)*r,x2=Math.cos(a)*r*1.18,y2=Math.sin(a)*r*1.18;
ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);}ctx.stroke();ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.fill();ctx.stroke();
ctx.beginPath();ctx.arc(0,0,r*.25,0,7);ctx.fillStyle='#f4f1ea';ctx.fill();ctx.stroke();ctx.restore();}
function draw(){t+=.01;ctx.clearRect(0,0,W,H);ctx.fillStyle='#23211c';ctx.fillRect(0,0,W,H);
var g1={x:W*.32,y:H/2,r:70,teeth:12},g2={x:W*.32+70+52,y:H/2,r:52,teeth:9};
gear(g1.x,g1.y,g1.r,g1.teeth,t,'#d9531a');gear(g2.x,g2.y,g2.r,g2.teeth,-t*(12/9)+.3,'#e8e2cc');
ctx.fillStyle='#8f968f';ctx.font='12px monospace';ctx.fillText('12 TEETH · DRIVER',W*.32-70,H/2+110);ctx.fillText('9 TEETH · RATIO 4:3',W*.32+70+52-70,H/2+92);
if(run)requestAnimationFrame(draw);}
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!reduce){if(!run){run=true;draw();}}},{threshold:.05});io.observe(cv);
document.addEventListener('visibilitychange',function(){if(document.hidden)run=false;else if(!reduce){run=true;draw();}});
draw();})();</script>"""

# ---------- HOME ----------
page("", "The garage that shows its work",
 "Bore & Stroke Automotive — a fictional technical-publication garage: interactive system explorer, exploded brake study, motion lab, transparent estimates and honest economics.",
 f"""<section class="block"><div class="wrap"><div class="hero-grid"><div>
<p class="kick">N°14 — the garage issue · fictional shop</p>
<h1>Torque you <em>can read.</em></h1>
<p class="lede">Bore & Stroke is a fictional independent garage drawn like a technical publication: annotated diagrams, measured findings, estimates you can approve line by line. Nothing here diagnoses, invoices or turns a wrench for real.</p>
<div class="actions"><a class="btn org" href="{BASE}/explorer/">Explore the vehicle</a><a class="btn" href="{BASE}/appointment/">Book service</a></div>
<p class="cap">P.01 — ten systems · one exploded brake · three honest finding states</p></div>
<figure class="hero-fig"><img src="{IMG}/hero-bay.jpg" alt="Fictional workshop study: sedan on a lift in a clean service bay" fetchpriority="high"><p class="cap">Bay study — fictional workshop · no customer vehicles</p></figure></div>
<canvas class="gears" id="gear-cv" role="img" aria-label="Two meshing parametric gears turning at a 4 to 3 ratio" style="margin-top:30px"></canvas>
<p class="cap">Procedural gears — original canvas geometry; still when reduced-motion is set or offscreen.</p></div></section>{GEAR_JS}
<section class="block"><div class="wrap"><p class="kick">N°02 — systems</p><h2>Ten systems, <em>zero jargon walls.</em></h2>
<div class="callouts">"""+"".join(
f'<div><p class="no">0{i+1}</p><h3>{n}</h3><p>{z}.</p><a href="{BASE}/explorer/">Study →</a></div>' for i,(n,z) in enumerate([("Engine","front bay"),("Brakes","measured friction"),("Suspension","ride & control"),("Electrical","tested, not guessed"),("Tires","contact patches"),("Cooling","stop-and-shut-down")])) + f"""</div>
<div class="actions"><a class="btn" href="{BASE}/explorer/">Open the full explorer</a><a class="btn line" href="{BASE}/inspection/">See an inspection</a></div></div></section>
<section class="block"><div class="wrap"><div class="grid2"><div class="card org-top"><h3>The transparent estimate</h3><p>Parts and labor separated, approve or decline line by line, totals that reconcile. Fictional numbers, real arithmetic.</p><a class="more" href="/examples/auto-repair/estimate/">Review an estimate →</a></div>
<div class="card"><h3>The honest calculator</h3><p>What extra inquiries are worth after attendance, authorization, capacity and margins — shown with the math.</p><a class="more" href="{BASE}/calculator/">Open the calculator →</a></div></div></div></section>""", BASE+"/")

# ---------- EXPLORER ----------
sys_js = "{"+",".join(f'{s}:[{x},{y}]' for s,_,_,_,(x,y,_) in SYSTEMS)+"}"
sys_data = "["+",".join(f'{{id:"{s}",name:"{n}",zone:"{z}",desc:{d!r},href:"{h}"}}' for s,n,z,d,(x,y,h) in SYSTEMS)+"]"
page("explorer","Vehicle system explorer",
 "Ten explorable systems on a simplified conceptual sedan — highlight, description, service links and a professional-assessment entry point.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · the explorer</p><h1>One car, <em>ten chapters.</em></h1>
<p class="lede">A simplified conceptual illustration — not a repair manual, not a model of any production vehicle. Select a number on the drawing or a chapter below.</p></div></section>
<section class="block"><div class="wrap"><div class="sysgrid"><div>""" + car_svg() + """
<p class="cap">FIG.01 · fictional study · static when reduced-motion is set</p></div>
<div><div class="syslist" id="sysList" role="group" aria-label="Vehicle systems">"""+"".join(
f'<button data-s="{s}" aria-pressed="false" type="button"><b>{i}. {n}</b><small>{z}</small></button>' for i,(s,n,z,_,_) in enumerate(SYSTEMS,1))+"""</div>
<div class="card org-top" style="margin-top:12px"><h3 id="sysName">Select a system</h3><p id="sysDesc">Ten numbered chapters. Each links to its service page and its inspection states.</p><div class="actions"><a class="btn" id="sysLink" href="/examples/auto-repair/repair/">Read the service page</a></div></div></div></div></div></section>
<script>(function(){var data="""+sys_data+""";
function pick(id){data.forEach(function(d){var on=d.id===id;
document.querySelectorAll('#sysList [data-s="'+d.id+'"]').forEach(function(b){b.setAttribute('aria-pressed',String(on));});
document.querySelectorAll('#carSvg .hot[data-s="'+d.id+'"]').forEach(function(g){g.classList.toggle('on',on);});});
var d=data.filter(function(x){return x.id===id;})[0];
document.getElementById('sysName').textContent=d.name+' — '+d.zone;
document.getElementById('sysDesc').textContent=d.desc;
document.getElementById('sysLink').href=d.href;document.getElementById('sysLink').textContent='Read about '+d.name.toLowerCase();}
document.getElementById('sysList').addEventListener('click',function(e){var b=e.target.closest('button');if(b)pick(b.dataset.s);});
document.querySelectorAll('#carSvg .hot').forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.s);});
g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(g.dataset.s);}});});
pick('engine');window.__explorer={pick:pick};})();</script>""")

# ---------- ASSEMBLY ----------
page("assembly","Exploded brake assembly",
 "An interactive exploded study of a disc brake: separate the stack, highlight components, rotate the rotor — educational, never procedural.",
 f"""<section class="block"><div class="wrap"><p class="kick">Signature · exploded study</p><h1>One brake, <em>four layers.</em></h1>
<p class="lede">Drag the separation control or pick a component. General education only — no repair procedures, no torque specifications, no disassembly instructions for safety-critical parts.</p></div></section>
<section class="block"><div class="wrap"><div class="sysgrid"><div>
<svg id="brakeSvg" viewBox="0 0 520 340" role="img" aria-label="Exploded disc brake study with four separable layers" style="width:100%;background:var(--card);border:2px solid var(--ink)">
<text x="16" y="28" font-family="monospace" font-size="11" letter-spacing="2" fill="#5c665f">FIG.02 — DISC BRAKE, CONCEPTUAL</text>
<g id="L-hub"><rect x="60" y="120" width="70" height="100" fill="#35322a" stroke="#23211c" stroke-width="3"/><text x="95" y="240" text-anchor="middle" font-family="monospace" font-size="11" fill="#e8e2cc">HUB</text></g>
<g id="L-rotor"><circle id="rotorDisc" cx="230" cy="170" r="80" fill="none" stroke="#5c665f" stroke-width="26"/><circle cx="230" cy="170" r="30" fill="#35322a" stroke="#23211c" stroke-width="3"/><text x="230" y="290" text-anchor="middle" font-family="monospace" font-size="11" fill="#23211c">ROTOR</text></g>
<g id="L-pads"><rect x="330" y="100" width="26" height="140" fill="#d9531a" stroke="#23211c" stroke-width="3"/><rect x="380" y="100" width="26" height="140" fill="#d9531a" stroke="#23211c" stroke-width="3"/><text x="368" y="270" text-anchor="middle" font-family="monospace" font-size="11" fill="#23211c">PADS</text></g>
<g id="L-cal"><rect x="430" y="90" width="60" height="160" fill="#23211c"/><text x="460" y="270" text-anchor="middle" font-family="monospace" font-size="11" fill="#e8e2cc">CALIPER</text></g>
</svg>
<fieldset style="margin-top:12px"><legend>Separation — <span id="sepVal">40%</span></legend><input type="range" id="sep" min="0" max="100" value="40" aria-label="Exploded separation amount"></fieldset>
<fieldset><legend>Options</legend><div class="pills"><button id="rotBtn" aria-pressed="false" type="button">Rotate rotor</button></div></fieldset></div>
<div><div class="syslist" id="partList" role="group" aria-label="Brake components">
<button data-p="hub" aria-pressed="false" type="button"><b>Hub</b><small>mounts the assembly</small></button>
<button data-p="rotor" aria-pressed="false" type="button"><b>Rotor</b><small>friction surface, measured</small></button>
<button data-p="pads" aria-pressed="false" type="button"><b>Pads</b><small>friction material, wears</small></button>
<button data-p="cal" aria-pressed="false" type="button"><b>Caliper</b><small>hydraulic clamp</small></button></div>
<div class="data" id="partNote" aria-live="polite" style="margin-top:12px">COMPONENT — pick a layer.</div></div></div></div></section>
<script>(function(){{var notes={{hub:'HUB — carries wheel and rotor. Runout here becomes vibration everywhere.',rotor:'ROTOR — thickness and runout measured against specification; never machined blind.',pads:'PADS — friction material with wear indicators; replaced, never relined here.',cal:'CALIPER — hydraulic clamp on slides and seals; serviced with the system open.'}};
var order=['hub','rotor','pads','cal'];
function sep(){{var v=+document.getElementById('sep').value;document.getElementById('sepVal').textContent=v+'%';
order.forEach(function(k,i){{var g=document.getElementById('L-'+k);g.setAttribute('transform','translate('+((i-1.5)*v*0.9)+',0)');}});}}
document.getElementById('sep').addEventListener('input',sep);
document.getElementById('partList').addEventListener('click',function(e){{var b=e.target.closest('button');if(!b)return;
document.querySelectorAll('#partList button').forEach(function(x){{x.setAttribute('aria-pressed',String(x===b));}});
document.getElementById('partNote').textContent=notes[b.dataset.p];}});
var rot=false,ang=0,rotor=document.getElementById('rotorDisc');
document.getElementById('rotBtn').addEventListener('click',function(){{rot=!rot;this.setAttribute('aria-pressed',String(rot));
if(rot&&(function spin(){{if(!rot)return;ang+=2;rotor.setAttribute('transform','rotate('+ang+' 230 170)');requestAnimationFrame(spin);}})());}});
if(matchMedia('(prefers-reduced-motion: reduce)').matches){{document.getElementById('rotBtn').disabled=true;document.getElementById('rotBtn').textContent='Rotation off (reduced motion)';}}
sep();window.__assembly={{sep:sep,notes:notes}};}})();</script>""")

# ---------- MOTION ----------
page("motion","Mechanical motion laboratory",
 "A slider-crank animation with adjustable speed: how rotation becomes reciprocation — internally coherent, brand-agnostic, never a production model.",
 f"""<section class="block"><div class="wrap"><p class="kick">Signature · motion lab</p><h1>Round goes <em>up and down.</em></h1>
<p class="lede">Crank, rod, piston: one coherent mechanism, drawn live. Change the speed, pause the cycle, read the static explanation. A teaching sketch — not any production engine, not a simulation.</p></div></section>
<section class="block"><div class="wrap"><div class="sysgrid"><div>
<canvas id="pistonCv" width="520" height="380" style="width:100%;background:var(--card);border:2px solid var(--ink)" role="img" aria-label="Animated slider-crank: rotating crank driving a reciprocating piston"></canvas>
<fieldset style="margin-top:12px"><legend>Speed — <span id="spdVal">60 rpm (illustrative)</span></legend><input type="range" id="spd" min="0" max="240" value="60" aria-label="Illustrative crank speed"></fieldset>
<div class="fbtns"><button class="btn" id="ppBtn" type="button">Pause</button></div></div>
<div><h2>What you are seeing</h2><p style="max-width:60ch">A crank pin circles at radius r. A rigid rod joins it to a piston constrained to a vertical line. The piston's height follows h = r·sin θ + √(L² − r²·cos² θ) — rotation in, reciprocation out. Flywheels smooth the pulses; valves and ignition are separate stories told elsewhere.</p>
<div class="data" id="motOut" aria-live="polite">θ = 0° · piston at mid-travel</div></div></div></div></section>
<script>(function(){{var cv=document.getElementById('pistonCv'),ctx=cv.getContext('2d');
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var th=0,run=!reduce,rpm=60;
var cx=260,cy=230,r=60,L=150;
function frame(dt){{if(run)th+=(rpm/60)*Math.PI*2*dt;
var px=cx+r*Math.cos(th),py=cy+r*Math.sin(th);
var h=r*Math.sin(th)+Math.sqrt(L*L-Math.pow(r*Math.cos(th),2));
var pistonY=cy+h;
ctx.clearRect(0,0,520,380);
ctx.strokeStyle='#d5cdb6';ctx.lineWidth=1;for(var gx=20;gx<520;gx+=20){{ctx.beginPath();ctx.moveTo(gx,0);ctx.lineTo(gx,380);ctx.stroke();}}
ctx.fillStyle='#35322a';ctx.fillRect(180,pistonY-46,160,46);
ctx.fillStyle='#d9531a';ctx.fillRect(180,pistonY-46,160,10);
ctx.strokeStyle='#23211c';ctx.lineWidth=4;ctx.strokeRect(180,pistonY-46,160,46);
ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(px,py);ctx.lineWidth=10;ctx.strokeStyle='#23211c';ctx.stroke();
ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(260,pistonY-23);ctx.lineWidth=8;ctx.strokeStyle='#5c665f';ctx.stroke();
ctx.beginPath();ctx.arc(cx,cy,26,0,7);ctx.fillStyle='#23211c';ctx.fill();
ctx.beginPath();ctx.arc(px,py,9,0,7);ctx.fillStyle='#d9531a';ctx.fill();
ctx.beginPath();ctx.arc(260,pistonY-23,9,0,7);ctx.fillStyle='#d9531a';ctx.fill();
ctx.fillStyle='#23211c';ctx.font='12px monospace';
ctx.fillText('CRANK r='+r,VARTEXT);
document.getElementById('motOut').textContent='θ = '+Math.round(th*180/Math.PI%360)+'° · piston '+(Math.sin(th)>0.33?'near top':Math.sin(th)<-0.33?'near bottom':'at mid-travel')+' · '+rpm+' rpm (illustrative)';}}
var last=null;function loop(t){{if(last==null)last=t;var dt=Math.min((t-last)/1000,.05);last=t;frame(dt);requestAnimationFrame(loop);}}
requestAnimationFrame(loop);
document.getElementById('spd').addEventListener('input',function(e){{rpm=+e.target.value;document.getElementById('spdVal').textContent=rpm+' rpm (illustrative)';}});
document.getElementById('ppBtn').addEventListener('click',function(){{run=!run;this.textContent=run?'Pause':'Run';}});
if(reduce){{document.getElementById('ppBtn').textContent='Paused (reduced motion)';frame(0);}}
window.__motion={{frame:frame,get:function(){{return{{th:th,rpm:rpm,run:run}}}},set:function(r){{rpm=r;}}}};}})();</script>""".replace('VARTEXT','20,360'))

# ---------- INSPECTION ----------
page("inspection","Digital vehicle inspection",
 "A complete simulated inspection report for a fictional sedan — three honest finding states, expandable notes, no safe-to-drive verdicts.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · inspection report</p><h1>Read like <em>an advisor.</em></h1>
<p class="lede">Vehicle: 2018 midsize sedan, 87,400 mi — <b>fictional</b>. Findings below are predefined examples showing how a shop communicates. A green row here establishes nothing about any real vehicle.</p>
<div class="grid2"><div class="card org-top"><h3>87,400 mi · fictional</h3><p>Eight categories, three states: <b>● no issue noted</b> · <b>◐ review suggested</b> · <b>■ priority</b>. Expand any row for the note.</p></div>
<div class="card"><h3>How to read this</h3><p>Priorities first, then reviews, then the all-clear. The estimate page turns approved findings into line items.</p><a class="more" href="/examples/auto-repair/estimate/">See the estimate →</a></div></div></div></section>
<section class="block"><div class="wrap"><div id="inspList" style="display:grid;gap:10px">"""+"".join(
f"""<details class="card" data-st="{st}"><summary style="cursor:pointer;font-weight:800"><span aria-hidden="true">{dot}</span> {cat} — {label}</summary><p>{note}</p><p class="cap">Example finding · fictional vehicle</p></details>"""
for cat,label,st,dot,note in [
 ("Brakes","review suggested","review","◐","Front pads at an illustrative 5 mm with even wear; rotors show light scoring. Suggested: measure at next visit, plan replacement by winter."),
 ("Tires","no issue noted","ok","●","Tread depths even across the example set; pressures set; date codes within serviceable range for this fiction."),
 ("Steering & suspension","priority","priority","■","Example play noted at a fictional front joint with an illustrative clunk. Priority: professional assessment before long trips; minimal driving."),
 ("Fluids","review suggested","review","◐","Engine oil due per the fictional schedule sticker; transmission fluid shows illustrative discoloration. Suggested: service at next visit."),
 ("Cooling","no issue noted","ok","●","No leaks observed in this example; hoses pliable; coolant condition acceptable for the fiction."),
 ("Lighting","no issue noted","ok","●","All exterior lamps functional in this example; aim not measured here."),
 ("Battery & electrical","review suggested","review","◐","Battery at an illustrative 4 years with passing but unremarkable test values. Suggested: retest at next service."),
 ("Maintenance","review suggested","review","◐","Cabin filter due; wipers streaking in the example. Small items, bundled honestly.")])+"""</div>
<div class="fbtns"><button class="btn" type="button" id="inspPrior">Show priorities only</button><button class="btn line" type="button" id="inspAll">Show all</button></div></div></section>
<script>(function(){document.getElementById('inspPrior').onclick=function(){document.querySelectorAll('#inspList details').forEach(function(d){d.open=false;d.style.display=d.dataset.st==='priority'?'':'none';});};
document.getElementById('inspAll').onclick=function(){document.querySelectorAll('#inspList details').forEach(function(d){d.style.display='';});};
window.__insp={counts:function(){var c={ok:0,review:0,priority:0};document.querySelectorAll('#inspList details').forEach(function(d){c[d.dataset.st]++;});return c;}};})();</script>""")

# ---------- PLANNER ----------
page("planner","Maintenance planner",
 "An educational checklist builder: age, mileage, usage, records and topics — nonbinding, manufacturer-deferring, VIN-free.",
 """<section class="block"><div class="wrap"><p class="kick">Signature · planner</p><h1>Pack for <em>the visit.</em></h1>
<p class="lede">Five questions produce a discussion checklist — not intervals, not part recommendations. Your manufacturer's schedule and a qualified inspection decide; this page organizes the conversation.</p></div></section>
<section class="block"><div class="wrap"><form class="sim" id="mpForm" onsubmit="return false">
<label class="fl">Vehicle age<select id="M-age"><option value="">Choose…</option><option>Under 3 years</option><option>3–7 years</option><option>Over 7 years</option></select></label>
<label class="fl">Mileage band<select id="M-mi"><option value="">Choose…</option><option>Under 36k</option><option>36k–80k</option><option>Over 80k</option></select></label>
<label class="fl">Usage pattern<select id="M-use"><option value="">Choose…</option><option>Short city trips</option><option>Mixed commuting</option><option>Long highway / towing</option></select></label>
<label class="fl">Records on hand<select id="M-rec"><option value="">Choose…</option><option>Full service history</option><option>Partial records</option><option>Unknown history</option></select></label>
<fieldset><legend>Discussion topics (pick any)</legend><div class="pills" id="M-top">
<button type="button" data-t="fluids" aria-pressed="false">Fluids</button><button type="button" data-t="brakes" aria-pressed="false">Brakes</button><button type="button" data-t="tires" aria-pressed="false">Tires & alignment</button><button type="button" data-t="cooling" aria-pressed="false">Cooling</button><button type="button" data-t="electrical" aria-pressed="false">Battery & electrical</button><button type="button" data-t="records" aria-pressed="false">Baseline inspection</button></div></fieldset>
<div class="fbtns"><button class="btn org" type="button" id="M-go">Build my checklist</button><button class="btn line" type="button" id="M-reset">Reset</button></div>
<div class="ticket" id="M-out" aria-live="polite">Answer above, then build.</div></form></div></section>
<script>(function(){var tops={};
document.getElementById('M-top').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var k=b.dataset.t;tops[k]=!tops[k];b.setAttribute('aria-pressed',String(!!tops[k]));});
document.getElementById('M-go').onclick=function(){var a=document.getElementById('M-age').value,mi=document.getElementById('M-mi').value,u=document.getElementById('M-use').value,r=document.getElementById('M-rec').value;
if(!a||!mi||!u||!r){document.getElementById('M-out').textContent='Four answers first — the checklist needs all of them.';return;}
var t=Object.keys(tops).filter(function(k){return tops[k];});
if(!t.length){document.getElementById('M-out').textContent='Pick at least one discussion topic.';return;}
var lines=['CHECKLIST (discussion only, nonbinding)','AGE  '+a,'MILEAGE  '+mi,'USAGE  '+u,'RECORDS  '+r,''];
t.forEach(function(k){lines.push('— '+k+': ask what was last done, what is due per the manufacturer, what the inspection shows');});
if(r==='Unknown history')lines.push('— unknown history: request a baseline inspection before any interval debate');
lines.push('','Intervals come from the manufacturer + condition. This page recommends no parts.');
document.getElementById('M-out').textContent=lines.join('\\n');};
document.getElementById('M-reset').onclick=function(){tops={};document.querySelectorAll('#M-top button').forEach(function(x){x.setAttribute('aria-pressed','false');});['M-age','M-mi','M-use','M-rec'].forEach(function(id){document.getElementById(id).value='';});document.getElementById('M-out').textContent='Answer above, then build.';};
window.__planner={build:function(){document.getElementById('M-go').click();return document.getElementById('M-out').textContent;}};})();</script>""")
print("PART2 PAGES:",len(PAGES))
