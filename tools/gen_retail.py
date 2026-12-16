#!/usr/bin/env python3
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1] / 'site-source'
EX = ROOT / 'examples' / 'retail'
BRAND = 'Object & Field'
DISC = 'Fictional demonstration by DeployLocal. Not a real store, products, inventory, orders, or payments. No actual transactions or customer data.'
NAV = [('Shop','/shop/'),('Collections','/collections/'),('Studio','/studio/'),('Gift finder','/gift-finder/'),('Store','/store/'),('Cart','/cart/')]

CATALOG = [
 {"slug":"ridge-vase","name":"Ridge Vase","cat":"ceramics","catName":"Ceramics","collection":"Collected Living","material":"Stoneware","colors":["Terracotta","Chalk","Olive"],"price":4800,"new":True,"seasonal":False,"desc":"A sculptural vessel with a stepped shoulder and a matte, tactile surface. Hand-finished form study for a shelf, mantel, or table centre.","dims":"H 28 cm × Ø 14 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-RV-TER","color":"Terracotta","size":"Standard","price":4800,"store":6,"depot":8},{"sku":"OF-RV-CHK","color":"Chalk","size":"Standard","price":4800,"store":3,"depot":4},{"sku":"OF-RV-OLV","color":"Olive","size":"Standard","price":5100,"store":0,"depot":2}]},
 {"slug":"fold-bowl-set","name":"Fold Bowl Set","cat":"ceramics","catName":"Ceramics","collection":"Everyday Table","material":"Stoneware","colors":["Oat","Graphite"],"price":6400,"new":True,"seasonal":False,"desc":"Three nesting bowls with a soft folded rim. A calm table set for breakfast, fruit, or keys by the door.","dims":"Ø 12 / 15 / 18 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-FB-OAT","color":"Oat","size":"Set of 3","price":6400,"store":4,"depot":6},{"sku":"OF-FB-GRA","color":"Graphite","size":"Set of 3","price":6600,"store":2,"depot":2}]},
 {"slug":"kiln-carafe","name":"Kiln Carafe","cat":"ceramics","catName":"Ceramics","collection":"Everyday Table","material":"Stoneware","colors":["Clay","Chalk"],"price":3600,"new":False,"seasonal":False,"desc":"A balanced everyday carafe for water or stems. Sits comfortably in the hand.","dims":"H 22 cm × Ø 9 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-KC-CLA","color":"Clay","size":"1 L","price":3600,"store":8,"depot":10},{"sku":"OF-KC-CHK","color":"Chalk","size":"1 L","price":3600,"store":1,"depot":3}]},
 {"slug":"linen-throw","name":"Linen Throw","cat":"textiles","catName":"Textiles","collection":"Quiet Rooms","material":"Linen blend","colors":["Natural","Clay","Olive"],"price":8800,"new":False,"seasonal":True,"desc":"A washed, textured throw with a hand-knotted fringe. For sofa backs, reading chairs, and cool evenings.","dims":"130 × 180 cm (illustrative)","pack":"Folded wrap","variants":[{"sku":"OF-LT-NAT","color":"Natural","size":"Throw","price":8800,"store":5,"depot":5},{"sku":"OF-LT-CLA","color":"Clay","size":"Throw","price":8800,"store":2,"depot":3},{"sku":"OF-LT-OLV","color":"Olive","size":"Throw","price":9200,"store":0,"depot":1}]},
 {"slug":"woven-cushion","name":"Woven Cushion","cat":"textiles","catName":"Textiles","collection":"Quiet Rooms","material":"Cotton weave","colors":["Rust","Sand"],"price":5400,"new":True,"seasonal":False,"desc":"A dense woven cushion with a subtle rib and a hidden zip. Designed to soften a plain sofa.","dims":"50 × 50 cm (illustrative)","pack":"Recycled wrap","variants":[{"sku":"OF-WC-RUS","color":"Rust","size":"50 cm","price":5400,"store":7,"depot":4},{"sku":"OF-WC-SND","color":"Sand","size":"50 cm","price":5400,"store":3,"depot":6}]},
 {"slug":"column-lamp","name":"Column Lamp","cat":"lighting","catName":"Lighting","collection":"Light Studies","material":"Powder-coated steel","colors":["Chalk","Graphite"],"price":14800,"new":True,"seasonal":False,"desc":"A compact table lamp with a cylindrical shade and a warm pool of light. An approachable architectural silhouette.","dims":"H 34 cm × Ø 18 cm (illustrative)","pack":"Protective carton","variants":[{"sku":"OF-CL-CHK","color":"Chalk","size":"Table","price":14800,"store":2,"depot":3},{"sku":"OF-CL-GRA","color":"Graphite","size":"Table","price":15200,"store":1,"depot":1}]},
 {"slug":"field-tote","name":"Field Tote","cat":"accessories","catName":"Accessories","collection":"Carry Goods","material":"Heavy canvas","colors":["Olive","Natural"],"price":6200,"new":False,"seasonal":False,"desc":"A structured everyday tote with a gusseted base, inner pocket, and quietly reinforced handles.","dims":"W 38 × H 40 × D 14 cm (illustrative)","pack":"Recycled wrap","variants":[{"sku":"OF-FT-OLV","color":"Olive","size":"Standard","price":6200,"store":9,"depot":6},{"sku":"OF-FT-NAT","color":"Natural","size":"Standard","price":6200,"store":4,"depot":4}]},
 {"slug":"brass-desk-tray","name":"Desk Tray","cat":"home-objects","catName":"Home Objects","collection":"Work Surface","material":"Brushed aluminum","colors":["Brass tone","Graphite"],"price":5200,"new":False,"seasonal":False,"desc":"A shallow catch-all tray for keys, pens, and small tools. Machined-edged with a soft felt base.","dims":"W 24 × D 12 × H 2 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-DT-BRS","color":"Brass tone","size":"Small","price":5200,"store":6,"depot":4},{"sku":"OF-DT-GRA","color":"Graphite","size":"Small","price":5200,"store":2,"depot":5}]},
 {"slug":"arc-bookends","name":"Arc Bookends","cat":"home-objects","catName":"Home Objects","collection":"Work Surface","material":"Cast metal","colors":["Graphite","Chalk"],"price":6800,"new":False,"seasonal":False,"desc":"A pair of weighted bookends with a simple arc profile. Grounded, quiet, and useful.","dims":"H 14 × W 10 cm (illustrative)","pack":"Protective carton","variants":[{"sku":"OF-AB-GRA","color":"Graphite","size":"Pair","price":6800,"store":3,"depot":3},{"sku":"OF-AB-CHK","color":"Chalk","size":"Pair","price":6800,"store":1,"depot":2}]},
 {"slug":"field-notebook-set","name":"Field Notebook Set","cat":"stationery","catName":"Stationery","collection":"Paper Goods","material":"Recycled paper","colors":["Kraft","Charcoal"],"price":2400,"new":True,"seasonal":False,"desc":"Two slim notebooks — one ruled, one dot grid — with lay-flat binding and a sturdy cover.","dims":"A5 · 2 × 48 pages (illustrative)","pack":"Paper band","variants":[{"sku":"OF-NB-KRF","color":"Kraft","size":"Ruled + Dot","price":2400,"store":14,"depot":12},{"sku":"OF-NB-CHR","color":"Charcoal","size":"Ruled + Dot","price":2400,"store":5,"depot":8}]},
 {"slug":"letterpress-card-library","name":"Card Library","cat":"stationery","catName":"Stationery","collection":"Paper Goods","material":"Cotton paper","colors":["Cream","Mixed"],"price":1800,"new":False,"seasonal":False,"desc":"A boxed set of twelve blank cards with soft-tone envelopes for notes that deserve a stamp.","dims":"A6 · 12 cards (illustrative)","pack":"Boxed","variants":[{"sku":"OF-CL-CRM","color":"Cream","size":"12 cards","price":1800,"store":12,"depot":10},{"sku":"OF-CL-MIX","color":"Mixed","size":"12 cards","price":1800,"store":4,"depot":6}]},
 {"slug":"gather-vessel-trio","name":"Gather Vessel Trio","cat":"gifts","catName":"Gifts","collection":"Gift Edit","material":"Stoneware","colors":["Oat","Clay"],"price":4200,"new":False,"seasonal":True,"desc":"A small stoneware vessel concept with a lid — a calm gift for a new home, a table, or a desk.","dims":"H 9 cm × Ø 10 cm (illustrative)","pack":"Gift box available","variants":[{"sku":"OF-GV-OAT","color":"Oat","size":"Small","price":4200,"store":5,"depot":5},{"sku":"OF-GV-CLA","color":"Clay","size":"Small","price":4200,"store":2,"depot":2}]},
]
CSS = r'''
:root{--ink:#26261f;--paper:#f5f1e8;--paper2:#ece6d9;--white:#fbf9f4;--line:#d7cfbf;--muted:#5c5a52;--olive:#4f5a3c;--terracotta:#8f4a2a;--olive-soft:#e8ebdf;--terra-soft:#f3e4da;--display:'Fraunces',Georgia,serif;--sans:'DM Sans','Avenir Next',Arial,sans-serif;--max:1300px;--pad:clamp(18px,4vw,68px)}
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.75;overflow-x:hidden}
img{max-width:100%;display:block;height:auto}a{color:inherit}p{margin:0 0 1.1em}ul{margin:0 0 1.1em;padding-left:1.25em}
h1,h2,h3,h4{font-family:var(--display);font-weight:500;line-height:1.05;margin:0 0 .45em;color:var(--ink);letter-spacing:-.015em}h1{font-size:clamp(2.5rem,6.2vw,5rem);line-height:1.0}h2{font-size:clamp(1.9rem,4vw,3.3rem)}h3{font-size:clamp(1.15rem,1.8vw,1.6rem)}
.lead{font-size:clamp(1rem,1.6vw,1.18rem);color:#44433d;max-width:760px;line-height:1.85}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--olive);display:flex;align-items:center;gap:12px;margin-bottom:16px}.eyebrow::before{content:'';width:26px;height:1px;background:var(--olive)}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;padding:12px 18px;background:var(--ink);color:#fff;z-index:10000}
.disclosure{background:#26261f;color:#ddd7cb;font-size:12px;padding:10px var(--pad);text-align:center}
.site-header{position:sticky;top:0;z-index:500;background:rgba(245,241,232,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:0 var(--pad);display:flex;align-items:center;justify-content:space-between;min-height:74px;gap:18px}
.wordmark{display:inline-flex;align-items:center;gap:11px;text-decoration:none;color:var(--ink)}.wm-name{font-family:var(--display);font-size:1.65rem;font-weight:600}.wm-amp{color:var(--terracotta)}
.site-nav{display:flex;align-items:center;gap:18px;flex-wrap:wrap}.site-nav a{font-size:12px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;text-decoration:none;color:#4a4942;padding:6px 0;border-bottom:1px solid transparent}.site-nav a:hover,.site-nav a.active{color:var(--ink);border-bottom-color:var(--terracotta)}
.cart-pill{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--ink);padding:9px 12px!important;color:var(--ink)!important;border-bottom:1px solid var(--ink)!important}.nav-cta{padding:11px 16px!important;border:1px solid var(--ink)!important;background:var(--ink);color:var(--paper)!important}
.nav-toggle{display:none;background:none;border:1px solid var(--ink);width:46px;height:46px;padding:10px;cursor:pointer;flex-direction:column;justify-content:center;gap:6px}.nav-toggle span{display:block;height:1px;background:var(--ink)}
.section{padding:clamp(48px,7vw,92px) var(--pad)}.section-inner{max-width:var(--max);margin:0 auto}
.section-paper2{background:var(--paper2)}.section-white{background:var(--white)}.section-olive{background:#28301f;color:#eeeadf}.section-olive h2,.section-olive h3{color:#f7f3e9}.section-olive .lead{color:#d6d0c1}.section-olive .eyebrow{color:#d8c9a6}.section-olive .eyebrow::before{background:#d8c9a6}
.grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(22px,4vw,56px);align-items:start}.grid-2>*{min-width:0}.grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.grid-3>*{min-width:0}.grid-4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.grid-4>*{min-width:0}
.btn{display:inline-flex;align-items:center;gap:9px;padding:14px 24px;font:700 11px/1 var(--sans);letter-spacing:.11em;text-transform:uppercase;text-decoration:none;border:1px solid var(--ink);color:var(--ink);background:transparent;cursor:pointer;min-height:46px}.btn:hover{background:var(--ink);color:var(--paper)}.btn-fill{background:var(--ink);color:var(--paper)}.btn-fill:hover{background:var(--terracotta);border-color:var(--terracotta);color:#fff}.btn-light{border-color:#f7f3e9;color:#f7f3e9}.btn-light:hover{background:#f7f3e9;color:#26261f}.btn-terra{border-color:#d9a98e;color:#f0c9b2}.btn-terra:hover{background:#f0c9b2;color:#26261f}
.btn-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.hero{padding:clamp(28px,4vw,52px) var(--pad) clamp(36px,5vw,72px);border-bottom:1px solid var(--line)}.hero-inner{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(22px,4vw,52px);align-items:end}.hero-inner>*{min-width:0}.hero-copy .lead{margin-top:20px}
.hero-mosaic{display:grid;grid-template-columns:1.2fr .8fr;grid-template-rows:220px 150px;gap:12px}.tile{border:1px solid var(--line);position:relative;overflow:hidden;min-height:120px;display:flex;align-items:flex-end;padding:16px}.tile .lbl{font-family:var(--display);font-size:1.25rem;background:rgba(245,241,232,.9);padding:8px 12px;border:1px solid var(--line)}.tile.a{grid-row:span 2}.tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.tile .lbl{position:relative;z-index:2}
.card{background:var(--white);border:1px solid var(--line);padding:26px;min-width:0;max-width:100%;overflow:hidden}.card p{color:var(--muted);font-size:15px;line-height:1.8;margin:0}
.card-link{display:block;text-decoration:none;background:var(--white);border:1px solid var(--line);padding:26px;transition:transform .2s ease}.card-link:hover{transform:translateY(-2px)}.card-link .kicker{font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--olive);display:block;margin-bottom:8px}.card-link p{color:var(--muted);font-size:15px;line-height:1.75;margin:0}
.detail-hero{padding:clamp(30px,5vw,64px) var(--pad);border-bottom:1px solid var(--line);background:var(--white)}.detail-hero-inner{max-width:var(--max);margin:0 auto}.breadcrumb{font-size:12px;color:var(--muted);margin-bottom:18px;display:flex;gap:8px;flex-wrap:wrap}.breadcrumb a{color:var(--muted);text-decoration:none}.detail-hero .lead{margin-top:16px}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border:1px solid var(--line);margin-top:28px;background:var(--white)}.stat{padding:20px;border-right:1px solid var(--line)}.stat:last-child{border-right:0}.stat strong{display:block;font-family:var(--display);font-size:2rem;line-height:1}.stat span{display:block;font-size:13px;color:var(--muted);margin-top:7px;line-height:1.55}
.list-line{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}.list-line li{padding:14px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;align-items:baseline}
.price{font-family:var(--display);font-size:1.9rem;color:var(--ink);line-height:1}.meta{font-size:12px;color:var(--muted);margin-top:5px}
.form-wrap{background:var(--white);border:1px solid var(--line);padding:clamp(20px,3vw,34px);min-width:0;max-width:100%;overflow:hidden}
.field{margin-bottom:16px}.field label{display:block;font-size:13px;font-weight:700;color:var(--ink);margin-bottom:7px}
.field input,.field select,.field textarea{width:100%;padding:13px 14px;font:15px/1.4 var(--sans);color:var(--ink);background:var(--paper);border:1px solid #c5bdae;min-height:46px}
.field-row{display:grid;grid-template-columns:1fr 1fr;gap:14px}.help{font-size:12px;color:var(--muted);margin-top:5px;line-height:1.6}
.status-msg{padding:13px 15px;font-size:14px;line-height:1.6;margin-top:14px;border:1px solid var(--line);background:var(--paper);display:none}.status-msg.show{display:block}.status-msg.error{border-color:#e2b7b1;background:#fbf1ef;color:#7a2e22}.status-msg.ok{border-color:#b9cdbf;background:#f1f7f3;color:#234a35}
.table-wrap{display:block;overflow-x:auto;max-width:100%;width:100%}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:11px 9px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);font-weight:700}
.result-grid{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line)}.result{padding:16px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}.result .rlabel{font-size:12px;color:var(--muted);display:block;margin-bottom:5px;line-height:1.45}.result .rval{font-family:var(--display);font-size:1.7rem;color:var(--ink);line-height:1}.result .rval.neg{color:#a33228}
.note{font-size:13px;color:var(--muted);border-top:1px solid var(--line);padding-top:14px;margin-top:24px}
.callout{border-left:3px solid var(--terracotta);padding:16px 20px;background:#f7efe7;margin:24px 0;font-size:15px;color:#4a4540}
.pill{display:inline-block;font-size:10px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;padding:6px 9px;border:1px solid var(--line);background:var(--paper)}.pill.ok{background:#eef6f1;border-color:#bfd6c7;color:#28553a}.pill.warn{background:#fbf3e7;border-color:#ecd8a8;color:#6a4d12}.pill.hold{background:#fbf1ef;border-color:#e3c4bc;color:#7a2e22}
.kv{display:grid;grid-template-columns:170px 1fr;gap:9px 14px;font-size:14px}.kv dt{color:var(--muted)}.kv dd{margin:0}
.faq-list{border-top:1px solid var(--ink);max-width:900px}.faq-item{border-bottom:1px solid var(--line)}.faq-q{width:100%;text-align:left;padding:20px 46px 20px 0;background:none;border:0;font:500 1.45rem/1.2 var(--display);color:var(--ink);cursor:pointer;position:relative}.faq-q::after{content:'+';position:absolute;right:0;top:16px;font-size:26px;color:var(--terracotta);font-family:var(--sans)}.faq-q[aria-expanded="true"]::after{content:'–'}.faq-a{padding:0 0 22px;max-width:760px}.faq-a p{color:var(--muted);font-size:15px;line-height:1.8}.faq-a[hidden]{display:none}
/* product cards */
.product-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px 22px}.product-card{border:0;background:transparent;text-decoration:none;display:flex;flex-direction:column;color:inherit}.thumb{aspect-ratio:4/5;border:1px solid var(--line);position:relative;overflow:hidden;display:flex;align-items:flex-end;padding:16px;margin-bottom:12px}.thumb .shape{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}.thumb .shape svg{width:72%;height:72%}.thumb .tag{position:relative;z-index:2;background:rgba(245,241,232,.9);border:1px solid var(--line);font-size:10px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:5px 8px}.product-card h3{font-size:1.25rem;margin:0 0 3px}.product-card .pc-meta{font-size:13px;color:var(--muted);margin:0}.product-card .pc-price{font-family:var(--display);font-size:1.2rem;margin-top:6px}
.color-dot{display:inline-block;width:10px;height:10px;border-radius:50%;border:1px solid rgba(0,0,0,.25);margin-right:4px;vertical-align:middle}
.swatch-row{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.swatch{font:700 11px var(--sans);letter-spacing:.04em;padding:9px 12px;border:1px solid var(--line);background:var(--white);cursor:pointer;min-height:40px}.swatch[aria-pressed="true"]{border-color:var(--ink);background:var(--ink);color:var(--paper)}.swatch:disabled{opacity:.4;cursor:not-allowed}
.pd-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(22px,4vw,56px);align-items:start}.pd-grid>*{min-width:0}.pd-visual{aspect-ratio:4/5;border:1px solid var(--line);background:var(--white);display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}.pd-visual svg{width:70%;height:70%}
.filter-bar{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:20px}.filter-bar .field{margin:0}.filter-bar select,.filter-bar input{min-height:44px;padding:10px 12px;font-size:14px}.filter-actions{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:10px 0 20px}
/* studio */
.studio-shell{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:22px;align-items:start}.studio-shell>*{min-width:0}.viewer{background:#e7e1d4;border:1px solid var(--line);position:relative;overflow:hidden}.viewer canvas{width:100%;height:520px;display:block;touch-action:none;cursor:grab}.viewer canvas:active{cursor:grabbing}.viewer-note{padding:11px 15px;font-size:12px;color:var(--muted);border-top:1px solid var(--line);background:#f7f3ea}.viewer-fallback{display:none;padding:34px}.viewer-fallback svg{width:100%;height:auto;display:block}
/* cart */
.cart-line{display:grid;grid-template-columns:84px minmax(0,1fr) auto auto;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}.cart-line .ci{width:84px;height:84px;border:1px solid var(--line);background:var(--white);display:flex;align-items:center;justify-content:center}.cart-line .ci svg{width:70%;height:70%}
.site-footer{background:#26261f;color:#ddd7cb;padding:52px var(--pad) 26px}.footer-grid{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) repeat(3,minmax(0,.5fr));gap:36px;padding-bottom:32px;border-bottom:1px solid rgba(255,255,255,.15)}.footer-brand{font-family:var(--display);font-size:2.2rem;color:#f5f1e8;line-height:1;margin-bottom:8px}.footer-tag{color:#f5f1e8;margin-bottom:14px}.footer-small{font-size:13px;line-height:1.8;color:#bdb7aa;max-width:340px}.footer-head{font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:#d9bea8;margin-bottom:14px;font-weight:700}.footer-links{list-style:none;padding:0;margin:0}.footer-links li{margin-bottom:9px}.footer-links a{color:#ddd7cb;text-decoration:none;font-size:14px}.footer-links a:hover{color:#fff}.footer-bottom{max-width:var(--max);margin:20px auto 0;display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;font-size:12px;color:#bdb7aa}.footer-bottom a{color:#f5f1e8}.footer-bottom-links{display:flex;gap:16px}
@media (max-width:980px){.hero-inner,.grid-2,.pd-grid,.studio-shell,.footer-grid{grid-template-columns:1fr}.grid-3,.grid-4,.product-grid{grid-template-columns:1fr 1fr}.filter-bar{grid-template-columns:1fr 1fr}.stat-row{grid-template-columns:repeat(2,minmax(0,1fr))}.stat{border-bottom:1px solid var(--line)}}
@media (max-width:760px){.site-nav{display:none;position:absolute;top:100%;left:0;right:0;background:rgba(245,241,232,.98);border-bottom:1px solid var(--line);padding:16px var(--pad) 22px;flex-direction:column;align-items:flex-start}.site-nav.open{display:flex}.nav-toggle{display:inline-flex}.grid-3,.grid-4,.product-grid,.field-row,.filter-bar,.result-grid{grid-template-columns:1fr}.kv{grid-template-columns:1fr;gap:2px}.viewer canvas{height:360px}.cart-line{grid-template-columns:64px 1fr;}.hero-mosaic{grid-template-rows:180px 120px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
:focus-visible{outline:2px solid var(--terracotta);outline-offset:2px}
'''
CAT_JS = json.dumps(CATALOG, separators=(',',':'))
JS = r'''
(() => {
  const $=(s,c=document)=>c.querySelector(s); const $$=(s,c=document)=>Array.from(c.querySelectorAll(s));
  const CATALOG = __CATALOG__;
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
'''
JS_HTML = JS.replace('__CATALOG__', CAT_JS)

def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

def head(title, desc, path):
    canon = f'https://www.deploylocal.app/examples/retail{path}'
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} — {BRAND} | DeployLocal</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect fill='%23f5f1e8' width='32' height='32'/%3E%3Ccircle cx='16' cy='16' r='8' fill='none' stroke='%234f5a3c' stroke-width='2'/%3E%3Ccircle cx='16' cy='16' r='3' fill='%238f4a2a'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/examples/retail/assets/objectfield.css">
</head>"""

def header(active=''):
    items=''
    for label,href in NAV:
        cls=' class="active"' if active==href else ''
        items+=f'<a href="/examples/retail{href}"{cls}>{label}</a>'
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="disclosure" role="region" aria-label="Demonstration notice">{DISC}</div>
<header class="site-header">
  <a class="wordmark" href="/examples/retail/"><span class="wm-icon" aria-hidden="true"><svg viewBox="0 0 32 32" width="30" height="30" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="16" cy="16" r="13" stroke="currentColor" stroke-width="1.4"/><circle cx="16" cy="16" r="5" fill="#8f4a2a"/></svg></span><span class="wm-name">Object <span class="wm-amp">&amp;</span> Field</span></a>
  <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button>
  <nav id="site-nav" class="site-nav" aria-label="Primary">{items}<a class="cart-pill" href="/examples/retail/cart/">Cart <span class="js-cart-count">0</span></a><a class="nav-cta" href="/examples/retail/collections/">Browse</a></nav>
</header>"""

def footer():
    return """<footer class="site-footer">
  <div class="footer-grid">
    <div><div class="footer-brand">Object &amp; Field</div><p class="footer-tag">Useful things, chosen slowly.</p><p class="footer-small">A fictional independent retail demonstration by DeployLocal. No real store, products, inventory, orders, or payments.</p></div>
    <div><div class="footer-head">Shop</div><ul class="footer-links"><li><a href="/examples/retail/shop/">All products</a></li><li><a href="/examples/retail/new-arrivals/">New arrivals</a></li><li><a href="/examples/retail/seasonal/">Seasonal edit</a></li><li><a href="/examples/retail/gift-finder/">Gift finder</a></li></ul></div>
    <div><div class="footer-head">Experience</div><ul class="footer-links"><li><a href="/examples/retail/studio/">3D product studio</a></li><li><a href="/examples/retail/collections/">Collections</a></li><li><a href="/examples/retail/materials/">Materials</a></li><li><a href="/examples/retail/compare/">Compare</a></li></ul></div>
    <div><div class="footer-head">Demo</div><ul class="footer-links"><li><a href="/examples/retail/account/">Customer account</a></li><li><a href="/examples/retail/dashboard/">Operations desk</a></li><li><a href="/examples/retail/calculator/">Value calculator</a></li><li><a href="/industries/retail/">Showcase</a></li></ul></div>
  </div>
  <div class="footer-bottom"><span>© 2026 Object &amp; Field · Fictional concept by <a href="https://www.deploylocal.app/">DeployLocal</a></span><span class="footer-bottom-links"><a href="/examples/retail/faq/">FAQ</a> <a href="/examples/retail/contact/">Contact</a></span></div>
</footer>
<script src="/examples/retail/assets/objectfield.js" defer></script>
</body></html>"""

def page(path,title,desc,body,active='',extra=''):
    return head(title,desc,path)+header(active)+f'<main id="main">{body}</main>'+extra+footer()

def write_page(rel, content):
    p = EX / rel.strip('/') / 'index.html' if rel != '/' else EX / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')

def sec(cls, eyebrow='', h2='', lead=''):
    inner='<div class="section-inner">'; headr=''
    if eyebrow or h2 or lead:
        headr='<div style="max-width:760px;margin-bottom:34px">'
        if eyebrow: headr+=f'<div class="eyebrow">{esc(eyebrow)}</div>'
        if h2: headr+=f'<h2>{esc(h2)}</h2>'
        if lead: headr+=f'<p class="lead">{esc(lead)}</p>'
        headr+='</div>'
    return f'<section class="section {cls}">{inner}{headr}'
def endsec(): return '</div></section>'

def S(title, path, eyebrow, lead, body, active=''):
    hero = f"""<div class="detail-hero"><div class="detail-hero-inner"><div class="breadcrumb"><a href="/examples/retail/">Home</a> / <span>{esc(title)}</span></div><div class="eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p></div></div>"""
    return page(path, title, lead, hero+body, active)

def cta():
    return """<section class="section section-olive"><div class="section-inner cta-row" style="display:flex;justify-content:space-between;gap:26px;align-items:end;flex-wrap:wrap"><div style="max-width:700px"><div class="eyebrow">Visit or browse</div><h2>Useful things, chosen slowly.</h2><p class="lead">Explore the fictional collection, try the 3D product studio, or plan a demo pickup at the store.</p></div><div class="btn-row" style="margin-top:0"><a class="btn btn-light" href="/examples/retail/shop/">Shop all</a><a class="btn btn-terra" href="/examples/retail/store/">Visit the store</a></div></div></section>"""

def img_or_none(name):
    p = ROOT/'assets'/'omega'/'objectfield'/name
    return f'/assets/omega/objectfield/{name}' if p.exists() else None

VASE_IMG = img_or_none('ceramic-vase.jpg')
STORE_IMG = img_or_none('store-interior.jpg')

def home_page():
    vase = VASE_IMG or ''
    store = STORE_IMG or ''
    hero_media = f"""<div class="hero-mosaic">
      <div class="tile a" style="background:{'#efe7da' if not vase else '#e9e2d4'}">{'<img src="'+vase+'" alt="Sculptural terracotta ceramic vase on a warm paper backdrop — fictional product study">' if vase else ''}<span class="lbl">Ridge Vase</span></div>
      <div class="tile" style="background:#e6e0d2">{''}<span class="lbl">Quiet Rooms</span></div>
      <div class="tile" style="background:{'#efe6d8' if not store else '#e9e2d4'}">{'<img src="'+store+'" alt="Independent design store interior with shelves of ceramics and textiles — fictional study">' if store else ''}<span class="lbl">The store</span></div>
    </div>"""
    body = f"""<section class="hero"><div class="hero-inner"><div class="hero-copy">
      <div class="eyebrow">Object &amp; Field — fictional retail demo</div>
      <h1>Objects for the everyday,<br><em style="font-style:italic;color:var(--terracotta)">chosen slowly.</em></h1>
      <p class="lead">A fictional independent design store — curated ceramics, textiles, stationery, small objects, and gifts. Browse the catalog, configure a vessel in 3D, and try a connected store-pickup checkout. Concept by DeployLocal.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/retail/shop/">Shop the collection</a><a class="btn" href="/examples/retail/studio/">Explore 3D studio</a></div>
      <div class="stat-row"><div class="stat"><strong>12</strong><span>Fictional products</span></div><div class="stat"><strong>7</strong><span>Curated collections</span></div><div class="stat"><strong>1</strong><span>Fictional store + depot</span></div><div class="stat"><strong>0</strong><span>Real orders or payments</span></div></div>
    </div><div>{hero_media}</div></div></section>"""
    body += sec('section-white','Featured objects','A small, considered edit.','Every piece is fictional and part of one shared catalog — filters, search, product pages, cart, pickup, and operations all use the same data.')
    body += '<div class="product-grid" data-mount-grid="" data-limit="6"></div><div class="btn-row"><a class="btn" href="/examples/retail/shop/">View all products</a><a class="btn" href="/examples/retail/search/">Search the catalog</a></div>' + endsec()
    body += sec('section-paper2','Collections','Browse by material and use.')
    body += """<div class="grid-4" style="gap:16px">
      <a class="card-link" href="/examples/retail/collections/ceramics/"><span class="kicker">Ceramics</span><h3>Clay &amp; glaze</h3><p>Vessels and tableware.</p></a>
      <a class="card-link" href="/examples/retail/collections/textiles/"><span class="kicker">Textiles</span><h3>Quiet rooms</h3><p>Throws and cushions.</p></a>
      <a class="card-link" href="/examples/retail/collections/lighting/"><span class="kicker">Lighting</span><h3>Light studies</h3><p>Compact lamps.</p></a>
      <a class="card-link" href="/examples/retail/collections/stationery/"><span class="kicker">Stationery</span><h3>Paper goods</h3><p>Notebooks and cards.</p></a>
      <a class="card-link" href="/examples/retail/collections/home-objects/"><span class="kicker">Home objects</span><h3>Work surface</h3><p>Trays and bookends.</p></a>
      <a class="card-link" href="/examples/retail/collections/accessories/"><span class="kicker">Accessories</span><h3>Carry goods</h3><p>Everyday tote.</p></a>
      <a class="card-link" href="/examples/retail/collections/gifts/"><span class="kicker">Gifts</span><h3>Gift edit</h3><p>Easy things to give.</p></a>
      <a class="card-link" href="/examples/retail/gift-finder/"><span class="kicker">Gift finder</span><h3>Find a gift</h3><p>Filter by budget and taste.</p></a>
    </div>""" + endsec()
    body += sec('section-olive','3D product studio','Look around the Ridge Vase.','An original interactive WebGL study — real geometry you can orbit and zoom, with material, colour, and lighting controls. Not a photo or a CSS trick.')
    body += """<div class="grid-2"><div style="max-width:640px"><p class="lead">A procedural sculptural vessel rendered live in your browser. Switch between matte, satin, and gloss finishes, try colours, or open the closing study.</p><div class="btn-row"><a class="btn btn-light" href="/examples/retail/studio/">Open the studio</a></div></div><div class="card" style="background:#2f3825;border-color:#4a5540"><h3 style="color:#f5f1e8">Ridge Vase</h3><p style="color:#d6d0c1">Stoneware form study · from $48.00</p><div class="btn-row"><a class="btn btn-light" href="/examples/retail/products/ridge-vase/">View product</a></div></div></div>""" + endsec()
    body += sec('section-white','Store pickup, connected','Fictional stock, visible end to end.','The store and depot share one synthetic inventory ledger. Place a demo pickup order, watch stock reserve, and see the operations desk prepare it.')
    body += """<div class="grid-3">
      <div class="card"><h3>Local availability</h3><p>Variant-level store and depot stock shown on product pages from the same shared state.</p></div>
      <div class="card"><h3>Simulated pickup</h3><p>Choose pickup at checkout. The store team prepares, marks ready, and completes — with a synthetic pickup code.</p></div>
      <div class="card"><h3>Honest ledger</h3><p>Orders reserve stock. Cancellations release eligible reservations. Returns restock only when explicitly accepted as resalable.</p></div>
    </div><div class="btn-row"><a class="btn" href="/examples/retail/store/">Visit the store page</a><a class="btn" href="/examples/retail/dashboard/">See the operations desk</a></div>""" + endsec()
    body += cta()
    return page('/', 'Object & Field — Thoughtful Objects for Everyday Living', 'Object & Field — a fictional independent retail demo with editorial storefront, product discovery, real 3D product studio, cart, pickup, account, and operations.', body, '')

def shop_page():
    body = sec('section-white','Shop all','The full catalog.','Filter one shared fictional catalog by category, price, material, colour, or in-store availability. Search and sorting included.')
    body += """<div class="filter-bar">
      <div class="field"><label for="f-q">Search</label><input id="f-q" type="search" placeholder="Vase, linen, lamp…"></div>
      <div class="field"><label for="f-cat">Category</label><select id="f-cat"><option value="">All categories</option><option value="ceramics">Ceramics</option><option value="home-objects">Home objects</option><option value="textiles">Textiles</option><option value="stationery">Stationery</option><option value="accessories">Accessories</option><option value="lighting">Lighting</option><option value="gifts">Gifts</option></select></div>
      <div class="field"><label for="f-price">Price</label><select id="f-price"><option value="">Any price</option><option value="under5000">Under $50</option><option value="5000to10000">$50–$100</option><option value="over10000">Over $100</option></select></div>
      <div class="field"><label for="f-material">Material</label><select id="f-material"><option value="">Any material</option></select></div>
      <div class="field"><label for="f-color">Colour</label><select id="f-color"><option value="">Any colour</option></select></div>
      <div class="field"><label for="f-avail">Availability</label><select id="f-avail"><option value="">Any availability</option><option value="instore">In fictional store</option></select></div>
      <div class="field"><label for="f-sort">Sort</label><select id="f-sort"><option value="featured">Featured</option><option value="price-asc">Price low → high</option><option value="price-desc">Price high → low</option><option value="name">Name A → Z</option></select></div>
      <div class="field" style="display:flex;align-items:flex-end"><button class="btn" id="shop-reset" type="button">Reset filters</button></div>
    </div>
    <p class="meta" id="shop-count" aria-live="polite" style="margin-bottom:14px"></p>
    <div class="product-grid" id="shop-grid"></div>"""
    body += endsec()+cta()
    return S('Shop All','/shop/','Shop','A complete fictional catalog with search, filters, and sorting.', body, '/shop/')

def collection_page(slug,title,eyebrow,lead,cat,copy):
    body = sec('section-white',eyebrow,title,lead)
    body += f'<p class="lead" style="margin-bottom:24px">{esc(copy)}</p><div class="product-grid" data-mount-grid="{cat}"></div><div class="btn-row"><a class="btn" href="/examples/retail/shop/">Shop all products</a><a class="btn" href="/examples/retail/gift-finder/">Gift finder</a></div>' + endsec() + cta()
    return S(title, slug, 'Collection', lead, body, '/collections/')

def product_page(p):
    slug=p['slug']; path=f'/products/{slug}/'
    variants=''.join([f'<button type="button" class="swatch" data-sku="{v["sku"]}" aria-pressed="{"true" if i==0 else "false"}">{esc(v["color"])}{" · "+esc(v["size"]) if v["size"] not in ("Standard",) else ""}</button>' for i,v in enumerate(p['variants'])])
    gallery = ''
    if slug=='ridge-vase' and VASE_IMG:
        gallery = f'<figure style="margin:0"><img src="{VASE_IMG}" alt="Sculptural terracotta ceramic vase — fictional product study" style="border:1px solid var(--line)"><figcaption class="meta" style="margin-top:8px">Fictional campaign study — generated imagery; visual inspection pending.</figcaption></figure>'
    sw = [p['variants'][0]['color'], p['variants'][-1]['color']]
    box = f"""<div class="pd-grid" id="product-page" data-slug="{slug}">
      <div><div class="pd-visual" id="pd-visual"></div>{gallery}</div>
      <div>
        <div class="eyebrow">{esc(p['catName'])} · {esc(p['collection'])}</div>
        <h1 id="pd-title" style="font-size:clamp(2.2rem,4.5vw,3.6rem)">{esc(p['name'])}</h1>
        <p class="lead" style="margin-top:0">{esc(p['desc'])}</p>
        <p class="meta" id="pd-meta"></p>
        <p class="price" id="pd-price" style="margin:16px 0 8px"></p>
        <p class="meta">SKU: <span id="pd-sku"></span> · Variant-specific stock shown below (demo).</p>
        <p id="pd-stock" style="margin:12px 0"></p>
        <p class="meta" style="margin-bottom:6px">Choose colour / variant</p>
        <div class="swatch-row" role="group" aria-label="Product variants">{variants}</div>
        <div class="field" style="max-width:140px"><label for="pd-qty">Quantity</label><input id="pd-qty" type="number" min="1" max="9" value="1"></div>
        <div class="btn-row"><button class="btn btn-fill" id="pd-add" type="button">Add to cart</button><button class="btn" id="pd-wish" type="button">♡ Wishlist</button><button class="btn" id="pd-compare" type="button">Compare</button></div>
        <div id="pd-msg" class="status-msg" aria-live="polite"></div>
        <div class="card" style="margin-top:24px;padding:20px"><h3 style="font-size:1.15rem">Details</h3>
          <dl class="kv"><dt>Material (illustrative)</dt><dd>{esc(p['material'])}</dd><dt>Dimensions (illustrative)</dt><dd>{esc(p['dims'])}</dd><dt>Packaging concept</dt><dd>{esc(p['pack'])}</dd><dt>Colours</dt><dd>{esc(' / '.join(p['colors']))}</dd></dl>
          <p class="note">Fictional product data. No certified performance claims, manufacturing origin, or safety approval. Actual product specifications would require manufacturer documentation.</p>
        </div>
      </div>
    </div>"""
    body = '<section class="section section-white"><div class="section-inner">'+box+'</div></section>'
    body += sec('section-paper2','More from the shop','Related objects')
    body += f'<div class="product-grid" data-mount-grid="{p["cat"]}" data-limit="3"></div>' + endsec()
    return page(path, p['name'], p['desc'], body, '')

def studio_page():
    body = sec('section-white','3D product studio','The Ridge Vase, in the round.','A real, lightweight WebGL model — original procedural geometry (revolved lathe profile), not a photo or CSS illusion. Orbit, zoom, switch material, colour, lighting, and view.')
    body += """<div class="studio-shell">
      <div>
        <div class="viewer" aria-label="3D product studio">
          <canvas id="object3d" role="img" aria-label="Interactive 3D model of the fictional Ridge Vase. Drag to orbit, scroll to zoom, use arrow keys to rotate."></canvas>
          <div id="object3d-fallback" class="viewer-fallback">
            <svg viewBox="0 0 520 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Static illustration of the Ridge Vase fallback">
              <rect width="520" height="420" fill="#efe9dd"/>
              <path d="M205 70h110l18 64c78 46 102 122 84 198l-21 70c-27 86-102 126-135 126s-108-40-135-126l-21-70c-18-76 6-152 84-198z" fill="#b9623d" stroke="#2c2b26" stroke-width="4"/>
              <text x="260" y="402" font-family="Georgia,serif" font-size="16" fill="#5c5a52" text-anchor="middle">Static fallback — interactive 3D unavailable</text>
            </svg>
          </div>
          <div class="viewer-note" id="object3d-status">Loading 3D studio…</div>
        </div>
        <p class="help" style="margin-top:10px">Drag to orbit · scroll/pinch to zoom · arrow keys adjust the view. Reduced-motion users get a static render.</p>
      </div>
      <div class="form-wrap">
        <div class="field"><label for="o-material">Glaze / material</label><select id="o-material"><option value="matte">Matte stoneware</option><option value="satin">Satin glaze</option><option value="gloss">Gloss glaze</option></select></div>
        <div class="field"><label for="o-color">Colour</label><select id="o-color"><option value="terracotta">Terracotta</option><option value="chalk">Chalk</option><option value="olive">Olive</option></select></div>
        <div class="field-row"><div class="field"><label for="o-light">Lighting</label><select id="o-light"><option value="day">Daylight</option><option value="evening">Evening</option><option value="studio">Studio</option></select></div><div class="field"><label for="o-view">View</label><select id="o-view"><option value="threeq">Three-quarter</option><option value="front">Front</option><option value="detail">Detail</option><option value="top">Top</option></select></div></div>
        <div class="field"><label for="o-open">Assembly / opening study (illustrative)</label><input id="o-open" type="range" min="0" max="100" value="0"></div>
        <div class="btn-row"><button class="btn" id="o-reset" type="button">Reset view</button><a class="btn btn-fill" href="/examples/retail/products/ridge-vase/">View product</a></div>
        <p class="note">Original conceptual geometry. Not manufactured, not to scale, not installation or safety guidance. Geometry is illustrative only.</p>
      </div>
    </div>"""
    body += endsec()+cta()
    return page('/studio/','3D Product Studio — Ridge Vase','Interactive 3D product studio for the fictional Ridge Vase — real WebGL geometry with orbit, zoom, materials, colour, and lighting controls.', body, '/studio/', extra='<script src="/examples/retail/assets/form3d.js" defer></script>')

def materials_page():
    body = sec('section-white','Materials & glazes','Surface, colour, light.','An interactive procedural glaze study plus plain-language notes on the illustrative materials used across the fictional catalog.')
    body += """<div class="grid-2">
      <div><canvas id="glaze-canvas" aria-label="Procedural ceramic glaze study" style="width:100%;height:340px;border:1px solid var(--line);display:block"></canvas>
        <div class="field-row" style="margin-top:14px"><div class="field"><label for="glaze-style">Finish (procedural study)</label><select id="glaze-style"><option value="matte">Matte</option><option value="satin">Satin</option><option value="gloss">Gloss</option></select></div><div class="field"><label for="glaze-color">Glaze tone</label><input id="glaze-color" type="color" value="#b9623d" style="height:46px;padding:5px"></div></div>
        <p class="help">An original generative glaze study (canvas). Not a manufacturer colour match. Respects reduced-motion with a static render.</p>
      </div>
      <div><div class="card" style="margin-bottom:14px"><h3>Stoneware</h3><p>Dense, tactile ceramic look with a matte or satin surface. Colours: Terracotta, Chalk, Olive, Oat, Clay.</p></div>
      <div class="card" style="margin-bottom:14px"><h3>Linen &amp; cotton weave</h3><p>Washed, textured textiles with a soft hand. Colours: Natural, Clay, Olive, Rust, Sand.</p></div>
      <div class="card" style="margin-bottom:14px"><h3>Powder-coated steel &amp; cast metal</h3><p>Clean architectural finishes for lighting and desk objects. Colours: Chalk, Graphite, Brass tone.</p></div>
      <div class="card"><h3>Paper &amp; canvas</h3><p>Recycled paper goods and heavy canvas carry goods in Kraft, Charcoal, Olive, and Natural.</p><p class="note">General aesthetic notes only — no durability, sustainability, or performance certification claims.</p></div></div>
    </div>"""
    body += endsec()+cta()
    return S('Materials & Finishes','/materials/','Materials','Illustrative material and glaze library with an original procedural glaze study.', body, '')

def gift_finder_page():
    body = sec('section-white','Gift finder','A little direction.','Deterministic, preference-based discovery. No AI inference, no sensitive personal characteristics, no urgency tricks.')
    body += """<div class="form-wrap" id="gift-finder" style="margin-bottom:26px">
      <div class="filter-bar" style="margin-bottom:8px">
        <div class="field"><label for="gf-budget">Budget (illustrative)</label><select id="gf-budget"><option value="any">Any budget</option><option value="3000">Under $30</option><option value="5000">Under $50</option><option value="8000">Under $80</option><option value="20000">Under $200</option></select></div>
        <div class="field"><label for="gf-cat">Category</label><select id="gf-cat"><option value="">Any category</option><option value="ceramics">Ceramics</option><option value="home-objects">Home objects</option><option value="textiles">Textiles</option><option value="stationery">Stationery</option><option value="accessories">Accessories</option><option value="lighting">Lighting</option><option value="gifts">Gifts</option></select></div>
        <div class="field"><label for="gf-color">Colour preference</label><select id="gf-color"><option value="">Any colour</option><option>Terracotta</option><option>Chalk</option><option>Olive</option><option>Oat</option><option>Clay</option><option>Natural</option><option>Rust</option><option>Graphite</option><option>Cream</option></select></div>
        <div class="field"><label for="gf-material">Material</label><select id="gf-material"><option value="">Any material</option><option>Stoneware</option><option>Linen blend</option><option>Cotton weave</option><option>Powder-coated steel</option><option>Heavy canvas</option><option>Brushed aluminum</option><option>Cast metal</option><option>Recycled paper</option><option>Cotton paper</option></select></div>
        <div class="field"><label for="gf-occasion">Occasion (general)</label><select id="gf-occasion"><option value="any">Any</option><option value="housewarming">Housewarming</option><option value="thank-you">Thank you</option><option value="birthday">Birthday</option></select></div>
        <div class="field"><label>Packaging</label><select id="gf-pack" aria-label="Gift packaging preference"><option>Gift box where available</option><option>Recycled wrap</option><option>No preference</option></select></div>
      </div>
    </div>
    <div id="gf-out" aria-live="polite"></div>"""
    body += endsec()+cta()
    return S('Gift Finder','/gift-finder/','Gift discovery','Filter fictional products by budget, category, colour, material, and occasion.', body, '/gift-finder/')

def cart_page():
    body = sec('section-white','Your cart','A simple, honest basket.','Local demo cart. Prices are fictional, in whole cents internally, and totals are recomputed from the shared catalog.')
    body += """<div id="cart-app" class="grid-2">
      <div><div id="cart-empty" hidden><div class="card"><h3>Your cart is empty.</h3><p>Browse the fictional collection or use the gift finder to get started.</p><div class="btn-row"><a class="btn btn-fill" href="/examples/retail/shop/">Shop all</a><a class="btn" href="/examples/retail/gift-finder/">Gift finder</a></div></div></div><div id="cart-lines"></div><div class="btn-row"><button class="btn" id="cart-reset" type="button">Empty cart</button></div></div>
      <div class="card"><h3>Summary</h3><div id="cart-totals"></div><div class="btn-row"><a class="btn btn-fill" href="/examples/retail/checkout/">Continue to checkout</a></div></div>
    </div>"""
    body += endsec()+cta()
    return S('Shopping Cart','/cart/','Cart','Local functional cart with quantity controls, explicit illustrative discount, and clear totals.', body, '/cart/')

def checkout_page():
    body = sec('section-white','Simulated checkout','Review, then confirm.','Choose fictional store pickup or example delivery. On confirmation, stock is revalidated and reserved in the shared local ledger. No real payment, address, or customer identity.')
    body += """<div id="checkout-app" class="grid-2">
      <div class="form-wrap">
        <h3>Order review</h3><div id="co-lines"></div>
        <div class="field" style="margin-top:18px"><label for="co-method">Fulfilment preference</label><select id="co-method"><option value="pickup">Store pickup — Object &amp; Field, 14 Alder Lane (fictional) — $0.00</option><option value="delivery">Example delivery — illustrative fee $12.00</option></select></div>
        <label class="help" style="display:flex;gap:10px;align-items:flex-start;margin-bottom:8px"><input id="co-loyalty" type="checkbox" style="width:auto;min-height:auto;margin-top:3px"> Redeem 100 loyalty points for $5.00 off this order (once)</label>
        <p class="help" id="co-loyalty-note"></p>
        <div class="btn-row"><button class="btn btn-fill" id="co-confirm" type="button">Confirm synthetic order</button><a class="btn" href="/examples/retail/cart/">Back to cart</a></div>
        <div id="co-msg" class="status-msg" aria-live="polite"></div>
        <p class="note">Predefined synthetic customer only. No payment credentials, addresses, or real transactions. Repeated confirmation is blocked while processing and when the cart is empty; stock is revalidated at confirmation.</p>
      </div>
      <div><div class="card"><h3>Totals (demo)</h3><div id="co-totals"></div></div><div class="card" id="co-confirmation" hidden style="margin-top:16px"></div><div class="card" style="margin-top:16px"><h3>Pickup note</h3><p>Selecting pickup creates a pickup request, not an instant reservation. The fictional store team must mark the order “Ready for pickup” before collection in the operations demo.</p><div class="btn-row"><a class="btn" href="/examples/retail/pickup/">Pickup status</a></div></div></div>
    </div>"""
    body += endsec()+cta()
    return S('Simulated Checkout','/checkout/','Checkout','Local-only checkout simulation with stock revalidation, reservations, and illustrative loyalty redemption.', body, '')

def pickup_page():
    body = sec('section-white','Store pickup','Choose pickup, track the demo.','Pickup availability is coordinated with the shared local inventory and order status. A pickup request is not a real reservation until prepared.')
    body += """<div class="grid-2" id="pickup-app"><div class="form-wrap"><h3>Your pickup orders (local demo)</h3><div id="pickup-out"></div><div class="btn-row"><a class="btn btn-fill" href="/examples/retail/checkout/">Go to checkout</a><a class="btn" href="/examples/retail/store/">Store details</a></div><p class="note">Fictional store: Object &amp; Field — 14 Alder Lane. No real location, tracking, notifications, or commitments.</p></div>
    <div class="card"><h3>How pickup works in this demo</h3><ul class="list-line"><li><span>1</span><span>Order placed → status New</span></li><li><span>2</span><span>Store starts preparing → Preparing</span></li><li><span>3</span><span>Order ready → Ready for pickup</span></li><li><span>4</span><span>Collected simulation → Completed</span></li></ul><div class="btn-row"><a class="btn" href="/examples/retail/fulfillment/">Open fulfillment desk</a></div></div></div>"""
    body += endsec()+cta()
    return S('Store Pickup','/pickup/','Pickup','Simulated pickup status synced with orders and inventory.', body, '')

def store_page():
    photo = f'<img src="{STORE_IMG}" alt="Fictional independent design store interior with wooden shelves and ceramics" style="width:100%;border:1px solid var(--line);margin-bottom:24px"><p class="meta">Fictional store study — generated imagery; visual inspection pending.</p>' if STORE_IMG else ''
    body = sec('section-white','The store','A small room, carefully arranged.','Object &amp; Field is imagined as a compact neighborhood design store with a back stockroom, a counter for pickups, and shelves that change with the season.')
    body += f"""<div class="grid-2"><div>{photo}<div class="card"><h3>Visit (fictional)</h3><dl class="kv"><dt>Address</dt><dd>14 Alder Lane (fictional — not a real location)</dd><dt>Hours (example)</dt><dd>Tue–Sat 10:00–18:00 · Sun 12:00–16:00</dd><dt>Pickup</dt><dd>Order preparation and collection demo</dd><dt>Contact</dt><dd>See contact page — demo only</dd></dl></div></div>
    <div><div class="card" style="margin-bottom:14px"><h3>Merchandising</h3><p>Collections are grouped by material and use, with negative space and tactile still lifes. No fabricated store awards, certifications, or real customer stories.</p></div><div class="card" style="margin-bottom:14px"><h3>Local stock</h3><p>Store and depot stock are tracked per variant in the shared demo state. Product pages show both.</p><div class="btn-row"><a class="btn" href="/examples/retail/shop/">Shop the catalog</a></div></div><div class="card"><h3>Operations</h3><p>Try the pickup workflow on the operations desk: prepare, mark ready, complete, or cancel and release stock.</p><div class="btn-row"><a class="btn" href="/examples/retail/dashboard/">Operations desk</a></div></div></div></div>"""
    body += endsec()+cta()
    return S('The Store','/store/','Store','A fictional independent design store experience with local pickup.', body, '')

def account_page():
    body = sec('section-white','Customer account','A local demo account.','Everything here is browser-local demo state — not secure production authentication. No real customer identity or addresses.')
    body += """<div id="account-app">
      <div class="grid-2" style="margin-bottom:26px">
        <div class="card"><h3>Loyalty (demo)</h3><div id="acc-loyalty"></div></div>
        <div class="card"><h3>Wishlist &amp; preferences</h3><p class="meta">Saved variants live in the wishlist page from this same browser-local state.</p><div class="btn-row"><a class="btn" href="/examples/retail/wishlist/">Open wishlist</a><a class="btn" href="/examples/retail/loyalty/">Loyalty details</a></div></div>
      </div>
      <div class="card" style="margin-bottom:26px"><h3>Order history</h3><div id="acc-orders"></div></div>
      <div class="grid-2" style="margin-bottom:26px">
        <div class="card"><h3>Returns</h3><p class="meta">Request a return from any completed order above. Requests go to human review in the demo operations desk.</p><div id="acc-returns"></div></div>
        <div class="card"><h3>Support request (simulated)</h3><form id="support-form"><div class="field"><label for="support-msg">Predefined-style note (no personal data)</label><textarea id="support-msg" maxlength="160" placeholder="Example: question about demo order status."></textarea></div><button class="btn" type="submit">Send demo request</button></form><div id="acc-support" style="margin-top:14px"></div></div>
      </div>
      <div class="btn-row"><button class="btn js-reset-all" type="button">Reset all local demo data</button></div>
    </div>"""
    body += endsec()+cta()
    return S('Customer Account','/account/','Account','Simulated customer dashboard with orders, loyalty, returns, and support.', body, '')

def orders_page():
    body = sec('section-white','Order History','Every synthetic order.','Orders created in the demo checkout appear here with status and available actions. No real orders or payments exist.')
    body += '<div id="orders-app"><div class="card"><div id="acc-orders"></div></div><div class="card" style="margin-top:16px"><h3>Returns</h3><div id="acc-returns"></div></div><div class="btn-row"><button class="btn js-reset-all" type="button">Reset all local demo data</button></div></div>'
    body += endsec()+cta()
    return S('Order History','/orders/','Orders','Synthetic order history with pickup and return status.', body, '')

def loyalty_page():
    body = sec('section-white','Loyalty','Simple, transparent rewards.','Earn 1 point per $1 of completed demo orders. Redeem 100 points for $5.00 off once at checkout. No dark patterns, no real subscription, no cash value.')
    body += """<div class="grid-2" id="orders-app"><div class="card"><h3>Your balance</h3><div id="acc-loyalty"></div><div class="btn-row"><a class="btn" href="/examples/retail/checkout/">Use at checkout</a></div></div><div class="card"><h3>Rules</h3><ul class="list-line"><li><span>Earning</span><span>1 point / $1 completed order</span></li><li><span>Redemption</span><span>100 points = $5.00 off</span></li><li><span>Usage</span><span>Once per order</span></li><li><span>Redeemed credits</span><span>Not counted as new cash</span></li></ul><p class="note">Demo loyalty only. Points are local and lose nothing by waiting; there is no expiry pressure.</p></div></div>"""
    body += endsec()+cta()
    return S('Loyalty','/loyalty/','Loyalty','A transparent fictional loyalty demonstration.', body, '')

def inventory_page():
    body = sec('section-white','Inventory management','Variant-level stock.','Shared synthetic inventory across store and depot. Reserved units derive from active orders. Adjustments are explicit and recorded in a ledger.')
    body += """<div id="inventory-app">
      <div class="form-wrap" style="margin-bottom:22px"><h3>Stock adjustment (demo)</h3><form id="inv-form"><div class="filter-bar" style="margin-bottom:8px"><div class="field"><label for="adj-sku">Variant</label><select id="adj-sku"></select></div><div class="field"><label for="adj-loc">Location</label><select id="adj-loc"><option value="store">Store</option><option value="depot">Depot</option></select></div><div class="field"><label for="adj-delta">Change (+/−)</label><input id="adj-delta" type="number" value="1" step="1"></div><div class="field"><label for="adj-reason">Reason</label><input id="adj-reason" type="text" placeholder="Example: count correction"></div></div><button class="btn btn-fill" type="submit">Record adjustment</button></form><p class="note">Adjustments cannot take stock negative. This is a local synthetic ledger, not a production inventory system.</p></div>
      <div class="card" style="margin-bottom:22px"><h3>Stock on hand</h3><div class="table-wrap"><table><thead><tr><th>Variant</th><th>SKU</th><th>Store</th><th>Depot</th><th>Reserved</th><th>Total available</th><th>Flag</th></tr></thead><tbody id="inv-body"></tbody></table></div></div>
      <div class="card"><h3>Inventory ledger</h3><div id="inv-ledger"></div></div>
    </div>"""
    body += endsec()+cta()
    return S('Inventory Management','/inventory/','Operations','Variant-level stock, reservations, adjustments, and ledger.', body, '')

def fulfillment_page():
    body = sec('section-white','Order Fulfillment','Move orders through the workflow.','New → Preparing → Ready for pickup / Dispatched → Completed. Cancellations release eligible reserved stock. Invalid transitions are blocked.')
    body += '<div id="fulfillment-app"><div class="card"><h3>Orders</h3><div id="fulfillment-orders"></div></div><p class="note">Synthetic orders only. Completing an order awards loyalty points once. No real dispatch or customer contact.</p></div>'
    body += endsec()+cta()
    return S('Order Fulfillment','/fulfillment/','Operations','Simulated order workflow and pickup preparation.', body, '')

def dashboard_page():
    body = sec('section-white','Retail operations','One connected back office.','Summary of orders, stock, reservations, and returns — plus fulfillment actions and human-reviewed return decisions. Local demo only.')
    body += """<div id="dashboard-app">
      <div id="dash-summary" style="margin-bottom:22px"></div>
      <div class="card" style="margin-bottom:22px"><h3>Order fulfillment</h3><div id="fulfillment-orders"></div></div>
      <div class="card" style="margin-bottom:22px"><h3>Returns review</h3><p class="meta">Accept and restock only resalable items. Damaged/opened returns should not be restocked automatically.</p><div id="ops-returns"></div></div>
      <div class="grid-3"><a class="card-link" href="/examples/retail/inventory/"><span class="kicker">Inventory</span><h3>Stock &amp; ledger</h3></a><a class="card-link" href="/examples/retail/fulfillment/"><span class="kicker">Fulfillment</span><h3>Orders &amp; pickup</h3></a><a class="card-link" href="/examples/retail/calculator/"><span class="kicker">Finance</span><h3>Business calculator</h3></a></div>
    </div>"""
    body += endsec()+cta()
    return S('Retail Operations Dashboard','/dashboard/','Operations','Simulated retail operations workspace with orders, returns, and inventory links.', body, '')

def calculator_page():
    body = sec('section-white','Retail business-value calculator','Growth, honestly modeled.','An editable model for how better digital discovery, pickup, retention, and admin automation might affect a physical retailer. Distinguishes incremental sales from channel switching and constrains them with inventory and fulfillment capacity.')
    inputs = [
      ('Demand & online conversion', [
        ('c-visits','Additional qualified digital visits / month',1200),('c-conv','Online conversion %',2.5),('c-aov','Average order value ($)',56),
        ('c-margin','Merchandise contribution margin %',50),('c-switch','Channel-switch share of digital orders % (replaces in-store)',25)]),
      ('Inventory & fulfillment capacity', [
        ('c-invcap','Available inventory units / month',120),('c-ffcap','Fulfillment orders capacity / month',45),('c-ffcost','Fulfillment cost per order ($)',8.50),('c-proc','Payment processing % of online net',2.5)]),
      ('Store & pickup', [
        ('c-storevisits','Additional store visits / month',80),('c-storeconv','Store-visit conversion %',35),('c-pickup','Pickup share of store visits % (excluded from extra store sales)',40)]),
      ('Returns, discounts & retention', [
        ('c-returns','Return rate %',6),('c-disc','Discount rate %',5),('c-repeat','Repeat purchase rate %',35),('c-repeats','Additional repeat orders per retained customer / yr',1.2)]),
      ('Costs & investment', [
        ('c-avoid','Actual avoidable expenses / month ($)',0),('c-setup','Setup investment ($)',5000),('c-monthly','Monthly service cost ($)',800)]),
    ]
    html = '<div id="retail-calc" class="grid-2"><div class="form-wrap">'
    for title, fields in inputs:
        html += f'<h3 style="margin:22px 0 14px">{esc(title)}</h3>'
        for i in range(0,len(fields),2):
            html += '<div class="field-row">'
            for fid,label,val in fields[i:i+2]:
                html += f'<div class="field"><label for="{fid}">{esc(label)}</label><input id="{fid}" type="number" min="0" step="any" value="{val}"></div>'
            html += '</div>'
    html += '<div class="btn-row"><button class="btn" id="calc-reset" type="button">Reset defaults</button></div></div><div><h3 style="margin-bottom:16px">Scenario output</h3><div id="calc-out"></div></div></div>'
    body += html
    body += endsec()
    return S('Business-Value Calculator','/calculator/','Calculator','Editable, capacity-constrained retail financial model with transparent formulas.', body, '')

def journal_page():
    body = sec('section-white','Journal','Notes from the shop.','Short fictional editorial notes on choosing, caring for, and living with everyday objects.')
    body += """<div class="grid-3">
      <div class="card"><span class="kicker" style="font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--olive);display:block;margin-bottom:8px">Choosing</span><h3>Buy less, choose slowly</h3><p>A general note on considering how an object will be used before bringing it home. Fictional editorial copy.</p></div>
      <div class="card"><span class="kicker" style="font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--olive);display:block;margin-bottom:8px">Care</span><h3>Living with ceramics</h3><p>Dust with a soft cloth and hand wash where appropriate. General care notes only — follow any actual product care instructions.</p></div>
      <div class="card"><span class="kicker" style="font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--olive);display:block;margin-bottom:8px">Shop</span><h3>Why local pickup matters</h3><p>A short demo essay on connecting the digital storefront with a physical shop. No real customer story.</p></div>
    </div><p class="note">Fictional editorial content. General information only.</p>"""
    body += endsec()+cta()
    return S('Journal','/journal/','Journal','Fictional editorial notes from Object & Field.', body, '')

def misc_pages():
    out=[]
    out.append(('/search/', S('Search & Discovery','/search/','Search','Search the shared fictional catalog.','<section class="section section-white"><div class="section-inner"><div class="form-wrap" id="search-app"><div class="field"><label for="search-q">Search products, materials, colours, collections</label><input id="search-q" type="search" placeholder="Try “vase”, “linen”, “lamp”, “tote”…"></div><p class="meta" id="search-count" aria-live="polite"></p><div id="search-results"></div></div></div></section>'+cta(), '')))
    out.append(('/compare/', S('Compare Products','/compare/','Compare','Compare two fictional products side by side.','<section class="section section-white"><div class="section-inner"><div id="compare-app" class="form-wrap"><div class="field-row"><div class="field"><label for="cmp-a">Product A</label><select id="cmp-a"></select></div><div class="field"><label for="cmp-b">Product B</label><select id="cmp-b"></select></div></div><div id="cmp-out" style="margin-top:20px"></div><p class="note">Illustrative comparison only — no tested ratings, certifications, or manufacturer specifications.</p></div></div></section>'+cta(), '')))
    out.append(('/wishlist/', S('Wishlist','/wishlist/','Wishlist','Saved variants, stored locally.','<section class="section section-white"><div class="section-inner"><div id="wishlist-app"><div class="product-grid" id="wish-grid"></div></div></div></section>'+cta(), '')))
    out.append(('/about/', S('About Object & Field','/about/','About','A fictional independent retail demonstration.','<section class="section section-white"><div class="section-inner"><div class="grid-2"><div class="prose"><h2>A connected shop demo</h2><p>Object &amp; Field is a fictional independent design store created by DeployLocal to demonstrate editorial merchandising, product discovery, a real 3D product studio, connected cart and pickup, customer loyalty, operations, and honest financial modeling.</p><p>No real store, products, inventory, orders, or payments exist.</p></div><div class="card"><h3>What\'s inside</h3><ul class="list-line"><li><span>Catalog</span><span>12 fictional products</span></li><li><span>3D product studio</span><span>Real WebGL geometry</span></li><li><span>Pickup &amp; operations</span><span>Shared local state</span></li><li><span>Calculator</span><span>Capacity-constrained model</span></li></ul></div></div></div></section>'+cta(), '')))
    out.append(('/faq/', S('FAQ','/faq/','FAQ','Straight answers.','<section class="section section-white"><div class="section-inner"><div class="faq-list">'
      '<div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq1" id="faq1q">Is this a real store?</button><div class="faq-a" id="faq1" role="region" aria-labelledby="faq1q" hidden><p>No. Object &amp; Field is a fictional demonstration by DeployLocal. No real products, store location, or orders exist.</p></div></div>'
      '<div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq2" id="faq2q">Can I really buy or pick up an order?</button><div class="faq-a" id="faq2" role="region" aria-labelledby="faq2q" hidden><p>No. Cart, checkout, pickup, and loyalty are local browser demos. No payments, orders, or reservations are real.</p></div></div>'
      '<div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq3" id="faq3q">Is the 3D product studio real 3D?</button><div class="faq-a" id="faq3" role="region" aria-labelledby="faq3q" hidden><p>Yes — it renders original procedural geometry using WebGL in your browser. It is a conceptual product study, not a photographed or manufactured product.</p></div></div>'
      '<div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq4" id="faq4q">How does inventory work in the demo?</button><div class="faq-a" id="faq4" role="region" aria-labelledby="faq4q" hidden><p>A single synthetic inventory state is shared across product pages, cart, checkout, returns, and the operations desk. Orders reserve units, cancellations release eligible reservations, and returns restock only when explicitly accepted as resalable. It is not production transactional software.</p></div></div>'
      '</div></div></section>'+cta(), '')))
    out.append(('/contact/', S('Contact','/contact/','Contact','Demo only.','<section class="section section-white"><div class="section-inner"><div class="grid-2"><div class="prose"><p>Object &amp; Field is a fictional demonstration. For DeployLocal, visit the main site.</p><div class="btn-row"><a class="btn btn-fill" href="https://www.deploylocal.app/">DeployLocal</a><a class="btn" href="/industries/retail/">Retail showcase</a></div></div><div class="card"><h3>Demo note</h3><p>No real store address, phone number, or order inbox is provided because this is not a real business.</p></div></div></div></section>', '')))
    return out

def concept_pages():
    a = S('Concept A — Collected Living','/concepts/collected-living/','Concept A (provisional flagship)','Warm paper, olive, terracotta, graphite. Contemporary editorial, museum-store merchandising, measurable individuality.',
        '<section class="section section-white"><div class="section-inner"><div class="grid-2"><div><h2>Collected Living</h2><p class="lead">A warm, editorial direction led by composition, negative space, and material still lifes. It should feel selected by a person, not generated by a template.</p><p><strong>Status:</strong> provisional flagship. Founder retains final choice.</p></div><div class="card" style="background:#f5f1e8"><div class="eyebrow">Palette</div><h3>Paper / Olive / Terracotta</h3><p>Warm paper, olive ink, terracotta accent, natural wood, graphite.</p></div></div></div></section>'+cta(), '')
    b = S('Concept B — Everyday Objects','/concepts/everyday-objects/','Concept B (preserved)','Ultramarine, marigold, coral, architectural white. Colour-blocked, modular, playful.',
        '<section class="section section-white"><div class="section-inner"><div class="grid-2"><div><h2>Everyday Objects</h2><p class="lead">A bolder, colour-blocked direction using modular product compositions and playful typography. Preserved as an alternative.</p><p><strong>Status:</strong> preserved concept. Founder retains final choice.</p></div><div class="card" style="background:#1c2f8f;color:#fff;border-color:#1c2f8f"><div class="eyebrow" style="color:#ffd166">Palette</div><h3 style="color:#fff">Ultramarine / Marigold / Coral</h3><p style="color:#e6e9ff">Bold, accessible, contemporary consumer culture.</p></div></div></div></section>'+cta(), '')
    return [('/concepts/collected-living/',a), ('/concepts/everyday-objects/',b)]

def showcase_html():
    return """<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Object &amp; Field — DeployLocal Retail Showcase</title>
<meta name="description" content="A fictional independent retail demo by DeployLocal: editorial storefront, product discovery, real 3D product studio, cart, store pickup, account, and operations.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&display=swap" rel="stylesheet">
<style>
:root{--ink:#26261f;--paper:#f5f1e8;--olive:#4f5a3c;--terra:#8f4a2a;--display:'Fraunces',Georgia,serif;--sans:'DM Sans',Arial,sans-serif}
*{box-sizing:border-box}body{margin:0;font-family:var(--sans);background:var(--paper);color:var(--ink);line-height:1.7}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}.top{padding:16px 0;border-bottom:1px solid #d7cfbf;position:sticky;top:0;background:rgba(245,241,232,.96);backdrop-filter:blur(8px);z-index:10}
.top .wrap{display:flex;justify-content:space-between;gap:16px;align-items:center;flex-wrap:wrap}
.brand{font-family:var(--display);font-size:1.8rem;text-decoration:none;color:inherit;font-weight:600}
.btn{display:inline-flex;padding:14px 22px;border:1px solid #26261f;text-decoration:none;font-weight:700;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:inherit}
.btn-fill{background:#26261f;color:#f5f1e8}
.hero{padding:52px 0 26px}.eyebrow{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--olive);margin-bottom:12px}
h1{font-family:var(--display);font-size:clamp(2.6rem,7vw,5.4rem);line-height:1.0;margin:0 0 16px;font-weight:500}h2{font-family:var(--display);font-size:clamp(1.8rem,4vw,3rem);line-height:1.1;margin:0 0 12px;font-weight:500}
.lead{font-size:1.08rem;color:#44433d;max-width:760px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:26px 0}
.card{border:1px solid #d7cfbf;background:#fbf9f4;padding:22px}.card p{margin:0;color:#555;font-size:15px}
.preview{border:1px solid #d7cfbf;background:#fff;margin:26px 0}.preview-bar{padding:12px 16px;border-bottom:1px solid #d7cfbf;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.dot{width:10px;height:10px;border-radius:50%;background:#26261f}.url{font-size:12px;color:#666;margin-left:auto}
iframe{width:100%;height:min(78vh,900px);border:0;display:block;background:#fff}
.toggle{font:700 11px var(--sans);letter-spacing:.08em;text-transform:uppercase;padding:10px 14px;border:1px solid #26261f;background:transparent;cursor:pointer}.toggle.active{background:#26261f;color:#f5f1e8}
.note{font-size:13px;color:#666;margin:14px 0 0}.section{padding:40px 0;border-top:1px solid #d7cfbf}.footer{padding:26px 0 44px;border-top:1px solid #d7cfbf;font-size:13px;color:#555}
@media(max-width:800px){.grid{grid-template-columns:1fr}iframe{height:72vh}}
</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="https://www.deploylocal.app/">DeployLocal</a><a class="btn btn-fill" href="/examples/retail/" target="_blank" rel="noopener">Open Full Website</a></div></div>
<main>
<section class="hero"><div class="wrap"><div class="eyebrow">Retail showcase — fictional demo</div><h1>Object &amp; Field</h1><p class="lead">An independent design store concept by DeployLocal. Editorial storefront, shared-catalog discovery, a real 3D product studio, functional cart and checkout, store pickup, customer loyalty, operations desk, and a capacity-constrained financial model.</p><p class="note"><strong>Fictional concept.</strong> No real store, products, inventory, orders, or payments.</p></div></section>
<section><div class="wrap"><div class="preview">
  <div class="preview-bar"><span class="dot"></span><span class="dot" style="background:#8f4a2a"></span><span class="dot" style="background:#ccc"></span><span style="font-weight:700;font-size:13px;margin-left:8px">Live demo preview</span><span class="url">/examples/retail/</span></div>
  <div style="padding:12px 16px;border-bottom:1px solid #ddd;display:flex;gap:10px;flex-wrap:wrap"><button class="toggle active" data-view="desktop" type="button">Desktop</button><button class="toggle" data-view="mobile" type="button">Mobile</button><a class="btn" href="/examples/retail/" target="_blank" rel="noopener" style="margin-left:auto">Open Full Website</a></div>
  <div id="frame-wrap" style="background:#e8e2d8;padding:0;transition:padding .2s ease"><iframe id="preview" src="/examples/retail/" title="Object & Field demo preview" loading="lazy"></iframe></div>
</div></div></section>
<section class="section"><div class="wrap"><div class="eyebrow">What's inside</div><h2>Editorial retail, connected end to end.</h2><div class="grid">
  <div class="card"><h3 style="font-family:var(--display);font-size:1.5rem;margin:0 0 8px">Discover &amp; configure</h3><p>Shared-catalog search and filters, variant-aware product pages, gift finder, compare, wishlist, and a real WebGL 3D product studio.</p></div>
  <div class="card"><h3 style="font-family:var(--display);font-size:1.5rem;margin:0 0 8px">Cart, checkout &amp; pickup</h3><p>Local commerce state with reservations, stock revalidation, duplicate-confirm protection, pickup workflow, and explicit example discounts.</p></div>
  <div class="card"><h3 style="font-family:var(--display);font-size:1.5rem;margin:0 0 8px">Account &amp; operations</h3><p>Customer dashboard with orders, loyalty, returns and support; operations desk with inventory ledger, fulfillment, return decisions, and financial model.</p></div>
</div></div></section>
</main>
<div class="footer"><div class="wrap">© 2026 DeployLocal. Object &amp; Field is a fictional demonstration. No real products or services.</div></div>
<script>
const frame=document.getElementById('preview');const wrap=document.getElementById('frame-wrap');
document.querySelectorAll('[data-view]').forEach(btn=>btn.addEventListener('click',()=>{
  document.querySelectorAll('[data-view]').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
  if(btn.dataset.view==='mobile'){wrap.style.padding='24px';wrap.style.display='flex';wrap.style.justifyContent='center';frame.style.width='390px';frame.style.height='780px';frame.style.border='1px solid #d7cfbf';}
  else{wrap.style.padding='0';wrap.style.display='block';frame.style.width='100%';frame.style.height='min(78vh,900px)';frame.style.border='0';}
}));
</script></body></html>"""

CATS = [
 ('ceramics','Ceramics','Clay & glaze','Vessels and tableware for everyday rituals.','Fictional stoneware studies with matte and satin surfaces. Inclusive, general-product language only.'),
 ('home-objects','Home Objects','Work surface','Small objects for desks, shelves, and doorways.','Trays, bookends, and quiet functional pieces.'),
 ('textiles','Textiles','Quiet rooms','Throws and cushions with texture and warmth.','Woven and washed textiles for sofas, chairs, and reading nooks.'),
 ('stationery','Stationery','Paper goods','Notebooks and cards for notes worth keeping.','Recycled paper and simple formats for daily writing.'),
 ('accessories','Accessories','Carry goods','One well-made everyday tote.','Heavy canvas, gusseted base, quiet details.'),
 ('lighting','Lighting','Light studies','Compact architectural lamps.','Cylindrical forms that give a warm pool of light.'),
 ('gifts','Gifts','Gift edit','Easy things to give.','Small objects and vessels for housewarmings and thank-yous.'),
]

def collections_index():
    cards=''
    for cat,title,kicker,lead,copy in CATS:
        cards+=f'<a class="card-link" href="/examples/retail/collections/{cat}/"><span class="kicker">{esc(kicker)}</span><h3>{esc(title)}</h3><p>{esc(lead)}</p></a>'
    body = sec('section-white','Collections','Seven ways in.','Browse the fictional catalog by collection. Every collection page uses the same shared product data as search, cart, and operations.')
    body += f'<div class="grid-3">{cards}</div>' + endsec() + cta()
    return S('Collections','/collections/','Collections','Browse Object & Field collections.', body, '/collections/')

def new_arrivals():
    body = sec('section-white','New arrivals','Just added.','The newest fictional products in the catalog.')
    body += '<div class="product-grid" data-mount-grid="" data-only="new"></div>' + endsec() + cta()
    return S('New Arrivals','/new-arrivals/','New','New fictional arrivals.', body, '')
def seasonal():
    body = sec('section-white','Seasonal edit','For slower evenings.','A fictional seasonal selection of warm textiles and small vessels.')
    body += '<div class="product-grid" data-mount-grid="" data-only="seasonal"></div>' + endsec() + cta()
    return S('Seasonal Collection','/seasonal/','Seasonal','Seasonal fictional collection.', body, '')

def build():
    (EX/'assets').mkdir(parents=True, exist_ok=True)
    (EX/'assets'/'objectfield.css').write_text(CSS, encoding='utf-8')
    (EX/'assets'/'objectfield.js').write_text(JS_HTML, encoding='utf-8')
    pages=[]
    pages.append(('/', home_page()))
    pages.append(('/shop/', shop_page()))
    pages.append(('/collections/', collections_index()))
    for cat,title,kicker,lead,copy in CATS:
        pages.append((f'/collections/{cat}/', collection_page(f'/collections/{cat}/', title, kicker, lead, cat, copy)))
    pages.append(('/new-arrivals/', new_arrivals()))
    pages.append(('/seasonal/', seasonal()))
    for p in CATALOG:
        pages.append((f'/products/{p["slug"]}/', product_page(p)))
    pages.append(('/studio/', studio_page()))
    pages.append(('/materials/', materials_page()))
    pages.append(('/gift-finder/', gift_finder_page()))
    pages.append(('/compare/', [x for x in misc_pages() if x[0]=='/compare/'][0][1])) if False else None
    # build misc explicitly to avoid re-running
    misc = dict(misc_pages())
    for c in concept_pages(): pages.append(c)
    pages.append(('/cart/', cart_page()))
    pages.append(('/checkout/', checkout_page()))
    pages.append(('/pickup/', pickup_page()))
    pages.append(('/store/', store_page()))
    pages.append(('/account/', account_page()))
    pages.append(('/orders/', orders_page()))
    pages.append(('/loyalty/', loyalty_page()))
    pages.append(('/inventory/', inventory_page()))
    pages.append(('/fulfillment/', fulfillment_page()))
    pages.append(('/dashboard/', dashboard_page()))
    pages.append(('/calculator/', calculator_page()))
    pages.append(('/journal/', journal_page()))
    for k in ['/search/','/compare/','/wishlist/','/about/','/faq/','/contact/']:
        pages.append((k, misc[k]))
    seen=set(); uniq=[]
    for s,h in pages:
        if not h or s in seen: continue
        seen.add(s); uniq.append((s,h))
    for slug,html in uniq: write_page(slug, html)
    print('total pages:', len(uniq))
    out = ROOT/'industries'/'retail'/'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(showcase_html(), encoding='utf-8')
    print('wrote showcase')
    print('routes:', json.dumps([s for s,_ in uniq]))

if __name__=='__main__':
    build()
