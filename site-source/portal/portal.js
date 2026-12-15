const supabaseSDK = window.supabase;
const loginPanel = document.getElementById('login-panel');
const dashboardPanel = document.getElementById('dashboard-panel');
const form = document.getElementById('login-form');
const message = document.getElementById('login-message');
let client;
async function init() {
  const response = await fetch('/api/config');
  const config = await response.json();
  if (!response.ok || !config.portalEnabled || !config.supabaseUrl || !config.supabaseAnonKey || !supabaseSDK) {
    message.textContent = 'Secure client access is being connected. Email hello@deploylocal.app and we’ll share project updates directly.';
    form.querySelector('button').disabled = true;
    return;
  }
  client = supabaseSDK.createClient(config.supabaseUrl, config.supabaseAnonKey, {auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true}});
  client.auth.onAuthStateChange((_event, session) => session ? showDashboard() : showLogin());
  const {data:{session}} = await client.auth.getSession();
  if (session) await showDashboard();
}
function showLogin(){loginPanel.hidden=false;dashboardPanel.hidden=true;}
async function showDashboard(){
  loginPanel.hidden=true;dashboardPanel.hidden=false;
  const {data:{user}}=await client.auth.getUser();
  document.getElementById('welcome-copy').textContent=`Signed in as ${user.email}. Your current projects and updates are below.`;
  const list=document.getElementById('project-list');
  list.innerHTML='<p class="portal-loading">Loading your workspace…</p>';
  const {data,error}=await client.from('client_projects').select('id,name,status,preview_url,updated_at,project_milestones(id,title,status,due_date),client_invoices(id,description,amount_cents,currency,status,hosted_invoice_url,due_date)').order('updated_at',{ascending:false});
  if(error){list.innerHTML='<div class="portal-empty"><h2>Workspace access is not ready</h2><p>Your account is signed in, but project access is still being connected. Email <a href="mailto:hello@deploylocal.app">hello@deploylocal.app</a> and we’ll help.</p></div>';return;}
  if(!data?.length){list.innerHTML='<div class="portal-empty"><h2>No projects linked yet</h2><p>Your account is ready. We’ll add your project here when your engagement begins.</p></div>';return;}
  list.innerHTML=data.map(project=>`<article class="portal-project"><div class="project-card-head"><div><span class="status-pill">${escapeHTML(project.status||'In progress')}</span><h2>${escapeHTML(project.name)}</h2></div>${project.preview_url?`<a class="button button-small" href="${safeURL(project.preview_url)}" target="_blank" rel="noopener">Preview site <span aria-hidden="true">↗</span></a>`:''}</div><div class="portal-columns"><section><h3>Project steps</h3>${project.project_milestones?.length?`<ol class="milestone-list">${project.project_milestones.map(m=>`<li><span class="milestone-dot ${m.status==='complete'?'complete':''}"></span><div><b>${escapeHTML(m.title)}</b><small>${escapeHTML(m.status||'up next')}${m.due_date?` · ${new Date(m.due_date+'T00:00:00').toLocaleDateString()}`:''}</small></div></li>`).join('')}</ol>`:'<p class="muted">We’ll post milestones here as the project takes shape.</p>'}</section><section><h3>Invoices</h3>${project.client_invoices?.length?project.client_invoices.map(i=>`<div class="invoice-row"><span><b>${escapeHTML(i.description)}</b><small>${money(i.amount_cents,i.currency)} · ${escapeHTML(i.status)}</small></span>${i.hosted_invoice_url?`<a href="${safeURL(i.hosted_invoice_url)}" target="_blank" rel="noopener">Open invoice ↗</a>`:''}</div>`).join(''):'<p class="muted">No invoices yet.</p>'}</section></div><form class="request-form" data-project="${escapeHTML(project.id)}"><label for="req-${escapeHTML(project.id)}">Ask a question or request a change</label><div><input id="req-${escapeHTML(project.id)}" name="message" required maxlength="2000" placeholder="Tell us what you need"><button class="button button-small" type="submit">Send</button></div><p class="request-status" role="status"></p></form></article>`).join('');
  list.querySelectorAll('.request-form').forEach(f=>f.addEventListener('submit',sendRequest));
}
async function sendRequest(event){event.preventDefault();const f=event.currentTarget;const note=f.querySelector('.request-status');const text=f.message.value.trim();if(!text)return;note.textContent='Sending…';const {data:{user}}=await client.auth.getUser();const {data:account,error:accountError}=await client.from('client_accounts').select('id').eq('auth_user_id',user.id).maybeSingle();if(accountError||!account){note.textContent='Workspace access is still being configured. Please email hello@deploylocal.app.';return;}const {data:ticket,error}=await client.from('support_tickets').insert({client_account_id:account.id,project_id:f.dataset.project,subject:'Project question or change request',status:'open'}).select('id').single();if(error){note.textContent='Could not send this right now. Please email hello@deploylocal.app.';return;}const {error:messageError}=await client.from('support_messages').insert({ticket_id:ticket.id,author_id:user.id,body:text});if(messageError){note.textContent='Request started, but the message did not send. Please email hello@deploylocal.app.';return;}f.reset();note.textContent='Sent. We’ll follow up by email.';}
function escapeHTML(value){return String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function safeURL(value){try{const u=new URL(value);return ['http:','https:'].includes(u.protocol)?u.href:'#'}catch{return '#'}}
function money(cents,currency='USD'){try{return new Intl.NumberFormat(undefined,{style:'currency',currency:currency||'USD'}).format((Number(cents)||0)/100)}catch{return `$${((Number(cents)||0)/100).toFixed(2)}`}}
form.addEventListener('submit',async e=>{e.preventDefault();if(!client)return;const button=form.querySelector('button');button.disabled=true;message.textContent='Sending your sign-in link…';const {error}=await client.auth.signInWithOtp({email:form.email.value.trim(),options:{emailRedirectTo:`${location.origin}/portal/`,shouldCreateUser:false}});message.textContent=error?'Could not send a link. Check the address or email hello@deploylocal.app.':'Check your inbox for a secure sign-in link. It expires after a short time.';button.disabled=false;});
document.getElementById('sign-out').addEventListener('click',async()=>{await client?.auth.signOut();showLogin();});
init().catch(()=>{message.textContent='Secure client access is unavailable right now. Email hello@deploylocal.app for help.';});
