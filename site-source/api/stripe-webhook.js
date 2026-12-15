const SUPABASE_URL=process.env.SUPABASE_URL||process.env.NEXT_PUBLIC_SUPABASE_URL;
const SUPABASE_ANON_KEY=process.env.SUPABASE_ANON_KEY||process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
const SERVICE_KEY=process.env.SUPABASE_SERVICE_ROLE_KEY;
function json(res,status,body){res.setHeader('Cache-Control','no-store');res.status(status).json(body)}
const crypto=require('node:crypto');
module.exports.config={api:{bodyParser:false}};
async function rawBody(req){const chunks=[];for await(const chunk of req)chunks.push(Buffer.from(chunk));return Buffer.concat(chunks);}
function verifySignature(raw,header,secret){
 const parts=Object.fromEntries(String(header||'').split(',').map(x=>x.split('=')));
 const timestamp=Number(parts.t);if(!timestamp||Math.abs(Date.now()/1000-timestamp)>300)return false;
 const digest=crypto.createHmac('sha256',secret).update(`${timestamp}.`).update(raw).digest('hex');
 return (String(header).match(/(?:^|,)v1=([a-f0-9]+)/g)||[]).some(part=>{const candidate=part.split('=')[1];try{return crypto.timingSafeEqual(Buffer.from(candidate,'hex'),Buffer.from(digest,'hex'));}catch{return false;}});
}
module.exports=async function handler(req,res){
 if(req.method!=='POST')return json(res,405,{error:'Method not allowed.'});
 const secret=process.env.STRIPE_WEBHOOK_SECRET;if(!secret||!SERVICE_KEY||!SUPABASE_URL)return json(res,503,{error:'Webhook is not configured.'});
 const raw=await rawBody(req);if(!verifySignature(raw,req.headers['stripe-signature'],secret))return json(res,400,{error:'Invalid signature.'});
 try{
  const event=JSON.parse(raw.toString('utf8'));const invoice=event.data?.object;const mapping={'invoice.paid':'paid','invoice.payment_failed':'payment_failed','invoice.finalized':'open','invoice.voided':'void','invoice.marked_uncollectible':'uncollectible'};const status=mapping[event.type];
  if(status&&invoice?.id){const url=new URL('/rest/v1/client_invoices',SUPABASE_URL);url.searchParams.set('stripe_invoice_id',`eq.${invoice.id}`);const paid_at=status==='paid'?new Date((invoice.status_transitions?.paid_at||Date.now()/1000)*1000).toISOString():null;const response=await fetch(url,{method:'PATCH',headers:{apikey:SERVICE_KEY,authorization:`Bearer ${SERVICE_KEY}`,'content-type':'application/json',prefer:'return=minimal'},body:JSON.stringify({status,...(paid_at?{paid_at}:{})})});if(!response.ok)throw new Error('Could not update invoice status.');}
  return json(res,200,{received:true});
 }catch{return json(res,500,{error:'Webhook processing failed.'});}
};
