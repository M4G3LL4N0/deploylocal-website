
(() => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
      toggle.setAttribute('aria-label', open ? 'Open menu' : 'Close menu');
    });
  }

  // FAQ
  document.querySelectorAll('.faq-q').forEach(btn => {
    btn.addEventListener('click', () => {
      const expanded = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!expanded));
      const a = document.getElementById(btn.getAttribute('aria-controls'));
      if (a) a.hidden = expanded;
    });
  });

  // Generic tab panes
  document.querySelectorAll('[data-pane-group]').forEach(group => {
    const btns = group.querySelectorAll('[data-pane]');
    const panes = group.querySelectorAll('.pane');
    btns.forEach(btn => {
      btn.addEventListener('click', () => {
        btns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        panes.forEach(p => p.classList.toggle('active', p.id === btn.dataset.pane));
      });
    });
  });

  // Practice explorer
  const explorer = document.getElementById('practice-explorer');
  if (explorer) {
    const nodes = explorer.querySelectorAll('.map-node');
    const title = document.getElementById('exp-title');
    const kicker = document.getElementById('exp-kicker');
    const body = document.getElementById('exp-body');
    const list = document.getElementById('exp-list');
    const links = document.getElementById('exp-links');
    const filters = explorer.querySelectorAll('.filter-btn');
    const data = {
      business: {k:'Business & Corporate', t:'Business formation and structure', b:'General educational overview of how a business may choose a structure, document ownership, and organize governance. Actual entity selection depends on jurisdiction, tax position, liability exposure, and professional advice.', l:['Entity formation concepts','Founder and ownership arrangements','Governance documents','Registered-agent and records basics'], links:[['Business & corporate','/examples/law-firms/practice/business-corporate/'],['Small-business needs','/examples/law-firms/small-business/']]},
      contracts: {k:'Commercial Contracts', t:'Commercial agreements', b:'Contracts define obligations, timing, payment, remedies, and exit paths. A careful review focuses on what the document actually says, not what the parties assume it means.', l:['Scope and deliverables','Payment and timing','Termination and remedies','Confidentiality and risk allocation'], links:[['Commercial contracts','/examples/law-firms/practice/commercial-contracts/'],['Reading a contract (article)','/examples/law-firms/library/reading-a-contract/']]},
      disputes: {k:'Civil Litigation', t:'Business disputes and civil claims', b:'When a disagreement escalates, the path forward may include negotiation, mediation, arbitration, or court proceedings. The right process depends on the contract, facts, jurisdiction, and goals.', l:['Issue identification','Document preservation','Negotiation and resolution options','Formal proceedings overview'], links:[['Civil litigation','/examples/law-firms/practice/civil-litigation/'],['Dispute resolution','/examples/law-firms/practice/dispute-resolution/'],['When a dispute arises (article)','/examples/law-firms/library/dispute-options/']]},
      employment: {k:'Employment', t:'Employment matters', b:'Workplace relationships involve policies, agreements, and compliance duties. Clear documentation and early review can reduce uncertainty for both organizations and individuals.', l:['Hiring documents and policies','Contractor/employee classification concepts','Workplace policies','Separation and dispute concepts'], links:[['Employment','/examples/law-firms/practice/employment/'],['Industries served','/examples/law-firms/industries/']]},
      property: {k:'Real Estate', t:'Property matters', b:'Property transactions and leases turn on documents, deadlines, title, permitted use, and risk allocation. Administrative checklists help, but legal review is matter-specific.', l:['Purchase and sale concepts','Lease terms','Due diligence documents','Use and development considerations'], links:[['Real estate','/examples/law-firms/practice/real-estate/'],['Small-business needs','/examples/law-firms/small-business/']]},
      ip: {k:'Intellectual Property', t:'Intellectual property', b:'Names, content, software, and confidential information can carry legal value. Protection often starts with contracts, records, and clear ownership terms.', l:['Ownership and assignments','Confidentiality terms','Licensing basics','Brand and content use concepts'], links:[['Intellectual property','/examples/law-firms/practice/intellectual-property/'],['Technology & business','/examples/law-firms/practice/technology-business/']]},
      estate: {k:'Estate Planning', t:'Estate planning', b:'Estate planning organizes how decisions are made and how assets are handled. Documents should reflect real family, tax, and property circumstances.', l:['Wills and trusts concepts','Decision-making documents','Beneficiary review','Document storage and updates'], links:[['Estate planning','/examples/law-firms/practice/estate-planning/'],['Individual clients','/examples/law-firms/individuals/']]},
      litigation: {k:'Civil Litigation', t:'General civil litigation', b:'Civil litigation is a formal process for resolving legal disputes. It involves pleadings, information exchange, motions, and potential hearing or trial, but many matters resolve earlier.', l:['Pleadings and responses','Information exchange','Motions and hearings','Resolution or judgment'], links:[['Civil litigation','/examples/law-firms/practice/civil-litigation/'],['Process explorer','/examples/law-firms/process/']]},
    };
    function show(key) {
      const d = data[key]; if (!d) return;
      nodes.forEach(n => n.classList.toggle('active', n.dataset.key === key));
      nodes.forEach(n => n.setAttribute('aria-pressed', String(n.dataset.key === key)));
      if (kicker) kicker.textContent = d.k;
      if (title) title.textContent = d.t;
      if (body) body.textContent = d.b;
      if (list) { list.innerHTML = ''; d.l.forEach(x => { const li = document.createElement('li'); li.textContent = x; list.appendChild(li); }); }
      if (links) { links.innerHTML = ''; d.links.forEach(([label, href]) => { const a = document.createElement('a'); a.href = href; a.textContent = label + ' →'; links.appendChild(a); }); }
    }
    nodes.forEach(n => {
      n.addEventListener('click', () => show(n.dataset.key));
      n.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(n.dataset.key); } });
    });
    filters.forEach(btn => {
      btn.addEventListener('click', () => {
        filters.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const g = btn.dataset.group;
        nodes.forEach(n => {
          const showNode = g === 'all' || n.dataset.group === g;
          n.style.opacity = showNode ? '1' : '0.18';
          n.style.pointerEvents = showNode ? 'auto' : 'none';
        });
      });
    });
    show('business');
  }

  // Process explorer
  const proc = document.getElementById('process-explorer');
  if (proc) {
    const btns = proc.querySelectorAll('.step-btn');
    const title = document.getElementById('proc-title');
    const body = document.getElementById('proc-body');
    const admin = document.getElementById('proc-admin');
    const client = document.getElementById('proc-client');
    const data = {
      intake: {t:'Initial consultation', b:'An initial conversation identifies the general topic, the people or entities involved, timing concerns, and whether the matter is within the firm\'s practice. This stage is administrative and informational until conflicts and engagement terms are reviewed.', a:['Confirm the general inquiry category','Identify parties for conflict check (administrative only)','Note any scheduling constraints without collecting confidential facts','Explain next administrative steps'], c:['Prepare a high-level summary','Gather key dates and document names you already have','Avoid sending confidential details through unsecured demo forms']},
      conflict: {t:'Conflict review', b:'Before a firm can consider a new matter, it runs an administrative conflict check against known party records. A potential match is not a legal determination; it is a flag for human review.', a:['Search synthetic party records','Flag exact or similar names','Pause for human review when indicated','Record review outcome before proceeding'], c:['Provide accurate party names through proper channels','Disclose related entities when asked','Wait for confirmation before assuming representation']},
      engagement: {t:'Engagement discussion', b:'If the matter is appropriate and conflicts are cleared by human review, scope, timing, responsibilities, and fee structure are discussed. A written engagement defines the relationship.', a:['Define proposed scope and assumptions','Discuss fee structure and billing practices','Prepare engagement terms for review','Confirm who will work on the matter'], c:['Review scope carefully','Ask what is included and excluded','Confirm communication expectations']},
      gather: {t:'Information gathering', b:'The firm collects relevant documents and facts through appropriate channels. The scope depends on the matter and should be handled with confidentiality and care.', a:['Request relevant documents','Create a matter checklist','Confirm key dates and contacts','Organize records for review'], c:['Provide requested documents promptly','Keep a chronological record','Use approved communication channels']},
      research: {t:'Legal research and analysis', b:'Legal research applies the relevant law to the facts. The work is specific to jurisdiction, documents, and timing. General educational content is not a substitute for matter-specific analysis.', a:['Identify applicable issues','Review documents and authority','Evaluate options and risks','Prepare recommendations for attorney review'], c:['Respond to follow-up questions','Share new facts as they arise','Review drafts carefully']},
      communicate: {t:'Communication and negotiation', b:'Many matters involve communication with other parties, negotiation, or structured correspondence. Strategy and tone depend on the facts, goals, and professional judgment.', a:['Draft correspondence for review','Track deadlines and responses','Document key communications','Update the client on status'], c:['Avoid direct commitments without advice','Forward relevant communications promptly','Ask before signing or sending substantive documents']},
      resolution: {t:'Negotiation or appropriate proceedings', b:'Some matters resolve through agreement; others require formal proceedings. The appropriate path depends on the dispute, forum, evidence, cost, and client goals.', a:['Evaluate resolution options','Prepare filings or agreements as appropriate','Coordinate schedules and responsibilities','Document outcomes'], c:['Understand options and tradeoffs','Attend required meetings or proceedings','Keep decision-makers available']},
      closure: {t:'Review and closure', b:'At the end of a matter, documents are finalized, obligations are confirmed, and records are organized. Closure steps vary by matter type.', a:['Confirm final documents and obligations','Summarize outcomes and next steps','Close administrative records','Provide final account information as applicable'], c:['Store final documents safely','Calendar any follow-up obligations','Ask about future preventive steps']},
    };
    function show(key) {
      const d = data[key]; if (!d) return;
      btns.forEach(b => { const on = b.dataset.step === key; b.classList.toggle('active', on); b.setAttribute('aria-selected', String(on)); });
      if (title) title.textContent = d.t;
      if (body) body.textContent = d.b;
      if (admin) { admin.innerHTML = ''; d.a.forEach(x => { const li=document.createElement('li'); li.textContent=x; admin.appendChild(li); }); }
      if (client) { client.innerHTML = ''; d.c.forEach(x => { const li=document.createElement('li'); li.textContent=x; client.appendChild(li); }); }
    }
    btns.forEach(b => b.addEventListener('click', () => show(b.dataset.step)));
    show('intake');
  }

  // Library filter
  const lib = document.getElementById('library-app');
  if (lib) {
    const q = document.getElementById('lib-q');
    const cat = document.getElementById('lib-cat');
    const cards = lib.querySelectorAll('[data-cat]');
    const empty = document.getElementById('lib-empty');
    function run() {
      const term = (q ? q.value : '').toLowerCase().trim();
      const c = cat ? cat.value : 'all';
      let n = 0;
      cards.forEach(card => {
        const hay = (card.textContent || '').toLowerCase();
        const ok = (c === 'all' || card.dataset.cat === c) && (!term || hay.indexOf(term) !== -1);
        card.style.display = ok ? '' : 'none';
        if (ok) n++;
      });
      if (empty) empty.style.display = n ? 'none' : 'block';
    }
    if (q) q.addEventListener('input', run);
    if (cat) cat.addEventListener('change', run);
  }

  // Consultation planner
  const plan = document.getElementById('consultation-planner');
  if (plan) {
    const steps = Array.from(plan.querySelectorAll('.plan-step'));
    const pills = Array.from(plan.querySelectorAll('.step-pill'));
    let idx = 0;
    const state = {category:'', who:'', area:'', existing:'', jurisdiction:'', urgency:'', pref:'', window:''};
    function show(i) {
      idx = Math.max(0, Math.min(i, steps.length - 1));
      steps.forEach((s,k) => s.style.display = k === idx ? 'block' : 'none');
      pills.forEach((p,k) => { p.classList.toggle('current', k === idx); p.classList.toggle('done', k < idx); });
      const prev = plan.querySelector('#plan-prev');
      const next = plan.querySelector('#plan-next');
      if (prev) prev.style.display = idx === 0 ? 'none' : '';
      if (next) next.textContent = idx === steps.length - 2 ? 'Review request' : (idx === steps.length - 1 ? 'Submit demonstration request' : 'Continue');
      if (idx === steps.length - 2) renderReview();
    }
    function val(id) { const el = plan.querySelector('#'+id); return el ? el.value : ''; }
    function setErr(msg) { const e = plan.querySelector('#plan-error'); if(e){ e.textContent = msg; e.className = 'status-msg show ' + (msg ? 'error' : ''); e.style.display = msg ? 'block' : 'none'; } }
    function renderReview() {
      state.category = val('pl-category'); state.who = val('pl-who'); state.area = val('pl-area');
      state.existing = val('pl-existing'); state.jurisdiction = val('pl-jurisdiction');
      state.urgency = val('pl-urgency'); state.pref = val('pl-pref'); state.window = val('pl-window');
      const box = plan.querySelector('#plan-review');
      if (box) box.innerHTML = '<dl class="kv">'
        + row('Inquiry category', state.category) + row('Context', state.who) + row('Practice area', state.area)
        + row('Existing representation', state.existing) + row('Illustrative jurisdiction', state.jurisdiction)
        + row('Administrative urgency', state.urgency) + row('Consultation preference', state.pref)
        + row('Preferred window', state.window) + '</dl>';
    }
    function row(k,v){ return '<dt>'+esc(k)+'</dt><dd>'+esc(v||'Not selected')+'</dd>'; }
    function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    function validate(i) {
      setErr('');
      if (i === 0 && !val('pl-category')) return 'Select a general inquiry category to continue.';
      if (i === 1 && (!val('pl-who') || !val('pl-area'))) return 'Select a context and a general practice area.';
      if (i === 2 && (!val('pl-existing') || !val('pl-jurisdiction'))) return 'Select existing representation status and an illustrative jurisdiction.';
      if (i === 3 && (!val('pl-urgency') || !val('pl-pref') || !val('pl-window'))) return 'Select urgency, preference, and a preferred window.';
      if (i === 4) {
        const ack = plan.querySelector('#pl-ack');
        if (!ack || !ack.checked) return 'Please confirm the demonstration notice before submitting.';
      }
      return '';
    }
    plan.querySelector('#plan-next').addEventListener('click', () => {
      const err = validate(idx);
      if (err) { setErr(err); return; }
      if (idx === steps.length - 2) {
        const ref = 'LMC-' + new Date().getFullYear() + '-' + Math.floor(1000 + Math.random()*9000);
        const out = plan.querySelector('#plan-result');
        const store = {ref:ref, ...state, status:'Submitted (demonstration)', created:new Date().toISOString()};
        try { localStorage.setItem('lockmere_consult', JSON.stringify(store)); } catch(e) {}
        show(idx + 1);
        if (out) { out.className = 'status-msg show ok'; out.style.display='block'; out.innerHTML = '<strong>Demonstration request recorded locally.</strong><br>Reference: '+esc(ref)+'<br>Status: Submitted (demonstration only). No attorney-client relationship was created. No real consultation was scheduled. No information was transmitted.'; }
        plan.querySelector('#plan-next').style.display = 'none';
        plan.querySelector('#plan-prev').style.display = 'none';
        return;
      }
      show(idx + 1);
    });
    plan.querySelector('#plan-prev').addEventListener('click', () => { setErr(''); show(idx - 1); });
    show(0);
  }

  // Conflict review demo
  const conf = document.getElementById('conflict-app');
  if (conf) {
    const DB = [
      {id:'P-1001', name:'North Pier Trading Ltd', type:'Organization', matter:'M-2041', role:'Current client (synthetic)', status:'Active matter'},
      {id:'P-1002', name:'Elena Marrow', type:'Individual', matter:'M-2033', role:'Former client (synthetic)', status:'Closed matter'},
      {id:'P-1003', name:'Cobalt Ridge Properties LLC', type:'Organization', matter:'M-2048', role:'Adverse party (synthetic)', status:'Active matter'},
      {id:'P-1004', name:'Juniper & Co. Studio', type:'Organization', matter:'M-2027', role:'Current client (synthetic)', status:'Active matter'},
      {id:'P-1005', name:'Samuel Kerr', type:'Individual', matter:'M-2050', role:'Related party (synthetic)', status:'Pending review'}
    ];
    const q = conf.querySelector('#conf-name');
    const role = conf.querySelector('#conf-role');
    const btn = conf.querySelector('#conf-run');
    const out = conf.querySelector('#conf-result');
    const queue = conf.querySelector('#conf-queue');
    function loadQ() { try { return JSON.parse(localStorage.getItem('lockmere_conflicts')||'[]'); } catch(e){ return []; } }
    function saveQ(v) { try { localStorage.setItem('lockmere_conflicts', JSON.stringify(v)); } catch(e){} }
    function renderQueue() {
      const items = loadQ();
      if (!queue) return;
      if (!items.length) { queue.innerHTML = '<p class="small">No synthetic conflict-review records yet.</p>'; return; }
      queue.innerHTML = '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Searched name</th><th>Result</th><th>Status</th><th>Action</th></tr></thead><tbody>'
        + items.map((it,i)=>'<tr><td>'+esc(it.id)+'</td><td>'+esc(it.name)+'</td><td>'+esc(it.result)+'</td><td><span class="pill '+esc(it.pill)+'">'+esc(it.status)+'</span></td><td>'+(it.status==='Human review required'?'<button class="btn" data-review="'+i+'" style="padding:8px 12px;min-height:36px;font-size:11px">Record review</button>':'<span class="small">Logged</span>')+'</td></tr>').join('')
        + '</tbody></table></div>';
      queue.querySelectorAll('[data-review]').forEach(b => b.addEventListener('click', () => {
        const items = loadQ(); const i = Number(b.dataset.review); if(!items[i]) return;
        const note = window.prompt('Enter an administrative review note (synthetic demo). Example: "Reviewed by supervising attorney; matter declined."');
        if (note === null) return;
        items[i].status = 'Reviewed — hold/decline recorded';
        items[i].pill = 'hold';
        items[i].result = items[i].result + ' | Note: ' + (note || 'No note');
        saveQ(items);
        renderQueue();
      }));
    }
    function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    function norm(s){ return String(s||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim(); }
    function similarity(a,b){
      a = norm(a); b = norm(b); if(!a||!b) return 0; if(a===b) return 1;
      const A = new Set(a.split(' ').filter(Boolean)); const B = new Set(b.split(' ').filter(Boolean));
      let inter=0; A.forEach(x=>{ if(B.has(x)) inter++; });
      return inter / Math.max(A.size,B.size,1);
    }
    btn.addEventListener('click', () => {
      const name = (q.value||'').trim();
      const r = role.value;
      if (!name) { out.className='status-msg show error'; out.style.display='block'; out.textContent='Enter a synthetic party name to run the administrative check.'; return; }
      if (!r) { out.className='status-msg show error'; out.style.display='block'; out.textContent='Select a party role.'; return; }
      const exact = DB.filter(d => norm(d.name) === norm(name));
      const similar = DB.filter(d => norm(d.name) !== norm(name) && similarity(d.name, name) >= 0.5);
      const items = loadQ();
      const ref = 'CR-' + Math.floor(1000 + Math.random()*9000);
      let status, pill, result, cls;
      if (exact.length) {
        status = 'Human review required'; pill='hold'; cls='error';
        result = 'Exact match: ' + exact.map(x=>x.name+' ('+x.id+', '+x.matter+', '+x.role+')').join('; ');
        out.className='status-msg show error'; out.style.display='block';
        out.innerHTML = '<strong>Potential conflict flag — human review required.</strong><br>'+esc(result)+'<br><br>This is an administrative match against synthetic records. It is <strong>not</strong> a legal conflict determination and <strong>not</strong> conflict clearance. The matter cannot proceed until a qualified person reviews the flag.';
      } else if (similar.length) {
        status = 'Human review required'; pill='warn'; cls='error';
        result = 'Possible similarity: ' + similar.map(x=>x.name+' ('+x.id+', '+x.matter+')').join('; ');
        out.className='status-msg show error'; out.style.display='block';
        out.innerHTML = '<strong>Possible name similarity — human review required.</strong><br>'+esc(result)+'<br><br>Similarity requires human review. No automated clearance has been given.';
      } else {
        status = 'No automated match — review still required'; pill='warn'; cls='ok';
        result = 'No exact/similar match in synthetic records';
        out.className='status-msg show ok'; out.style.display='block';
        out.innerHTML = '<strong>No automated match found in the synthetic demo records.</strong><br>Searched: '+esc(name)+' ('+esc(r)+').<br><br>This is <strong>not</strong> conflict clearance. A real conflict check requires complete party information, additional databases/systems, and qualified human review before any engagement decision.';
      }
      items.unshift({id:ref, name:name+' ('+r+')', result:result, status:status, pill:pill, at:new Date().toISOString()});
      saveQ(items.slice(0,12));
      renderQueue();
    });
    const reset = conf.querySelector('#conf-reset');
    if (reset) reset.addEventListener('click', () => { saveQ([]); renderQueue(); out.className='status-msg'; out.style.display='none'; out.textContent=''; if(q) q.value=''; });
    renderQueue();
  }

  // Fee explorer
  const fee = document.getElementById('fee-app');
  if (fee) {
    const type = fee.querySelector('#fee-type');
    const hours = fee.querySelector('#fee-hours');
    const rate = fee.querySelector('#fee-rate');
    const fixed = fee.querySelector('#fee-fixed');
    const costs = fee.querySelector('#fee-costs');
    const out = fee.querySelector('#fee-out');
    function money(n){ return '$' + Math.round(n).toLocaleString('en-US'); }
    function calc(){
      const t = type.value;
      const h = Math.max(0, Number(hours.value||0));
      const r = Math.max(0, Number(rate.value||0));
      const f = Math.max(0, Number(fixed.value||0));
      const c = Math.max(0, Number(costs.value||0));
      let prof = 0; let label = '';
      if (t === 'hourly') { prof = h*r; label = 'Hourly estimate (illustrative): hours × hourly rate.'; }
      else if (t === 'fixed') { prof = f; label = 'Fixed-fee estimate (illustrative): stated fixed fee.'; }
      else if (t === 'staged') { prof = f; label = 'Staged/project estimate (illustrative): staged fixed amount shown.'; }
      else { prof = f; label = 'Limited-scope estimate (illustrative): limited fixed amount shown.'; }
      const total = prof + c;
      out.innerHTML = '<div class="result-grid">'
        + '<div class="result"><span class="rlabel">Professional fee (illustrative)</span><span class="rval">'+money(prof)+'</span></div>'
        + '<div class="result"><span class="rlabel">Explicit optional costs (illustrative)</span><span class="rval">'+money(c)+'</span></div>'
        + '<div class="result wide"><span class="rlabel">Illustrative total (not a quote)</span><span class="rval">'+money(total)+'</span></div>'
        + '</div><p class="small" style="margin-top:14px">'+esc(label)+' Costs are shown separately and may not apply. Taxes, court fees, third-party charges, and actual scope can change the total. This is not a quote, bid, or engagement term.</p>';
      // toggle relevance
      fee.querySelector('#row-hours').style.display = (t==='hourly') ? '' : 'none';
      fee.querySelector('#row-rate').style.display = (t==='hourly') ? '' : 'none';
      fee.querySelector('#row-fixed').style.display = (t!=='hourly') ? '' : 'none';
    }
    function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;'); }
    [type,hours,rate,fixed,costs].forEach(el => el.addEventListener('input', calc));
    [type].forEach(el => el.addEventListener('change', calc));
    calc();
  }

  // Portal / matter workspace shared state
  function lmLoad(key, fallback) { try { const v = JSON.parse(localStorage.getItem(key)); return v || fallback; } catch(e){ return fallback; } }
  function lmSave(key, v) { try { localStorage.setItem(key, JSON.stringify(v)); } catch(e){} }
  function seedMatter() {
    return {
      id:'LM-2042', title:'North Pier Trading Ltd — Vendor Agreement Review (synthetic)', practice:'Commercial Contracts',
      status:'In review (demonstration)', stage:'Information gathering', owner:'Assigned: M. Hale (fictional)',
      opened:'2026-11-03', next:'Document checklist review',
      docs:[
        {name:'Engagement letter (draft example)', status:'Awaiting signature (simulated)', done:false},
        {name:'Vendor agreement — counterparty draft (synthetic)', status:'Received (simulated)', done:true},
        {name:'Business registration summary (sample)', status:'Received (simulated)', done:true},
        {name:'Insurance certificate (sample)', status:'Requested (simulated)', done:false},
        {name:'Closing checklist', status:'In progress (simulated)', done:false}
      ],
      tasks:[
        {task:'Confirm parties for administrative conflict review', owner:'Operations (fictional)', due:'2026-11-03', status:'Complete'},
        {task:'Human review of conflict check', owner:'Supervising reviewer (fictional)', due:'2026-11-03', status:'Complete'},
        {task:'Review vendor agreement draft', owner:'M. Hale (fictional)', due:'2026-11-07', status:'In progress'},
        {task:'Prepare issue list', owner:'P. Anand (fictional)', due:'2026-11-08', status:'Queued'}
      ],
      messages:[
        {who:'Lockmere Counsel (simulated)', when:'2026-11-04 09:20', body:'Welcome to the demonstration portal. This is a simulated message. No real communication is being sent or received.'},
        {who:'Client (simulated)', when:'2026-11-04 14:02', body:'Thank you. We have uploaded the vendor draft name to the checklist. (No real upload occurred in this demo.)'},
        {who:'Lockmere Counsel (simulated)', when:'2026-11-05 10:45', body:'The draft is under review. We will share an issue list in this simulated workspace when ready.'}
      ],
      billing:[
        {date:'2026-11-03', item:'Initial consultation (illustrative)', qty:'1.0 hr', rate:'$350/hr', amount:'$350.00'},
        {date:'2026-11-05', item:'Contract review (illustrative)', qty:'2.5 hr', rate:'$350/hr', amount:'$875.00'},
        {date:'2026-11-06', item:'Issue list drafting (illustrative)', qty:'1.2 hr', rate:'$350/hr', amount:'$420.00'}
      ],
      notes:[]
    };
  }
  const portal = document.getElementById('portal-app');
  if (portal) {
    const key = 'lockmere_matter';
    let m = lmLoad(key, null); if (!m) { m = seedMatter(); lmSave(key,m); }
    function save(){ lmSave(key,m); }
    function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    function render(){
      const status = portal.querySelector('#p-status');
      if(status) status.textContent = m.status;
      const meta = portal.querySelector('#p-meta');
      if(meta) meta.innerHTML = '<dl class="kv">'
        +'<dt>Matter ID</dt><dd>'+esc(m.id)+'</dd>'
        +'<dt>Practice</dt><dd>'+esc(m.practice)+'</dd>'
        +'<dt>Stage</dt><dd>'+esc(m.stage)+'</dd>'
        +'<dt>Owner</dt><dd>'+esc(m.owner)+'</dd>'
        +'<dt>Opened</dt><dd>'+esc(m.opened)+'</dd>'
        +'<dt>Next step</dt><dd>'+esc(m.next)+'</dd></dl>';
      const docs = portal.querySelector('#p-docs');
      if(docs) docs.innerHTML = '<div class="table-wrap"><table><thead><tr><th>Document</th><th>Status</th><th>Demo action</th></tr></thead><tbody>'
        + m.docs.map((d,i)=>'<tr><td>'+esc(d.name)+'</td><td>'+(d.done?'<span class="pill ok">Received</span>':'<span class="pill">'+esc(d.status)+'</span>')+'</td><td><button class="btn" data-doc="'+i+'" style="padding:8px 10px;min-height:36px;font-size:11px">'+(d.done?'Mark requested':'Mark received')+'</button></td></tr>').join('') + '</tbody></table></div><p class="small" style="margin-top:10px">Document actions are local simulations only. No real files are uploaded or stored on a server.</p>';
      const msgs = portal.querySelector('#p-msgs');
      if(msgs) msgs.innerHTML = m.messages.map(x=>'<div class="msg"><span class="who">'+esc(x.who)+'</span><span class="when">'+esc(x.when)+'</span><p>'+esc(x.body)+'</p></div>').join('');
      const bills = portal.querySelector('#p-bills');
      if(bills) { const total = m.billing.reduce((s,b)=>s + Number(String(b.amount).replace(/[^0-9.]/g,'')),0);
        bills.innerHTML = '<div class="table-wrap"><table><thead><tr><th>Date</th><th>Item</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead><tbody>'
        + m.billing.map(b=>'<tr><td>'+esc(b.date)+'</td><td>'+esc(b.item)+'</td><td>'+esc(b.qty)+'</td><td>'+esc(b.rate)+'</td><td>'+esc(b.amount)+'</td></tr>').join('')
        + '<tr><td colspan="4"><strong>Illustrative total (not an invoice)</strong></td><td><strong>$'+total.toFixed(2)+'</strong></td></tr></tbody></table></div><p class="small" style="margin-top:10px">Illustrative billing only. No payments, no trust funds, no real invoices.</p>'; }
      docs && docs.querySelectorAll('[data-doc]').forEach(b=>b.addEventListener('click',()=>{ const i=Number(b.dataset.doc); m.docs[i].done=!m.docs[i].done; m.docs[i].status=m.docs[i].done?'Received (simulated)':'Requested (simulated)'; save(); render(); }));
    }
    const reset = portal.querySelector('#p-reset');
    if (reset) reset.addEventListener('click', ()=>{ m = seedMatter(); save(); render(); });
    const advance = portal.querySelector('#p-advance');
    if (advance) advance.addEventListener('click', ()=>{
      const stages=['Intake review','Information gathering','In review (demonstration)','Draft prepared (simulated)','Client review (simulated)','Closed (demonstration)'];
      const cur = stages.indexOf(m.stage);
      if (cur < 0 || cur === stages.length-1) { m.stage = stages[stages.length-1]; m.status='Closed (demonstration)'; m.next='No further demo action'; }
      else { m.stage = stages[cur+1]; m.status = m.stage === 'Closed (demonstration)' ? 'Closed (demonstration)' : 'Active (demonstration)'; m.next = stages[Math.min(cur+2, stages.length-1)]; }
      save(); render();
    });
    const addMsg = portal.querySelector('#p-send');
    if (addMsg) addMsg.addEventListener('click', ()=>{
      const t = portal.querySelector('#p-msg-text');
      const v = (t.value||'').trim();
      if(!v){ return; }
      m.messages.push({who:'Client (simulated)', when:new Date().toISOString().slice(0,16).replace('T',' '), body:v + ' (simulated local message only — not transmitted)'});
      t.value=''; save(); render();
    });
    render();
  }

  // Matter workspace (operations)
  const work = document.getElementById('matter-app');
  if (work) {
    const key = 'lockmere_matter';
    const qkey = 'lockmere_intake_queue';
    let m = lmLoad(key, null); if(!m){ m = seedMatter(); lmSave(key,m); }
    let queue = lmLoad(qkey, [
      {id:'INQ-1041', name:'Synthetic — Harborline Foods', area:'Commercial Contracts', status:'New inquiry', conflict:'Not run'},
      {id:'INQ-1042', name:'Synthetic — J. Moreno', area:'Employment', status:'New inquiry', conflict:'Not run'},
      {id:'INQ-1043', name:'Synthetic — North Pier Trading Ltd', area:'Business & Corporate', status:'New inquiry', conflict:'Not run'}
    ]);
    function save(){ lmSave(key,m); lmSave(qkey,queue); }
    function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    function render(){
      const qel = work.querySelector('#w-queue');
      if(qel) qel.innerHTML = '<div class="table-wrap"><table><thead><tr><th>ID</th><th>Synthetic party</th><th>Area</th><th>Status</th><th>Conflict</th><th>Actions</th></tr></thead><tbody>'
        + queue.map((q,i)=>'<tr><td>'+esc(q.id)+'</td><td>'+esc(q.name)+'</td><td>'+esc(q.area)+'</td><td><span class="pill '+(q.status.indexOf('Hold')>-1?'hold':q.status.indexOf('Open')>-1?'ok':'')+'">'+esc(q.status)+'</span></td><td>'+esc(q.conflict)+'</td><td style="white-space:nowrap"><button class="btn" data-run="'+i+'" style="padding:6px 8px;min-height:32px;font-size:11px;margin:2px">Run conflict check</button><button class="btn" data-open="'+i+'" style="padding:6px 8px;min-height:32px;font-size:11px;margin:2px">Open matter</button></td></tr>').join('')
        + '</tbody></table></div>';
      qel && qel.querySelectorAll('[data-run]').forEach(b=>b.addEventListener('click',()=>{
        const i=Number(b.dataset.run); const it=queue[i];
        // synthetic deterministic rule: North Pier matches existing DB
        if (norm(it.name).indexOf('north pier')>-1) { it.conflict='Exact match — HOLD'; it.status='Hold — human review required'; m.notes = m.notes||[]; m.notes.unshift({at:new Date().toLocaleString(), text:'Conflict flag on '+it.id+' ('+it.name+'). Human review required. No automated clearance.'}); }
        else { it.conflict='No automated match (not clearance)'; it.status='Awaiting human review'; m.notes = m.notes||[]; m.notes.unshift({at:new Date().toLocaleString(), text:'Conflict check run for '+it.id+': no automated match in synthetic records. Human review still required before engagement.'}); }
        save(); render();
      }));
      qel && qel.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{
        const i=Number(b.dataset.open); const it=queue[i];
        if (it.status.indexOf('Hold')>-1) { alert('Cannot open matter: conflict hold requires human review. No automated override.'); return; }
        if (it.conflict === 'Not run') { alert('Cannot open matter: run administrative conflict check first.'); return; }
        if (it.status.indexOf('Awaiting human review')>-1) { alert('Cannot open matter: human review must be recorded before proceeding.'); return; }
        it.status = 'Matter opened (synthetic)';
        m.title = it.name + ' — ' + it.area + ' (synthetic)';
        m.practice = it.area;
        m.status = 'Active (demonstration)';
        m.stage = 'Engagement review';
        m.next = 'Engagement discussion';
        m.notes = m.notes||[]; m.notes.unshift({at:new Date().toLocaleString(), text:'Matter opened for '+it.id+' after human-review gate was satisfied (demo state).'});
        save(); render();
      }));

      const meta = work.querySelector('#w-meta');
      if(meta) meta.innerHTML = '<dl class="kv"><dt>Matter</dt><dd>'+esc(m.title)+'</dd><dt>Status</dt><dd>'+esc(m.status)+'</dd><dt>Stage</dt><dd>'+esc(m.stage)+'</dd><dt>Next</dt><dd>'+esc(m.next)+'</dd></dl>';
      const tasks = work.querySelector('#w-tasks');
      if(tasks) tasks.innerHTML = '<div class="table-wrap"><table><thead><tr><th>Task</th><th>Owner</th><th>Due</th><th>Status</th><th>Action</th></tr></thead><tbody>'
        + m.tasks.map((t,i)=>'<tr><td>'+esc(t.task)+'</td><td>'+esc(t.owner)+'</td><td>'+esc(t.due)+'</td><td>'+esc(t.status)+'</td><td><button class="btn" data-task="'+i+'" style="padding:6px 8px;min-height:32px;font-size:11px">'+(t.status==='Complete'?'Reopen':'Complete')+'</button></td></tr>').join('')
        + '</tbody></table></div>';
      tasks && tasks.querySelectorAll('[data-task]').forEach(b=>b.addEventListener('click',()=>{ const i=Number(b.dataset.task); m.tasks[i].status = m.tasks[i].status==='Complete'?'In progress':'Complete'; save(); render(); }));
      const notes = work.querySelector('#w-notes');
      const n = (m.notes||[]);
      if(notes) notes.innerHTML = n.length ? n.map(x=>'<div class="msg"><span class="who">Operations note</span><span class="when">'+esc(x.at)+'</span><p>'+esc(x.text)+'</p></div>').join('') : '<p class="small">No notes yet.</p>';
    }
    function norm(s){ return String(s||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim(); }
    work.querySelector('#w-reset') && work.querySelector('#w-reset').addEventListener('click', ()=>{ localStorage.removeItem(key); localStorage.removeItem(qkey); m=seedMatter(); queue=[
      {id:'INQ-1041', name:'Synthetic — Harborline Foods', area:'Commercial Contracts', status:'New inquiry', conflict:'Not run'},
      {id:'INQ-1042', name:'Synthetic — J. Moreno', area:'Employment', status:'New inquiry', conflict:'Not run'},
      {id:'INQ-1043', name:'Synthetic — North Pier Trading Ltd', area:'Business & Corporate', status:'New inquiry', conflict:'Not run'}
    ]; save(); render(); });
    work.querySelector('#w-human') && work.querySelector('#w-human').addEventListener('click', ()=>{
      const awaiting = queue.find(q=>q.status==='Awaiting human review');
      if(!awaiting){ alert('No item awaiting human review. Run a conflict check that returns no automated match first.'); return; }
      awaiting.status = 'Human-reviewed — cleared to proceed (demo)'; awaiting.conflict = awaiting.conflict + ' / human review recorded';
      m.notes=m.notes||[]; m.notes.unshift({at:new Date().toLocaleString(), text:'Human reviewer recorded review for '+awaiting.id+'. Administrative clearance to proceed recorded (demo only; not legal conflict clearance).'});
      save(); render();
    });
    work.querySelector('#w-close') && work.querySelector('#w-close').addEventListener('click', ()=>{
      m.status='Closed (demonstration)'; m.stage='Review and closure'; m.next='None (demo closed)'; m.notes=m.notes||[]; m.notes.unshift({at:new Date().toLocaleString(), text:'Matter closed (demonstration). No real legal work was completed by this action.'}); save(); render();
    });
    render();
  }

  // Business value calculator
  const calc = document.getElementById('calc-app');
  if (calc) {
    const $ = (id) => calc.querySelector('#'+id);
    const out = $('calc-out');
    const money = (n) => '$' + Math.round(n).toLocaleString('en-US');
    const num = (n) => Number(n).toLocaleString('en-US', {maximumFractionDigits:1});
    function v(id){ return Math.max(0, Number($(id).value || 0)); }
    function calcRun(){
      const inquiries = v('c-inquiries');
      const convConsult = Math.min(100,v('c-conv-consult'))/100;
      const attend = Math.min(100,v('c-attend'))/100;
      const convEng = Math.min(100,v('c-conv-eng'))/100;
      const fixedFee = v('c-fixed-fee');
      const hourlyMix = Math.min(100,v('c-hourly-mix'))/100;
      const fixedMix = 1 - hourlyMix;
      const billedHours = v('c-billed-hours');
      const hourlyRate = v('c-hourly-rate');
      const collectRate = Math.min(100,v('c-collect'))/100;
      const margin = Math.min(100,v('c-margin'))/100;
      const availHours = v('c-avail-hours');
      const committed = v('c-committed');
      const matterHours = Math.max(0.0001, v('c-matter-hours'));
      const duration = Math.max(1, v('c-duration')); // months
      const adminHours = v('c-admin-hours');
      const avoidable = v('c-avoidable');
      const setup = v('c-setup');
      const monthly = v('c-monthly');

      const attended = inquiries * convConsult * attend;
      const engagements = attended * convEng;
      const freeHours = Math.max(0, availHours - committed);
      // capacity: how many matter-slots can be served per month given overlapping duration
      // each new matter consumes matterHours/duration hours per month over its duration.
      const hoursPerMatterPerMonth = matterHours / duration;
      const maxNewMattersPerMonth = hoursPerMatterPerMonth > 0 ? (freeHours / hoursPerMatterPerMonth) : 0;
      const capacityStarts = Math.min(engagements, maxNewMattersPerMonth);

      const fixedEng = capacityStarts * fixedMix;
      const hourlyEng = capacityStarts * hourlyMix;
      const fixedValue = fixedEng * fixedFee;
      const hourlyBilled = hourlyEng * billedHours * hourlyRate; // billed (may differ from collected)
      // Earned fees over time: fixed fees recognized over duration (simplified straight-line), hourly earned when billed in month of work
      // For a steady-state monthly cohort, monthly earned from fixed = fixedEng * fixedFee / duration (portion earned this month)
      // hourly: assume billed/earned in month for simplicity of illustrative model
      const monthlyEarnedFixed = fixedEng * (fixedFee / duration);
      const monthlyEarnedHourly = hourlyEng * billedHours * hourlyRate; // earned/billed same period in this simple model
      const monthlyEarned = monthlyEarnedFixed + monthlyEarnedHourly;
      const monthlyBilled = (fixedEng * fixedFee / duration) + hourlyBilled; // illustrative billed this month
      const monthlyCollected = monthlyBilled * collectRate;
      const incrementalContribution = monthlyCollected * margin;
      // admin hours recovered are shown but NOT counted as cash unless avoidable expense entered
      const monthlyNet = incrementalContribution + avoidable - monthly;
      const firstYear = (monthlyNet * 12) - setup;

      // break-even
      let breakEven = 'N/A';
      if (monthlyNet > 0) { breakEven = money(Math.ceil((setup / monthlyNet) * 10) / 10 * monthlyNet / (monthlyNet/setup)) ; }
      // better break-even: months to recover setup
      let payback = 'No payback under these assumptions';
      if (monthlyNet > 0 && setup > 0) {
        const months = setup / monthlyNet;
        payback = num(months) + ' months';
      } else if (monthlyNet > 0 && setup === 0) {
        payback = 'Immediate (no setup cost)';
      } else if (monthlyNet === 0) {
        payback = 'No payback (monthly net is zero)';
      } else {
        payback = 'No payback (monthly net is negative)';
      }

      let breakEvenText = 'Not reachable under current assumptions';
      if (monthlyNet > 0) {
        const beMonths = setup > 0 ? (setup / monthlyNet) : 0;
        breakEvenText = setup > 0 ? ('Setup recovered in ~' + num(beMonths) + ' months') : 'No setup to recover; positive monthly net';
      } else if (monthlyNet === 0) {
        breakEvenText = 'Break-even not reached (net is zero)';
      }

      out.innerHTML = '<div class="result-grid">'
        + r('Additional attended consultations / month', num(attended))
        + r('Expected new engagements / month', num(engagements))
        + r('Capacity-constrained matter starts / month', num(capacityStarts) + (capacityStarts < engagements ? ' (capped)' : ''))
        + r('Free professional hours / month', num(freeHours))
        + r('Illustrative engagement value (mix-weighted)', money((fixedMix*fixedFee) + (hourlyMix*billedHours*hourlyRate)))
        + r('Expected earned fees / month (over time)', money(monthlyEarned))
        + r('Illustrative billed fees / month', money(monthlyBilled))
        + r('Expected collected revenue / month', money(monthlyCollected))
        + r('Incremental contribution / month', money(incrementalContribution))
        + r('Administrative hours recovered / month (not cash)', num(adminHours) + ' hrs')
        + r('Monthly net benefit (incl. avoidable expenses)', money(monthlyNet), monthlyNet < 0)
        + r('First-year scenario (net × 12 − setup)', money(firstYear), firstYear < 0)
        + r('Break-even on setup', breakEvenText, monthlyNet <= 0)
        + r('Estimated payback', payback, monthlyNet <= 0)
        + '</div>'
        + '<div class="formula"><strong>Transparent formulas (illustrative):</strong><br>'
        + '<code>attended = inquiries × consult_conversion × attendance</code><br>'
        + '<code>engagements = attended × engagement_conversion</code><br>'
        + '<code>free_hours = max(0, available_hours − committed_hours)</code><br>'
        + '<code>max_starts_by_capacity = free_hours / (matter_hours / duration_months)</code><br>'
        + '<code>starts = min(engagements, max_starts_by_capacity)</code><br>'
        + '<code>monthly_earned_fixed = starts × fixed_mix × fixed_fee / duration_months</code> (straight-line recognition; not immediate on signing)<br>'
        + '<code>monthly_billed = monthly_earned_fixed + starts × hourly_mix × billed_hours × hourly_rate</code><br>'
        + '<code>monthly_collected = monthly_billed × collection_rate</code><br>'
        + '<code>contribution = monthly_collected × contribution_margin</code><br>'
        + '<code>monthly_net = contribution + actual_avoidable_admin_expenses − monthly_service_costs</code><br>'
        + '<code>first_year = monthly_net × 12 − setup_investment</code><br>'
        + '<code>payback_months = setup_investment / monthly_net</code> (only when monthly_net &gt; 0)<br>'
        + '<em>Recovered admin hours are shown separately and are NOT counted as cash savings. No settlement/damages amounts are counted as firm revenue. Client trust funds are not firm revenue. This is a hypothetical planning model, not a forecast or guarantee.</em></div>';
    }
    function r(label, val, neg){ return '<div class="result"><span class="rlabel">'+label+'</span><span class="rval'+(neg?' neg':'')+'">'+val+'</span></div>'; }
    calc.querySelectorAll('input,select').forEach(el => { el.addEventListener('input', calcRun); el.addEventListener('change', calcRun); });
    const reset = $('c-reset');
    if (reset) reset.addEventListener('click', ()=>{
      const defs = {'c-inquiries':8,'c-conv-consult':60,'c-attend':80,'c-conv-eng':45,'c-fixed-fee':3500,'c-hourly-mix':40,'c-billed-hours':12,'c-hourly-rate':350,'c-collect':92,'c-margin':55,'c-avail-hours':120,'c-committed':72,'c-matter-hours':18,'c-duration':3,'c-admin-hours':6,'c-avoidable':0,'c-setup':4500,'c-monthly':900};
      Object.keys(defs).forEach(k=>{ if($(k)) $(k).value = defs[k]; }); calcRun();
    });
    calcRun();
  }

})();
