
(() => {
 const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
 const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
 const KEY='vl_state_v1'; const money=n=>'$'+Math.round(n).toLocaleString('en-US');
 const IMAGES=JSON.parse(document.getElementById('vf-catalog')?.textContent||'[]');
 const byId=id=>IMAGES.find(i=>i.id===id);
 function defState(){ return {saved:[],lab:{id:IMAGES[0]?.id||''},prints:[],brief:null,estimate:null,appointments:[],proofing:{project:'VL-2601 — Portrait Series',limit:3,selections:[],favorites:[],rejected:[],comments:{},submitted:false,locked:false,revision:null},project:{code:'VL-2601',stage:'New inquiry',brief:null,rightsReviewed:false,deliverables:'Delivery pending'},notes:[]}; }
 function load(){ try{ const s=JSON.parse(localStorage.getItem(KEY)); if(s&&s.proofing&&s.project) return s; }catch(e){} const s=defState(); save(s); return s; }
 function save(s){ try{ localStorage.setItem(KEY,JSON.stringify(s)); }catch(e){} }
 let S=load(); function refresh(){ S=load(); }
 function toast(m){ let el=$('#vl-toast'); if(!el){ el=document.createElement('div'); el.id='vl-toast'; el.setAttribute('role','status'); el.style.cssText='position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#141414;color:#f4f2ee;padding:11px 16px;font-size:13px;z-index:9999;max-width:90vw;border:1px solid #c96a3a'; document.body.appendChild(el);} el.textContent=m; el.style.display='block'; clearTimeout(window.__vlt); window.__vlt=setTimeout(()=>el.style.display='none',2500); }
 const toggle=$('.nav-toggle'), nav=$('#site-nav'); if(toggle&&nav) toggle.addEventListener('click',()=>{ const o=toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded',String(!o)); nav.classList.toggle('open',!o); });
 $$('.faq-q').forEach(b=>b.addEventListener('click',()=>{ const ex=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',String(!ex)); const a=document.getElementById(b.getAttribute('aria-controls')); if(a) a.hidden=ex; }));
 function seriesLabel(slug){ return ({'human-form':'Human Form','built-environments':'Built Environments','everyday-object':'The Everyday Object','open-territory':'Open Territory','movement':'Movement','quiet-details':'Quiet Details'})[slug]||slug; }
 window.VL={IMAGES,byId,state:()=>{refresh(); return S;},save:(s)=>{save(s); S=s;},money,seriesLabel,toast};

 // ---- Shared lightbox viewer with zoom/pan/keyboard ----
 const dlg=document.createElement('dialog'); dlg.className='lightbox'; dlg.setAttribute('aria-label','Photograph viewer'); dlg.innerHTML='<div class="lb-top"><span id="lb-count"></span><div class="lb-btns"><button class="lbbtn" id="lb-zoom" type="button">Zoom 2×</button><button class="lbbtn" id="lb-full" type="button">Fullscreen</button><button class="lbbtn" id="lb-save" type="button">♡ Save</button><button class="lbbtn" id="lb-close" type="button">Close</button></div></div><div class="lb-stage" id="lb-stage"><img id="lb-img" alt=""></div><button class="lbbtn lb-nav lb-prev" id="lb-prev" type="button" aria-label="Previous photograph">←</button><button class="lbbtn lb-nav lb-next" id="lb-next" type="button" aria-label="Next photograph">→</button><div class="lb-caption" id="lb-cap"></div>';
 document.body.appendChild(dlg);
 let list=[], idx=0, zoom=1, tx=0, ty=0, dragging=false, lx=0, ly=0;
 const img=$('#lb-img'), stage=$('#lb-stage');
 function applyZoom(){ img.style.transform=`translate(${tx}px,${ty}px) scale(${zoom})`; const b=$('#lb-zoom'); if(b) b.textContent=zoom>1?'Reset zoom':'Zoom 2×'; }
 function show(){ if(!list.length) return; const it=list[idx]; if(!it) return; img.src=it.src; img.alt=it.alt||it.title; const cnt=$('#lb-count'); if(cnt) cnt.textContent=(idx+1)+' / '+list.length+' · '+seriesLabel(it.series); const cap=$('#lb-cap'); if(cap) cap.textContent=it.title+' — '+seriesLabel(it.series)+'. Fictional photographic study; generated imagery, visual QA pending.'; const sb=$('#lb-save'); if(sb){ refresh(); sb.textContent=S.saved.includes(it.id)?'♥ Saved':'♡ Save'; } zoom=1; tx=0; ty=0; applyZoom(); }
 function openViewer(items,start){ list=items.slice(); idx=Math.max(0,Math.min(list.length-1,start||0)); show(); if(!dlg.open){ if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open',''); } }
 function close(){ if(dlg.close) dlg.close(); else dlg.removeAttribute('open'); zoom=1; tx=0; ty=0; }
 function step(n){ if(!list.length) return; idx=(idx+n+list.length)%list.length; show(); }
 $('#lb-close').addEventListener('click',close); $('#lb-prev').addEventListener('click',()=>step(-1)); $('#lb-next').addEventListener('click',()=>step(1));
 $('#lb-zoom').addEventListener('click',()=>{ zoom=zoom>1?1:2; if(zoom===1){tx=0;ty=0;} applyZoom(); });
 $('#lb-full').addEventListener('click',()=>{ const el=dlg; if(document.fullscreenElement){ document.exitFullscreen&&document.exitFullscreen(); } else if(el.requestFullscreen){ el.requestFullscreen().catch(()=>{}); } });
 $('#lb-save').addEventListener('click',()=>{ const it=list[idx]; if(!it) return; refresh(); const i=S.saved.indexOf(it.id); if(i>=0) S.saved.splice(i,1); else S.saved.push(it.id); save(S); show(); toast(i>=0?'Removed from saved selections.':'Saved locally (demo).'); });
 dlg.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft'){ e.preventDefault(); step(-1); } else if(e.key==='ArrowRight'){ e.preventDefault(); step(1); } else if(e.key==='+'||e.key==='='){ $('#lb-zoom').click(); } else if(e.key==='0'){ zoom=1;tx=0;ty=0;applyZoom(); } else if(e.key==='Escape'){ close(); } });
 dlg.addEventListener('close',()=>{ zoom=1;tx=0;ty=0;applyZoom(); });
 stage.addEventListener('pointerdown',e=>{ if(zoom<=1) return; dragging=true; lx=e.clientX; ly=e.clientY; stage.classList.add('dragging'); stage.setPointerCapture(e.pointerId); });
 stage.addEventListener('pointermove',e=>{ if(!dragging) return; tx+=(e.clientX-lx); ty+=(e.clientY-ly); lx=e.clientX; ly=e.clientY; applyZoom(); });
 stage.addEventListener('pointerup',()=>{ dragging=false; stage.classList.remove('dragging'); }); stage.addEventListener('pointercancel',()=>{ dragging=false; stage.classList.remove('dragging'); });
 stage.addEventListener('wheel',e=>{ if(!dlg.open) return; e.preventDefault(); zoom=Math.max(1,Math.min(3,zoom + (e.deltaY<0?0.2:-0.2))); if(zoom===1){tx=0;ty=0;} applyZoom(); },{passive:false});
 window.VL.openViewer=openViewer;

 // ---- Archive + saved ----
 const catEl=document.getElementById('vf-catalog'); // already parsed
 const arch=$('#archive-app');
 if(arch){
   let view='gallery', savedOnly=false;
   const grid=$('#archive-grid'), count=$('#archive-count');
   function filtered(){ refresh(); const se=$('#ar-series').value, or=$('#ar-orient').value, mo=$('#ar-mode').value, q=($('#ar-q').value||'').toLowerCase().trim();
     return IMAGES.filter(i=>{ if(se&&i.series!==se) return false; if(or&&i.orientation!==or) return false; if(mo&&i.mode!==mo) return false; if(savedOnly&&!S.saved.includes(i.id)) return false; if(q&&!(i.title+' '+seriesLabel(i.series)).toLowerCase().includes(q)) return false; return true; });
   }
   function render(){ const list=filtered(); if(count) count.textContent=list.length+' photograph'+(list.length===1?'':'s'); $$('.view-toggle button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===view)));
     if(!list.length){ grid.className=''; grid.innerHTML='<div class="emptybox"><strong>No photographs match.</strong><br>Try clearing filters or turning off saved-only. The campaign is a small fictional study set; content is intentionally limited.</div>'; return; }
     if(view==='contact'){ grid.className='contact-grid'; grid.innerHTML=list.map((it,i)=>`<button type="button" class="cs-cell" data-open="${i}" aria-pressed="${S.saved.includes(it.id)?'true':'false'}" aria-label="Open ${esc(it.title)}"><img src="${it.src}" alt="${esc(it.alt)}" loading="lazy"><span class="cs-tag"><span>${it.id.toUpperCase()} · ${it.orientation[0].toUpperCase()}</span><span>${it.mode==='mono'?'B/W':'COLOR'}</span></span></button>`).join(''); }
     else { grid.className='masonry'; grid.innerHTML=list.map((it,i)=>`<button type="button" class="work" data-open="${i}"><div class="frame"><img src="${it.src}" alt="${esc(it.alt)}" loading="lazy"></div><div class="cap"><span>${esc(it.title)}</span><span>${seriesLabel(it.series)} · ${it.mode==='mono'?'B/W':'Color'}</span></div></button>`).join(''); }
     grid.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>window.VL.openViewer(list.map(x=>({...x,src:x.src,alt:x.alt})),Number(b.dataset.open))));
   }
   $$('.view-toggle button').forEach(b=>b.addEventListener('click',()=>{ view=b.dataset.view; render(); }));
   ['ar-series','ar-orient','ar-mode'].forEach(id=>{ const el=$('#'+id); if(el) el.addEventListener('change',render); }); const q=$('#ar-q'); if(q) q.addEventListener('input',render);
   const so=$('#ar-saved'); if(so) so.addEventListener('change',()=>{ savedOnly=so.checked; render(); }); const rs=$('#ar-reset'); if(rs) rs.addEventListener('click',()=>{ if($('#ar-series'))$('#ar-series').value=''; if($('#ar-orient'))$('#ar-orient').value=''; if($('#ar-mode'))$('#ar-mode').value=''; if(q)q.value=''; if(so)so.checked=false; savedOnly=false; render(); });
   render();
 }
 // ---- Exhibition ----
 const exh=$('#exhibition-app');
 if(exh){
   let order=IMAGES.slice(); let idx=0;
   function show(){ const it=order[idx]; if(!it){ exh.innerHTML='<div class="emptybox">Exhibition photographs pending generation.</div>'; return; } const stage=$('#exh-img'); const cap=$('#exh-cap'); const cnt=$('#exh-count'); if(stage){ stage.src=it.src; stage.alt=it.alt; stage.classList.remove('next'); void stage.offsetWidth; stage.classList.add('next'); stage.onclick=()=>window.VL.openViewer(order,idx); } if(cap) cap.innerHTML=`<div class="eyebrow">${esc(seriesLabel(it.series))} · Chapter ${idx+1}</div><h2>${esc(it.title)}</h2><p>${esc(it.note||'Fictional photographic study; generated imagery, visual QA pending.')}</p>`; if(cnt) cnt.textContent=(idx+1)+' / '+order.length; const dots=$('#exh-thumbs'); if(dots){ dots.innerHTML=order.map((x,i)=>`<button type="button" class="${i===idx?'active':''}" data-thumb="${i}" aria-label="View ${esc(x.title)}" style="border:1px solid #c2beb5;padding:0;background:none;cursor:pointer;width:64px;height:46px;overflow:hidden"><img src="${x.src}" alt="" style="width:100%;height:100%;object-fit:cover"></button>`).join(''); dots.querySelectorAll('[data-thumb]').forEach(b=>b.addEventListener('click',()=>{ idx=Number(b.dataset.thumb); show(); })); }
     const sbtn=$('#exh-save'); if(sbtn){ refresh(); sbtn.textContent=S.saved.includes(it.id)?'♥ Saved':'♡ Save to selections'; } }
   function step(n){ idx=(idx+n+order.length)%order.length; show(); }
   $('#exh-prev')?.addEventListener('click',()=>step(-1)); $('#exh-next')?.addEventListener('click',()=>step(1));
   $('#exh-save')?.addEventListener('click',()=>{ const it=order[idx]; if(!it) return; refresh(); const i=S.saved.indexOf(it.id); if(i>=0) S.saved.splice(i,1); else S.saved.push(it.id); save(S); show(); });
   exh.addEventListener('keydown',e=>{ if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT') return; if(e.key==='ArrowLeft') step(-1); if(e.key==='ArrowRight') step(1); });
   const ch=$('#exh-chapter'); if(ch) ch.addEventListener('change',()=>{ const v=ch.value; order=v==='all'?IMAGES.slice():IMAGES.filter(i=>i.series===v); idx=0; show(); });
   show();
 }

 // ---- Presentation lab ----
 const lab=$('#lab-app');
 if(lab){
   function upd(){ const id=$('#lab-image').value; const it=byId(id)||IMAGES[0]; const img=$('#lab-img'); if(!it){ return; } img.src=it.src; img.alt=it.alt;
     const treat=$('#lab-treat').value; const aspect=$('#lab-aspect').value; const exp=Number($('#lab-exp').value), con=Number($('#lab-con').value), warm=Number($('#lab-warm').value); const bg=$('#lab-bg').value; const mat=$('#lab-mat').checked;
     let f=''; if(treat==='mono') f+='grayscale(1) '; f+=`brightness(${exp/100}) contrast(${con/100}) sepia(${warm/100})`;
     img.style.filter=f; img.style.aspectRatio=aspect==='original'?'auto':aspect; img.style.objectFit=aspect==='original'?'contain':'cover'; img.style.width=aspect==='original'?'auto':'min(100%,520px)'; img.style.maxHeight=aspect==='original'?'520px':'none';
     const st=$('#lab-stage'); st.style.background=({white:'#fbfaf8',gray:'#8a8882',black:'#141414'})[bg]; img.style.border=mat?'22px solid #fbfaf7':'0'; img.style.boxSizing='border-box';
     const info=$('#lab-info'); if(info) info.textContent=`Source: ${it.title} (${it.mode==='mono'?'monochrome study':'colour study'}). Display treatment: ${treat==='mono'?'monochrome preview':'colour preview'}, aspect ${aspect}, exposure ${exp}%, contrast ${con}%, warmth ${warm}%. Applied in-browser via CSS only; original file unchanged; no missing detail is recovered.`;
   }
   lab.querySelectorAll('input,select').forEach(el=>{ el.addEventListener('input',upd); el.addEventListener('change',upd); });
   const rs=$('#lab-reset'); if(rs) rs.addEventListener('click',()=>{ $('#lab-treat').value='color'; $('#lab-aspect').value='original'; $('#lab-exp').value=100; $('#lab-con').value=100; $('#lab-warm').value=0; $('#lab-bg').value='white'; $('#lab-mat').checked=false; upd(); }); upd();
 }

 // ---- Print collection + wall visualizer ----
 const PRINTS=[{id:'pr-01',img:'img-01',title:'Study 01 — Profile',sizes:{'30×40 cm':180,'50×70 cm':320,'70×100 cm':520},edition:12},{id:'pr-02',img:'img-02',title:'Study 02 — Concrete Span',sizes:{'30×40 cm':180,'50×70 cm':320,'70×100 cm':520},edition:12},{id:'pr-03',img:'img-03',title:'Study 03 — Vessel & Shadow',sizes:{'30×40 cm':180,'50×70 cm':320,'70×100 cm':520},edition:12}];
 const pr=$('#prints-app');
 if(pr){
   const wallImg=$('#print-wall-img'), wallArt=$('#print-art'); let size='50×70 cm', frame='black', mat=true, cur='pr-01';
   function renderWall(){ const it=PRINTS.find(p=>p.id===cur)||PRINTS[0]; const im=byId(it.img); if(wallImg&&im) { wallImg.src=im.src; wallImg.alt='Print visualisation of '+it.title; } const dims={'30×40 cm':[150,200],'50×70 cm':[200,280],'70×100 cm':[250,360]}[size]; if(wallArt){ wallArt.style.width=dims[0]+'px'; wallArt.style.height=dims[1]+'px'; wallArt.className='art '+(frame==='black'?'':frame==='oak'?'frame-oak':frame==='white'?'frame-white':'frame-none')+(mat?' mat':''); } const info=$('#print-vis-info'); if(info) info.textContent=`${it.title} · ${size} · ${frame==='none'?'no frame':frame+' frame'} · ${mat?'with mat':'no mat'}. Conceptual 2D wall visualisation only — not 3D, not exact colour matching or archival certification.`; }
   const visSize=$('#print-size'), visFrame=$('#print-frame'), visMat=$('#print-mat'), visSel=$('#print-visual-sel'); if(visSel&&!visSel.options.length){ PRINTS.forEach(p=>{ const o=document.createElement('option'); o.value=p.id; o.textContent=p.title; visSel.appendChild(o); }); }
   if(visSize) visSize.addEventListener('change',()=>{ size=visSize.value; renderWall(); }); if(visFrame) visFrame.addEventListener('change',()=>{ frame=visFrame.value; renderWall(); }); if(visMat) visMat.addEventListener('change',()=>{ mat=visMat.checked; renderWall(); }); if(visSel) visSel.addEventListener('change',()=>{ cur=visSel.value; renderWall(); });
   const list=$('#print-list');
   function render(){ refresh(); if(list) list.innerHTML=PRINTS.map(p=>`<div class="card"><h3>${esc(p.title)}</h3><p class="meta">Edition of ${p.edition} concept · fictional inventory</p><div class="field"><label for="ps-${p.id}">Size</label><select id="ps-${p.id}">${Object.keys(p.sizes).map(s=>`<option value="${s}">${s} — $${p.sizes[s]}</option>`).join('')}</select></div><div class="btn-row" style="margin-top:8px"><button type="button" class="btn" data-add-print="${p.id}">Add to demo selection</button></div></div>`).join('');
     if(list){ list.querySelectorAll('[data-add-print]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const p=PRINTS.find(x=>x.id===b.dataset.addPrint); const s=$('#ps-'+p.id).value; const existing=S.prints.find(x=>x.id===p.id&&x.size===s); if(existing){ existing.qty++; } else { S.prints.push({id:p.id,title:p.title,size:s,price:p.sizes[s],qty:1}); } save(S); renderCart(); toast('Added to fictional print selection (no order).'); })); }
     const cart=$('#print-cart'); if(cart){ const tot=S.prints.reduce((a,x)=>a+x.price*x.qty,0); cart.innerHTML=S.prints.length?'<div class="table-wrap"><table><thead><tr><th>Print</th><th>Size</th><th>Qty</th><th>Price</th></tr></thead><tbody>'+S.prints.map(x=>`<tr><td>${esc(x.title)}</td><td>${x.size}</td><td>${x.qty}</td><td>$${x.price*x.qty}</td></tr>`).join('')+'</tbody></table></div><p class="meta">Demo total: <strong>'+money(tot)+'</strong>. No checkout, payment, signature, or real edition scarcity.</p>':'<p class="meta">Selection empty. No real print orders or payments exist.</p>'; const r=$('#print-reset'); if(r&&!r.dataset.wired){ r.dataset.wired='1'; r.addEventListener('click',()=>{ refresh(); S.prints=[]; save(S); renderCart(); }); } }
   }
   function renderCart(){ render2(); }
   function render2(){ refresh(); const cart=$('#print-cart'); if(!cart) return; const tot=S.prints.reduce((a,x)=>a+x.price*x.qty,0); cart.innerHTML=S.prints.length?'<div class="table-wrap"><table><thead><tr><th>Print</th><th>Size</th><th>Qty</th><th>Price</th></tr></thead><tbody>'+S.prints.map(x=>`<tr><td>${esc(x.title)}</td><td>${x.size}</td><td>${x.qty}</td><td>$${x.price*x.qty}</td></tr>`).join('')+'</tbody></table></div><p class="meta">Demo total: <strong>'+money(tot)+'</strong>. No checkout, payment, signature, or real edition scarcity.</p>':'<p class="meta">Selection empty. No real print orders or payments exist.</p>'; }
   render(); renderWall(); render2();
   const rst=$('#print-reset'); if(rst) rst.addEventListener('click',()=>{ refresh(); S.prints=[]; save(S); render2(); });
 }

 // ---- Brief planner ----
 const br=$('#brief-app');
 if(br){
   const g=id=>$('#'+id);
   function preview(){ refresh(); const b={category:g('br-cat').value,objective:g('br-obj').value,subject:g('br-subject').value,usage:g('br-usage').value,direction:g('br-direction').value,images:g('br-images').value,duration:g('br-duration').value,production:$$('input[name="br-prod"]:checked').map(x=>x.value),delivery:g('br-delivery').value,budget:g('br-budget').value,schedule:g('br-schedule').value,inspiration:S.saved.slice()};
     g('br-preview').innerHTML=`<dl class="kv"><dt>Category</dt><dd>${esc(b.category)}</dd><dt>Objective</dt><dd>${esc(b.objective)}</dd><dt>Subject</dt><dd>${esc(b.subject)}</dd><dt>Intended usage</dt><dd>${esc(b.usage)}</dd><dt>Visual direction</dt><dd>${esc(b.direction)}</dd><dt>Final images</dt><dd>${esc(b.images)}</dd><dt>Shoot duration</dt><dd>${esc(b.duration)}</dd><dt>Production</dt><dd>${b.production.length?esc(b.production.join(', ')):'None selected'}</dd><dt>Delivery</dt><dd>${esc(b.delivery)}</dd><dt>Budget</dt><dd>${esc(b.budget)}</dd><dt>Schedule</dt><dd>${esc(b.schedule)}</dd><dt>Imported inspiration</dt><dd>${b.inspiration.length?esc(b.inspiration.join(', ')):'None saved'}</dd></dl>`; return b; }
   br.querySelectorAll('input,select,textarea').forEach(el=>{ el.addEventListener('change',preview); el.addEventListener('input',preview); });
   const sb=$('#br-submit'); if(sb) sb.addEventListener('click',()=>{ refresh(); const b=preview(); const id='BR-'+Math.floor(1000+Math.random()*9000); S.brief={id,...b,created:new Date().toISOString()}; S.project.stage='Review'; S.project.brief=id; save(S); const m=$('#br-msg'); m.className='status-msg show ok'; m.innerHTML=`<strong>Fictional creative brief ${id} recorded.</strong> No real commission, agreement, or message was sent. Shared with the demo client portal and studio operations desk.`; });
   preview();
 }
 // ---- Estimator ----
 const es=$('#estimator-app');
 if(es){
   const g=id=>$('#'+id); const num=id=>Math.max(0,Number(g(id)?.value||0));
   function run(){ const session=num('es-session'), pre=num('es-pre'), ratePre=num('es-prerate'), shoot=num('es-shoot'), rateShoot=num('es-shootrate'), editCount=num('es-edit'), rateEdit=num('es-editrate'), retouch=num('es-retouch'), rateRet=num('es-retrate'), extra=num('es-extra'), prod=num('es-prod');
     const usageSel=g('es-usage')?.value||'none'; const usageFee=({'none':0,'editorial':450,'digital-ad':1200,'campaign':3200})[usageSel];
     const preAmt=pre*ratePre, shootAmt=shoot*rateShoot, editAmt=editCount*rateEdit, retAmt=retouch*rateRet;
     const total=session+preAmt+shootAmt+editAmt+retAmt+extra+prod+usageFee; const out=$('#es-out'); out.innerHTML=`<div class="result-grid"><div class="result"><span class="rlabel">Creative / session fee</span><span class="rval">${money(session)}</span></div><div class="result"><span class="rlabel">Preproduction (${pre} h)</span><span class="rval">${money(preAmt)}</span></div><div class="result"><span class="rlabel">Shoot (${shoot} h)</span><span class="rval">${money(shootAmt)}</span></div><div class="result"><span class="rlabel">Editing (${editCount} finals)</span><span class="rval">${money(editAmt)}</span></div><div class="result"><span class="rlabel">Additional retouch (${retouch})</span><span class="rval">${money(retAmt)}</span></div><div class="result"><span class="rlabel">Extra deliverables / production</span><span class="rval">${money(extra+prod)}</span></div><div class="result"><span class="rlabel">Illustrative usage-rights category (${esc(usageSel)})</span><span class="rval">${money(usageFee)}</span></div><div class="result"><span class="rlabel">Illustrative total — not a quote</span><span class="rval">${money(total)}</span></div></div><p class="note">Editing covers the included final images; extra retouch is charged only for images beyond that included set. Usage fees are illustrative categories, not a legal license or real grant. No binding quote, tax, or travel unless entered here.</p>`;
     refresh(); S.estimate={total,usageSel,ts:Date.now()}; save(S);
   }
   es.querySelectorAll('input,select').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); }); run();
 }

 // ---- Booking (photographer + studio + equipment) ----
 const ACTIVE_APPT=['Requested','Scheduled'];
 function toMin(t){ const [h,m]=t.split(':').map(Number); return h*60+m; }
 function overlaps(a0,ad,b0,bd){ return a0<b0+bd && b0<a0+ad; }
 const bk=$('#booking-app');
 if(bk){
   const g=id=>$('#'+id);
   function getAppts(){ refresh(); return S.appointments; }
   function dur(){ return Number(g('bk-duration')?.value||4); }
   function check(st,date,time,d,buffer,kit){ const start=toMin(time), end=start+d*60+buffer; if(end>19*60) return {ok:false,reason:'Ends after illustrative studio close (19:00) with prep/cleanup buffer.'}; const same=st.appointments.filter(a=>a.date===date&&ACTIVE_APPT.includes(a.status)); const busy=same.filter(a=>overlaps(start,d*60+buffer,toMin(a.time),a.hours*60+(a.buffer||0))); if(busy.length) return {ok:false,reason:'Photographer or studio is already committed at that time (overlap check).'}; if(kit&&busy.some(a=>a.kit===kit)) return {ok:false,reason:'Selected equipment kit is already reserved.'}; return {ok:true}; }
   function renderList(){ refresh(); const out=$('#bk-list'); if(!out) return; out.innerHTML=S.appointments.length?'<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date</th><th>Time</th><th>Hours</th><th>Kit</th><th>Status</th></tr></thead><tbody>'+S.appointments.slice(0,8).map(a=>`<tr><td>${a.id}</td><td>${a.date}</td><td>${a.time}</td><td>${a.hours}h (+${a.buffer}m)</td><td>${a.kit}</td><td><span class="pill ${a.status==='Completed'?'ok':a.status==='Cancelled'?'hold':'warn'}">${a.status}</span></td></tr>`).join('')+'</tbody></table></div>':'<p class="meta">No demo bookings yet.</p>'; }
   const msg=$('#bk-msg');
   const submit=$('#bk-submit'); if(submit) submit.addEventListener('click',()=>{ refresh(); const date=g('bk-date').value, time=g('bk-time').value, kit=g('bk-kit').value, buffer=Number(g('bk-buffer').value||30), d=dur(); if(!date||!time){ msg.className='status-msg show error'; msg.textContent='Select a date and time.'; return; } const r=check(S,date,time,d,buffer,kit); if(!r.ok){ msg.className='status-msg show error'; msg.textContent='Cannot book: '+r.reason; return; } const id='SH-'+Math.floor(1000+Math.random()*9000); S.appointments.unshift({id,date,time,hours:d,buffer,kit,status:'Requested',photographer:'Elin (fictional)'}); save(S); renderList(); msg.className='status-msg show ok'; msg.textContent=`Synthetic booking request ${id} recorded for ${date} ${time} · ${d}h + ${buffer}m buffer · ${kit}. No real appointment or message.`; });
   const rs=$('#bk-reset'); if(rs) rs.addEventListener('click',()=>{ refresh(); S.appointments=[]; save(S); renderList(); msg.className='status-msg'; msg.style.display='none'; });
   const de=$('#bk-date'); if(de&&!de.value){ const d=new Date(); d.setDate(d.getDate()+3); de.value=d.toISOString().slice(0,10); }
   renderList();
 }
 // ---- Proofing ----
 const pf=$('#proofing-app');
 if(pf){
   function limit(){ refresh(); return S.proofing.limit; }
   function render(){
     refresh(); const p=S.proofing; const grid=$('#proof-grid'); if(!grid) return;
     grid.innerHTML=IMAGES.slice(0,6).map(it=>{ const sel=p.selections.includes(it.id), fav=p.favorites.includes(it.id), rej=p.rejected.includes(it.id); return `<div class="proof-card ${sel?'selected':''} ${fav?'favorite':''}"><img src="${it.src}" alt="${esc(it.alt)}" data-open-proof="${it.id}" loading="lazy"><div class="proof-body"><strong>${it.id.toUpperCase()}</strong> · ${esc(it.title)}<div class="meta">${sel?'<span class="pill ok">Selected</span>':rej?'<span class="pill hold">Not chosen</span>':'<span class="pill">Unmarked</span>'} ${fav?'<span class="pill warn">Favorite</span>':''}</div><div class="proof-actions"><button class="btn ${sel?'':'btn-fill'}" type="button" data-proof-sel="${it.id}" ${p.locked?'disabled':''}>${sel?'Unselect':'Select'}</button><button class="btn" type="button" data-proof-fav="${it.id}" ${p.locked?'disabled':''}>${fav?'♥ Fav':'♡ Fav'}</button><button class="btn" type="button" data-proof-rej="${it.id}" ${p.locked?'disabled':''}>${rej?'Un-reject':'Reject'}</button></div></div></div>`; }).join('');
     grid.querySelectorAll('[data-open-proof]').forEach(el=>el.addEventListener('click',()=>window.VL.openViewer(IMAGES.slice(0,6),IMAGES.findIndex(i=>i.id===el.dataset.openProof))));
     grid.querySelectorAll('[data-proof-sel]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const id=b.dataset.proofSel; const p=S.proofing; if(p.locked) return; const i=p.selections.indexOf(id); if(i>=0) p.selections.splice(i,1); else { if(p.selections.length>=p.limit){ toast('Selection limit of '+p.limit+' reached. Unselect an image first.',false); return; } p.selections.push(id); p.rejected=p.rejected.filter(x=>x!==id); } save(S); render(); }));
     grid.querySelectorAll('[data-proof-fav]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const id=b.dataset.proofFav; const p=S.proofing; const i=p.favorites.indexOf(id); if(i>=0) p.favorites.splice(i,1); else p.favorites.push(id); save(S); render(); }));
     grid.querySelectorAll('[data-proof-rej]').forEach(b=>b.addEventListener('click',()=>{ refresh(); const id=b.dataset.proofRej; const p=S.proofing; if(p.locked) return; const i=p.rejected.indexOf(id); if(i>=0) p.rejected.splice(i,1); else { p.rejected.push(id); p.selections=p.selections.filter(x=>x!==id); } save(S); render(); }));
     const stat=$('#proof-status'); if(stat) stat.innerHTML=`Selected <strong>${p.selections.length}</strong> of limit <strong>${p.limit}</strong> · Favorites ${p.favorites.length} · Rejected ${p.rejected.length} · Review status: <span class="pill ${p.submitted?'ok':'warn'}">${p.submitted?'Submitted':'Not submitted'}</span> ${p.locked?'<span class="pill hold">Locked</span>':''}`;
     const cm=$('#proof-comments'); if(cm) cm.innerHTML=Object.keys(p.comments).length?'<ul class="list-line">'+Object.entries(p.comments).map(([k,v])=>`<li><span>${k}: ${esc(v)}</span></li>`).join('')+'</ul>':'<p class="meta">No synthetic revision notes yet.</p>';
   }
   const sbtn=$('#proof-submit'); if(sbtn) sbtn.addEventListener('click',()=>{ refresh(); const p=S.proofing; if(p.submitted){ return; } if(!p.selections.length){ toast('Select at least one image before submitting.',false); return; } p.submitted=true; p.locked=true; save(S); const m=$('#proof-msg'); m.className='status-msg show ok'; m.textContent='Selections submitted and locked (demo). The studio desk can now request a revision or complete rights review; delivery remains gated.'; render(); });
   const lock=$('#proof-lock'); if(lock) lock.addEventListener('click',()=>{ refresh(); S.proofing.locked=true; save(S); render(); toast('Selections locked (demo).'); });
   const rev=$('#proof-revision'); if(rev) rev.addEventListener('click',()=>{ const cat=$('#proof-revcat')?.value||'General note'; const note=($('#proof-revnote')?.value||'').trim()||'Synthetic revision note (demo).'; refresh(); S.proofing.comments[cat]=note.slice(0,120); S.proofing.revision={cat,note:note.slice(0,120),status:'Requested'}; S.project.stage='Revision'; S.proofing.locked=false; S.proofing.submitted=false; save(S); if($('#proof-revnote')) $('#proof-revnote').value=''; const m=$('#proof-msg'); m.className='status-msg show info ok'; m.textContent='Revision request recorded (demo). Selections unlocked for update.'; render(); });
   const rs=$('#proof-reset'); if(rs) rs.addEventListener('click',()=>{ refresh(); S.proofing={project:'VL-2601 — Portrait Series',limit:3,selections:[],favorites:[],rejected:[],comments:{},submitted:false,locked:false,revision:null}; save(S); render(); });
   render();
 }
 // ---- Portal / ops shared ----
 const STAGES=['New inquiry','Review','Scope preparation','Estimate review','Synthetic approval','Production planning','Shoot simulation','Editing','Proofing','Revision','Delivery simulation','Closed'];
 function renderPortal(){
   const app=$('#portal-app'); if(!app) return; refresh(); const p=S.project; const pf=S.proofing;
   const sum=$('#pt-summary'); if(sum) sum.innerHTML=`<div class="stat-row"><div class="stat"><strong>${esc(p.code.split(' ')[0])}</strong><span>Project code</span></div><div class="stat"><strong>${esc(p.stage)}</strong><span>Illustrative stage</span></div><div class="stat"><strong>${pf.selections.length}/${pf.limit}</strong><span>Proof selections</span></div><div class="stat"><strong>${p.rightsReviewed?'Reviewed':'Pending'}</strong><span>Administrative usage-rights review</span></div></div><p class="note">${esc(p.code)} — fictional project · brief ${p.brief?'recorded':'template only'}. Local demo state; not secure image delivery or a real contract.</p>`;
   const st=$('#pt-stage'); if(st) st.innerHTML='<ul class="list-line">'+STAGES.map(s=>`<li><span>${s}</span><span class="pill ${p.stage===s?'ok':''}">${p.stage===s?'Current':'—'}</span></li>`).join('')+'</ul>';
   const b=$('#pt-brief'); if(b) b.innerHTML=S.brief?`<dl class="kv"><dt>Brief ID</dt><dd>${esc(S.brief.id)}</dd><dt>Category</dt><dd>${esc(S.brief.category)}</dd><dt>Usage category</dt><dd>${esc(S.brief.usage)}</dd><dt>Final images</dt><dd>${esc(S.brief.images)}</dd><dt>Imported inspiration</dt><dd>${(S.brief.inspiration||[]).length?esc(S.brief.inspiration.join(', ')):'None'}</dd></dl>`:'<p class="meta">No brief recorded yet. Use the creative brief planner (demo).</p>';
   const pr=$('#pt-proof'); if(pr) pr.innerHTML=`<p>Selections: <strong>${pf.selections.length}/${pf.limit}</strong> · ${pf.submitted?'Submitted':'Not submitted'} · ${pf.locked?'Locked':'Unlocked'}</p><p class="meta">Images: ${pf.selections.length?esc(pf.selections.join(', ')):'None selected'}</p><div class="btn-row"><a class="btn" href="/examples/photography/proofing/">Open proofing demo</a></div>`;
   const del=$('#pt-delivery'); if(del) del.innerHTML=`<p>${p.stage==='Closed'?'Delivery simulation complete (demo).':'Delivery pending — requires submitted/locked proofing AND recorded human rights review in the operations demo.'}</p><p class="meta">Deliverables: ${esc(p.deliverables)}</p>`;
   const inv=$('#pt-invoice'); if(inv) inv.innerHTML='<p>Illustrative invoice status: <span class="pill warn">Not invoiced</span> · collected $0.00 (demo). No real invoice or payment.</p>';
 }
 if($('#portal-app')) renderPortal();
 const ops=$('#ops-app');
 if(ops){
   function render(){
     refresh(); const p=S.project, pf=S.proofing;
     const nextBtn=$('#ops-next'); const stageEl=$('#ops-stage'); if(stageEl) stageEl.innerHTML=`Current stage: <strong>${esc(p.stage)}</strong> (${STAGES.indexOf(p.stage)+1}/${STAGES.length})<div class="meta">Guards: delivery requires submitted &amp; locked proofing + recorded rights review; human review never automated.</div>`;
     const nb=$('#ops-next'); if(nb){ const i=STAGES.indexOf(p.stage); if(p.stage==='Closed'){ nb.disabled=true; nb.textContent='Workflow closed'; } else { nb.disabled=false; nb.textContent='Advance to: '+STAGES[i+1]; } }
     const rev=$('#ops-rights'); if(rev){ rev.disabled = p.rightsReviewed; rev.textContent = p.rightsReviewed?'Rights review recorded ✓':'Record human rights review (demo)'; }
     const ev=$('#ops-events'); if(ev) ev.innerHTML=S.notes.length?'<ul class="list-line">'+S.notes.slice(0,10).map(n=>`<li><span>${esc(n.msg)}</span><span class="meta">${n.t.slice(11,19)}</span></li>`).join('')+'</ul>':'<p class="meta">No events yet.</p>';
     const pp=$('#ops-proof'); if(pp) pp.innerHTML=`Selections ${pf.selections.length}/${pf.limit} · ${pf.submitted?'Submitted':'Not submitted'} · ${pf.locked?'Locked':'Unlocked'}${pf.revision?' · Revision: '+esc(pf.revision.cat):''}<div class="btn-row"><a class="btn" href="/examples/photography/proofing/">Open proofing</a></div>`;
     const wf=$('#ops-wf'); if(wf) wf.innerHTML='<ul class="list-line">'+STAGES.map(s=>`<li><span>${s}</span><span class="pill ${p.stage===s?'ok':''}">${p.stage===s?'Current':'—'}</span></li>`).join('')+'</ul>';
   }
   const nb=$('#ops-next'); if(nb) nb.addEventListener('click',()=>{ refresh(); const p=S.project, pf=S.proofing; const i=STAGES.indexOf(p.stage); const nxt=STAGES[i+1]; if(!nxt) return; const m=$('#ops-msg');
     if(nxt==='Delivery simulation'){ if(!(pf.submitted && pf.locked)){ m.className='status-msg show error'; m.textContent='Blocked: proofing must be submitted and locked before delivery simulation.'; return; } if(!p.rightsReviewed){ m.className='status-msg show error'; m.textContent='Blocked: administrative usage-rights review must be recorded by a human before delivery simulation.'; return; } }
     if(nxt==='Closed' && p.stage!=='Delivery simulation'){ return; }
     p.stage=nxt; S.notes.unshift({t:new Date().toISOString(),msg:'Stage → '+nxt}); save(S); m.className='status-msg show ok'; m.textContent='Moved to '+nxt+' (demo).'; render(); });
   const rev=$('#ops-rights'); if(rev) rev.addEventListener('click',()=>{ refresh(); S.project.rightsReviewed=true; S.notes.unshift({t:new Date().toISOString(),msg:'Human usage-rights review recorded (demo only; not legal clearance)'}); save(S); render(); });
   const rs=$('#ops-reset'); if(rs) rs.addEventListener('click',()=>{ localStorage.removeItem(KEY); S=load(); render(); });
   const cancel=$('#ops-cancel'); if(cancel) cancel.addEventListener('click',()=>{ refresh(); S.project.stage='Closed'; S.project.deliverables='Cancelled (demo)'; S.notes.unshift({t:new Date().toISOString(),msg:'Project cancellation simulation (demo)'}); save(S); render(); });
   render();
 }

 // ---- Photography business-value calculator ----
 const calc=$('#calc-app');
 if(calc){
   const g=id=>calc.querySelector('#'+id); const out=$('#calc-out'); const n=id=>Math.max(0,Number(g(id).value||0));
   function run(){
     const inq=n('c-inq'), consult=n('c-consult')/100, attend=n('c-attend')/100, accept=n('c-accept')/100, complete=n('c-complete')/100;
     const fee=n('c-fee'), margin=n('c-margin')/100, delivRate=n('c-delivrate')/100, delivFee=n('c-delivfee'), usagePct=n('c-usagepct')/100, usageFee=n('c-usagefee');
     const photh=n('c-photh'), usedh=n('c-usedh'), prep=n('c-prep'), shoot=n('c-shoot'), edit=n('c-edit'), studh=n('c-studh'), stuse=n('c-stuse');
     const varCost=n('c-varcost'), printsales=n('c-printsales'), printmargin=n('c-printmargin')/100, rep=n('c-rep')/100, repeatval=n('c-repeatval');
     const coll=n('c-coll')/100, avoid=n('c-avoid'), setup=n('c-setup'), monthly=n('c-monthly');
     const consults=inq*consult*attend, proposals=consults, accepted=proposals*accept;
     const hoursPer=prep+shoot+edit; const photoCap=hoursPer>0&&photh>usedh?(photh-usedh)/hoursPer:0; const studioCap=shoot>0&&studh>stuse?(studh-stuse)/shoot:0; const cap=Math.min(photoCap,studioCap);
     const completed=Math.min(accepted*complete,cap); const capped=completed<accepted*complete-1e-9;
     const booked=accepted; const invoiced=completed*fee; const collected=invoiced*coll;
     const serviceContr=invoiced*margin + completed*delivRate*delivFee + completed*usagePct*usageFee - completed*varCost;
     const printContr=printsales*printmargin;
     const net=serviceContr + printContr + avoid - monthly; const first=net*12 - setup;
     const repeatAnnual=completed*rep*repeatval; const payback=net>0?(setup>0?(setup/net).toFixed(1)+' months':'Immediate (no setup cost)'):'No payback under these assumptions';
     const perProject=(fee*margin + delivRate*delivFee + usagePct*usageFee - varCost); const be=perProject>0?Math.ceil(Math.max(0,monthly-avoid-printContr)/perProject):'Not achievable';
     const show=v=>v<0?'−'+money(Math.abs(v)):money(v);
     out.innerHTML=`<div class="result-grid">
       <div class="result"><span class="rlabel">Consultations / month</span><span class="rval">${consults.toFixed(1)}</span></div>
       <div class="result"><span class="rlabel">Proposals &amp; accepted projects</span><span class="rval">${proposals.toFixed(1)} → ${booked.toFixed(1)}</span></div>
       <div class="result"><span class="rlabel">Capacity (photographer ∩ studio, incl. prep/shoot/edit)</span><span class="rval">${cap.toFixed(2)}</span></div>
       <div class="result"><span class="rlabel">Completed projects (capacity-constrained)</span><span class="rval">${completed.toFixed(2)}${capped?' (capped)':''}</span></div>
       <div class="result"><span class="rlabel">Invoiced service revenue (not booked)</span><span class="rval">${money(invoiced)}</span></div>
       <div class="result"><span class="rlabel">Collected cash (collection assumption)</span><span class="rval">${money(collected)}</span></div>
       <div class="result"><span class="rlabel">Service contribution (deliverables + usage − variable costs)</span><span class="rval">${money(serviceContr)}</span></div>
       <div class="result"><span class="rlabel">Print contribution (separate)</span><span class="rval">${money(printContr)}</span></div>
       <div class="result"><span class="rlabel">Illustrative repeat-customer value / year</span><span class="rval">${money(repeatAnnual)}</span></div>
       <div class="result"><span class="rlabel">Monthly net benefit</span><span class="rval ${net<0?'neg':''}" style="font-size:1.3rem">${show(net)}</span></div>
       <div class="result"><span class="rlabel">First-year scenario</span><span class="rval ${first<0?'neg':''}" style="font-size:1.3rem">${show(first)}</span></div>
       <div class="result"><span class="rlabel">Estimated payback</span><span class="rval ${net<=0?'neg':''}" style="font-size:1.15rem">${payback}</span></div>
       <div class="result"><span class="rlabel">Break-even completed projects / month</span><span class="rval" style="font-size:1.25rem">${be}</span></div>
     </div><p class="note"><strong>Formulas (illustrative):</strong> consults = inquiries × consultation% × attendance; accepted = consults × acceptance%. Capacity = min((photographer hours − committed)/(prep+shoot+edit), (studio hours − committed)/shoot) — not every hour is sellable shoot time. Completed = min(accepted × completion%, capacity). Invoiced = completed × fee; collected = invoiced × collection%. Contribution = invoiced × margin + deliverable/usage contributions (only when attach applies) − variable production cost per project; prints separate. Usage fees counted only when usage attach % applies. Recovered admin hours are not cash unless avoidable expense is entered. Repeat value shown separately. Not a forecast or guarantee.</p>`;
   }
   calc.querySelectorAll('input').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); }); run();
   const rs=$('#calc-reset'); if(rs) rs.addEventListener('click',()=>{ const d={'c-inq':25,'c-consult':60,'c-attend':90,'c-accept':35,'c-complete':95,'c-fee':2400,'c-margin':60,'c-delivrate':40,'c-delivfee':250,'c-usagepct':30,'c-usagefee':900,'c-photh':140,'c-usedh':30,'c-prep':3,'c-shoot':5,'c-edit':6,'c-studh':160,'c-stuse':20,'c-varcost':180,'c-printsales':400,'c-printmargin':50,'c-rep':30,'c-repeatval':800,'c-coll':85,'c-avoid':0,'c-setup':3200,'c-monthly':600}; Object.keys(d).forEach(k=>{ if(g(k)) g(k).value=d[k]; }); run(); });
 }
})();
