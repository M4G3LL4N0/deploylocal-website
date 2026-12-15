const SUPABASE_URL=process.env.SUPABASE_URL||process.env.NEXT_PUBLIC_SUPABASE_URL;
const SUPABASE_ANON_KEY=process.env.SUPABASE_ANON_KEY||process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
const SERVICE_KEY=process.env.SUPABASE_SERVICE_ROLE_KEY;
async function staffFromRequest(req){const auth=String(req.headers.authorization||'');if(!auth.startsWith('Bearer ')||!SUPABASE_URL||!SUPABASE_ANON_KEY)return null;const r=await fetch(`${SUPABASE_URL}/auth/v1/user`,{headers:{apikey:SUPABASE_ANON_KEY,authorization:auth}});if(!r.ok)return null;const user=await r.json();let claims={};try{claims=JSON.parse(Buffer.from(auth.slice(7).split('.')[1],'base64url').toString('utf8'))}catch{}return user?.app_metadata?.role==='deploylocal_staff'&&claims.aal==='aal2'?user:null;}
async function db(path,{method='GET',body,prefer}={}){if(!SUPABASE_URL||!SERVICE_KEY)throw new Error('Server database credentials are not configured.');const r=await fetch(`${SUPABASE_URL}/rest/v1/${path}`,{method,headers:{apikey:SERVICE_KEY,authorization:`Bearer ${SERVICE_KEY}`,'content-type':'application/json',...(prefer?{prefer}:{})},...(body!==undefined?{body:JSON.stringify(body)}:{})});const t=await r.text();if(!r.ok)throw new Error(`Database request failed (${r.status}): ${t.slice(0,300)}`);return t?JSON.parse(t):null;}
function json(res,status,body){res.setHeader('Cache-Control','no-store');res.status(status).json(body)}
module.exports=async function handler(req,res){
  if(req.method!=='POST')return json(res,405,{error:'Method not allowed.'});
  const staff=await staffFromRequest(req).catch(()=>null);if(!staff)return json(res,403,{error:'Staff access required.'});
  if(!SUPABASE_URL||!SERVICE_KEY)return json(res,503,{error:'Client invitations are not configured yet.'});
  const email=String(req.body?.email||'').trim().toLowerCase();const displayName=String(req.body?.displayName||'').trim();
  if(!/^\S+@\S+\.\S+$/.test(email)||displayName.length>120)return json(res,400,{error:'Enter a valid email and a name under 120 characters.'});
  try{
    const url=`${SUPABASE_URL}/auth/v1/invite`;
    const invited=await fetch(url,{method:'POST',headers:{apikey:SERVICE_KEY,authorization:`Bearer ${SERVICE_KEY}`,'content-type':'application/json'},body:JSON.stringify({email,data:{display_name:displayName},redirect_to:`${(process.env.SITE_URL||'https://www.deploylocal.app').replace(/\/$/,'')}/portal/`})});
    const user=await invited.json();if(!invited.ok)return json(res,409,{error:user.msg||user.message||'Invitation could not be created. The address may already have an account.'});
    await db('client_accounts',{method:'POST',body:{auth_user_id:user.id,email,display_name:displayName},prefer:'return=minimal'});
    return json(res,200,{ok:true,message:'Invitation sent.'});
  }catch(error){return json(res,502,{error:'Invitation was not completed. Check the account and try again.'});}
};
