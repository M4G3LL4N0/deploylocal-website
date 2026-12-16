
(() => {
  const $ = (s, c=document) => c.querySelector(s);
  const $$ = (s, c=document) => Array.from(c.querySelectorAll(s));
  const toggle = $('.nav-toggle'); const nav = $('#site-nav');
  if (toggle && nav) toggle.addEventListener('click', () => { const o = toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded', String(!o)); nav.classList.toggle('open', !o); });
  $$('.faq-q').forEach(btn => btn.addEventListener('click', () => { const ex = btn.getAttribute('aria-expanded')==='true'; btn.setAttribute('aria-expanded', String(!ex)); const a = document.getElementById(btn.getAttribute('aria-controls')); if (a) a.hidden = ex; }));

  // simple pane groups
  $$('[data-pane-group]').forEach(g => { const btns=$$('[data-pane]',g); const panes=$$('.pane',g.parentElement.querySelector('.app-main')||g.closest('.app-shell')||document); btns.forEach(b=>b.addEventListener('click',()=>{ btns.forEach(x=>x.classList.remove('active')); b.classList.add('active'); panes.forEach(p=>p.classList.toggle('active', p.id===b.dataset.pane)); })); });

  // Lookbook filters
  const lb = $('#lookbook');
  if (lb) {
    const cards = $$('.shot', lb);
    const btns = $$('.filter-btn', lb);
    const cap = $('#lb-cap');
    const modal = $('#lb-modal');
    const modalImg = $('#lb-modal-img');
    const modalText = $('#lb-modal-text');
    btns.forEach(btn => btn.addEventListener('click', () => {
      btns.forEach(b=>b.classList.remove('active')); btn.classList.add('active');
      const f = btn.dataset.filter;
      cards.forEach(c => { const ok = f==='all' || c.dataset.cat===f || c.dataset.texture===f; c.style.display = ok?'':'none'; });
    }));
    cards.forEach(c => c.addEventListener('click', () => {
      if (!modal) return;
      modal.showModal ? modal.showModal() : (modal.style.display='block');
      if (modalImg) { modalImg.style.background = c.dataset.bg || '#333'; modalImg.textContent = c.dataset.label || ''; }
      if (modalText) modalText.textContent = (c.dataset.label||'Look') + ' — ' + (c.dataset.desc||'Fictional style study.');
    }));
    const close = $('#lb-close'); if (close && modal) close.addEventListener('click', ()=> modal.close ? modal.close() : (modal.style.display='none'));
  }

  // Style explorer
  const sx = $('#style-explorer');
  if (sx) {
    const out = $('#sx-out');
    const data = [
      {name:'Tight Crop', length:'short', texture:'straight', vibe:'clean', maint:'low', beard:'short', desc:'A clean, low-maintenance crop with sharp edges. Fictional style study.'},
      {name:'Textured Fringe', length:'short', texture:'wavy', vibe:'contemporary', maint:'medium', beard:'stubble', desc:'Forward texture with movement up top. Fictional style study.'},
      {name:'Classic Side Part', length:'medium', texture:'straight', vibe:'classic', maint:'medium', beard:'clean', desc:'A timeless side part with controlled volume. Fictional style study.'},
      {name:'Curly Taper', length:'short', texture:'curly', vibe:'contemporary', maint:'low', beard:'short', desc:'Natural curl on top with a tapered shape. Fictional style study.'},
      {name:'Coil Shape-Up', length:'short', texture:'coily', vibe:'clean', maint:'low', beard:'clean', desc:'Defined shape with natural coils. Fictional style study.'},
      {name:'Flow Back', length:'long', texture:'wavy', vibe:'contemporary', maint:'high', beard:'medium', desc:'Longer length styled back with natural movement. Fictional style study.'}
    ];
    function render(){
      const len=$('#sx-length').value, tex=$('#sx-texture').value, vibe=$('#sx-vibe').value, maint=$('#sx-maint').value;
      const hits = data.filter(d => (len==='any'||d.length===len) && (tex==='any'||d.texture===tex) && (vibe==='any'||d.vibe===vibe) && (maint==='any'||d.maint===maint));
      out.innerHTML = (hits.length?hits:data.slice(0,3)).map(d=>`<div class="card"><span class="kicker" style="font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--red);display:block;margin-bottom:8px">Suggested study</span><h3>${d.name}</h3><p>${d.desc}</p><p class="meta">Length: ${d.length} · Texture: ${d.texture} · Vibe: ${d.vibe}</p></div>`).join('') + (hits.length? '':'<p class="meta" style="margin-top:12px">No exact match — showing closest style studies.</p>');
    }
    $$('#sx-length,#sx-texture,#sx-vibe,#sx-maint').forEach(el=>el.addEventListener('change', render));
    render();
  }

  // Beard studio
  const bs = $('#beard-studio');
  if (bs) {
    const a=$('#beard-a'), b=$('#beard-b'), ta=$('#beard-a-text'), tb=$('#beard-b-text');
    const info = {
      clean:{t:'Clean-shaven', d:'A smooth finish with defined lines. Fictional style study — not a guarantee of outcome.'},
      stubble:{t:'Short stubble', d:'Low, even stubble for a relaxed look. Fictional style study.'},
      short:{t:'Short beard', d:'Trimmed and shaped close to the jaw. Fictional style study.'},
      medium:{t:'Medium beard', d:'Fuller shape with intentional contouring. Fictional style study.'},
      full:{t:'Full beard', d:'Longer volume with maintained edges. Fictional style study.'}
    };
    function upd(){ const A=info[a.value]; const B=info[b.value]; ta.innerHTML='<h3>'+A.t+'</h3><p>'+A.d+'</p>'; tb.innerHTML='<h3>'+B.t+'</h3><p>'+B.d+'</p>'; }
    a.addEventListener('change',upd); b.addEventListener('change',upd); upd();
  }

  // Shared shop state
  function load(k,f){ try{ return JSON.parse(localStorage.getItem(k))||f; }catch(e){ return f; } }
  function save(k,v){ try{ localStorage.setItem(k,JSON.stringify(v)); }catch(e){} }
  function seedAppts(){ return [
    {id:'A-1001', client:'(synthetic) Jay R.', barber:'Marlowe', service:'Haircut', dur:45, date:nextDate(1), time:'10:00', chair:1, status:'Booked'},
    {id:'A-1002', client:'(synthetic) Devon K.', barber:'Jett', service:'Haircut + Beard', dur:60, date:nextDate(1), time:'11:00', chair:2, status:'Booked'}
  ]; }
  function nextDate(offset){ const d=new Date(); d.setDate(d.getDate()+offset); const day=d.getDay(); const add=(day===0)?1:(day===6)?2:0; d.setDate(d.getDate()+add); return d.toISOString().slice(0,10); }
  function seedQueue(){ return [{id:'Q-501', name:'Walk-in (synthetic)', service:'Haircut', dur:45, pref:'Any', status:'Waiting'}]; }
  function getState(){ return {appts:load('cc_appts', seedAppts()), queue:load('cc_queue', seedQueue()), members:load('cc_members', {enrolled:false, plan:'None', credits:0, used:0})}; }
  function setState(s){ save('cc_appts',s.appts); save('cc_queue',s.queue); save('cc_members',s.members); }

  // Booking
  const bk = $('#booking-app');
  if (bk) {
    const st = getState();
    const svc = $('#bk-service'), barber=$('#bk-barber'), date=$('#bk-date'), time=$('#bk-time'), msg=$('#bk-msg'), list=$('#bk-list');
    if (date && !date.value) date.value = nextDate(1);
    const addon = $('#bk-addon');
    function svcDur(v){ const base = ({'Haircut':45,'Beard trim':30,'Haircut + Beard':60,'Longer style':60,'Kids cut (demo)':30}[v]||45); return base + ((addon && addon.checked) ? 10 : 0); }
    function toMin(t){ const [h,m]=t.split(':').map(Number); return h*60+m; }
    function overlaps(aStart,aDur,bStart,bDur){ const a0=toMin(aStart), a1=a0+aDur, b0=toMin(bStart), b1=b0+bDur; return a0 < b1 && b0 < a1; }
    function availTimes(){
      const d=date.value; const b=barber.value; const dur=svcDur(svc.value);
      const base=['09:00','09:45','10:30','11:15','12:00','13:00','13:45','14:30','15:15','16:00','16:45'];
      const dayEnd = 17*60; // 5pm
      return base.filter(t => {
        if (toMin(t) + dur > dayEnd) return false; // outside hours
        const sameDay = st.appts.filter(a=>a.date===d && a.status!=='Cancelled' && a.status!=='Completed');
        const barberConflict = b!=='Any' && sameDay.some(a=>a.barber===b && overlaps(t,dur,a.time,a.dur||45));
        const chairConflict = sameDay.filter(a=>overlaps(t,dur,a.time,a.dur||45)).length >= 2;
        // if Any barber, require at least one barber free and a chair free
        if (b==='Any') {
          const barbers=['Marlowe','Jett','Sage'];
          const freeBarber = barbers.some(name => !sameDay.some(a=>a.barber===name && overlaps(t,dur,a.time,a.dur||45)));
          return freeBarber && !chairConflict;
        }
        return !barberConflict && !chairConflict;
      });
    }
    function renderTimes(){
      const times=availTimes(); time.innerHTML = times.length ? times.map(t=>`<option value="${t}">${t}</option>`).join('') : '<option value="">No times available</option>';
      $('#bk-note').textContent = times.length ? `${times.length} slot(s) available for this selection (demo).` : 'No slots available for this selection. Try another date/barber.';
    }
    function renderList(){
      const mine = st.appts.filter(a=>a.status!=='Cancelled');
      list.innerHTML = mine.length ? '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date</th><th>Time</th><th>Barber</th><th>Service</th><th>Status</th><th>Action</th></tr></thead><tbody>'+mine.map((a,i)=>`<tr><td>${a.id}</td><td>${a.date}</td><td>${a.time}</td><td>${a.barber}</td><td>${a.service}</td><td><span class="pill ${a.status==='Booked'?'ok':a.status==='Cancelled'?'hold':'warn'}">${a.status}</span></td><td>${a.status==='Booked'?`<button class="btn" data-cancel="${a.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Cancel</button> <button class="btn" data-resched="${a.id}" style="padding:6px 8px;min-height:32px;font-size:11px">+1 day</button>`:''}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No appointments yet.</p>';
      $$('#bk-list [data-cancel]').forEach(btn=>btn.addEventListener('click',()=>{ const a=st.appts.find(x=>x.id===btn.dataset.cancel); if(a){a.status='Cancelled'; setState(st); renderTimes(); renderList(); msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='Appointment cancelled (demo).'; }}));
      $$('#bk-list [data-resched]').forEach(btn=>btn.addEventListener('click',()=>{ const a=st.appts.find(x=>x.id===btn.dataset.resched); if(!a) return; const nd=new Date(a.date+'T00:00:00'); nd.setDate(nd.getDate()+1); const nds=nd.toISOString().slice(0,10); const sameDay = st.appts.filter(x=>x.id!==a.id && x.status==='Booked' && x.date===nds);
        const conflict = sameDay.some(x=>x.barber===a.barber && overlaps(a.time,a.dur||45,x.time,x.dur||45));
        const chairConflict = sameDay.filter(x=>overlaps(a.time,a.dur||45,x.time,x.dur||45)).length >= 2;
        if(conflict||chairConflict){ msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='Cannot reschedule: that slot conflicts (barber/chair). Cancel and rebook manually.'; return; }
        a.date=nds; a.status='Booked'; setState(st); renderTimes(); renderList(); msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='Appointment moved to '+nds+' (demo). Capacity rechecked.'; }));
    }
    [svc,barber,date,addon].filter(Boolean).forEach(el=>el.addEventListener('change',()=>{ renderTimes(); }));
    $('#bk-book').addEventListener('click', () => {
      const t=time.value; if(!t){ msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='Select an available time.'; return; }
      const d=date.value; const dur=svcDur(svc.value);
      let b=barber.value;
      const sameDay = st.appts.filter(a=>a.status==='Booked' && a.date===d);
      if (b==='Any') {
        const barbers=['Marlowe','Jett','Sage'];
        b = barbers.find(name => !sameDay.some(a=>a.barber===name && overlaps(t,dur,a.time,a.dur||45))) || '';
      }
      if (!b){ msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='No barber available for that slot. Please pick another.'; renderTimes(); return; }
      const conflict = sameDay.some(a=>a.barber===b && overlaps(t,dur,a.time,a.dur||45));
      const chairConflict = sameDay.filter(a=>overlaps(t,dur,a.time,a.dur||45)).length >= 2;
      if (conflict || chairConflict || (toMin(t)+dur > 17*60)){ msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='That slot is no longer available (barber/chair/hours). Please pick another.'; renderTimes(); return; }
      const chair = sameDay.some(a=>overlaps(t,dur,a.time,a.dur||45) && a.chair===1) ? 2 : 1;
      const id='A-' + Math.floor(1000+Math.random()*9000);
      st.appts.unshift({id, client:'(synthetic) You', barber:b, service:svc.value + ((addon&&addon.checked)?' + hot towel':''), dur, date:d, time:t, chair, status:'Booked'});
      setState(st); renderTimes(); renderList();
      msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='Appointment booked (demo): '+id+' · '+d+' '+t+' · '+b+' · Chair '+chair+'. No real appointment created.';
    });
    $('#bk-reset').addEventListener('click', ()=>{ st.appts=seedAppts(); setState(st); renderTimes(); renderList(); msg.className='status-msg'; msg.style.display='none'; });
    renderTimes(); renderList();
  }

  // Queue
  const q = $('#queue-app');
  if (q) {
    const st=getState();
    const list=$('#q-list'), msg=$('#q-msg');
    function render(){
      const waiting = st.queue.filter(x=>x.status==='Waiting' || x.status==='In chair');
      list.innerHTML = waiting.length ? '<div class="table-wrap"><table><thead><tr><th>Ticket</th><th>Service</th><th>Pref</th><th>Status</th><th></th></tr></thead><tbody>'+waiting.map((x,i)=>`<tr><td>${x.id}</td><td>${x.service}</td><td>${x.pref}</td><td><span class="pill ${x.status==='Waiting'?'warn':'ok'}">${x.status}</span></td><td>${x.status==='Waiting'?`<button class="btn" data-qx="${x.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Leave queue</button>`:''}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No one in the queue.</p>';
      $$('#q-list [data-qx]').forEach(btn=>btn.addEventListener('click',()=>{ const it=st.queue.find(x=>x.id===btn.dataset.qx); if(it){ it.status='Left'; setState(st); render(); msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='You left the queue (demo).'; } }));
      const ahead = st.queue.filter(x=>x.status==='Waiting').length;
      $('#q-ahead').textContent = String(ahead);
      const mins = ahead * 20;
      $('#q-est').textContent = mins===0 ? 'Next up' : mins + '-' + (mins+15) + ' min (illustrative range)';
    }
    $('#q-join').addEventListener('click',()=>{
      const svc=$('#q-service').value; const pref=$('#q-pref').value;
      const id='Q-' + Math.floor(100+Math.random()*900);
      st.queue.push({id, name:'Walk-in (synthetic)', service:svc, dur:45, pref, status:'Waiting'});
      setState(st); render(); msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='Added to queue (demo): '+id+'. Estimated wait is illustrative, not a promise.';
    });
    $('#q-reset').addEventListener('click',()=>{ st.queue=seedQueue(); setState(st); render(); msg.className='status-msg'; msg.style.display='none'; });
    render();
  }

  // Desk
  const desk = $('#desk-app');
  if (desk) {
    const st=getState();
    const outA=$('#desk-appts'), outQ=$('#desk-queue');
    function render(){
      outA.innerHTML = '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date/Time</th><th>Barber</th><th>Service</th><th>Status</th><th>Action</th></tr></thead><tbody>'+st.appts.slice(0,8).map(a=>`<tr><td>${a.id}</td><td>${a.date} ${a.time}</td><td>${a.barber}</td><td>${a.service}</td><td><span class="pill ${a.status==='Booked'?'ok':a.status==='Completed'?'':'warn'}">${a.status}</span></td><td>${a.status==='Booked'?`<button class="btn" data-complete="${a.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Complete</button>`:''}</td></tr>`).join('')+'</tbody></table></div>';
      outQ.innerHTML = '<div class="table-wrap"><table><thead><tr><th>Ticket</th><th>Service</th><th>Status</th><th>Action</th></tr></thead><tbody>'+st.queue.map(q=>`<tr><td>${q.id}</td><td>${q.service}</td><td>${q.status}</td><td>${q.status==='Waiting'?`<button class="btn" data-seat="${q.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Seat</button>`:q.status==='In chair'?`<button class="btn" data-doneq="${q.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Done</button>`:''}</td></tr>`).join('')+'</tbody></table></div>';
      $$('#desk-appts [data-complete]').forEach(btn=>btn.addEventListener('click',()=>{ const a=st.appts.find(x=>x.id===btn.dataset.complete); if(a){a.status='Completed'; setState(st); render(); } }));
      $$('#desk-queue [data-seat]').forEach(btn=>btn.addEventListener('click',()=>{ const it=st.queue.find(x=>x.id===btn.dataset.seat); if(it){it.status='In chair'; setState(st); render(); } }));
      $$('#desk-queue [data-doneq]').forEach(btn=>btn.addEventListener('click',()=>{ const it=st.queue.find(x=>x.id===btn.dataset.doneq); if(it){it.status='Done'; setState(st); render(); } }));
    }
    $('#desk-reset').addEventListener('click',()=>{ st.appts=seedAppts(); st.queue=seedQueue(); setState(st); render(); });
    render();
  }

  // Membership
  const mem = $('#member-app');
  if (mem) {
    const st=getState();
    const out=$('#mem-out');
    function render(){
      const m=st.members;
      out.innerHTML = '<dl class="kv"><dt>Plan</dt><dd>'+(m.enrolled?m.plan:'Not enrolled')+'</dd><dt>Credits remaining</dt><dd>'+m.credits+'</dd><dt>Credits used (demo)</dt><dd>'+m.used+'</dd><dt>Status</dt><dd>'+(m.enrolled?'Active (demo)':'None')+'</dd></dl>';
    }
    $('#mem-enroll').addEventListener('click',()=>{ st.members={enrolled:true, plan:$('#mem-plan').value, credits:4, used:0}; setState(st); render(); });
    $('#mem-use').addEventListener('click',()=>{ if(!st.members.enrolled||st.members.credits<=0) return; st.members.credits--; st.members.used++; setState(st); render(); });
    $('#mem-cancel').addEventListener('click',()=>{ st.members={enrolled:false, plan:'None', credits:0, used:st.members.used||0}; setState(st); render(); });
    $('#mem-reset').addEventListener('click',()=>{ st.members={enrolled:false, plan:'None', credits:0, used:0}; setState(st); render(); });
    render();
  }

  // Procedural halftone poster (original print-graphics technique) — static fallback when reduced motion or no canvas
  const hc = document.getElementById('halftone-hero');
  if (hc && hc.getContext) {
    const ctx = hc.getContext('2d');
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let w=0,h=0,raf=0,t=0;
    function size(){ const r=hc.parentElement.getBoundingClientRect(); const d=Math.min(window.devicePixelRatio||1,2); w=Math.floor(r.width*d); h=Math.floor(r.height*d); hc.width=w; hc.height=h; }
    function draw(){
      if(!w||!h) return;
      ctx.clearRect(0,0,w,h);
      ctx.fillStyle='#f5f1ea'; ctx.fillRect(0,0,w,h);
      const gap = Math.max(10, Math.floor(w/34));
      const maxR = gap*0.52;
      for(let y=gap/2; y<h+gap; y+=gap){
        for(let x=gap/2; x<w+gap; x+=gap){
          const nx = x/w, ny=y/h;
          // diagonal print field + soft red block
          const field = Math.max(0, 1 - nx*1.1 - ny*0.15);
          const redBlock = (nx>0.38 && nx<0.62 && ny>0.25 && ny<0.75) ? 0.9 : 0;
          const wave = reduce ? 0 : Math.sin((nx*8)+(t*0.0008)+(ny*3))*0.08;
          const v = Math.min(1, Math.max(0, field*0.85 + redBlock*0.25 + wave));
          const r = maxR * v;
          if (r>0.4){
            ctx.beginPath();
            ctx.fillStyle = (redBlock>0.5 && v>0.35) ? '#d63c2f' : '#111111';
            ctx.globalAlpha = 0.15 + v*0.75;
            ctx.arc(x,y,r,0,Math.PI*2);
            ctx.fill();
          }
        }
      }
      ctx.globalAlpha=1;
      // type block
      ctx.fillStyle='#111'; ctx.fillRect(w*0.08, h*0.68, w*0.46, h*0.18);
      ctx.fillStyle='#f5f1ea'; ctx.font = `bold ${Math.floor(w*0.055)}px Arial Black, Impact, sans-serif`;
      ctx.fillText('CUT CULTURE', w*0.1, h*0.79);
      ctx.fillStyle='#d63c2f'; ctx.fillRect(w*0.1, h*0.815, w*0.18, Math.max(3,h*0.012));
    }
    function frame(ts){ t=ts||0; draw(); if(!reduce) raf=requestAnimationFrame(frame); }
    size(); draw(); if(!reduce) raf=requestAnimationFrame(frame);
    window.addEventListener('resize', ()=>{ size(); draw(); }, {passive:true});
  }

  // Calculator
  const calc = $('#calc-app');
  if (calc) {
    const g=id=>calc.querySelector('#'+id);
    const out=g('calc-out');
    const money=n=>'$'+Math.round(n).toLocaleString('en-US');
    const num=n=>Number(n).toLocaleString('en-US',{maximumFractionDigits:1});
    const v=id=>Math.max(0,Number(g(id).value||0));
    function run(){
      const inquiries=v('k-inq'), conv=v('k-conv')/100, attend=v('k-attend')/100, walk=v('k-walk'), walkConv=v('k-walkconv')/100;
      const avg=v('k-avg'), beardRate=v('k-beardrate')/100, beardInc=v('k-beardinc'), prodRate=v('k-prodrate')/100, prodInc=v('k-prodinc');
      const barberH=v('k-barberh'), occupied=v('k-occ'), chairs=v('k-chairs'), dur=Math.max(0.1,v('k-dur')/60), buffer=Math.max(0,v('k-buffer')/60);
      const members=v('k-members'), mfee=v('k-mfee'), credits=v('k-credits'), retention=Math.min(100,v('k-retention'))/100;
      const adminH=v('k-adminh'), avoid=v('k-avoid'), setup=v('k-setup'), monthly=v('k-monthly'), margin=Math.min(100,v('k-margin'))/100;
      const apptDemand = inquiries*conv*attend;
      const walkDemand = walk*walkConv;
      const demand = apptDemand + walkDemand;
      const barberCap = Math.max(0,(barberH-occupied)/(dur+buffer));
      const chairCap = Math.max(0,(chairs*barberH)/(dur+buffer));
      const cap = Math.min(barberCap, chairCap);
      const completed = Math.min(demand, cap);
      const serviceRev = completed * avg;
      const beardRev = completed * beardRate * beardInc;
      const prodRev = completed * prodRate * prodInc;
      // membership revenue is recurring fee; redeemed prepaid credits are NOT extra revenue
      const monthlyMemberRev = members * mfee;
      const annualCohort = monthlyMemberRev * (1 + retention*11/12*0.5); // simplified retention effect
      const gross = serviceRev + beardRev + prodRev + monthlyMemberRev;
      const contribution = gross * margin;
      const net = contribution + avoid - monthly;
      const firstYear = net*12 - setup;
      const payback = net>0 ? (setup>0 ? (num(setup/net)+' months') : 'Immediate (no setup cost)') : 'No payback under these assumptions';
      out.innerHTML = '<div class="result-grid">'
        + R('Appt demand / month', num(apptDemand)) + R('Walk-in demand / month', num(walkDemand))
        + R('Barber-hour capacity (services)', num(barberCap)) + R('Chair-hour capacity (services)', num(chairCap))
        + R('Capacity-constrained completed services', num(completed) + (completed<demand?' (capped)':'')) + R('Service revenue / month', money(serviceRev))
        + R('Beard add-on contribution / month', money(beardRev)) + R('Product contribution / month', money(prodRev))
        + R('Membership revenue / month (recurring)', money(monthlyMemberRev)) + R('Gross incremental revenue / month', money(gross))
        + R('Contribution / month', money(contribution)) + R('Admin hours recovered (not cash)', num(adminH)+' hrs')
        + R('Monthly net benefit', money(net), net<0) + R('First-year scenario', money(firstYear), firstYear<0)
        + R('Estimated payback', payback, net<=0) + R('Capacity used', (cap>0?Math.round((completed/cap)*100):0)+'%')
        + '</div><p class="note"><strong>Formulas (illustrative):</strong> demand = inquiries×conv×attendance + walk-ins×walk-in conv. Capacity = min((barberHours-occupied)/(dur+buffer), (chairs×barberHours)/(dur+buffer)). Gross = services + beard add-ons + product contribution + membership fees. Redeemed prepaid credits are not counted as extra revenue. Recovered admin hours are not cash unless avoidable expense is entered. Not a forecast.</p>';
    }
    function R(l,v,neg){ return '<div class="result"><span class="rlabel">'+l+'</span><span class="rval'+(neg?' neg':'')+'">'+v+'</span></div>'; }
    $$('#calc-app input, #calc-app select').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); });
    g('k-reset').addEventListener('click',()=>{ const d={ 'k-inq':40,'k-conv':35,'k-attend':80,'k-walk':60,'k-walkconv':50,'k-avg':42,'k-beardrate':30,'k-beardinc':18,'k-prodrate':15,'k-prodinc':14,'k-barberh':320,'k-occ':220,'k-chairs':3,'k-dur':45,'k-buffer':10,'k-members':25,'k-mfee':55,'k-credits':2,'k-retention':70,'k-adminh':8,'k-avoid':0,'k-setup':3500,'k-monthly':700,'k-margin':60}; Object.keys(d).forEach(k=>g(k).value=d[k]); run(); });
    run();
  }
})();
