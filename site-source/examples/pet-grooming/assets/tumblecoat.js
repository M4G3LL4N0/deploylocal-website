
(() => {
 const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
 const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
 const KEY='tc_state_v1';
 const SIZES={small:{label:'Small (under 10 kg illus.)',add:0,dur:0},medium:{label:'Medium (10–25 kg illus.)',add:12,dur:15},large:{label:'Large (25+ kg illus.)',add:26,dur:25}};
 const COATS={short:{label:'Short coat',add:0},long:{label:'Long coat',add:14},curly:{label:'Curly coat',add:18},wire:{label:'Wiry coat',add:12},double:{label:'Double coat',add:20}};
 const SERVICES={bath:{label:'Bath & brush',base:42,dur:60},full:{label:'Full groom',base:68,dur:90},maintenance:{label:'Coat maintenance',base:34,dur:45},nails:{label:'Nail care (general)',base:18,dur:20},puppy:{label:'Puppy introductory groom',base:38,dur:45},senior:{label:'Senior gentle groom',base:48,dur:60}};
 const ADDONS={bandana:{label:'Bandana finish',price:6,dur:0},pawbalm:{label:'Paw balm application (general care)',price:8,dur:5},brushout:{label:'Extra brush-out (not included services)',price:12,dur:10},conditioner:{label:'Conditioner finish',price:10,dur:10}};
 const FREQ={once:{label:'One-time visit',visits:0},w4:{label:'Every 4 weeks',visits:13,perMonth:13/12},w6:{label:'Every 6 weeks',visits:8.67,perMonth:8.67/12},w8:{label:'Every 8 weeks',visits:6.5,perMonth:6.5/12}};
 const GROOMERS={nova:{label:'Nova (fictional groomer)',station:1},basil:{label:'Basil (fictional groomer)',station:2}};
 const WORKSTATIONS=2;
 function defState(){ return {config:{size:'small',coat:'curly',service:'bath',addons:[],freq:'once',groomer:'any',duration:60,review:false},saved:[],appointments:[],waitlist:[],pet:{name:'Mochi',size:'small',coat:'curly',note:'Synthetic demo pet'},plan:{status:'None',type:'none',skips:0},loyalty:{points:0,redeemed:0},history:[],support:[],seq:1,opsLog:[]}; }
 function load(){ try{ const s=JSON.parse(localStorage.getItem(KEY)); if(s&&s.appointments&&s.config) return s; }catch(e){} const s=defState(); save(s); return s; }
 function save(s){ try{ localStorage.setItem(KEY,JSON.stringify(s)); }catch(e){} }
 let S=load(); function refresh(){ S=load(); }
 const money=c=>'$'+(c/100).toFixed(2);
 function configDur(c){ const svc=SERVICES[c.service]||SERVICES.bath; let d=svc.dur+(SIZES[c.size]?.dur||0); (c.addons||[]).forEach(a=>d+=(ADDONS[a]?.dur||0)); return Math.max(20,d); }
 function price(c){
   const svc=SERVICES[c.service]||SERVICES.bath; const size=SIZES[c.size]||SIZES.small; const coat=COATS[c.coat]||COATS.short;
   let base=svc.base+size.add+coat.add; let addons=0; (c.addons||[]).forEach(a=>addons+=(ADDONS[a]?.price||0));
   const one=base+addons; const visits=(FREQ[c.freq]||FREQ.once).visits; let recurring=0;
   if(c.freq&&c.freq!=='once'){ recurring=Math.round(one*visits*0.9); }
   return {base:svc.base,sizeAdd:size.add,coatAdd:coat.add,addons,one,visits,recurring,perVisit:one};
 }
 function toast(msg,ok=true){ let el=$('#tc-toast'); if(!el){ el=document.createElement('div'); el.id='tc-toast'; el.setAttribute('role','status'); el.style.cssText='position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#3a2a22;color:#fdf4e8;padding:11px 16px;font-size:13px;border-radius:999px;z-index:9999;max-width:90vw'; document.body.appendChild(el);} el.textContent=msg; el.style.display='block'; clearTimeout(window.__tct); window.__tct=setTimeout(()=>el.style.display='none',2600); }
 const toggle=$('.nav-toggle'), nav=$('#site-nav'); if(toggle&&nav) toggle.addEventListener('click',()=>{ const o=toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded',String(!o)); nav.classList.toggle('open',!o); });
 $$('.faq-q').forEach(b=>b.addEventListener('click',()=>{ const ex=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',String(!ex)); const a=document.getElementById(b.getAttribute('aria-controls')); if(a)a.hidden=ex; }));
 window.TC={S:()=>{refresh(); return S;}, save:(s)=>{save(s); S=s;}, money, price, configDur, SIZES, COATS, SERVICES, ADDONS, FREQ, GROOMERS, WORKSTATIONS};
 function readConfigForm(){
   const c={size:$('#cf-size')?.value||'small',coat:$('#cf-coat')?.value||'curly',service:$('#cf-service')?.value||'bath',freq:$('#cf-freq')?.value||'once',groomer:$('#cf-groomer')?.value||'any',addons:$$('input[name="cf-addon"]:checked').map(x=>x.value)};
   c.review = ($('#cf-review')?.checked)||false;
   c.duration = configDur(c);
   const p=price(c); return {c,p};
 }
 function fillConfigForm(form,c){ if(!form) return; const map={'cf-size':'size','cf-coat':'coat','cf-service':'service','cf-freq':'freq','cf-groomer':'groomer'}; Object.entries(map).forEach(([id,k])=>{ const el=$('#'+id); if(el) el.value=c[k]; }); $$('input[name="cf-addon"]',form).forEach(x=>x.checked=(c.addons||[]).includes(x.value)); const rv=$('#cf-review'); if(rv) rv.checked=!!c.review; }
 // ---- Configurator page ----
 const cf=$('#configurator-app');
 if(cf){
   function render(){
     const {c,p}=readConfigForm(); const out=$('#cf-out'); const review=c.review;
     out.innerHTML=`<div class="result-grid"><div class="result"><span class="rlabel">Service</span><span class="rval" style="font-size:1.15rem">${SERVICES[c.service].label}</span></div><div class="result"><span class="rlabel">Illustrative duration</span><span class="rval">${c.duration} min</span></div><div class="result"><span class="rlabel">One-time estimate (demo)</span><span class="rval">${money(p.one*100)}</span></div><div class="result"><span class="rlabel">Plan</span><span class="rval" style="font-size:1.15rem">${FREQ[c.freq].label}${c.freq!=='once'?' · '+p.visits+' visits/yr':''}</span></div></div><p class="meta">Size: ${SIZES[c.size].label} · Coat: ${COATS[c.coat].label} · Add-ons: ${c.addons.length?c.addons.map(a=>ADDONS[a].label).join(', '):'none'}</p><p class="note">${review?'<strong>Human review required:</strong> you indicated an uncertainty or special-handling consideration. This configuration is a conversation starter only — no price is binding and no suitability decision is automated. A qualified groomer must review; a veterinarian should be consulted for health concerns.':'Illustrative configuration only. No breed determines grooming requirements; individual assessment by a qualified groomer is required.'}</p>`;
     $('#cf-save').disabled=false;
   }
   $$('#configurator-app input, #configurator-app select').forEach(el=>{ el.addEventListener('change',render); el.addEventListener('input',render); });
   const saved=S.config; if(saved){ fillConfigForm(cf,saved); }
   render();
   $('#cf-save').addEventListener('click',()=>{ const {c}=readConfigForm(); refresh(); S.config=c; S.saved.unshift({...c,ts:new Date().toISOString()}); S.saved=S.saved.slice(0,10); save(S); toast('Configuration saved locally (demo).'); });
   $('#cf-est').addEventListener('click',()=>{ const {c}=readConfigForm(); refresh(); S.config=c; save(S); location.href='/examples/pet-grooming/estimator/'; });
   $('#cf-book').addEventListener('click',()=>{ const {c}=readConfigForm(); refresh(); S.config=c; save(S); location.href='/examples/pet-grooming/booking/'; });
 }
 // ---- Estimator page ----
 const est=$('#estimator-app');
 if(est){
   function render(){
     refresh(); const c=S.config; const p=price(c); const out=$('#est-out');
     const isPlan=c.freq!=='once';
     out.innerHTML=`<div class="result-grid"><div class="result"><span class="rlabel">Base service (illustrative)</span><span class="rval">${money(p.base*100)}</span></div><div class="result"><span class="rlabel">Size adjustment</span><span class="rval">${money(p.sizeAdd*100)}</span></div><div class="result"><span class="rlabel">Coat handling adjustment</span><span class="rval">${money(p.coatAdd*100)}</span></div><div class="result"><span class="rlabel">Add-ons (${c.addons.length})</span><span class="rval">${money(p.addons*100)}</span></div><div class="result"><span class="rlabel">One-time total</span><span class="rval">${money(p.one*100)}</span></div><div class="result"><span class="rlabel">Illustrative annual plan (${c.freq!=='once'?p.visits+' visits × 90%':''})</span><span class="rval">${isPlan?money(p.recurring*100):'—'}</span></div></div>
     <p class="note">${c.review?'<strong>Review needed:</strong> a human groomer must assess before any price is confirmed. This is not a quote; no charges exist.':'Transparent illustrative total only. No medical, behavior, or breed-based charges. Actual pricing would require professional assessment. Included package components are not double-counted.'}</p>
     <div class="btn-row"><a class="btn btn-fill" href="/examples/pet-grooming/configurator/">Edit configuration</a><a class="btn" href="/examples/pet-grooming/booking/">Continue to booking</a></div>`;
   }
   render();
 }

 // ---- Pet SVG illustrations ----
 const PCOL={peach:'#f2b18f',tomato:'#c8402b',choc:'#3a2a22',cream:'#f7ead8',butter:'#f0d9a8'};
 function petSVG(coat,color,idx=0){
   const c=PCOL[color]||color||'#f2b18f'; const curl=(coat==='curly'||coat==='double');
   const fur=coat==='wire'? `<path d="M70 95l-8-10 10 2-6-12 12 6 2-12 8 11 7-10 5 12 10-6-3 12 11-2-8 10" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/>` : curl? `<g fill="${c}"><circle cx="82" cy="96" r="16"/><circle cx="112" cy="86" r="18"/><circle cx="142" cy="98" r="16"/><circle cx="100" cy="112" r="18"/><circle cx="128" cy="112" r="17"/></g>` : `<path d="M72 116c0-30 22-44 45-44s45 14 45 44c0 16-20 26-45 26s-45-10-45-26z" fill="${c}"/>`;
   return `<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Original illustrated pet study — fictional character"><rect width="220" height="200" rx="24" fill="#f9ddcf"/><ellipse cx="110" cy="150" rx="62" ry="30" fill="${coat==='long'?'#e8c9ae':c}" opacity=".85"/><path d="M74 96c0-26 16-42 36-42s36 16 36 42-16 38-36 38-36-12-36-38z" fill="${c}" opacity=".55"/>${fur}<ellipse cx="110" cy="96" rx="34" ry="30" fill="${c}" opacity=".75"/><circle cx="98" cy="94" r="4.5" fill="#2a1c17"/><circle cx="122" cy="94" r="4.5" fill="#2a1c17"/><ellipse cx="110" cy="106" rx="7" ry="5" fill="#3a2a22"/><path d="M104 112c2 4 10 4 12 0" stroke="#3a2a22" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="82" cy="108" r="5" fill="#e98a78" opacity=".5"/><circle cx="138" cy="108" r="5" fill="#e98a78" opacity=".5"/>${coat==='long'?`<path d="M84 86c-2 14 4 24 4 24M136 86c2 14-4 24-4 24M92 106c0 10 4 16 4 16M128 106c0 10-4 16-4 16" stroke="${c}" stroke-width="4" fill="none" stroke-linecap="round"/>`:''}${coat==='short'?`<path d="M88 78c8-8 18-10 22-10s14 2 22 10" stroke="#fff" stroke-width="3" fill="none" opacity=".4"/>`:''}</svg>`;
 }
 // ---- Lookbook / Coat explorer ----
 const LOOKS=[
  {id:'l1',name:'Short coat — fresh outline',coats:['short'],styles:['clean','low-maintenance'],maintenance:'low',color:'peach',note:'A tidy outline with a soft finish. Fictional style study.'},
  {id:'l2',name:'Long coat — movement cut',coats:['long'],styles:['feather','classic'],maintenance:'high',color:'butter',note:'Length kept with a light shape and feathering. Fictional style study.'},
  {id:'l3',name:'Curly coat — rounded shape',coats:['curly'],styles:['rounded','playful'],maintenance:'medium',color:'tomato',note:'A soft rounded silhouette on curl. Fictional style study.'},
  {id:'l4',name:'Wire coat — hand-stripped look',coats:['wire'],styles:['texture','classic'],maintenance:'medium',color:'choc',note:'A textured outline concept. Fictional style study; not a procedure guide.'},
  {id:'l5',name:'Double coat — natural shape',coats:['double'],styles:['natural','low-maintenance'],maintenance:'medium',color:'cream',note:'Shape following the natural coat. Fictional study; no breed requirement implied.'},
  {id:'l6',name:'Curly coat — compact companion',coats:['curly'],styles:['rounded','low-maintenance'],maintenance:'low',color:'peach',note:'A shorter rounded option for small companions. Fictional study.'},
  {id:'l7',name:'Long coat — studio portrait',coats:['long'],styles:['classic','glossy'],maintenance:'high',color:'cream',note:'A relaxed, polished portrait concept. Fictional style study.',photo:true},
  {id:'l8',name:'Short coat — bandana day',coats:['short'],styles:['playful'],maintenance:'low',color:'tomato',note:'A cheerful accessory pairing concept. Fictional study.'}
 ];
 function mountLookbook(){
   const lb=$('#lookbook-app'); if(!lb) return;
   refresh(); let activeCoat='all', activeStyle='all', cur=0; const grid=$('#look-grid'); const dlg=$('#look-dialog');
   function list(){ return LOOKS.filter(l=>(activeCoat==='all'||l.coats.includes(activeCoat))&&(activeStyle==='all'||l.styles.includes(activeStyle))); }
   function render(){
     const ls=list(); if(!ls.length){ grid.innerHTML='<div class="card" style="grid-column:1/-1"><h3>No looks match those filters.</h3><p>Try “All coats” or another style direction. Fictional lookbook.</p></div>'; return; }
     grid.innerHTML=ls.map((l,i)=>`<article class="look-card"><button type="button" data-look="${l.id}" style="border:0;padding:0;background:none;cursor:pointer;text-align:left" aria-label="Open look ${esc(l.name)}"><div class="art">${l.photo?'<img src="/assets/omega/tumblecoat/dog-portrait.jpg" alt="Fictional campaign portrait of a long-haired dog — generated imagery, visual inspection pending">':petSVG(l.coats[0],l.color)}</div></button><div class="look-body"><span class="pill">${l.coats.join(', ')}</span><h3 style="font-size:1.15rem;margin:0">${esc(l.name)}</h3><p class="meta" style="margin:0">${esc(l.note)}</p><div class="btn-row" style="margin-top:4px"><button class="btn" type="button" data-open="${l.id}" style="padding:8px 12px;min-height:36px;font-size:10px">Full view</button><button class="btn" type="button" data-save="${l.id}" style="padding:8px 12px;min-height:36px;font-size:10px">${S.saved.some(x=>x.id===l.id)?'♥ Saved':'♡ Save'}</button></div></div></article>`).join('');
     grid.querySelectorAll('[data-look],[data-open]').forEach(b=>b.addEventListener('click',()=>open(b.dataset.look||b.dataset.open)));
     grid.querySelectorAll('[data-save]').forEach(b=>b.addEventListener('click',()=>{ const id=b.dataset.save; const i=S.saved.findIndex(x=>x.id===id); if(i>=0) S.saved.splice(i,1); else S.saved.push({id,ts:new Date().toISOString()}); save(S); toast(i>=0?'Removed from inspiration.':'Saved for inspiration (local demo).'); render(); }));
     function open(id){ cur=Math.max(0,LOOKS.findIndex(l=>l.id===id)); if(!dlg) return; show(); if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open',''); }
     function show(){ if(!dlg||!dlg.hasAttribute('open')&&!dlg.open) return; const l=LOOKS[cur]; const body=$('#look-dialog-body'); if(body) body.innerHTML=`${l.photo?'<img src="/assets/omega/tumblecoat/dog-portrait.jpg" alt="Fictional long-haired dog campaign portrait" style="width:100%;border-radius:16px;border:2px solid #3a2a22">':`<div style="max-width:280px;margin:0 auto">${petSVG(l.coats[0],l.color)}</div>`}<h3 style="margin-top:14px">${esc(l.name)}</h3><p class="meta">Coat: ${l.coats.join(', ')} · Style: ${l.styles.join(', ')} · Maintenance interest: ${l.maintenance}</p><p>${esc(l.note)} Individual grooming decisions require a qualified groomer’s assessment.</p>`; const idx=$('#look-index'); if(idx) idx.textContent=(cur+1)+' / '+LOOKS.length; }
     if(dlg && !dlg.dataset.wired){ dlg.dataset.wired='1'; const close=$('#look-close'); if(close) close.addEventListener('click',()=>{ if(dlg.close) dlg.close(); else dlg.removeAttribute('open'); }); const prev=$('#look-prev'), next=$('#look-next'); if(prev) prev.addEventListener('click',()=>{ cur=(cur-1+LOOKS.length)%LOOKS.length; show(); }); if(next) next.addEventListener('click',()=>{ cur=(cur+1)%LOOKS.length; show(); }); dlg.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft'){ cur=(cur-1+LOOKS.length)%LOOKS.length; show(); } if(e.key==='ArrowRight'){ cur=(cur+1)%LOOKS.length; show(); } }); if(close&&dlg.tagName==='DIALOG'){ close.type='button'; } }
   }
   $$('[data-lb-coat]').forEach(b=>b.addEventListener('click',()=>{ activeCoat=b.dataset.lbCoat; $$('[data-lb-coat]').forEach(x=>x.setAttribute('aria-pressed',String(x===b))); render(); }));
   const ss=$('#lb-style'); if(ss) ss.addEventListener('change',()=>{ activeStyle=ss.value; render(); });
   render();
 }

 mountLookbook();
 // ---- Coat explorer ----
 const ce=$('#coat-explorer-app');
 if(ce){
   function render(){ refresh(); const coat=$('#ce-coat')?.value||'curly', style=$('#ce-style')?.value||'any', maint=$('#ce-maint')?.value||'any';
     const hits=LOOKS.filter(l=>l.coats.includes(coat)&&(style==='any'||l.styles.includes(style))&&(maint==='any'||l.maintenance===maint));
     const out=$('#ce-out'); const show=hits.length?hits:[LOOKS.find(l=>l.coats.includes(coat))||LOOKS[0]];
     out.innerHTML=`<div class="pet-grid">${show.map(l=>`<article class="pet-card"><div class="pet-art">${petSVG(l.coats[0],l.color)}</div><div class="pet-body"><span class="pill">${l.coats.join(', ')}</span><h3 style="margin-top:8px">${esc(l.name)}</h3><p class="meta">${esc(l.note)}</p></div></article>`).join('')}</div>${hits.length?'':'<p class="note">No exact match — showing a close style study.</p>'}<p class="note">General inspiration only. A general coat category does not determine grooming requirements or suitability; a qualified groomer must assess each animal. No medical diagnosis.</p>`;
     const cm=$('#ce-compare'); if(cm) cm.innerHTML=`<div class="table-wrap"><table><thead><tr><th>Interest</th><th>${esc(COATS[coat].label)}</th></tr></thead><tbody><tr><th>General note</th><td>${coat==='short'?'Short coats are often quick to dry and simple to maintain; a fresh outline can keep the shape tidy.':coat==='long'?'Long coats can tangle and need regular gentle brushing and careful drying; length and shape are chosen with the groomer.':coat==='curly'?'Curl can be shaped into rounded silhouettes; drying and brushing approaches are decided with a groomer.':coat==='wire'?'Wire textures can be shaped by hand; technique and comfort must be assessed professionally.':'Double coats carry dense undercoat; never shave or clip without qualified advice — a groomer will advise on what is appropriate.'}</td></tr><tr><th>Maintenance interest</th><td>${maint==='low'?'Low-frequency routine — verify with a qualified groomer.':maint==='high'?'Higher-touch routine — regular brushing and scheduled grooming.':'To be discussed at assessment.'}</td></tr></tbody></table></div>`; }
   ['ce-coat','ce-style','ce-maint'].forEach(id=>{ const el=$('#'+id); if(el){ el.addEventListener('change',render); } });
   const ceSaveBtn=$('#ce-save'); if(ceSaveBtn) ceSaveBtn.addEventListener('click',()=>{ refresh(); S.config.coat=$('#ce-coat').value; S.config.review=true; save(S); toast('Coat interest saved to your demo configuration (review noted).'); });
   render();
 }

 // ---- Booking + scheduling ----
 const ACTIVE=['Requested','Admin review','Scheduled','Checked in','Preparing','Grooming','Quality review','Ready for collection'];
 function toMin(t){ const [h,m]=t.split(':').map(Number); return h*60+m; }
 function overlaps(a0,ad,b0,bd){ return a0<b0+bd && b0<a0+ad; }
 function occDates(dateStr,freq){ const base=new Date(dateStr+'T00:00:00'); const offsets=freq==='w4'?[0,28,56,84,112,140]:freq==='w6'?[0,42,84,126]:freq==='w8'?[0,56,112]:[0]; return offsets.map(o=>{ const d=new Date(base); d.setDate(d.getDate()+o); return d.toISOString().slice(0,10); }); }
 function checkSlot(st,date,time,dur,groomerPref){
   if(toMin(time)+dur>18*60) return {ok:false,reason:'Ends after illustrative closing time (18:00).'};
   const s0=toMin(time), same=st.appointments.filter(a=>a.date===date && ACTIVE.includes(a.status));
   const busy=same.filter(a=>overlaps(s0,dur,toMin(a.time),a.dur));
   const usedStations=new Set(busy.map(a=>a.station));
   if(usedStations.size>=WORKSTATIONS) return {ok:false,reason:'Both illustrative workstations are busy at that time.'};
   let groomer=groomerPref;
   if(groomerPref==='any'){ groomer=['nova','basil'].find(g=>!busy.some(a=>a.groomer===g))||''; if(!groomer) return {ok:false,reason:'No fictional groomer is free at that time.'}; }
   else if(busy.some(a=>a.groomer===groomer)) return {ok:false,reason:GROOMERS[groomer].label+' is already booked at that time.'};
   const station=!usedStations.has(1)?1:2;
   return {ok:true,groomer,station};
 }
 const bk=$('#booking-app');
 if(bk){
   function renderSummary(){
     refresh(); const c=S.config; const p=price(c); const sum=$('#bk-summary');
     sum.innerHTML=`<dl class="kv"><dt>Pet (synthetic)</dt><dd>${esc(S.pet.name)} — ${SIZES[c.size].label}, ${COATS[c.coat].label}</dd><dt>Service</dt><dd>${SERVICES[c.service].label} · ${configDur(c)} min</dd><dt>Add-ons</dt><dd>${c.addons.length?c.addons.map(a=>ADDONS[a].label).join(', '):'None'}</dd><dt>Plan</dt><dd>${FREQ[c.freq].label}</dd><dt>Illustrative one-time</dt><dd>${money(p.one*100)}</dd><dt>Human review</dt><dd>${c.review?'<span class="pill hold">Review required before scheduling</span>':'<span class="pill ok">Standard demo intake</span>'}</dd></dl><p class="note">Synthetic pet only. No real owner identity, medical records, vaccination documents, or payment. For emergencies or severe distress contact a veterinarian — do not rely on automated booking.</p>`;
   }
   renderSummary();
   const dateEl=$('#bk-date'); if(dateEl&&!dateEl.value){ const d=new Date(); d.setDate(d.getDate()+2); dateEl.value=d.toISOString().slice(0,10); }
   const msg=$('#bk-msg');
   function attempt(mode){
     refresh(); const c=S.config; const p=price(c); const dur=configDur(c); const date=dateEl.value; const time=$('#bk-time').value; const gp=$('#bk-groomer').value||c.groomer||'any';
     if(!date||!time){ msg.className='status-msg show error'; msg.textContent='Select a date and time.'; return; }
     const dates=occDates(date,c.freq);
     // verify every modeled recurring occurrence
     for(const d of dates){ const r=checkSlot(S,d,time,dur,gp); if(!r.ok){ msg.className='status-msg show error'; msg.textContent='Cannot book: '+d+' '+time+' — '+r.reason+' Adjust time/date, choose Any groomer, or join the waitlist for the first occurrence.'; return; } }
     if(mode==='wait'){ const id='WL-'+Math.floor(100+Math.random()*900); S.waitlist.unshift({id,date,time,dur,groomerPref:gp,service:c.service,size:c.size,coat:c.coat,addons:c.addons,review:c.review,status:'Waiting'}); save(S); msg.className='status-msg show ok'; msg.textContent='Added to illustrative waitlist: '+id+' for '+date+' '+time+'. A human team would contact you in a real service — nothing is dispatched here.'; renderLists(); return; }
     const ids=[]; let humanReviewed=false;
     for(const d of dates){ const r=checkSlot(S,d,time,dur,gp); if(!r.ok){ msg.className='status-msg show error'; msg.textContent='Confirmation revalidation failed for '+d+': '+r.reason; return; } const id='TC-'+(1000+Math.floor(Math.random()*9000)); S.appointments.unshift({id,date:d,time,dur,groomer:r.groomer,station:r.station,service:c.service,size:c.size,coat:c.coat,addons:c.addons,price:p.one*100,pet:S.pet.name,status:'Requested',review:c.review,humanReviewed:false,loyaltyAwarded:false,recurring:c.freq!=='once'}); ids.push(id); }
     save(S); renderSummary(); renderLists(); msg.className='status-msg show ok'; msg.innerHTML=`<strong>Request${ids.length>1?'s':''} recorded (synthetic): ${ids.join(', ')} · ${dates.length} occurrence${dates.length>1?'s':''}.</strong> Status: Requested.${c.review?' A human review flag applies — the request stays in Admin review until a person records review; no automated suitability approval.':''} No real appointment created.`;
   }
   function renderLists(){ refresh(); const out=$('#bk-list'); if(!out) return; out.innerHTML=S.appointments.length?'<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date</th><th>Time</th><th>Groomer</th><th>Station</th><th>Status</th></tr></thead><tbody>'+S.appointments.slice(0,8).map(a=>`<tr><td>${a.id}</td><td>${a.date}</td><td>${a.time}</td><td>${GROOMERS[a.groomer]?.label||a.groomer}</td><td>${a.station}</td><td><span class="pill ${a.status==='Completed'?'ok':a.status==='Cancelled'?'hold':'warn'}">${a.status}</span>${a.review&&!a.humanReviewed?' <span class="pill hold">review</span>':''}</td></tr>`).join('')+'</tbody></table></div>':'<p class="meta">No demo appointments yet.</p>'; const wl=$('#bk-waitlist'); if(wl) wl.innerHTML=S.waitlist.length?'<ul class="list-line">'+S.waitlist.map(w=>`<li><span>${w.id} · ${w.date} ${w.time} · ${w.groomerPref}</span><span class="pill ${w.status==='Waiting'?'warn':w.status==='Promoted'?'ok':'hold'}">${w.status}</span></li>`).join('')+'</ul>':'<p class="meta">Waitlist empty.</p>'; }
   $('#bk-book').addEventListener('click',()=>attempt('book')); $('#bk-wait').addEventListener('click',()=>attempt('wait'));
   $('#bk-reset').addEventListener('click',()=>{ refresh(); S.appointments=[]; S.waitlist=[]; save(S); renderLists(); msg.className='status-msg'; msg.style.display='none'; });
   renderLists();
 }
 // ---- Portal ----
 const portal=$('#portal-app');
 if(portal){
   function render(){
     refresh(); const c=S.config; const p=price(c);
     $('#pt-config').innerHTML=`<dl class="kv"><dt>Saved configuration</dt><dd>${SERVICES[c.service].label} · ${SIZES[c.size].label} · ${COATS[c.coat].label}</dd><dt>Add-ons</dt><dd>${c.addons.length?c.addons.map(a=>ADDONS[a].label).join(', '):'None'}</dd><dt>Plan selected</dt><dd>${FREQ[c.freq].label} · one-time ${money(p.one*100)}${c.freq!=='once'?' · illustrative annual plan '+money(p.recurring*100):''}</dd><dt>Review flag</dt><dd>${c.review?'<span class="pill hold">Human review needed</span>':'None'}</dd></dl><p class="note">Playful, synthetic preferences only. No real pet records or medical data.</p>`;
     const up=S.appointments.filter(a=>a.status!=='Cancelled'); const out=$('#pt-appts');
     out.innerHTML=up.length?'<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date/time</th><th>Service</th><th>Status</th><th>Actions</th></tr></thead><tbody>'+up.map(a=>`<tr><td>${a.id}</td><td>${a.date} ${a.time}</td><td>${SERVICES[a.service].label} (${a.dur} min)</td><td><span class="pill ${a.status==='Completed'?'ok':a.status==='Cancelled'?'hold':'warn'}">${a.status}</span>${a.review&&!a.humanReviewed?' <span class="pill hold">review hold</span>':''}</td><td>${['Requested','Admin review'].includes(a.status)?`<button class="btn" type="button" data-cancel="${a.id}" style="padding:6px 10px;min-height:34px;font-size:10px">Cancel</button>`:a.status==='Scheduled'?`<button class="btn" type="button" data-move="${a.id}" style="padding:6px 10px;min-height:34px;font-size:10px">Move +1 day</button> <button class="btn" type="button" data-cancel="${a.id}" style="padding:6px 10px;min-height:34px;font-size:10px">Cancel</button>`:a.status==='Ready for collection'?`<button class="btn" type="button" data-complete="${a.id}" style="padding:6px 10px;min-height:34px;font-size:10px">Simulate collection</button>`:'—'}</td></tr>`).join('')+'</tbody></table></div>':'<p class="meta">No upcoming demo appointments.</p>';
     out.querySelectorAll('[data-cancel]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.cancel); if(a&&!['Completed','Cancelled'].includes(a.status)){ a.status='Cancelled'; save(S); render(); toast('Appointment cancelled — demo capacity released.'); } }));
     out.querySelectorAll('[data-move]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.move); if(!a) return; const d=new Date(a.date+'T00:00:00'); d.setDate(d.getDate()+1); const nd=d.toISOString().slice(0,10); const others={appointments:S.appointments.filter(x=>x.id!==a.id)}; const r=checkSlot(others,nd,a.time,a.dur,a.groomer); if(!r.ok){ toast('Cannot move: '+r.reason,false); return; } a.date=nd; a.station=r.station; a.status='Scheduled'; save(S); render(); toast('Moved to '+nd+' (demo); availability rechecked.'); }));
     out.querySelectorAll('[data-complete]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.complete); if(a&&a.status==='Ready for collection'){ a.status='Completed'; if(!a.loyaltyAwarded){ a.loyaltyAwarded=true; S.loyalty.points+=Math.floor((a.price||0)/100); } save(S); render(); } }));
     const h=$('#pt-history'); h.innerHTML=S.history.length?'<ul class="list-line">'+S.history.slice(0,6).map(x=>`<li><span>${x.date||''} ${x.name}</span><span>${x.note}</span></li>`).join('')+'</ul>':'<p class="meta">No completed demo history yet. Completing a Ready-for-collection appointment adds it.</p>';
     $('#pt-loyalty').innerHTML=`<div class="result-grid"><div class="result"><span class="rlabel">Treat points (demo)</span><span class="rval">${S.loyalty.points}</span></div><div class="result"><span class="rlabel">Plan status</span><span class="rval" style="font-size:1.15rem">${S.plan.status}</span></div></div><p class="note">1 point per $1 of completed demo service. Points are illustrative, never cash, and not redeemable for real anything.</p>`;
     const plan=$('#pt-plan'); plan.innerHTML=`<dl class="kv"><dt>Plan</dt><dd>${S.plan.status==='Active'?FREQ[S.plan.type]?.label||'None':'None'}</dd><dt>Skipped visits (demo)</dt><dd>${S.plan.skips}</dd></dl><div class="btn-row"><button class="btn" type="button" id="pl-w4" style="padding:8px 12px;min-height:36px;font-size:10px">Start 4-week plan</button><button class="btn" type="button" id="pl-w6" style="padding:8px 12px;min-height:36px;font-size:10px">Start 6-week plan</button><button class="btn" type="button" id="pl-skip" style="padding:8px 12px;min-height:36px;font-size:10px">Skip next</button><button class="btn" type="button" id="pl-pause" style="padding:8px 12px;min-height:36px;font-size:10px">Pause</button><button class="btn" type="button" id="pl-resume" style="padding:8px 12px;min-height:36px;font-size:10px">Resume</button><button class="btn" type="button" id="pl-cancel" style="padding:8px 12px;min-height:36px;font-size:10px">Cancel plan</button></div>`;
     const wire=(id,fn)=>{ const el=$('#'+id); if(el) el.addEventListener('click',fn); };
     wire('pl-w4',()=>{ refresh(); S.plan={status:'Active',type:'w4',skips:S.plan.skips||0}; save(S); render(); }); wire('pl-w6',()=>{ refresh(); S.plan={status:'Active',type:'w6',skips:S.plan.skips||0}; save(S); render(); });
     wire('pl-skip',()=>{ refresh(); if(S.plan.status==='Active'){ S.plan.skips++; S.history.unshift({date:new Date().toISOString().slice(0,10),name:'Plan skip',note:'Skipped next visit (demo)'}); save(S); render(); } });
     wire('pl-pause',()=>{ refresh(); if(S.plan.status==='Active'){ S.plan.status='Paused'; save(S); render(); } }); wire('pl-resume',()=>{ refresh(); if(S.plan.status==='Paused'){ S.plan.status='Active'; save(S); render(); } }); wire('pl-cancel',()=>{ refresh(); S.plan={status:'None',type:'none',skips:S.plan.skips||0}; save(S); render(); });
   }
   render();
   const sup=$('#portal-support-form'); if(sup) sup.addEventListener('submit',e=>{ e.preventDefault(); const v=($('#portal-support-msg').value||'').trim(); if(!v) return; refresh(); S.support.unshift({id:'SP-'+Math.floor(100+Math.random()*900),msg:v.slice(0,140),status:'Received (demo)'}); save(S); $('#portal-support-msg').value=''; const o=$('#portal-support-out'); o.innerHTML='<ul class="list-line">'+S.support.slice(0,5).map(x=>`<li><span>${esc(x.msg)}</span><span class="pill">${x.status}</span></li>`).join('')+'</ul>'; });
   const ws=$('#portal-wishlist'); if(ws){ refresh(); ws.innerHTML = S.saved.length ? '<ul class="list-line">'+S.saved.map(x=>{ const l=LOOKS.find(k=>k.id===x.id)||x; return `<li><span>${l.name||'Style inspiration'}</span><span class="pill">Saved</span></li>`; }).join('')+'</ul>' : '<p class="meta">No saved inspiration yet. Save looks from the lookbook.</p>'; }
 }
 // ---- Ops desk ----
 const ops=$('#ops-app');
 if(ops){
   const NEXT={Requested:[['to-review','Send to admin review']], 'Admin review':[['approve','Approve scheduling']], Scheduled:[['checkin','Check in (simulation)']], 'Checked in':[['prepare','Start preparation']], Preparing:[['groom','Start grooming simulation']], Grooming:[['quality','Move to quality review']], 'Quality review':[['ready','Ready for collection']], 'Ready for collection':[['complete','Complete service']]};
   function render(){
     refresh();
     const body=$('#ops-appts');
     if(!S.appointments.length) body.innerHTML='<p class="meta">No demo appointments. Create one in booking.</p>';
     else body.innerHTML='<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date/time</th><th>Pet/Service</th><th>Groomer/Station</th><th>Status</th><th>Actions</th></tr></thead><tbody>'+S.appointments.map(a=>{ const acts=[]; if(['Requested','Admin review','Scheduled','Checked in','Preparing','Grooming','Quality review'].includes(a.status)) acts.push(`<button class="btn" type="button" data-ops-cancel="${a.id}" style="padding:5px 8px;min-height:30px;font-size:10px">Cancel</button>`); if(a.status==='Admin review'&&a.review&&!a.humanReviewed) acts.push(`<button class="btn btn-fill" type="button" data-ops-review="${a.id}" style="padding:5px 8px;min-height:30px;font-size:10px">Record human review</button>`); else if(NEXT[a.status]) acts.unshift(`<button class="btn btn-fill" type="button" data-ops="${a.id}" data-a="${NEXT[a.status][0][0]}" ${a.status==='Admin review'&&a.review&&!a.humanReviewed?'disabled':''} style="padding:5px 8px;min-height:30px;font-size:10px">${NEXT[a.status][0][1]}</button>`); const rv=a.review?' <span class="pill hold">human review'+(a.humanReviewed?' ✓':'')+'</span>':''; const sc=a.status==='Completed'?'ok':a.status==='Cancelled'?'hold':'warn'; return `<tr><td>${a.id}</td><td>${a.date} ${a.time} (${a.dur}m)</td><td>${a.pet} · ${SERVICES[a.service].label}</td><td>${GROOMERS[a.groomer]?.label||a.groomer} · Station ${a.station}</td><td><span class="pill ${sc}">${a.status}</span>${rv}</td><td>${acts.join(' ')||'—'}</td></tr>`; }).join('')+'</tbody></table></div>';
     body.querySelectorAll('[data-ops-review]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.opsReview); if(a&&a.status==='Admin review'){ a.humanReviewed=true; S.opsLog.unshift({t:new Date().toISOString(),msg:'Human review recorded for '+a.id}); save(S); render(); toast('Human review recorded (demo). Scheduling still requires explicit approval.'); } }));
     body.querySelectorAll('[data-ops]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.ops); if(!a) return; if(a.status==='Admin review'&&a.review&&!a.humanReviewed) return; const a1=b.dataset.a; const map={'to-review':'Admin review',approve:'Scheduled',checkin:'Checked in',prepare:'Preparing',groom:'Grooming',quality:'Quality review',ready:'Ready for collection',complete:'Completed'}; const ns=map[a1]; if(!ns) return; a.status=ns; if(ns==='Completed'){ if(!a.loyaltyAwarded){ a.loyaltyAwarded=true; S.loyalty.points+=Math.floor((a.price||0)/100); } S.history.unshift({date:a.date,name:SERVICES[a.service].label,note:'Completed (demo)'}); } save(S); render(); }));
     body.querySelectorAll('[data-ops-cancel]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const a=S.appointments.find(x=>x.id===b.dataset.opsCancel); if(a&&a.status!=='Completed'){ a.status='Cancelled'; save(S); render(); renderWl(); } }));
     const wl=$('#ops-waitlist'); function renderWl(){ refresh(); const listEl=$('#ops-waitlist'); if(!listEl) return; listEl.innerHTML=S.waitlist.length?'<div class="table-wrap"><table><thead><tr><th>ID</th><th>Wanted</th><th>Status</th><th>Action</th></tr></thead><tbody>'+S.waitlist.map(w=>`<tr><td>${w.id}</td><td>${w.date} ${w.time} · ${w.service}</td><td><span class="pill ${w.status==='Waiting'?'warn':w.status==='Promoted'?'ok':'hold'}">${w.status}</span></td><td>${w.status==='Waiting'?`<button class="btn" type="button" data-promote="${w.id}" style="padding:5px 8px;min-height:30px;font-size:10px">Try promote</button>`:'—'}</td></tr>`).join('')+'</tbody></table></div>':'<p class="meta">No waitlist entries.</p>'; listEl.querySelectorAll('[data-promote]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const w=S.waitlist.find(x=>x.id===b.dataset.promote); if(!w||w.status!=='Waiting') return; const r=checkSlot(S,w.date,w.time,w.dur,w.groomerPref); if(!r.ok){ toast('Waitlist cannot be promoted yet: '+r.reason,false); return; } const id='TC-'+(1000+Math.floor(Math.random()*9000)); S.appointments.unshift({id,date:w.date,time:w.time,dur:w.dur,groomer:r.groomer,station:r.station,service:w.service,size:w.size,coat:w.coat,addons:w.addons,price:price({...w,freq:'once'}).one*100,pet:S.pet.name,status:'Scheduled',review:w.review,humanReviewed:!w.review,loyaltyAwarded:false,recurring:false}); w.status='Promoted'; save(S); render(); renderWl(); toast('Waitlist entry promoted to Scheduled (demo) after slot check.'); })); }
     renderWl();
     const log=$('#ops-log'); if(log) log.innerHTML=S.opsLog.length?'<ul class="list-line">'+S.opsLog.slice(0,8).map(x=>`<li><span>${x.msg}</span><span class="meta">${x.t.slice(11,19)}</span></li>`).join('')+'</ul>':'<p class="meta">No operations notes yet.</p>';
   }
   const or=$('#ops-reset'); if(or) or.addEventListener('click',()=>{ refresh(); S.appointments=[]; S.waitlist=[]; S.loyalty={points:0,redeemed:0}; S.history=[]; S.opsLog=[]; save(S); render(); });
   render();
 }

 // ---- Calculator ----
 const calc=$('#calc-app');
 if(calc){
   const g=id=>calc.querySelector('#'+id); const out=$('#calc-out');
   function run(){
     const n=id=>Math.max(0,Number(g(id).value||0));
     const inq=n('c-inq'), conv=n('c-conv')/100, att=n('c-attend')/100, avg=n('c-avg'), margin=n('c-margin')/100;
     const addRate=n('c-addrate')/100, addInc=n('c-addinc'), prodRate=n('c-prodrate')/100, prodInc=n('c-prodinc');
     const gh=n('c-groomh'), used=n('c-usedh'), sh=n('c-stationh'), dur=Math.max(0.25,n('c-dur')/60), buf=Math.max(0,n('c-buffer')/60);
     const members=n('c-members'), mfee=n('c-mfee'), ret=n('c-retention')/100, avoid=n('c-avoid'), setup=n('c-setup'), monthly=n('c-monthly');
     const demand=inq*conv*att;
     const gcap=gh>used ? (gh-used)/(dur+buf) : 0; const scap=sh/(dur+buf); const cap=Math.min(gcap,scap);
     const completed=Math.min(demand,cap); const capped=completed<demand-1e-9;
     const serviceRev=completed*avg; const serviceContr=serviceRev*margin;
     const addonContr=completed*addRate*addInc; const prodContr=completed*prodRate*prodInc;
     const memberMonthly=members*mfee;
     const annualCohort=memberMonthly*12*ret + memberMonthly*12*(1-ret)*0.25;
     const gross=serviceRev+completed*addRate*addInc+completed*prodRate*prodInc+memberMonthly;
     const net=serviceContr+addonContr+prodContr+memberMonthly+avoid-monthly;
     const first=net*12-(setup||0);
     const payback=net>0?(setup>0?(setup/net).toFixed(1)+' months':'Immediate (no setup cost)'):'No payback under these assumptions';
     const be=completed>0&&cap>0 ? 'See net benefit' : (cap>0 ? 'Need demand' : 'Capacity blocked');
     const show=v=>v<0?'−'+money(Math.abs(v)*100):money(v*100);
     out.innerHTML=`<div class="result-grid">
       <div class="result"><span class="rlabel">Completed grooming appointments / month (capacity-constrained)</span><span class="rval">${completed.toFixed(1)}${capped?' (capped)':''}</span></div>
       <div class="result"><span class="rlabel">Shared capacity (groomers ∩ workstations)</span><span class="rval">${cap.toFixed(1)}</span></div>
       <div class="result"><span class="rlabel">Incremental service revenue</span><span class="rval">${money(serviceRev*100)}</span></div>
       <div class="result"><span class="rlabel">Service contribution</span><span class="rval">${money(serviceContr*100)}</span></div>
       <div class="result"><span class="rlabel">Add-on contribution (incremental)</span><span class="rval">${money(addonContr*100)}</span></div>
       <div class="result"><span class="rlabel">Product contribution</span><span class="rval">${money(prodContr*100)}</span></div>
       <div class="result"><span class="rlabel">Recurring membership cash / month</span><span class="rval">${money(memberMonthly*100)}</span></div>
       <div class="result"><span class="rlabel">Retention-adjusted annual cohort value</span><span class="rval">${money(annualCohort*100)}</span></div>
       <div class="result"><span class="rlabel">Monthly net benefit</span><span class="rval ${net<0?'neg':''}" style="font-size:1.3rem">${show(net)}</span></div>
       <div class="result"><span class="rlabel">First-year scenario</span><span class="rval ${first<0?'neg':''}" style="font-size:1.3rem">${show(first)}</span></div>
       <div class="result"><span class="rlabel">Estimated payback</span><span class="rval ${net<=0?'neg':''}" style="font-size:1.15rem">${payback}</span></div>
       <div class="result"><span class="rlabel">Break-even note</span><span class="rval" style="font-size:1.15rem">${be}</span></div>
     </div><p class="note"><strong>Formulas (illustrative):</strong> completed = min(inquiries × conversion × attendance, min((groomerHours − committed)/(duration+buffer), workstationHours/(duration+buffer))). Shared pool across services. Included membership/plan visits and redeemed prepaid credits are NOT counted as extra service revenue; membership fees are counted once. Add-on and product inputs are incremental contribution amounts (not double-margined). Recovered admin hours are not cash unless actual avoidable expense is entered. Retention only adjusts the annual cohort illustration. ${capped?'<strong>Capacity is binding.</strong>':''} Not a forecast or guarantee.</p>`;
   }
   calc.querySelectorAll('input').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); }); run();
   const rs=$('#calc-reset'); if(rs) rs.addEventListener('click',()=>{ const d={'c-inq':45,'c-conv':50,'c-attend':90,'c-avg':72,'c-margin':55,'c-addrate':35,'c-addinc':12,'c-prodrate':20,'c-prodinc':9,'c-groomh':160,'c-usedh':20,'c-stationh':320,'c-dur':75,'c-buffer':10,'c-members':18,'c-mfee':65,'c-retention':70,'c-avoid':0,'c-setup':3200,'c-monthly':600}; Object.keys(d).forEach(k=>{ if(g(k)) g(k).value=d[k]; }); run(); });
 }

 // ---- Procedural fur / coat pattern canvas (original study) ----
 const fc=$('#fur-canvas');
 if(fc && fc.getContext){
   const ctx=fc.getContext('2d'); const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches; let t=0, raf=0;
   function draw(){
     const dpr=Math.min(window.devicePixelRatio||1,2); const r=fc.getBoundingClientRect(); const w=Math.max(300,Math.floor(r.width*dpr)), h=Math.max(220,Math.floor(r.height*dpr)); if(fc.width!==w||fc.height!==h){ fc.width=w; fc.height=h; }
     const coat=$('#fur-coat')?.value||'curly'; const color=$('#fur-color')?.value||'#c8402b';
     ctx.fillStyle='#f5ecd8'; ctx.fillRect(0,0,w,h);
     ctx.strokeStyle=color; ctx.lineCap='round';
     for(let i=0;i<160;i++){
       const x=(i*73%w), y=(i*151%h); const breath=reduce?0:Math.sin(t/1400+i)*3;
       ctx.lineWidth=1.2+((i%4)*0.7);
       ctx.beginPath();
       if(coat==='curly'){ const rad=4+(i%4)*2; for(let a=0;a<Math.PI*1.7;a+=0.3){ const px=x+Math.cos(a)*rad+breath, py=y+Math.sin(a)*rad; a===0?ctx.moveTo(px,py):ctx.lineTo(px,py); } }
       else if(coat==='wire'){ ctx.moveTo(x,y); ctx.lineTo(x+8+breath,y-10); ctx.lineTo(x+4,y-20); ctx.lineTo(x+12+breath,y-28); }
       else if(coat==='long'){ ctx.moveTo(x,y); ctx.bezierCurveTo(x+6,y+18,x-8+breath,y+36,x+4,y+58); }
       else if(coat==='double'){ for(let k=0;k<3;k++){ ctx.moveTo(x+k*4,y); ctx.lineTo(x+k*4+breath*0.4,y+20+(i%5)*2); } }
       else { ctx.moveTo(x,y); ctx.lineTo(x+10+breath,y+4); ctx.lineTo(x+18,y); }
       ctx.stroke();
     }
     ctx.fillStyle='rgba(58,42,34,.85)'; ctx.font=`800 ${Math.floor(w*0.035)}px 'Bricolage Grotesque',Arial,sans-serif`; ctx.fillText('COAT STUDY — '+coat.toUpperCase(), w*0.05, h*0.93);
   }
   function loop(ts){ t=ts||0; draw(); if(!reduce) raf=requestAnimationFrame(loop); }
   draw(); if(!reduce) raf=requestAnimationFrame(loop);
   window.addEventListener('resize',draw,{passive:true}); ['fur-coat','fur-color'].forEach(id=>{ const el=$('#'+id); if(el) el.addEventListener('change',draw); });
 }
})();
