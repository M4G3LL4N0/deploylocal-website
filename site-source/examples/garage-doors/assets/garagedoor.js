
(() => {
  const $ = (s,c=document)=>c.querySelector(s);
  const $$ = (s,c=document)=>Array.from(c.querySelectorAll(s));
  const toggle=$('.nav-toggle'), nav=$('#site-nav');
  if(toggle&&nav) toggle.addEventListener('click',()=>{ const o=toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded',String(!o)); nav.classList.toggle('open',!o); });
  $$('.faq-q').forEach(btn=>btn.addEventListener('click',()=>{ const ex=btn.getAttribute('aria-expanded')==='true'; btn.setAttribute('aria-expanded',String(!ex)); const a=document.getElementById(btn.getAttribute('aria-controls')); if(a) a.hidden=ex; }));

  function load(k,f){ try{return JSON.parse(localStorage.getItem(k))||f;}catch(e){return f;} }
  function save(k,v){ try{localStorage.setItem(k,JSON.stringify(v));}catch(e){} }
  const money=n=>'$'+Math.round(n).toLocaleString('en-US');

  // Estimator
  const est = $('#estimator');
  if (est) {
    const g=id=>est.querySelector('#'+id);
    function calc(){
      const width=g('e-width').value;
      const style=g('e-style').value;
      const material=g('e-material').value;
      const windows=g('e-windows').value;
      const opener=g('e-opener').checked;
      const removal=g('e-removal').checked;
      const base = width==='double' ? 2200 : 1500;
      const styleAdd = ({flush:0,raised:250,slat:350,glass:900}[style]||0);
      const matAdd = ({painted:0,timber:1200,aluminum:800,composite:600}[material]||0);
      const winAdd = ({none:0,top:250,grid:450,full:0}[windows]||0);
      const openerAdd = opener?450:0;
      const removalAdd = removal?250:0;
      const install = width==='double'?850:650;
      const total = base+styleAdd+matAdd+winAdd+openerAdd+removalAdd+install;
      $('#e-out').innerHTML = `<div class="result-grid">
        <div class="result"><span class="rlabel">Base door (illustrative)</span><span class="rval">${money(base)}</span></div>
        <div class="result"><span class="rlabel">Style/material/windows</span><span class="rval">${money(styleAdd+matAdd+winAdd)}</span></div>
        <div class="result"><span class="rlabel">Installation labor (illustrative)</span><span class="rval">${money(install)}</span></div>
        <div class="result"><span class="rlabel">Optional services</span><span class="rval">${money(openerAdd+removalAdd)}</span></div>
        <div class="result" style="grid-column:span 2"><span class="rlabel">Estimated total (illustrative, not a quote)</span><span class="rval">${money(total)}</span></div>
      </div><p class="note">Illustrative only. No taxes, permits, site conditions, structural work, or manufacturer pricing included. Not a binding quote.</p>`;
      save('formline_estimate',{width,style,material,windows,opener,removal,total,ts:Date.now()});
    }
    est.querySelectorAll('input,select').forEach(el=>{ el.addEventListener('change',calc); el.addEventListener('input',calc); });
    calc();
  }

  // Booking
  const book = $('#booking');
  if (book) {
    const msg=$('#bk-msg'), list=$('#bk-list');
    const g=id=>book.querySelector('#'+id);
    function getAppts(){ return load('formline_appts', []); }
    function setAppts(a){ save('formline_appts',a); }
    function slots(){ return ['08:00','09:30','11:00','13:00','14:30','16:00']; }
    function dur(type){ return ({'Service appointment':60,'Diagnostic assessment':75,'Installation consultation':60,'Installation project (illustrative)':240,'Follow-up visit':45}[type]||60); }
    function toMin(t){ const [h,m]=t.split(':').map(Number); return h*60+m; }
    function overlaps(aS,aD,bS,bD){ const a0=toMin(aS),a1=a0+aD,b0=toMin(bS),b1=b0+bD; return a0<b1 && b0<a1; }
    function render(){
      const appts=getAppts().filter(a=>a.status!=='Cancelled');
      list.innerHTML = appts.length ? '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Date</th><th>Time</th><th>Type</th><th>Team</th><th>Status</th><th>Action</th></tr></thead><tbody>'+appts.map(a=>`<tr><td>${a.id}</td><td>${a.date}</td><td>${a.time}</td><td>${a.type}</td><td>${a.team}</td><td><span class="pill ${a.status==='Booked'?'ok':'warn'}">${a.status}</span></td><td>${a.status==='Booked'?`<button class="btn" data-cancel="${a.id}" style="padding:6px 8px;min-height:32px;font-size:11px">Cancel</button>`:''}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No appointments yet.</p>';
      list.querySelectorAll('[data-cancel]').forEach(btn=>btn.addEventListener('click',()=>{ const appts=getAppts(); const a=appts.find(x=>x.id===btn.dataset.cancel); if(a){a.status='Cancelled'; setAppts(appts); render(); msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent='Appointment cancelled (demo).'; }}));
    }
    g('bk-submit').addEventListener('click',()=>{
      const type=g('bk-type').value, date=g('bk-date').value, time=g('bk-time').value, team=g('bk-team').value;
      if(!date||!time){ msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='Select a date and time.'; return; }
      const appts=getAppts();
      const d=dur(type);
      const same=appts.filter(a=>a.status==='Booked' && a.date===date);
      const teamConflict = same.some(a=>a.team===team && overlaps(time,d,a.time,a.dur||60));
      const cap = team==='Install Crew' ? 1 : 2;
      const teamLoad = same.filter(a=>a.team===team && overlaps(time,d,a.time,a.dur||60)).length;
      const crewNeed = type==='Installation project (illustrative)' ? 2 : 1; // illustrative multi-tech
      if(teamConflict || teamLoad >= cap || (type==='Installation project (illustrative)' && same.filter(a=>a.team==='Install Crew' && overlaps(time,d,a.time,a.dur||60)).length>=1)){
        msg.className='status-msg show error'; msg.style.display='block'; msg.textContent='That slot is not available for the selected team/type (capacity conflict). Choose another.'; return;
      }
      const id='FG-'+Math.floor(1000+Math.random()*9000);
      appts.unshift({id,type,date,time,dur:d,team,status:'Booked',crewNeed});
      setAppts(appts); render();
      msg.className='status-msg show ok'; msg.style.display='block'; msg.textContent=`Booked (demo): ${id} · ${date} ${time} · ${type} · ${team}. No real appointment created.`;
    });
    g('bk-reset').addEventListener('click',()=>{ setAppts([]); render(); msg.className='status-msg'; msg.style.display='none'; });
    render();
  }

  // Portal / desk shared state
  const portal = $('#portal');
  function getProject(){ return load('formline_project', {ref:'FG-2201', stage:'Estimate prepared (demo)', config:'Flush / Painted / No windows / Double', status:'Awaiting synthetic approval'}); }
  function setProject(p){ save('formline_project',p); }
  if (portal) {
    const out=$('#portal-out');
    function render(){ const p=getProject(); out.innerHTML = `<dl class="kv"><dt>Reference</dt><dd>${p.ref}</dd><dt>Configuration</dt><dd>${p.config}</dd><dt>Stage</dt><dd><span class="pill ok">${p.stage}</span></dd><dt>Status</dt><dd>${p.status}</dd></dl>`; }
    $('#p-advance').addEventListener('click',()=>{ const p=getProject(); const stages=['Inquiry received (demo)','Consultation scheduled (demo)','Estimate prepared (demo)','Synthetic approval recorded','Installation scheduled (demo)','Completed (demo)']; const i=stages.indexOf(p.stage); p.stage = stages[Math.min(stages.length-1, i+1)]||stages[0]; p.status = p.stage.includes('Completed')?'Closed (demo)':'In progress (demo)'; setProject(p); render(); });
    $('#p-reset').addEventListener('click',()=>{ localStorage.removeItem('formline_project'); render(); });
    render();
  }
  const desk = $('#desk');
  if (desk) {
    const out=$('#desk-out');
    function render(){ const p=getProject(); const appts=load('formline_appts',[]); out.innerHTML = `<h3>Project</h3><dl class="kv"><dt>Ref</dt><dd>${p.ref}</dd><dt>Stage</dt><dd>${p.stage}</dd><dt>Status</dt><dd>${p.status}</dd></dl><h3 style="margin-top:24px">Appointments</h3>` + (appts.length?`<div class="table-wrap"><table><thead><tr><th>ID</th><th>Type</th><th>Date</th><th>Team</th><th>Status</th></tr></thead><tbody>${appts.slice(0,6).map(a=>`<tr><td>${a.id}</td><td>${a.type}</td><td>${a.date} ${a.time}</td><td>${a.team}</td><td>${a.status}</td></tr>`).join('')}</tbody></table></div>`:'<p class="meta">No appointments.</p>'); }
    $('#d-approve').addEventListener('click',()=>{ const p=getProject(); p.stage='Synthetic approval recorded'; p.status='Ready for scheduling (demo)'; setProject(p); render(); });
    $('#d-reset').addEventListener('click',()=>{ localStorage.removeItem('formline_project'); localStorage.removeItem('formline_appts'); render(); });
    render();
  }

  // Calculator
  const calc = $('#calc');
  if (calc) {
    const g=id=>calc.querySelector('#'+id);
    const out=$('#calc-out');
    const n=id=>Math.max(0, Number(g(id).value||0));
    function run(){
      const inquiries=n('c-inq'), conv=n('c-conv')/100, installRate=n('c-close')/100, avgRev=n('c-rev'), margin=n('c-margin')/100;
      const svcInq=n('c-svcinq'), svcConv=n('c-svcconv')/100, avgSvc=n('c-svc'), svcMargin=n('c-svcmargin')/100;
      const crewH=n('c-crewh'), crewUsed=n('c-crewused'), installH=n('c-installh'), techH=n('c-techh'), techUsed=n('c-techused'), svcDur=n('c-svcdur')/60;
      const setup=n('c-setup'), monthly=n('c-monthly'), avoid=n('c-avoid');
      const installDemand = inquiries*conv*installRate;
      const installCap = installH>0 ? Math.max(0,(crewH-crewUsed)/installH) : 0;
      const installs = Math.min(installDemand, installCap);
      const installRev = installs*avgRev;
      const installContr = installRev*margin;
      const svcDemand = svcInq*svcConv;
      const svcCap = svcDur>0 ? Math.max(0,(techH-techUsed)/svcDur) : 0;
      const svcs = Math.min(svcDemand, svcCap);
      const svcRev = svcs*avgSvc;
      const svcContr = svcRev*svcMargin;
      const gross = installRev + svcRev;
      const net = installContr + svcContr + avoid - monthly;
      const first = net*12 - setup;
      const payback = net>0 ? (setup>0 ? (setup/net).toFixed(1)+' months' : 'Immediate (no setup cost)') : 'No payback under these assumptions';
      out.innerHTML = `<div class="result-grid">
        <div class="result"><span class="rlabel">Install demand / month</span><span class="rval">${installDemand.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Install capacity / month</span><span class="rval">${installCap.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Completed installs (capacity-constrained)</span><span class="rval">${installs.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Service appointments completed</span><span class="rval">${svcs.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Installation revenue (illustrative)</span><span class="rval">${money(installRev)}</span></div>
        <div class="result"><span class="rlabel">Service revenue (illustrative)</span><span class="rval">${money(svcRev)}</span></div>
        <div class="result"><span class="rlabel">Monthly net benefit</span><span class="rval ${net<0?'neg':''}">${money(net)}</span></div>
        <div class="result"><span class="rlabel">First-year scenario</span><span class="rval ${first<0?'neg':''}">${money(first)}</span></div>
        <div class="result" style="grid-column:span 2"><span class="rlabel">Estimated payback</span><span class="rval ${net<=0?'neg':''}" style="font-size:1.4rem">${payback}</span></div>
      </div><p class="note">Illustrative only. Installation and service kept separate. Capacity-constrained. Recovered admin hours not counted as cash unless avoidable expense entered. Not a forecast.</p>`;
    }
    calc.querySelectorAll('input').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); });
    run();
  }
})();
