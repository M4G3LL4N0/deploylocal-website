
(() => {
  const $=(s,c=document)=>c.querySelector(s); const $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
  const CATALOG = [{"slug":"ridge-vase","name":"Ridge Vase","cat":"ceramics","catName":"Ceramics","collection":"Collected Living","material":"Stoneware","colors":["Terracotta","Chalk","Olive"],"price":4800,"new":true,"seasonal":false,"desc":"A sculptural vessel with a stepped shoulder and a matte, tactile surface. Hand-finished form study for a shelf, mantel, or table centre.","dims":"H 28 cm \u00d7 \u00d8 14 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-RV-TER","color":"Terracotta","size":"Standard","price":4800,"store":6,"depot":8},{"sku":"OF-RV-CHK","color":"Chalk","size":"Standard","price":4800,"store":3,"depot":4},{"sku":"OF-RV-OLV","color":"Olive","size":"Standard","price":5100,"store":0,"depot":2}]},{"slug":"fold-bowl-set","name":"Fold Bowl Set","cat":"ceramics","catName":"Ceramics","collection":"Everyday Table","material":"Stoneware","colors":["Oat","Graphite"],"price":6400,"new":true,"seasonal":false,"desc":"Three nesting bowls with a soft folded rim. A calm table set for breakfast, fruit, or keys by the door.","dims":"\u00d8 12 / 15 / 18 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-FB-OAT","color":"Oat","size":"Set of 3","price":6400,"store":4,"depot":6},{"sku":"OF-FB-GRA","color":"Graphite","size":"Set of 3","price":6600,"store":2,"depot":2}]},{"slug":"kiln-carafe","name":"Kiln Carafe","cat":"ceramics","catName":"Ceramics","collection":"Everyday Table","material":"Stoneware","colors":["Clay","Chalk"],"price":3600,"new":false,"seasonal":false,"desc":"A balanced everyday carafe for water or stems. Sits comfortably in the hand.","dims":"H 22 cm \u00d7 \u00d8 9 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-KC-CLA","color":"Clay","size":"1 L","price":3600,"store":8,"depot":10},{"sku":"OF-KC-CHK","color":"Chalk","size":"1 L","price":3600,"store":1,"depot":3}]},{"slug":"linen-throw","name":"Linen Throw","cat":"textiles","catName":"Textiles","collection":"Quiet Rooms","material":"Linen blend","colors":["Natural","Clay","Olive"],"price":8800,"new":false,"seasonal":true,"desc":"A washed, textured throw with a hand-knotted fringe. For sofa backs, reading chairs, and cool evenings.","dims":"130 \u00d7 180 cm (illustrative)","pack":"Folded wrap","variants":[{"sku":"OF-LT-NAT","color":"Natural","size":"Throw","price":8800,"store":5,"depot":5},{"sku":"OF-LT-CLA","color":"Clay","size":"Throw","price":8800,"store":2,"depot":3},{"sku":"OF-LT-OLV","color":"Olive","size":"Throw","price":9200,"store":0,"depot":1}]},{"slug":"woven-cushion","name":"Woven Cushion","cat":"textiles","catName":"Textiles","collection":"Quiet Rooms","material":"Cotton weave","colors":["Rust","Sand"],"price":5400,"new":true,"seasonal":false,"desc":"A dense woven cushion with a subtle rib and a hidden zip. Designed to soften a plain sofa.","dims":"50 \u00d7 50 cm (illustrative)","pack":"Recycled wrap","variants":[{"sku":"OF-WC-RUS","color":"Rust","size":"50 cm","price":5400,"store":7,"depot":4},{"sku":"OF-WC-SND","color":"Sand","size":"50 cm","price":5400,"store":3,"depot":6}]},{"slug":"column-lamp","name":"Column Lamp","cat":"lighting","catName":"Lighting","collection":"Light Studies","material":"Powder-coated steel","colors":["Chalk","Graphite"],"price":14800,"new":true,"seasonal":false,"desc":"A compact table lamp with a cylindrical shade and a warm pool of light. An approachable architectural silhouette.","dims":"H 34 cm \u00d7 \u00d8 18 cm (illustrative)","pack":"Protective carton","variants":[{"sku":"OF-CL-CHK","color":"Chalk","size":"Table","price":14800,"store":2,"depot":3},{"sku":"OF-CL-GRA","color":"Graphite","size":"Table","price":15200,"store":1,"depot":1}]},{"slug":"field-tote","name":"Field Tote","cat":"accessories","catName":"Accessories","collection":"Carry Goods","material":"Heavy canvas","colors":["Olive","Natural"],"price":6200,"new":false,"seasonal":false,"desc":"A structured everyday tote with a gusseted base, inner pocket, and quietly reinforced handles.","dims":"W 38 \u00d7 H 40 \u00d7 D 14 cm (illustrative)","pack":"Recycled wrap","variants":[{"sku":"OF-FT-OLV","color":"Olive","size":"Standard","price":6200,"store":9,"depot":6},{"sku":"OF-FT-NAT","color":"Natural","size":"Standard","price":6200,"store":4,"depot":4}]},{"slug":"brass-desk-tray","name":"Desk Tray","cat":"home-objects","catName":"Home Objects","collection":"Work Surface","material":"Brushed aluminum","colors":["Brass tone","Graphite"],"price":5200,"new":false,"seasonal":false,"desc":"A shallow catch-all tray for keys, pens, and small tools. Machined-edged with a soft felt base.","dims":"W 24 \u00d7 D 12 \u00d7 H 2 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-DT-BRS","color":"Brass tone","size":"Small","price":5200,"store":6,"depot":4},{"sku":"OF-DT-GRA","color":"Graphite","size":"Small","price":5200,"store":2,"depot":5}]},{"slug":"arc-bookends","name":"Arc Bookends","cat":"home-objects","catName":"Home Objects","collection":"Work Surface","material":"Cast metal","colors":["Graphite","Chalk"],"price":6800,"new":false,"seasonal":false,"desc":"A pair of weighted bookends with a simple arc profile. Grounded, quiet, and useful.","dims":"H 14 \u00d7 W 10 cm (illustrative)","pack":"Protective carton","variants":[{"sku":"OF-AB-GRA","color":"Graphite","size":"Pair","price":6800,"store":3,"depot":3},{"sku":"OF-AB-CHK","color":"Chalk","size":"Pair","price":6800,"store":1,"depot":2}]},{"slug":"field-notebook-set","name":"Field Notebook Set","cat":"stationery","catName":"Stationery","collection":"Paper Goods","material":"Recycled paper","colors":["Kraft","Charcoal"],"price":2400,"new":true,"seasonal":false,"desc":"Two slim notebooks \u2014 one ruled, one dot grid \u2014 with lay-flat binding and a sturdy cover.","dims":"A5 \u00b7 2 \u00d7 48 pages (illustrative)","pack":"Paper band","variants":[{"sku":"OF-NB-KRF","color":"Kraft","size":"Ruled + Dot","price":2400,"store":14,"depot":12},{"sku":"OF-NB-CHR","color":"Charcoal","size":"Ruled + Dot","price":2400,"store":5,"depot":8}]},{"slug":"letterpress-card-library","name":"Card Library","cat":"stationery","catName":"Stationery","collection":"Paper Goods","material":"Cotton paper","colors":["Cream","Mixed"],"price":1800,"new":false,"seasonal":false,"desc":"A boxed set of twelve blank cards with soft-tone envelopes for notes that deserve a stamp.","dims":"A6 \u00b7 12 cards (illustrative)","pack":"Boxed","variants":[{"sku":"OF-CL-CRM","color":"Cream","size":"12 cards","price":1800,"store":12,"depot":10},{"sku":"OF-CL-MIX","color":"Mixed","size":"12 cards","price":1800,"store":4,"depot":6}]},{"slug":"gather-vessel-trio","name":"Gather Vessel Trio","cat":"gifts","catName":"Gifts","collection":"Gift Edit","material":"Stoneware","colors":["Oat","Clay"],"price":4200,"new":false,"seasonal":true,"desc":"A small stoneware vessel concept with a lid \u2014 a calm gift for a new home, a table, or a desk.","dims":"H 9 cm \u00d7 \u00d8 10 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-GV-OAT","color":"Oat","size":"Small","price":4200,"store":5,"depot":5},{"sku":"OF-GV-CLA","color":"Clay","size":"Small","price":4200,"store":2,"depot":2}]}];
  const KEY='of_state_v1';
  const bySlug=s=>CATALOG.find(p=>p.slug===s); const bySku=sku=>{ for(const p of CATALOG){ const v=p.variants.find(x=>x.sku===sku); if(v) return {p,v}; } return null; };
  const money=c=>'$'+(c/100).toFixed(2);
  function baseInv(){ const o={}; for(const p of CATALOG) for(const v of p.variants) o[v.sku]={store:v.store,depot:v.depot}; return o; }
  function defState(){ return {cart:[],wishlist:[],orders:[],returns:[],support:[],loyalty:{points:0,redeemed:0},inventory:baseInv(),ledger:[],customer:{name:'Synthetic Customer A'},seq:1}; }
  function load(){ try{ const s=JSON.parse(localStorage.getItem(KEY)); if(s&&s.inventory&&s.loyalty) return s; }catch(e){} const s=defState(); save(s); return s; }
  function save(s){ try{ localStorage.setItem(KEY,JSON.stringify(s)); }catch(e){} }
  let S=load();
  function refresh(){ S=load(); }

  // ---- Procedural SVG product studies (original shapes per category) ----
  const COLORMAP={'Terracotta':'#b9623d','Chalk':'#eee7d9','Olive':'#6b7554','Oat':'#d9c8a9','Graphite':'#3b3b38','Clay':'#c47a5a','Natural':'#dccdb4','Rust':'#a8502f','Sand':'#d7c2a0','Brass tone':'#b08a55','Kraft':'#b89a74','Charcoal':'#3a3a37','Cream':'#efe6d2','Mixed':'#d9b396'};
  function col(c){ return COLORMAP[c]||'#c9b99f'; }
  function shapeFor(p,color){
    const c=col(color);
    if(p.cat==='ceramics'&&p.slug==='ridge-vase') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M62 26h36l6 22c26 16 34 42 28 68l-7 24c-9 30-34 44-45 44s-36-14-45-44l-7-24c-6-26 2-52 28-68z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M58 66c18 9 26 9 44 0" fill="none" stroke="#2c2b26" stroke-width="1.5" opacity=".5"/><ellipse cx="80" cy="28" rx="18" ry="4" fill="#2c2b26" opacity=".35"/></svg>`;
    if(p.cat==='ceramics'&&p.slug==='fold-bowl-set') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M24 110c0 34 24 54 56 54s56-20 56-54z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M44 80c0 26 18 42 36 42s36-16 36-42z" fill="${c}" opacity=".86" stroke="#2c2b26" stroke-width="2"/><path d="M62 54c0 18 10 28 18 28s18-10 18-28z" fill="${c}" opacity=".72" stroke="#2c2b26" stroke-width="2"/></svg>`;
    if(p.cat==='ceramics') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M66 36h28l10 32c20 18 22 42 12 68l-6 14c-10 22-22 28-30 28s-20-6-30-28l-6-14c-10-26-8-50 12-68z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M68 36c8 6 16 6 24 0" fill="none" stroke="#2c2b26" stroke-width="2"/></svg>`;
    if(p.cat==='textiles') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="28" y="30" width="104" height="140" rx="16" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M28 60h104M28 90h104M28 120h104M28 150h104" stroke="#2c2b26" stroke-width="1" opacity=".3"/><path d="M28 164c14 8 22-8 34 0s20-8 34 0 22-8 36 0" fill="none" stroke="#2c2b26" stroke-width="1.5" opacity=".5"/></svg>`;
    if(p.cat==='lighting') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M46 24h68l8 70H38z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><rect x="74" y="94" width="12" height="62" fill="#3b3b38"/><ellipse cx="80" cy="164" rx="40" ry="8" fill="#3b3b38"/><path d="M46 94h68" stroke="#2c2b26" stroke-width="2"/></svg>`;
    if(p.cat==='accessories') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M48 66c0-16 12-28 32-28s32 12 32 28" fill="none" stroke="#2c2b26" stroke-width="5"/><path d="M28 64h104l10 108H18z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M44 92c10 14 62 14 72 0" fill="none" stroke="#2c2b26" stroke-width="1.5" opacity=".4"/></svg>`;
    if(p.cat==='home-objects') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M26 128c20-56 88-56 108 0z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><rect x="20" y="128" width="120" height="22" rx="3" fill="${c}" stroke="#2c2b26" stroke-width="2"/><path d="M52 74c14-16 42-16 56 0" fill="none" stroke="#2c2b26" stroke-width="2" opacity=".5"/></svg>`;
    if(p.cat==='stationery') return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="44" y="28" width="76" height="144" fill="${c}" stroke="#2c2b26" stroke-width="2"/><rect x="36" y="38" width="76" height="144" fill="#fbf7ee" stroke="#2c2b26" stroke-width="2"/><path d="M52 66h44M52 84h44M52 102h30" stroke="#2c2b26" stroke-width="1.5" opacity=".45"/><rect x="84" y="128" width="16" height="30" fill="${c}"/></svg>`;
    return `<svg viewBox="0 0 160 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M44 120c0-28 16-44 36-44s36 16 36 44c0 20-12 40-36 40s-36-20-36-40z" fill="${c}" stroke="#2c2b26" stroke-width="2"/><rect x="62" y="58" width="36" height="20" rx="4" fill="${c}" stroke="#2c2b26" stroke-width="2"/></svg>`;
  }
  function thumbHTML(p,color){ const bg = p.cat==='ceramics' ? '#efe7da' : p.cat==='lighting' ? '#e7e4db' : p.cat==='textiles' ? '#ebe4d6' : p.cat==='stationery' ? '#f6f1e6' : '#eae5d8'; return `<div class="thumb" style="background:${bg}"><div class="shape">${shapeFor(p,color)}</div><span class="tag">${p.catName||''}</span></div>`; }
  window.OF = { CATALOG, money, col, shapeFor, thumbHTML };

  // header cart count
  function renderCartCount(){ const n=S.cart.reduce((a,l)=>a+l.qty,0); $$('.js-cart-count').forEach(el=>{ el.textContent=n; }); }
  const toggle=$('.nav-toggle'), nav=$('#site-nav'); if(toggle&&nav) toggle.addEventListener('click',()=>{ const o=toggle.getAttribute('aria-expanded')==='true'; toggle.setAttribute('aria-expanded',String(!o)); nav.classList.toggle('open',!o); });
  $$('.faq-q').forEach(btn=>btn.addEventListener('click',()=>{ const ex=btn.getAttribute('aria-expanded')==='true'; btn.setAttribute('aria-expanded',String(!ex)); const a=document.getElementById(btn.getAttribute('aria-controls')); if(a) a.hidden=ex; }));

  function toast(msg, ok=true){ let el=$('#of-toast'); if(!el){ el=document.createElement('div'); el.id='of-toast'; el.setAttribute('role','status'); el.style.cssText='position:fixed;left:50%;bottom:22px;transform:translateX(-50%);background:#26261f;color:#f5f1e8;padding:12px 18px;font-size:13px;z-index:9999;max-width:90vw;border:1px solid #555'; document.body.appendChild(el); } el.textContent=msg; el.style.display='block'; clearTimeout(window.__oft); window.__oft=setTimeout(()=>{el.style.display='none';},2600); }
  window.OF.toast=toast;
  function avail(sku,loc){ const inv=S.inventory[sku]||{store:0,depot:0}; return inv[loc]||0; }
  window.OF.avail=(sku,loc)=>{ refresh(); return avail(sku,loc); };
  function lineFromSku(sku,qty){ const r=bySku(sku); return {sku,qty,name:r.p.name,color:r.v.color,size:r.v.size,price:r.v.price,slug:r.p.slug}; }
  function saveAndRender(s){ save(s); S=s; renderCartCount(); }
  window.OF.addToCart=(sku,qty=1)=>{ refresh(); const r=bySku(sku); if(!r) return false; const q=Math.max(1,Math.min(9,Number(qty)||1)); if(avail(sku,'store')+avail(sku,'depot')<q){ toast('That variant is currently unavailable (demo stock).',false); return false; } const found=S.cart.find(l=>l.sku===sku); const inCart=found?found.qty:0; if(avail(sku,'store')+avail(sku,'depot')<inCart+q){ toast('Not enough demo stock for that quantity.',false); return false; } if(found) found.qty+=q; else S.cart.push({sku,qty:q}); saveAndRender(S); toast('Added to cart (demo).'); return true; };
  window.OF.toggleWish=(sku)=>{ refresh(); const i=S.wishlist.indexOf(sku); if(i>=0) S.wishlist.splice(i,1); else S.wishlist.push(sku); saveAndRender(S); toast(i>=0?'Removed from wishlist.':'Saved to wishlist (demo).'); return i<0; };
  window.OF.inWish=(sku)=>{ refresh(); return S.wishlist.includes(sku); };
  window.OF.state=()=>{ refresh(); return S; };
  window.OF.saveState=(s)=>{ saveAndRender(s); };
  window.OF.resetAll=()=>{ localStorage.removeItem(KEY); S=load(); renderCartCount(); };
  window.OF.bySku=bySku; window.OF.bySlug=bySlug; window.OF.lineFromSku=lineFromSku;
  const addToCart=(...a)=>window.OF.addToCart(...a); const toggleWish=(...a)=>window.OF.toggleWish(...a); const resetAll=()=>window.OF.resetAll();

  // ---- Shop / collection filtering ----
  const shopGrid=$('#shop-grid');
  if(shopGrid){
    const preset = shopGrid.dataset.cat || '';
    const q=$('#f-q'), cat=$('#f-cat'), price=$('#f-price'), mat=$('#f-material'), colorSel=$('#f-color'), sort=$('#f-sort'), availSel=$('#f-avail'), countEl=$('#shop-count');
    if(cat && preset) cat.value=preset;
    if(cat && !preset && new URLSearchParams(location.search).get('cat')) cat.value=new URLSearchParams(location.search).get('cat');
    if(q && new URLSearchParams(location.search).get('q')) q.value=new URLSearchParams(location.search).get('q');
    const mats=[...new Set(CATALOG.flatMap(p=>p.material))]; const cols=[...new Set(CATALOG.flatMap(p=>p.colors))];
    if(mat && mat.options.length<=1){ mats.forEach(m=>{const o=document.createElement('option');o.value=m;o.textContent=m;mat.appendChild(o);}); }
    if(colorSel && colorSel.options.length<=1){ cols.forEach(c=>{const o=document.createElement('option');o.value=c;o.textContent=c;colorSel.appendChild(o);}); }
    function render(){
      const text=(q?.value||'').toLowerCase().trim(), catv=cat?.value||'', pv=price?.value||'', matv=mat?.value||'', colv=colorSel?.value||'', sv=sort?.value||'featured', av=availSel?.value||'';
      let list=CATALOG.filter(p=>{
        if(catv && p.cat!==catv) return false;
        if(text && !(p.name+' '+p.catName+' '+p.material+' '+p.desc+' '+p.colors.join(' ')).toLowerCase().includes(text)) return false;
        if(matv && p.material!==matv) return false;
        if(colv && !p.colors.includes(colv)) return false;
        if(pv){ const min=p.variants[0].price; if(pv==='under5000'&&min>=5000) return false; if(pv==='5000to10000'&&(min<5000||min>10000)) return false; if(pv==='over10000'&&min<=10000) return false; }
        if(av==='instore'){ if(!p.variants.some(v=>avail(v.sku,'store')>0)) return false; }
        return true;
      });
      if(sv==='price-asc') list.sort((a,b)=>a.variants[0].price-b.variants[0].price);
      if(sv==='price-desc') list.sort((a,b)=>b.variants[0].price-a.variants[0].price);
      if(sv==='name') list.sort((a,b)=>a.name.localeCompare(b.name));
      if(countEl) countEl.textContent=list.length+' product'+(list.length===1?'':'s');
      if(!list.length){ shopGrid.innerHTML='<div class="card" style="grid-column:1/-1"><h3>No products match those filters.</h3><p>Try clearing a filter or browsing all products. This is a fictional catalog.</p><div class="btn-row"><button class="btn" id="shop-clear" type="button">Reset filters</button></div></div>'; const cl=$('#shop-clear'); if(cl) cl.addEventListener('click',reset); return; }
      shopGrid.innerHTML=list.map(p=>{ const v=p.variants[0]; return `<a class="product-card" href="/examples/retail/products/${p.slug}/" data-slug="${p.slug}">${thumbHTML(p,v.color)}<h3>${p.name}</h3><p class="pc-meta">${p.material} · ${p.colors.join(' / ')}</p><div class="pc-price">${money(v.price)}</div></a>`; }).join('');
    }
    function reset(){ if(q)q.value=''; if(cat&&!preset)cat.value=''; if(price)price.value=''; if(mat)mat.value=''; if(colorSel)colorSel.value=''; if(availSel)availSel.value=''; if(sort)sort.value='featured'; render(); }
    [q,cat,price,mat,colorSel,sort,availSel].forEach(el=>{ if(el) el.addEventListener('input',render); if(el) el.addEventListener('change',render); });
    const rb=$('#shop-reset'); if(rb) rb.addEventListener('click',reset);
    render();
  }

  // ---- Product detail ----
  const pp=$('#product-page');
  if(pp){
    const slug=pp.dataset.slug; const p=bySlug(slug); let vsel=p.variants[0].sku;
    const visual=$('#pd-visual'), meta=$('#pd-meta'), priceEl=$('#pd-price'), stockEl=$('#pd-stock'), heading=$('#pd-title'), skuEl=$('#pd-sku');
    const qty=$('#pd-qty'), addBtn=$('#pd-add'), wishBtn=$('#pd-wish'), cmpBtn=$('#pd-compare'), msg=$('#pd-msg');
    function render(){
      const r=bySku(vsel); const v=r.v;
      if(heading) heading.textContent=p.name;
      if(visual) visual.innerHTML=shapeFor(p,v.color);
      if(priceEl) priceEl.textContent=money(v.price);
      if(skuEl) skuEl.textContent=v.sku;
      if(meta) meta.textContent=`${p.material} · ${p.colors.join(' / ')} · ${p.collection}`;
      const st=avail(v.sku,'store'), dp=avail(v.sku,'depot');
      if(stockEl) stockEl.innerHTML = (st+dp>0) ? `<span class="pill ok">In demo stock</span> <span class="meta">Store: ${st} · Depot: ${dp}</span>` : `<span class="pill hold">Unavailable (demo)</span>`;
      $$('.swatch',pp).forEach(b=>{ const active=b.dataset.sku===vsel; b.setAttribute('aria-pressed',String(active)); });
      if(addBtn) addBtn.disabled = (st+dp<=0);
      if(wishBtn) wishBtn.textContent = S.wishlist.includes(v.sku) ? '♥ Saved' : '♡ Wishlist';
      if(cmpBtn) cmpBtn.textContent = (S.compare||[]).includes(p.slug) ? '✓ Comparing' : 'Compare';
    }
    $$('.swatch',pp).forEach(b=>b.addEventListener('click',()=>{ vsel=b.dataset.sku; render(); }));
    if(addBtn) addBtn.addEventListener('click',()=>{ const r=bySku(vsel); if(addToCart(vsel, qty?qty.value:1)){ if(msg){msg.className='status-msg show ok';msg.textContent=`Added ${r.p.name} (${r.v.color}) to cart (demo).`;} } else { if(msg){msg.className='status-msg show error';msg.textContent='Unavailable variant — cannot add to cart.';} } });
    if(wishBtn) wishBtn.addEventListener('click',()=>{ toggleWish(vsel); render(); });
    if(cmpBtn) cmpBtn.addEventListener('click',()=>{ S.compare=S.compare||[]; const i=S.compare.indexOf(p.slug); if(i>=0) S.compare.splice(i,1); else { if(S.compare.length>=3) S.compare.shift(); S.compare.push(p.slug); } saveAndRender(S); render(); });
    render();
  }

  // ---- Cart page ----
  const cartEl=$('#cart-app');
  function cartTotals(){ const sub=S.cart.reduce((a,l)=>{ const r=bySku(l.sku); return a+(r?r.v.price*l.qty:0); },0); const disc = sub>=10000 ? Math.round(sub*0.10) : 0; return {sub,disc,total:sub-disc}; }
  window.OF.cartTotals=cartTotals;
  function renderCart(){
    if(!cartEl) return; const lines=$('#cart-lines'), empty=$('#cart-empty'), totals=$('#cart-totals');
    if(!S.cart.length){ if(lines) lines.innerHTML=''; if(empty) empty.hidden=false; if(totals) totals.innerHTML=''; return; }
    if(empty) empty.hidden=true;
    lines.innerHTML = S.cart.map(l=>{ const r=bySku(l.sku); if(!r) return ''; const p=r.p, v=r.v; return `<div class="cart-line" data-sku="${l.sku}"><div class="ci">${shapeFor(p,v.color)}</div><div><a href="/examples/retail/products/${p.slug}/" style="font-family:var(--display);font-size:1.25rem;text-decoration:none">${p.name}</a><div class="meta">${v.color} · ${v.size} · ${v.sku}</div><div class="meta">${money(v.price)} each</div></div><div style="display:flex;gap:6px;align-items:center"><button class="btn js-cart-dec" type="button" aria-label="Decrease quantity" style="padding:6px 10px;min-height:36px">−</button><span aria-live="polite">${l.qty}</span><button class="btn js-cart-inc" type="button" aria-label="Increase quantity" style="padding:6px 10px;min-height:36px">+</button></div><div style="text-align:right"><strong>${money(v.price*l.qty)}</strong><br><button class="btn js-cart-remove" type="button" style="padding:5px 8px;min-height:30px;font-size:10px;margin-top:6px">Remove</button></div></div>`; }).join('');
    const t=cartTotals();
    if(totals) totals.innerHTML=`<dl class="kv"><dt>Subtotal</dt><dd>${money(t.sub)}</dd><dt>Illustrative discount${t.disc?' (10% over $100)':''}</dt><dd>${t.disc?'−'+money(t.disc):'$0.00'}</dd><dt><strong>Estimated total</strong></dt><dd><strong>${money(t.total)}</strong></dd></dl><p class="note">Example pricing only. Discount is illustrative; delivery fee shown at checkout. No real payment.</p>`;
    lines.querySelectorAll('.js-cart-inc').forEach(b=>b.addEventListener('click',()=>{ const sku=b.closest('.cart-line').dataset.sku; const l=S.cart.find(x=>x.sku===sku); const r=bySku(sku); if(l.qty<9 && avail(sku,'store')+avail(sku,'depot')>=l.qty+1){ l.qty++; saveAndRender(S); renderCart(); } else toast('Demo stock limit reached.',false); }));
    lines.querySelectorAll('.js-cart-dec').forEach(b=>b.addEventListener('click',()=>{ const sku=b.closest('.cart-line').dataset.sku; const l=S.cart.find(x=>x.sku===sku); if(l){ if(l.qty<=1) S.cart=S.cart.filter(x=>x.sku!==sku); else l.qty--; saveAndRender(S); renderCart(); } }));
    lines.querySelectorAll('.js-cart-remove').forEach(b=>b.addEventListener('click',()=>{ const sku=b.closest('.cart-line').dataset.sku; S.cart=S.cart.filter(x=>x.sku!==sku); saveAndRender(S); renderCart(); }));
  }
  if(cartEl){ renderCart(); const cr=$('#cart-reset'); if(cr) cr.addEventListener('click',()=>{ S.cart=[]; saveAndRender(S); renderCart(); }); }
  window.OF.refreshCart=()=>{ refresh(); renderCart(); };

  // ---- Wishlist page ----
  const wishEl=$('#wishlist-app');
  if(wishEl){ function rw(){ refresh(); const grid=$('#wish-grid'); const skus=S.wishlist; if(!skus.length){ grid.innerHTML='<div class="card" style="grid-column:1/-1"><h3>Your wishlist is empty.</h3><p>Save variants from any product page to keep them here (local demo).</p></div>'; return; } grid.innerHTML=skus.map(sku=>{ const r=bySku(sku); if(!r) return ''; const {p,v}=r; return `<div class="product-card"><a href="/examples/retail/products/${p.slug}/" style="text-decoration:none;color:inherit">${thumbHTML(p,v.color)}<h3>${p.name}</h3></a><p class="pc-meta">${v.color} · ${v.size} · ${money(v.price)}</p><p class="meta">${avail(v.sku,'store')+avail(v.sku,'depot')>0?'In demo stock':'Unavailable'}</p><div class="btn-row" style="margin-top:10px"><button class="btn btn-fill js-w-add" type="button" data-sku="${v.sku}">Add to cart</button><button class="btn js-w-rm" type="button" data-sku="${v.sku}">Remove</button></div></div>`; }).join(''); grid.querySelectorAll('.js-w-add').forEach(b=>b.addEventListener('click',()=>{ addToCart(b.dataset.sku,1); })); grid.querySelectorAll('.js-w-rm').forEach(b=>b.addEventListener('click',()=>{ toggleWish(b.dataset.sku); rw(); })); } rw(); }

  // ---- Checkout ----
  const co=$('#checkout-app');
  function orderTotals(method,useLoyalty){
    const t=cartTotals(); const fee = method==='delivery' ? 1200 : 0; const loy = (useLoyalty && S.loyalty.points>=100) ? 500 : 0; return {sub:t.sub, disc:t.disc, fee, loy, total:Math.max(0,t.sub-t.disc+fee-loy)};
  }
  function renderCheckout(){
    if(!co) return; refresh();
    const lines=$('#co-lines'), method=$('#co-method')?.value||'pickup', useLoyalty=$('#co-loyalty')?.checked||false;
    if(!S.cart.length){ if(lines) lines.innerHTML='<p class="meta">Your cart is empty.</p>'; if($('#co-confirm')) $('#co-confirm').disabled=true; }
    else { if(lines) lines.innerHTML='<ul class="list-line">'+S.cart.map(l=>{ const r=bySku(l.sku); return `<li><span>${r.p.name} · ${r.v.color} · ${r.v.size} × ${l.qty}</span><span>${money(r.v.price*l.qty)}</span></li>`; }).join('')+'</ul>'; if($('#co-confirm')) $('#co-confirm').disabled=false; }
    const t=orderTotals(method,useLoyalty);
    const out=$('#co-totals');
    if(out) out.innerHTML=`<dl class="kv"><dt>Subtotal</dt><dd>${money(t.sub)}</dd><dt>Discount</dt><dd>${t.disc?'−'+money(t.disc):'$0.00'}</dd><dt>${method==='pickup'?'Store pickup':'Example delivery fee'}</dt><dd>${t.fee?money(t.fee):'$0.00'}</dd><dt>Loyalty redemption</dt><dd>${t.loy?'−'+money(t.loy):'$0.00'}</dd><dt><strong>Total (demo)</strong></dt><dd><strong>${money(t.total)}</strong></dd></dl><p class="note">No real payment, address, or customer identity collected. Predefined synthetic customer only.</p>`;
    const loyNote=$('#co-loyalty-note'); if(loyNote) loyNote.textContent = S.loyalty.points>=100 ? `Loyalty balance: ${S.loyalty.points} points. Redeem 100 points for $5 off this order (demo).` : `Loyalty balance: ${S.loyalty.points} points. Earn 1 point per $1 on completed orders; 100 points = $5 off.`;
    const loy=$('#co-loyalty'); if(loy) loy.disabled = S.loyalty.points<100;
  }
  if(co){
    const method=$('#co-method'), loy=$('#co-loyalty'), confirm=$('#co-confirm'), msg=$('#co-msg');
    if(method) method.addEventListener('change',renderCheckout); if(loy) loy.addEventListener('change',renderCheckout);
    let processing=false;
    if(confirm) confirm.addEventListener('click',()=>{ if(processing) return; refresh();
      if(!S.cart.length){ msg.className='status-msg show error'; msg.textContent='Your cart is empty.'; return; }
      const m=method.value; const loc = m==='pickup'?'store':'depot';
      // revalidate all lines against current synthetic stock
      for(const l of S.cart){ if(avail(l.sku,loc) < l.qty){ msg.className='status-msg show error'; msg.textContent=`Stock changed: ${l.name} (${l.color}) no longer has enough available for ${m}. Please update cart.`; return; } }
      const useLoy = loy && loy.checked && S.loyalty.points>=100;
      const t=orderTotals(m,useLoy);
      processing=true; confirm.disabled=true;
      const id='OF-'+(1000+Math.floor(Math.random()*9000));
      const o={id, createdAt:new Date().toISOString(), method:m, loc, status:'New', lines:S.cart.map(l=>{ const r=bySku(l.sku); return {sku:l.sku, name:r.p.name, color:r.v.color, size:r.v.size, qty:l.qty, price:r.v.price, slug:r.p.slug}; }), subtotal:t.sub, discount:t.disc, fee:t.fee, loyaltyDiscount:t.loy, total:t.total, pickupCode:m==='pickup'?'PU-'+Math.floor(100+Math.random()*900):null};
      // reserve (decrement available)
      for(const l of o.lines){ S.inventory[l.sku][loc]-=l.qty; }
      if(useLoy){ S.loyalty.points-=100; S.loyalty.redeemed+=1; o.loyaltyRedeemed=true; }
      S.orders.unshift(o); S.cart=[];
      saveAndRender(S); renderCheckout();
      if(msg){ msg.className='status-msg show ok'; msg.innerHTML=`<strong>Order ${id} created (synthetic demo).</strong> Status: ${o.status}. ${m==='pickup'?'Pickup reservation requested — store preparation required before collection. Pickup code '+o.pickupCode+'.':'Example delivery will be dispatched by the fictional team.'} No real order or payment was created.`; }
      const conf=$('#co-confirmation'); if(conf){ conf.hidden=false; conf.innerHTML=`<h3>Order ${id}</h3><p>Total (demo): ${money(o.total)} · ${m==='pickup'?'Store pickup':'Example delivery'} · Status: ${o.status}</p><div class="btn-row"><a class="btn btn-fill" href="/examples/retail/orders/">View order history</a><a class="btn" href="/examples/retail/shop/">Continue shopping</a></div>`; }
      setTimeout(()=>{processing=false;},400);
    });
    renderCheckout();
  }

  // ---- Account / orders / pickup / returns / support ----
  function wireAccount(){
    refresh();
    const bal=$('#acc-loyalty'); if(bal) bal.innerHTML=`<div class="result-grid"><div class="result"><span class="rlabel">Loyalty points</span><span class="rval">${S.loyalty.points}</span></div><div class="result"><span class="rlabel">Redemptions (demo)</span><span class="rval">${S.loyalty.redeemed}</span></div></div><p class="note">1 point per $1 on completed orders. 100 points = $5 off at checkout. Redemptions can only be used once. No real loyalty account.</p>`;
    const ordersOut=$('#acc-orders'); const pick=$('#pickup-out');
    if(ordersOut){ ordersOut.innerHTML = S.orders.length ? '<div class="table-wrap"><table><thead><tr><th>Order</th><th>Date</th><th>Method</th><th>Total</th><th>Status</th><th>Actions</th></tr></thead><tbody>'+S.orders.map(o=>`<tr><td>${o.id}</td><td>${o.createdAt.slice(0,10)}</td><td>${o.method==='pickup'?'Pickup':'Delivery'}</td><td>${money(o.total)}</td><td><span class="pill ${o.status==='Completed'?'ok':o.status==='Cancelled'?'hold':'warn'}">${o.status}</span>${o.loyaltyRedeemed?' <span class="meta">loyalty used</span>':''}</td><td>${o.status==='Completed'?`<button class="btn js-return-req" type="button" data-id="${o.id}" style="padding:5px 8px;min-height:30px;font-size:10px">Request return</button>`:(['New','Preparing','Ready for pickup','Dispatched'].includes(o.status)?`<button class="btn js-order-cancel" type="button" data-id="${o.id}" style="padding:5px 8px;min-height:30px;font-size:10px">Cancel order</button>`:'')}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No orders yet. Place a demo order from the cart.</p>'; }
    if(ordersOut){ ordersOut.querySelectorAll('.js-order-cancel').forEach(b=>b.addEventListener('click',()=>{ cancelOrder(b.dataset.id); wireAccount(); })); ordersOut.querySelectorAll('.js-return-req').forEach(b=>b.addEventListener('click',()=>{ requestReturn(b.dataset.id); wireAccount(); })); }
    if(pick){ const pk=S.orders.filter(o=>o.method==='pickup'); pick.innerHTML = pk.length ? pk.map(o=>`<div class="card" style="margin-bottom:14px"><h3>${o.id} <span class="pill ${o.status==='Completed'?'ok':o.status==='Cancelled'?'hold':'warn'}">${o.status}</span></h3><p class="meta">Pickup code: <strong>${o.pickupCode||'—'}</strong> · Fictional store: Object & Field — 14 Alder Lane</p><p>${o.status==='New'?'Pickup request recorded. The fictional store team must prepare the order before it is ready.':o.status==='Preparing'?'The fictional team is preparing your order.':'Ready for collection when status is Ready for pickup.'}</p></div>`).join('') : '<p class="meta">No pickup orders yet. Choose Store pickup at checkout.</p>'; }
    const retOut=$('#acc-returns'); if(retOut){ retOut.innerHTML = S.returns.length ? '<div class="table-wrap"><table><thead><tr><th>Return</th><th>Order</th><th>SKU</th><th>Status</th></tr></thead><tbody>'+S.returns.map(r=>`<tr><td>${r.id}</td><td>${r.orderId}</td><td>${r.sku}</td><td><span class="pill ${r.status==='Declined'?'hold':r.status==='Closed (restocked)'||r.status==='Closed (not restocked)'?'ok':'warn'}">${r.status}</span></td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No return requests.</p>'; }
    const supOut=$('#acc-support'); if(supOut){ supOut.innerHTML = S.support.length ? '<ul class="list-line">'+S.support.map(r=>`<li><span>${r.msg}</span><span class="pill">${r.status}</span></li>`).join('')+'</ul>' : '<p class="meta">No support requests.</p>'; }
    $$('.js-reset-all').forEach(b=>b.addEventListener('click',()=>{ if(confirm('Reset all local demo data? This clears cart, orders, inventory changes, loyalty, wishlist.')){ resetAll(); location.reload(); } }));
    const supForm=$('#support-form'); if(supForm && !supForm.dataset.wired){ supForm.dataset.wired='1'; supForm.addEventListener('submit',e=>{ e.preventDefault(); const inp=$('#support-msg'); const val=(inp.value||'').trim(); if(!val) return; S.support.unshift({id:'SP-'+Math.floor(100+Math.random()*900), msg:val.slice(0,160), status:'Received (demo)'}); saveAndRender(S); inp.value=''; wireAccount(); }); }
    const retForm=$('#return-page-form'); if(retForm && !retForm.dataset.wired){ retForm.dataset.wired='1'; retForm.addEventListener('submit',e=>{ e.preventDefault(); const oid=$('#rp-order').value; const sku=$('#rp-sku').value; const reason=$('#rp-reason').value; if(!oid||!sku) return; createReturn(oid,sku,reason); wireAccount(); $('#rp-msg').className='status-msg show ok'; $('#rp-msg').textContent='Return request submitted for human review (demo).'; }); }
  }
  function cancelOrder(id){ refresh(); const o=S.orders.find(x=>x.id===id); if(!o) return; if(!['New','Preparing','Ready for pickup','Dispatched'].includes(o.status)){ toast('This order cannot be cancelled in its current state.',false); return; } for(const l of o.lines){ S.inventory[l.sku][o.loc]+=l.qty; S.ledger.push({t:new Date().toISOString(),sku:l.sku,loc:o.loc,delta:l.qty,reason:'Cancel '+o.id}); } o.status='Cancelled'; saveAndRender(S); toast('Order cancelled; reserved demo stock released.',true); }
  window.OF.cancelOrder=cancelOrder;
  function requestReturn(orderId,sku,reason){ refresh(); const o=S.orders.find(x=>x.id===orderId); if(!o||o.status!=='Completed') return; const useSku = sku || (o.lines[0]&&o.lines[0].sku); const line=o.lines.find(l=>l.sku===useSku); if(!line) return; if(S.returns.some(r=>r.orderId===orderId&&r.sku===useSku&&r.status==='Requested')) return; S.returns.unshift({id:'RT-'+Math.floor(100+Math.random()*900), orderId, sku:useSku, qty:1, reason:reason||'Changed mind (demo)', status:'Requested'}); saveAndRender(S); }
  function createReturn(orderId,sku,reason){ const o=S.orders.find(x=>x.id===orderId); if(!o||o.status!=='Completed') return; S.returns.unshift({id:'RT-'+Math.floor(100+Math.random()*900), orderId, sku, qty:1, reason:reason||'Changed mind (demo)', status:'Requested'}); saveAndRender(S); }
  if($('#account-app')||$('#orders-app')||$('#pickup-app')||$('#returns-page')) wireAccount();

  // ---- Compare ----
  const cmp=$('#compare-app');
  if(cmp){
    const a=$('#cmp-a'), b=$('#cmp-b'), out=$('#cmp-out');
    CATALOG.forEach(p=>{ [a,b].forEach(sel=>{ const o=document.createElement('option'); o.value=p.slug; o.textContent=p.name; sel.appendChild(o); }); });
    const saved=S.compare||[]; if(saved[0]) a.value=saved[0]; if(saved[1]) b.value=saved[1]; else if(saved[0]){ b.value=CATALOG.find(p=>p.slug!==saved[0])?.slug||CATALOG[1].slug; }
    function rc(){ refresh(); const pa=bySlug(a.value), pb=bySlug(b.value); const row=(label,fa,fb)=>`<tr><th>${label}</th><td>${fa}</td><td>${fb}</td></tr>`; out.innerHTML=`<div class="table-wrap"><table><thead><tr><th>Attribute</th><th>${pa.name}</th><th>${pb.name}</th></tr></thead><tbody>${row('Visual',shapeFor(pa,pa.variants[0].color),shapeFor(pb,pb.variants[0].color))}${row('Category',pa.catName,pb.catName)}${row('Collection',pa.collection,pb.collection)}${row('Material',pa.material,pb.material)}${row('Colors',pa.colors.join(', '),pb.colors.join(', '))}${row('Price from',money(pa.variants[0].price),money(pb.variants[0].price))}${row('Illustrative stock',pa.variants.map(v=>v.color+': '+(avail(v.sku,'store')+avail(v.sku,'depot'))).join(' · '),pb.variants.map(v=>v.color+': '+(avail(v.sku,'store')+avail(v.sku,'depot'))).join(' · '))}${row('Dimensions',pa.dims,pb.dims)}${row('Care/maintenance (general)',pa.cat==='ceramics'?'Dust with a soft cloth; hand wash where appropriate.':pa.cat==='textiles'?'Shake out, spot clean or gentle wash per care label concept.':pa.cat==='lighting'?'Wipe with a dry cloth; use compatible bulb concept only.':'Wipe clean; keep dry.' ,pb.cat==='ceramics'?'Dust with a soft cloth; hand wash where appropriate.':pb.cat==='textiles'?'Shake out, spot clean or gentle wash per care label concept.':pb.cat==='lighting'?'Wipe with a dry cloth; use compatible bulb concept only.':'Wipe clean; keep dry.')}</tbody></table></div><p class="note">Illustrative comparison only. No tested performance ratings or certifications. Actual product specs require manufacturer documentation; this is fictional.</p>`; }
    [a,b].forEach(el=>el.addEventListener('change',rc)); rc();
  }

  // ---- Gift finder ----
  const gf=$('#gift-finder');
  if(gf){
    const out=$('#gf-out');
    function rg(){ refresh(); const budget=$('#gf-budget').value, catv=$('#gf-cat').value, colv=$('#gf-color').value, matv=$('#gf-material').value, occ=$('#gf-occasion').value;
      let list=CATALOG.filter(p=>{ if(catv&&p.cat!==catv) return false; if(colv&&!p.colors.includes(colv)) return false; if(matv&&p.material!==matv) return false; if(budget!=='any'){ const max=Number(budget); if(!p.variants.some(v=>v.price<=max)) return false; } return true; });
      if(occ==='housewarming') list.sort((a,b)=>(a.cat==='ceramics'?0:1)-(b.cat==='ceramics'?0:1));
      if(occ==='thank-you') list.sort((a,b)=>(a.variants[0].price)-(b.variants[0].price));
      if(!list.length){ out.innerHTML='<div class="card"><h3>No gifts match yet.</h3><p>Try widening the budget or choosing “Any”. Deterministic demo matching — no AI or personal inference.</p></div>'; return; }
      out.innerHTML='<p class="meta" style="margin-bottom:12px">'+list.length+' fiction'+(list.length===1?'al product':'al products')+' match. Deterministic discovery — no AI recommendations.</p><div class="product-grid">'+list.map(p=>{ const v=p.variants.find(x=>avail(x.sku,'store')+avail(x.sku,'depot')>0)||p.variants[0]; return `<div class="product-card"><a href="/examples/retail/products/${p.slug}/" style="text-decoration:none;color:inherit">${thumbHTML(p,v.color)}<h3>${p.name}</h3></a><p class="pc-meta">${p.material} · from ${money(p.variants[0].price)}</p><div class="btn-row" style="margin-top:8px"><button class="btn btn-fill js-gf-add" type="button" data-sku="${v.sku}" style="padding:8px 10px;min-height:36px;font-size:10px" ${avail(v.sku,'store')+avail(v.sku,'depot')>0?'':'disabled'}>Add ${v.color}</button><button class="btn js-gf-wish" type="button" data-sku="${v.sku}" style="padding:8px 10px;min-height:36px;font-size:10px">♡ Save</button></div></div>`; }).join('')+'</div>';
      out.querySelectorAll('.js-gf-add').forEach(b=>b.addEventListener('click',()=>addToCart(b.dataset.sku,1)));
      out.querySelectorAll('.js-gf-wish').forEach(b=>b.addEventListener('click',()=>toggleWish(b.dataset.sku)));
    }
    ['gf-budget','gf-cat','gf-color','gf-material','gf-occasion'].forEach(id=>{ const el=$('#'+id); if(el) el.addEventListener('change',rg); });
    rg();
  }

  // ---- Operations: inventory / fulfillment / dashboard ----
  const ACTIVE=['New','Preparing','Ready for pickup','Dispatched'];
  function reservedFor(sku){ return S.orders.filter(o=>ACTIVE.includes(o.status)).reduce((a,o)=>a+o.lines.filter(l=>l.sku===sku).reduce((x,l)=>x+l.qty,0),0); }
  function wireInventory(){
    refresh(); const app=$('#inventory-app'); if(!app) return;
    const tb=$('#inv-body');
    tb.innerHTML = CATALOG.flatMap(p=>p.variants.map(v=>{ const inv=S.inventory[v.sku]||{store:0,depot:0}; const res=reservedFor(v.sku); return `<tr><td><strong>${p.name}</strong><div class="meta">${v.color} · ${v.size}</div></td><td>${v.sku}</td><td>${inv.store}</td><td>${inv.depot}</td><td>${res}</td><td>${inv.store+inv.depot}</td><td>${(inv.store+inv.depot)<=2?'<span class="pill hold">Low</span>':'<span class="pill ok">OK</span>'}</td></tr>`; })).join('');
    const l=$('#inv-ledger'); if(l) l.innerHTML = S.ledger.length ? '<div class="table-wrap"><table><thead><tr><th>Time</th><th>SKU</th><th>Location</th><th>Delta</th><th>Reason</th></tr></thead><tbody>'+S.ledger.slice(0,20).map(x=>`<tr><td>${x.t.slice(11,19)}</td><td>${x.sku}</td><td>${x.loc}</td><td>${x.delta>0?'+':''}${x.delta}</td><td>${x.reason}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No ledger entries yet.</p>';
    const sel=$('#adj-sku'); if(sel && !sel.options.length){ CATALOG.forEach(p=>p.variants.forEach(v=>{ const o=document.createElement('option'); o.value=v.sku; o.textContent=`${p.name} — ${v.color} (${v.sku})`; sel.appendChild(o); })); }
  }
  const invForm=$('#inv-form');
  if(invForm){ invForm.addEventListener('submit',e=>{ e.preventDefault(); refresh(); const sku=$('#adj-sku').value, loc=$('#adj-loc').value, delta=Number($('#adj-delta').value), reason=($('#adj-reason').value||'Manual adjustment'); if(!delta||isNaN(delta)) return; const cur=S.inventory[sku][loc]; if(cur+delta<0){ toast('Adjustment would make stock negative — not allowed.',false); return; } S.inventory[sku][loc]=cur+delta; S.ledger.unshift({t:new Date().toISOString(),sku,loc,delta,reason}); saveAndRender(S); wireInventory(); }); }
  function transitionOrder(id,action){
    refresh(); const o=S.orders.find(x=>x.id===id); if(!o) return;
    if(action==='prepare'){ if(o.status!=='New') return; o.status='Preparing'; }
    else if(action==='ready'){ if(o.status!=='Preparing') return; o.status=o.method==='pickup'?'Ready for pickup':'Dispatched'; }
    else if(action==='complete'){ if(!['Ready for pickup','Dispatched'].includes(o.status)) return; o.status='Completed'; if(!o.loyaltyAwarded){ o.loyaltyAwarded=true; S.loyalty.points += Math.floor(o.total/100); } }
    else if(action==='cancel'){ if(!ACTIVE.includes(o.status)) return; for(const l of o.lines){ S.inventory[l.sku][o.loc]+=l.qty; S.ledger.unshift({t:new Date().toISOString(),sku:l.sku,loc:o.loc,delta:l.qty,reason:'Cancel '+o.id}); } o.status='Cancelled'; }
    else return;
    saveAndRender(S); toast('Order '+id+' updated (demo).',true);
  }
  function wireFulfillment(){
    refresh(); const out=$('#fulfillment-orders'); if(!out) return;
    if(!S.orders.length){ out.innerHTML='<p class="meta">No orders yet.</p>'; return; }
    out.innerHTML='<div class="table-wrap"><table><thead><tr><th>Order</th><th>Items</th><th>Method</th><th>Total</th><th>Status</th><th>Actions</th></tr></thead><tbody>'+S.orders.map(o=>{ const items=o.lines.map(l=>`${l.name} × ${l.qty}`).join(', '); let acts=''; if(o.status==='New') acts+=`<button class="btn js-tr" data-id="${o.id}" data-a="prepare" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Start preparing</button> `; if(o.status==='Preparing') acts+=`<button class="btn js-tr" data-id="${o.id}" data-a="ready" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">${o.method==='pickup'?'Ready for pickup':'Mark dispatched'}</button> `; if(['Ready for pickup','Dispatched'].includes(o.status)) acts+=`<button class="btn js-tr" data-id="${o.id}" data-a="complete" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Complete</button> `; if(ACTIVE.includes(o.status)) acts+=`<button class="btn js-tr" data-id="${o.id}" data-a="cancel" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Cancel</button>`; return `<tr><td>${o.id}${o.pickupCode?'<div class="meta">'+o.pickupCode+'</div>':''}</td><td>${items}</td><td>${o.method==='pickup'?'Pickup':'Delivery'}</td><td>${money(o.total)}</td><td><span class="pill ${o.status==='Completed'?'ok':o.status==='Cancelled'?'hold':'warn'}">${o.status}</span></td><td>${acts||'—'}</td></tr>`; }).join('')+'</tbody></table></div>';
    out.querySelectorAll('.js-tr').forEach(b=>b.addEventListener('click',()=>{ transitionOrder(b.dataset.id,b.dataset.a); wireFulfillment(); wireDashboard(); }));
  }
  function wireDashboard(){
    refresh(); const d=$('#dashboard-app'); if(!d) return;
    const totalRev=S.orders.filter(o=>o.status==='Completed').reduce((a,o)=>a+o.total,0);
    const activeRes=S.orders.filter(o=>ACTIVE.includes(o.status)).reduce((a,o)=>a+o.lines.reduce((x,l)=>x+l.qty,0),0);
    const units=Object.values(S.inventory).reduce((a,x)=>a+x.store+x.depot,0);
    const low=CATALOG.flatMap(p=>p.variants).filter(v=>{const i=S.inventory[v.sku];return i.store+i.depot<=2;}).length;
    const sum=$('#dash-summary'); if(sum) sum.innerHTML=`<div class="stat-row"><div class="stat"><strong>${S.orders.length}</strong><span>Orders (demo)</span></div><div class="stat"><strong>${money(totalRev)}</strong><span>Completed order revenue (demo)</span></div><div class="stat"><strong>${units}</strong><span>Available stock units</span></div><div class="stat"><strong>${activeRes}</strong><span>Reserved units in active orders</span></div></div><p class="note">${low} variant(s) at low stock (≤2 units). All data is synthetic and stored locally in this browser.</p>`;
    const ret=$('#ops-returns'); if(ret){ const req=S.returns.filter(r=>r.status==='Requested'); ret.innerHTML = S.returns.length ? '<div class="table-wrap"><table><thead><tr><th>Return</th><th>Order</th><th>SKU</th><th>Reason</th><th>Status</th><th>Decision</th></tr></thead><tbody>'+S.returns.map(r=>`<tr><td>${r.id}</td><td>${r.orderId}</td><td>${r.sku}</td><td>${r.reason}</td><td><span class="pill ${r.status==='Declined'?'hold':r.status.startsWith('Closed')?'ok':'warn'}">${r.status}</span></td><td>${r.status==='Requested'?`<button class="btn js-ret" data-id="${r.id}" data-a="restock" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Accept + restock</button> <button class="btn js-ret" data-id="${r.id}" data-a="norestock" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Accept (no restock)</button> <button class="btn js-ret" data-id="${r.id}" data-a="decline" type="button" style="padding:5px 8px;min-height:30px;font-size:10px">Decline</button>`:'—'}</td></tr>`).join('')+'</tbody></table></div>' : '<p class="meta">No return requests.</p>';
      ret.querySelectorAll('.js-ret').forEach(b=>b.addEventListener('click',()=>{ refresh(); const r=S.returns.find(x=>x.id===b.dataset.id); if(!r||r.status!=='Requested') return; const a=b.dataset.a; if(a==='restock'){ S.inventory[r.sku].depot+=r.qty; S.ledger.unshift({t:new Date().toISOString(),sku:r.sku,loc:'depot',delta:r.qty,reason:'Return restock '+r.id}); r.status='Closed (restocked)'; } else if(a==='norestock'){ r.status='Closed (not restocked)'; } else { r.status='Declined'; } saveAndRender(S); wireDashboard(); })); }
  }
  if($('#inventory-app')) wireInventory();
  if($('#fulfillment-app')){ wireFulfillment(); }
  if($('#dashboard-app')){ wireDashboard(); wireFulfillment(); }
  const _wireInv=()=>{ if($('#inventory-app')) wireInventory(); };
  window.OF.wireInventory=_wireInv;

  // ---- Search page ----
  const searchEl=$('#search-app');
  if(searchEl){
    const inp=$('#search-q'), out=$('#search-results'), cnt=$('#search-count');
    function rs(){ refresh(); const qv=(inp.value||'').toLowerCase().trim(); if(!qv){ out.innerHTML='<p class="meta">Type a product, material, colour, or collection to search the fictional catalog.</p>'; if(cnt) cnt.textContent=''; return; } const list=CATALOG.filter(p=>(p.name+' '+p.catName+' '+p.collection+' '+p.material+' '+p.colors.join(' ')+' '+p.desc).toLowerCase().includes(qv)); if(cnt) cnt.textContent=list.length+' result'+(list.length===1?'':'s'); if(!list.length){ out.innerHTML='<div class="card"><h3>No results for “'+qv.replace(/[<>&]/g,'')+'”.</h3><p>Try “vase”, “linen”, “lamp”, “tote”, or “stationery”.</p></div>'; return; } out.innerHTML='<div class="product-grid">'+list.map(p=>`<a class="product-card" href="/examples/retail/products/${p.slug}/">${thumbHTML(p,p.variants[0].color)}<h3>${p.name}</h3><p class="pc-meta">${p.material} · from ${money(p.variants[0].price)}</p></a>`).join('')+'</div>'; }
    inp.addEventListener('input',rs); rs();
  }

  // ---- Procedural ceramic glaze canvas (materials page) ----
  const gz=$('#glaze-canvas');
  if(gz && gz.getContext){ const ctx=gz.getContext('2d'); const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches; let t=0, raf=0;
    function draw(){ const dpr=Math.min(window.devicePixelRatio||1,2); const r=gz.getBoundingClientRect(); const w=Math.max(280,Math.floor(r.width*dpr)), h=Math.max(200,Math.floor(r.height*dpr)); if(gz.width!==w||gz.height!==h){ gz.width=w; gz.height=h; }
      const style=$('#glaze-style')?.value||'matte'; const color=$('#glaze-color')?.value||'#b9623d';
      ctx.fillStyle='#f2ecdf'; ctx.fillRect(0,0,w,h);
      // seeded-like deterministic speckles + radial glaze pools
      for(let i=0;i<26;i++){ const x=(Math.sin(i*12.9898)*0.5+0.5)*w, y=(Math.cos(i*78.233)*0.5+0.5)*h, rad=(0.08+((i*7)%10)/40)*Math.min(w,h); const g=ctx.createRadialGradient(x,y,rad*0.1,x,y,rad); const a=style==='gloss'?0.34:style==='satin'?0.24:0.16; g.addColorStop(0,color+'55'); g.addColorStop(0.65,color+'22'); g.addColorStop(1,'#f2ecdf00'); ctx.globalAlpha=1; ctx.fillStyle=g; ctx.beginPath(); ctx.arc(x,y,rad,0,Math.PI*2); ctx.fill(); }
      ctx.globalAlpha=0.35; ctx.fillStyle='#2b2620';
      for(let i=0;i<160;i++){ const x=((i*97)%w), y=(((i*53)%h)+(reduce?0:Math.sin(t/1200+i)*2)); ctx.beginPath(); ctx.arc(x,y,0.7+(i%3)*0.4,0,Math.PI*2); ctx.fill(); }
      ctx.globalAlpha=1; ctx.fillStyle='#26261f'; ctx.font=`600 ${Math.floor(w*0.04)}px Georgia, serif`; ctx.fillText('PROCEDURAL GLAZE STUDY', w*0.06, h*0.9);
    }
    function loop(ts){ t=ts||0; draw(); if(!reduce) raf=requestAnimationFrame(loop); }
    draw(); if(!reduce) raf=requestAnimationFrame(loop);
    window.addEventListener('resize',draw,{passive:true});
    $('#glaze-style')?.addEventListener('change',draw); $('#glaze-color')?.addEventListener('input',draw);
  }

  // ---- Generic product grid mounts (home / collection pages) ----
  $$('[data-mount-grid]').forEach(el=>{ refresh(); const catv=el.dataset.mountGrid||''; const limit=Number(el.dataset.limit||0); let list=CATALOG.filter(p=>!catv||p.cat===catv); if(el.dataset.products){ list=el.dataset.products.split(',').map(bySlug).filter(Boolean); } else if(el.dataset.only==='new'){ list=list.filter(p=>p.new); } else if(el.dataset.only==='seasonal'){ list=list.filter(p=>p.seasonal); } if(limit) list=list.slice(0,limit); el.innerHTML=list.map(p=>`<a class="product-card" href="/examples/retail/products/${p.slug}/">${thumbHTML(p,p.variants[0].color)}<h3>${p.name}</h3><p class="pc-meta">${p.material} · ${p.colors.join(' / ')}</p><div class="pc-price">${money(p.variants[0].price)}</div></a>`).join(''); });

  // ---- Retail business-value calculator ----
  const calc=$('#retail-calc');
  if(calc){
    const g=id=>calc.querySelector('#'+id); const out=$('#calc-out');
    const money2=c=>'$'+Math.round(c).toLocaleString('en-US');
    function run(){
      const n=id=>Math.max(0,Number(g(id).value||0));
      const visits=n('c-visits'), conv=n('c-conv')/100, aov=n('c-aov'), margin=n('c-margin')/100;
      const invcap=n('c-invcap'), ffcap=n('c-ffcap'), sw=n('c-switch')/100;
      const svisits=n('c-storevisits'), sconv=n('c-storeconv')/100, pickup=n('c-pickup')/100;
      const ret=n('c-returns')/100, disc=n('c-disc')/100;
      const ffcost=n('c-ffcost'), proc=n('c-proc')/100, repeat=n('c-repeat')/100, repeats=n('c-repeats');
      const avoid=n('c-avoid'), setup=n('c-setup'), monthly=n('c-monthly');
      const demandOrders=visits*conv;
      const capOrders=Math.min(demandOrders, ffcap, invcap);
      const capped = capOrders < demandOrders - 1e-9;
      const incOrders=capOrders*(1-sw);
      const switched=capOrders*sw;
      const storeVisitsBuy=svisits*sconv;
      const storeExtra=storeVisitsBuy*(1-pickup); // pickup share excluded to avoid double-count
      const onlineGross=incOrders*aov;
      const onlineNet=onlineGross*(1-ret)*(1-disc);
      const onlineReturns=onlineGross*ret;
      const storeGross=storeExtra*aov;
      const storeNet=storeGross*(1-ret)*(1-disc);
      const contrib=onlineNet*margin + storeNet*margin;
      const fees=incOrders*ffcost + onlineNet*proc;
      const coreNet=contrib - fees + avoid - monthly;
      const contribPerOrder=(aov*(1-ret)*(1-disc)*margin) - ffcost - (aov*(1-ret)*(1-disc)*proc);
      const repeatAnnual=incOrders*repeat*repeats*aov*margin;
      const repeatMonthly=repeatAnnual/12;
      const firstYear=(coreNet+repeatMonthly)*12 - setup;
      const avgMonthly=coreNet+repeatMonthly;
      const payback = avgMonthly>0 ? (setup>0 ? (setup/avgMonthly).toFixed(1)+' months' : 'Immediate (no setup cost)') : 'No payback under these assumptions';
      const beOrders = contribPerOrder>0 ? Math.ceil(Math.max(0,(monthly-avoid))/contribPerOrder) : 'Not achievable at current assumptions';
      const show = v => v<0 ? '−'+money2(Math.abs(v)) : money2(v);
      out.innerHTML=`<div class="result-grid">
        <div class="result"><span class="rlabel">Additional completed orders (capacity-constrained)</span><span class="rval">${capOrders.toFixed(1)}${capped?' (capped)':''}</span></div>
        <div class="result"><span class="rlabel">Channel-switched (not incremental) orders</span><span class="rval">${switched.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Incremental online orders</span><span class="rval">${incOrders.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Incremental store purchases (pickup excluded)</span><span class="rval">${storeExtra.toFixed(1)}</span></div>
        <div class="result"><span class="rlabel">Online net revenue after returns &amp; discounts</span><span class="rval">${money2(onlineNet)}</span></div>
        <div class="result"><span class="rlabel">Incremental store net revenue</span><span class="rval">${money2(storeNet)}</span></div>
        <div class="result"><span class="rlabel">Incremental contribution (after fulfillment/processing)</span><span class="rval">${money2(contrib-fees)}</span></div>
        <div class="result"><span class="rlabel">Illustrative repeat-purchase contribution (annualised)</span><span class="rval">${money2(repeatAnnual)}</span></div>
        <div class="result"><span class="rlabel">Monthly net benefit</span><span class="rval ${coreNet<0?'neg':''}" style="font-size:1.3rem">${show(coreNet)}</span></div>
        <div class="result"><span class="rlabel">First-year scenario incl. setup</span><span class="rval ${firstYear<0?'neg':''}" style="font-size:1.3rem">${show(firstYear)}</span></div>
        <div class="result"><span class="rlabel">Break-even incremental orders / month</span><span class="rval" style="font-size:1.3rem">${beOrders}</span></div>
        <div class="result"><span class="rlabel">Estimated payback</span><span class="rval ${avgMonthly<=0?'neg':''}" style="font-size:1.15rem">${payback}</span></div>
      </div><p class="note"><strong>Formulas (illustrative):</strong> demand orders = visits × conversion; capped by min(fulfillment capacity, available inventory units). Incremental online orders = capped × (1 − channel-switch share). Store purchases = store visits × store conversion × (1 − pickup share); pickup is not counted again as an extra store sale. Net revenue = gross × (1 − return rate) × (1 − discount). Contribution = net revenue × margin. Fees = orders × fulfillment cost + online net × processing %. Monthly net = contribution − fees + avoidable expense − monthly service cost. Repeat contribution annual = incremental orders × repeat rate × repeat orders per retained customer × AOV × margin. Recovered admin hours are not counted as cash unless avoidable expense is entered. ${capped?'<strong>Capacity is binding:</strong> demand exceeds modeled fulfillment/inventory capacity.':''} Not a forecast or guarantee.</p>`;
    }
    calc.querySelectorAll('input').forEach(el=>{ el.addEventListener('input',run); el.addEventListener('change',run); });
    const rset=$('#calc-reset');
    if(rset) rset.addEventListener('click',()=>{ const d={ 'c-visits':1200,'c-conv':2.5,'c-aov':5600,'c-margin':50,'c-invcap':120,'c-ffcap':45,'c-switch':25,'c-storevisits':80,'c-storeconv':35,'c-pickup':40,'c-returns':6,'c-disc':5,'c-ffcost':850,'c-proc':2.5,'c-repeat':35,'c-repeats':1.2,'c-avoid':0,'c-setup':5000,'c-monthly':800}; Object.keys(d).forEach(k=>{ if(g(k)) g(k).value=d[k]; }); run(); });
    run();
  }
})();
