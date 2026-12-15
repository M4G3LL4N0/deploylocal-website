const SUPABASE_URL=process.env.SUPABASE_URL||process.env.NEXT_PUBLIC_SUPABASE_URL;
const SUPABASE_ANON_KEY=process.env.SUPABASE_ANON_KEY||process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
const SERVICE_KEY=process.env.SUPABASE_SERVICE_ROLE_KEY;
async function staffFromRequest(req){const auth=String(req.headers.authorization||'');if(!auth.startsWith('Bearer ')||!SUPABASE_URL||!SUPABASE_ANON_KEY)return null;const r=await fetch(`${SUPABASE_URL}/auth/v1/user`,{headers:{apikey:SUPABASE_ANON_KEY,authorization:auth}});if(!r.ok)return null;const user=await r.json();let claims={};try{claims=JSON.parse(Buffer.from(auth.slice(7).split('.')[1],'base64url').toString('utf8'))}catch{}return user?.app_metadata?.role==='deploylocal_staff'&&claims.aal==='aal2'?user:null;}
async function db(path,{method='GET',body,prefer}={}){if(!SUPABASE_URL||!SERVICE_KEY)throw new Error('Server database credentials are not configured.');const r=await fetch(`${SUPABASE_URL}/rest/v1/${path}`,{method,headers:{apikey:SERVICE_KEY,authorization:`Bearer ${SERVICE_KEY}`,'content-type':'application/json',...(prefer?{prefer}:{})},...(body!==undefined?{body:JSON.stringify(body)}:{})});const t=await r.text();if(!r.ok)throw new Error(`Database request failed (${r.status}): ${t.slice(0,300)}`);return t?JSON.parse(t):null;}
function json(res,status,body){res.setHeader('Cache-Control','no-store');res.status(status).json(body)}
async function stripe(path,params,method='POST',idempotencyKey){
 const key=process.env.STRIPE_SECRET_KEY;if(!key)throw new Error('Stripe is not configured.');
 const response=await fetch(`https://api.stripe.com/v1/${path}`,{method,headers:{authorization:`Bearer ${key}`,'content-type':'application/x-www-form-urlencoded',...(idempotencyKey?{'idempotency-key':idempotencyKey}:{})},...(params?{body:new URLSearchParams(params)}:{})});
 const data=await response.json();if(!response.ok)throw new Error(data.error?.message||'Stripe request failed.');return data;
}
module.exports=async function handler(req,res){
 if(req.method!=='POST')return json(res,405,{error:'Method not allowed.'});
 const staff=await staffFromRequest(req).catch(()=>null);if(!staff)return json(res,403,{error:'Staff access required.'});
 const {clientAccountId,projectId,description,operationId}=req.body||{};const amountCents=Number(req.body?.amountCents);if(!/^[0-9a-f-]{36}$/i.test(String(operationId||'')))return json(res,400,{error:'A unique invoice operation ID is required.'});
 if(!clientAccountId||!Number.isSafeInteger(amountCents)||amountCents<100||amountCents>5000000||String(description||'').trim().length<3||String(description).length>240)return json(res,400,{error:'Provide a client, description, and amount between $1 and $50,000.'});
 try{
  const accounts=await db(`client_accounts?id=eq.${encodeURIComponent(clientAccountId)}&select=id,email,display_name,stripe_customer_id`);const account=accounts?.[0];if(!account)return json(res,404,{error:'Client not found.'});
  if(projectId){const projects=await db(`client_projects?id=eq.${encodeURIComponent(projectId)}&client_account_id=eq.${encodeURIComponent(clientAccountId)}&select=id`);if(!projects?.length)return json(res,400,{error:'Selected project does not belong to this client.'});}
  let customer=account.stripe_customer_id;
  if(!customer){const created=await stripe('customers',{email:account.email,name:account.display_name||account.email,metadata:{deploylocal_client_account_id:account.id}},'POST',`deploylocal-customer-${account.id}`);customer=created.id;await db(`client_accounts?id=eq.${encodeURIComponent(account.id)}`,{method:'PATCH',body:{stripe_customer_id:customer},prefer:'return=minimal'});}
  const invoice=await stripe('invoices',{customer,collection_method:'send_invoice',days_until_due:'14',auto_advance:'true',description:String(description).trim(),metadata:{deploylocal_client_account_id:account.id,...(projectId?{deploylocal_project_id:projectId}:{})}},'POST',`deploylocal-invoice-${operationId}`);
  try{
   await stripe('invoiceitems',{customer,invoice:invoice.id,amount:String(amountCents),currency:'usd',description:String(description).trim()},'POST',`deploylocal-line-${operationId}`);
   const finalized=await stripe(`invoices/${invoice.id}/finalize`,{},'POST',`deploylocal-finalize-${operationId}`);
   await db('client_invoices',{method:'POST',body:{client_account_id:account.id,project_id:projectId||null,stripe_invoice_id:finalized.id,description:String(description).trim(),amount_cents:amountCents,currency:'usd',status:finalized.status||'open',hosted_invoice_url:finalized.hosted_invoice_url,due_date:finalized.due_date?new Date(finalized.due_date*1000).toISOString().slice(0,10):null},prefer:'resolution=merge-duplicates,return=minimal'});
   return json(res,200,{ok:true,hostedInvoiceUrl:finalized.hosted_invoice_url});
  }catch(error){try{await stripe(`invoices/${invoice.id}`,{auto_advance:'false'},'POST',`deploylocal-stop-${operationId}`);}catch{}throw error;}
 }catch(error){return json(res,502,{error:'Invoice creation failed. Confirm Stripe and portal configuration before retrying.'});}
};
