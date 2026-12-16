#!/usr/bin/env python3
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / 'site-source'
EX = ROOT / 'examples' / 'barbershops'
AS = '/assets/omega/crowncoal'
BRAND = 'Crown & Coal Barber Co.'
DISC = 'Fictional demonstration by DeployLocal. Not a real barbershop. No real appointments, walk-ins, products, memberships, or services.'

PAGES = [
    ('/','Home'), ('/philosophy/','Shop Philosophy'), ('/services/','Grooming Services'),
    ('/signature-cuts/','Signature Haircuts'), ('/precision-cuts/','Short & Precision Cuts'),
    ('/longer-styles/','Longer Styles'), ('/texture-grooming/','Texture-Focused Grooming'),
    ('/beard/','Beard Styling'), ('/shave/','Shave Service Information'), ('/packages/','Grooming Packages'),
    ('/barbers/','Barber Directory'), ('/barbers/marlowe/','Marlowe — Barber Profile'),
    ('/barbers/jett/','Jett — Barber Profile'), ('/barbers/sage/','Sage — Barber Profile'),
    ('/lookbook/','Haircut Lookbook'), ('/lookbook/short-crops/','Lookbook: Short Crops'),
    ('/lookbook/texture/','Lookbook: Texture & Movement'), ('/explorer/','Style Explorer'),
    ('/beard-studio/','Beard & Grooming Studio'), ('/experience/','Shop Experience'),
    ('/menu/','Service Menu & Pricing'), ('/booking/','Appointment Booking'),
    ('/queue/','Walk-In Queue'), ('/membership/','Membership & Loyalty'),
    ('/products/','Grooming Product Collection'), ('/dashboard/','Customer Dashboard'),
    ('/desk/','Shop Operations Desk'), ('/calculator/','Business-Value Calculator'),
    ('/journal/','Grooming Journal'), ('/about/','About'), ('/faq/','FAQ'), ('/contact/','Contact'),
    ('/concepts/modern-heritage/','Concept A — Modern Heritage'),
    ('/concepts/cut-culture/','Concept B — Cut Culture'),
]

NAV = [('Services','/services/'),('Lookbook','/lookbook/'),('Barbers','/barbers/'),('Book','/booking/'),('Queue','/queue/'),('Shop','/menu/')]

def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

def head(title, desc, path, extra=''):
    canon = f'https://www.deploylocal.app/examples/barbershops{path}'
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} — {BRAND} | DeployLocal</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#111111">
<link rel="canonical" href="{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect fill='%23111111' width='32' height='32'/%3E%3Ctext x='16' y='22' font-size='18' font-family='Arial Black,Arial,sans-serif' fill='%23f5f1ea' text-anchor='middle'%3ECC%3C/text%3E%3Crect x='7' y='24' width='18' height='2' fill='%23d63c2f'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=DM+Sans:wght@400;500;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/examples/barbershops/assets/crowncoal.css">{extra}
</head>"""

def nav_html(active):
    items=[]
    for label,href in NAV:
        cls=' class="active"' if active==href else ''
        items.append(f'<a href="/examples/barbershops{href}"{cls}>{label}</a>')
    return ''.join(items)

def header_html(active=''):
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="disclosure" role="region" aria-label="Demonstration notice">{DISC}</div>
<header class="site-header">
  <a class="wordmark" href="/examples/barbershops/">
    <span class="wm-mark" aria-hidden="true"><svg viewBox="0 0 44 44" width="38" height="38" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="22" cy="22" r="20" stroke="currentColor" stroke-width="2"/><path d="M13 28l4-12 5 7 5-7 4 12" stroke="currentColor" stroke-width="2" fill="none"/><path d="M13 31h18" stroke="#d63c2f" stroke-width="2"/></svg></span>
    <span class="wm-name">CROWN <span class="wm-and">&amp;</span> COAL <span class="wm-sub">BARBER CO.</span></span>
  </a>
  <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button>
  <nav id="site-nav" class="site-nav" aria-label="Primary">{nav_html(active)}<a class="nav-cta" href="/examples/barbershops/booking/">Book a chair</a></nav>
</header>"""

def footer_html():
    return f"""<footer class="site-footer">
  <div class="footer-grid">
    <div><div class="footer-brand">CROWN &amp; COAL</div><p class="footer-tag">Good cuts. No nonsense.</p><p class="footer-small">A fictional barbershop demonstration by DeployLocal. No real services, appointments, or products.</p></div>
    <div><div class="footer-head">The Shop</div><ul class="footer-links"><li><a href="/examples/barbershops/services/">Services</a></li><li><a href="/examples/barbershops/lookbook/">Lookbook</a></li><li><a href="/examples/barbershops/barbers/">Barbers</a></li><li><a href="/examples/barbershops/menu/">Menu &amp; pricing</a></li></ul></div>
    <div><div class="footer-head">Book</div><ul class="footer-links"><li><a href="/examples/barbershops/booking/">Appointment</a></li><li><a href="/examples/barbershops/queue/">Walk-in queue</a></li><li><a href="/examples/barbershops/membership/">Membership</a></li><li><a href="/examples/barbershops/products/">Products</a></li></ul></div>
    <div><div class="footer-head">Demo</div><ul class="footer-links"><li><a href="/examples/barbershops/dashboard/">Customer dashboard</a></li><li><a href="/examples/barbershops/desk/">Shop desk</a></li><li><a href="/examples/barbershops/calculator/">Value calculator</a></li><li><a href="/industries/barbershops/">Showcase</a></li></ul></div>
  </div>
  <div class="footer-bottom"><span>© 2026 Crown &amp; Coal Barber Co. · Fictional concept by <a href="https://www.deploylocal.app/">DeployLocal</a></span><span class="footer-bottom-links"><a href="/examples/barbershops/faq/">FAQ</a> <a href="/examples/barbershops/contact/">Contact</a></span></div>
</footer>
<script src="/examples/barbershops/assets/crowncoal.js" defer></script>
</body></html>"""

def page(path,title,desc,body,active='',extra=''):
    return head(title,desc,path,extra)+header_html(active)+f'<main id="main">{body}</main>'+footer_html()

def write_page(rel, content):
    p = EX / rel.strip('/') / 'index.html' if rel != '/' else EX / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')
    print('wrote', rel)

CSS = r'''
:root{--black:#111111;--ink:#1a1a1a;--paper:#f5f1ea;--white:#fbf9f5;--red:#b52b20;--red2:#9e241b;--bone:#e8e2d8;--line:#d6d0c5;--muted:#5f5d58;--display:'Bebas Neue','Arial Black',Impact,sans-serif;--sans:'DM Sans','Avenir Next','Segoe UI',Arial,sans-serif;--max:1280px;--pad:clamp(20px,4vw,72px);--t:200ms ease}
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.7;overflow-x:hidden}img{max-width:100%;display:block;height:auto}a{color:inherit}p{margin:0 0 1.1em}ul,ol{margin:0 0 1.1em;padding-left:1.3em}
h1,h2,h3,h4{font-family:var(--display);line-height:.95;letter-spacing:.02em;margin:0 0 .4em;color:var(--black);font-weight:400;text-transform:uppercase}
h1{font-size:clamp(3rem,9vw,7.5rem)}h2{font-size:clamp(2rem,5vw,4.2rem)}h3{font-size:clamp(1.3rem,2.4vw,2rem)}
.lead{font-size:clamp(1rem,1.8vw,1.22rem);color:#3f3d39;max-width:760px;line-height:1.8}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--red);display:flex;align-items:center;gap:14px;margin-bottom:18px}
.eyebrow::before{content:'';width:28px;height:2px;background:var(--red);flex:0 0 auto}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;width:auto;height:auto;padding:12px 18px;background:var(--black);color:#fff;z-index:10000}
.disclosure{background:#111;color:#d8d2c8;font-size:12px;padding:10px var(--pad);text-align:center;border-bottom:1px solid #333}
.site-header{position:sticky;top:0;z-index:500;background:rgba(245,241,234,.96);backdrop-filter:blur(8px);border-bottom:2px solid var(--black);padding:0 var(--pad);display:flex;align-items:center;justify-content:space-between;min-height:76px;gap:20px}
.wordmark{display:inline-flex;align-items:center;gap:12px;text-decoration:none;color:var(--black)}
.wm-mark{display:flex}.wm-name{font-family:var(--display);font-size:1.7rem;letter-spacing:.04em;line-height:1}
.wm-and{color:var(--red)}.wm-sub{font-family:var(--sans);font-size:10px;letter-spacing:.2em;font-weight:700;display:inline-block;margin-left:6px;vertical-align:middle}
.site-nav{display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.site-nav a{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;color:#333;padding:6px 0;border-bottom:2px solid transparent}
.site-nav a:hover,.site-nav a.active{color:var(--black);border-bottom-color:var(--red)}
.nav-cta{padding:12px 18px !important;border:2px solid var(--black)!important;background:var(--black);color:var(--paper)!important}
.nav-cta:hover{background:var(--red)!important;border-color:var(--red)!important}
.nav-toggle{display:none;background:none;border:2px solid var(--black);width:46px;height:46px;padding:10px;cursor:pointer;flex-direction:column;justify-content:center;gap:6px}
.nav-toggle span{display:block;height:2px;background:var(--black)}
.section{padding:clamp(52px,7vw,100px) var(--pad)}.section-inner{max-width:var(--max);margin:0 auto}
.section-black{background:var(--black);color:#e8e2d8}.section-black h2,.section-black h3,.section-black h4{color:var(--paper)}.section-black .lead{color:#d0c9bf}.section-black .eyebrow{color:#ff6a5c}.section-black .eyebrow::before{background:#ff6a5c}
.section-bone{background:var(--bone)}.section-white{background:var(--white)}
.grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,64px);align-items:start}.grid-2>*{min-width:0}.grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.grid-4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.v-center{align-items:center}
.btn{display:inline-flex;align-items:center;gap:10px;padding:15px 26px;font:700 12px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;border:2px solid var(--black);color:var(--black);background:transparent;cursor:pointer;min-height:48px}
.btn:hover{background:var(--black);color:var(--paper)}.btn-fill{background:var(--black);color:var(--paper)}.btn-fill:hover{background:var(--red);border-color:var(--red)}
.btn-red{border-color:var(--red);color:var(--red)}.btn-red:hover{background:var(--red);color:#fff}
.section-black .btn-red{border-color:#ff766a;color:#ff766a}.section-black .btn-red:hover{background:#ff766a;color:#111}
.btn-light{border-color:var(--paper);color:var(--paper)}.btn-light:hover{background:var(--paper);color:var(--black)}
.btn-row{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
.hero{padding:clamp(30px,4vw,56px) var(--pad) clamp(40px,5vw,80px);border-bottom:2px solid var(--black);overflow:hidden}
.hero-inner{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(24px,4vw,56px);align-items:end}
.hero-copy{padding:10px 0}.hero-copy h1{max-width:900px}.hero-copy .lead{margin-top:22px;max-width:620px}
.hero-media{position:relative;background:#d8d2c8;border:2px solid var(--black);min-height:420px;overflow:hidden}
.hero-media .poster{width:100%;height:100%;min-height:420px;display:flex;align-items:flex-end;padding:28px;background:linear-gradient(135deg,#1a1a1a 0%,#2b2b2b 40%,#d63c2f 40%,#d63c2f 43%,#f5f1ea 43%);color:var(--black)}
.poster-tag{background:var(--paper);padding:16px 18px;border:2px solid var(--black);max-width:320px}
.poster-tag b{display:block;font-family:var(--display);font-size:2rem;line-height:.95;margin-bottom:6px}
.poster-tag span{font-size:12px;line-height:1.6;color:#444}
.card{background:var(--white);border:2px solid var(--black);padding:28px;min-width:0;max-width:100%;overflow:hidden}.card p{color:var(--muted);font-size:15px;line-height:1.75;margin:0}
.card-link{display:block;text-decoration:none;background:var(--white);border:2px solid var(--black);padding:28px;transition:transform var(--t),box-shadow var(--t)}
.card-link:hover{transform:translate(-3px,-3px);box-shadow:6px 6px 0 var(--black)}
.card-link .kicker{font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--red);margin-bottom:10px;display:block}
.card-link p{color:var(--muted);font-size:15px;line-height:1.75;margin:0}
.price{font-family:var(--display);font-size:2rem;color:var(--black);line-height:1}
.meta{font-size:12px;color:var(--muted);margin-top:6px}
.list-line{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}.list-line li{padding:16px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border:2px solid var(--black);margin-top:30px;background:var(--white)}
.stat{padding:22px;border-right:2px solid var(--black)}.stat:last-child{border-right:0}
.stat strong{display:block;font-family:var(--display);font-size:2.2rem;line-height:1}.stat span{display:block;font-size:13px;color:var(--muted);margin-top:8px;line-height:1.6}
.detail-hero{padding:clamp(36px,5vw,72px) var(--pad);border-bottom:2px solid var(--black);background:var(--white)}
.detail-hero-inner{max-width:var(--max);margin:0 auto}.breadcrumb{font-size:12px;color:var(--muted);margin-bottom:20px;display:flex;gap:8px;flex-wrap:wrap}.breadcrumb a{color:var(--muted);text-decoration:none}
.detail-hero .lead{margin-top:18px}
.prose{max-width:820px}.prose p,.prose li{color:#3f3d39}.prose h2{margin-top:1.4em}
.callout{border-left:4px solid var(--red);padding:18px 22px;background:#f9f2ef;margin:28px 0;font-size:15px;color:#4a3f3d}
.note{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;margin-top:28px}
.form-wrap{background:var(--white);border:2px solid var(--black);padding:clamp(22px,3vw,36px);min-width:0;max-width:100%;overflow:hidden}
.field{margin-bottom:18px}.field label{display:block;font-size:13px;font-weight:700;color:var(--black);margin-bottom:8px}
.field input,.field select,.field textarea{width:100%;padding:14px 16px;font:15px/1.4 var(--sans);color:var(--ink);background:var(--paper);border:1px solid #bfb8aa;min-height:48px;border-radius:0}
.field textarea{min-height:100px;resize:vertical}.field input:focus,.field select:focus,.field textarea:focus{outline:2px solid var(--red);outline-offset:1px;border-color:var(--red)}
.field-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}.help{font-size:12px;color:var(--muted);margin-top:6px;line-height:1.6}
.checks{display:flex;flex-direction:column;gap:10px}.check{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:#3f3d39}.check input{margin-top:3px;width:18px;height:18px;flex:0 0 auto}
.status-msg{padding:14px 16px;font-size:14px;line-height:1.6;margin-top:16px;border:1px solid var(--line);background:var(--paper);display:none}
.status-msg.show{display:block}.status-msg.error{border-color:#e2b7b1;background:#fbf1ef;color:#7a2e22}.status-msg.ok{border-color:#b9cdbf;background:#f1f7f3;color:#234a35}
.pill{display:inline-block;font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:7px 10px;border:1px solid var(--line);background:var(--paper);color:var(--ink)}
.pill.ok{background:#eef6f1;border-color:#bfd6c7;color:#28553a}.pill.warn{background:#fbf3e7;border-color:#ecd8a8;color:#6a4d12}.pill.hold{background:#fbf1ef;border-color:#e3c4bc;color:#7a2e22}
.table-wrap{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;width:100%}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:700}
.app-shell{display:grid;grid-template-columns:280px minmax(0,1fr);gap:0;border:2px solid var(--black);background:var(--white);min-height:560px;max-width:100%}
.app-side{background:#efeae1;border-right:2px solid var(--black);padding:24px}
.app-side h3{font-size:1.2rem;margin-bottom:16px}
.app-nav button{display:block;width:100%;text-align:left;padding:12px 0;border:0;border-bottom:1px solid #ccc4b6;background:transparent;font:700 13px var(--sans);color:var(--muted);cursor:pointer;text-transform:uppercase;letter-spacing:.04em}
.app-nav button.active,.app-nav button:hover{color:var(--black)}
.app-main{padding:28px;min-width:0;overflow:hidden}.pane{display:none}.pane.active{display:block}
.kv{display:grid;grid-template-columns:180px 1fr;gap:10px 16px;font-size:14px}.kv dt{color:var(--muted)}.kv dd{margin:0;color:var(--ink)}
.result-grid{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line)}
.result{padding:18px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}.result .rlabel{font-size:12px;color:var(--muted);display:block;margin-bottom:6px;line-height:1.5}.result .rval{font-family:var(--display);font-size:1.8rem;color:var(--black);line-height:1}.result .rval.neg{color:#a33228}.result.wide{grid-column:span 2}
.faq-list{border-top:2px solid var(--black);max-width:900px}.faq-item{border-bottom:1px solid var(--line)}
.faq-q{width:100%;text-align:left;padding:22px 48px 22px 0;background:none;border:0;font:400 1.6rem/1 var(--display);color:var(--black);cursor:pointer;position:relative;letter-spacing:.02em}
.faq-q::after{content:'+';position:absolute;right:0;top:18px;font-size:28px;color:var(--red);font-family:var(--sans)}.faq-q[aria-expanded="true"]::after{content:'–'}
.faq-a{padding:0 0 24px;max-width:760px}.faq-a p{color:var(--muted);font-size:15px;line-height:1.8}.faq-a[hidden]{display:none}
.site-footer{background:#111;color:#d8d2c8;padding:56px var(--pad) 28px}
.footer-grid{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) repeat(3,minmax(0,.5fr));gap:40px;padding-bottom:36px;border-bottom:1px solid rgba(255,255,255,.15)}
.footer-brand{font-family:var(--display);font-size:2.4rem;color:#f5f1ea;line-height:.95;margin-bottom:8px}.footer-tag{color:#f5f1ea;margin-bottom:16px}.footer-small{font-size:13px;line-height:1.8;color:#b8b2a8;max-width:340px}
.footer-head{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#ff766a;margin-bottom:16px;font-weight:700}
.footer-links{list-style:none;padding:0;margin:0}.footer-links li{margin-bottom:10px}.footer-links a{color:#d8d2c8;text-decoration:none;font-size:14px}.footer-links a:hover{color:#fff}
.footer-bottom{max-width:var(--max);margin:22px auto 0;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;color:#b8b2a8}.footer-bottom a{color:#f5f1ea}.footer-bottom-links{display:flex;gap:18px}
.gallery{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.shot{border:2px solid var(--black);background:#d9d3c9;aspect-ratio:4/5;position:relative;overflow:hidden;cursor:pointer;padding:0}
.shot img{width:100%;height:100%;object-fit:cover;filter:grayscale(100%) contrast(1.1)}.shot:hover img{filter:grayscale(0%) contrast(1.02)}
.shot .cap{position:absolute;left:0;right:0;bottom:0;padding:14px;background:linear-gradient(transparent,rgba(0,0,0,.78));color:#fff;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.filter-bar{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:20px}.filter-btn{font:700 11px var(--sans);letter-spacing:.08em;text-transform:uppercase;padding:10px 16px;border:2px solid var(--black);background:transparent;color:var(--black);cursor:pointer;min-height:42px}
.filter-btn.active,.filter-btn:hover{background:var(--black);color:var(--paper)}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:20px}.compare-box{border:2px solid var(--black);background:var(--white);padding:18px;min-height:260px}
.barber-card{border:2px solid var(--black);background:var(--white);text-decoration:none;display:block}.barber-card .portrait{aspect-ratio:4/5;background:#2a2a2a;display:flex;align-items:end;padding:20px;color:#fff}
.barber-card .bbody{padding:20px}.barber-card .role{font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--red);display:block;margin-bottom:8px}
.queue-ticket{border:2px solid var(--black);background:var(--white);padding:24px}.big-num{font-family:var(--display);font-size:5rem;line-height:.9;color:var(--black)}
@media (max-width:980px){.hero-inner,.grid-2,.app-shell,.compare{grid-template-columns:1fr}.app-side{border-right:0;border-bottom:2px solid var(--black)}.grid-3,.grid-4,.gallery,.footer-grid,.field-row,.result-grid{grid-template-columns:1fr 1fr}.stat-row{grid-template-columns:repeat(2,minmax(0,1fr))}.stat{border-bottom:2px solid var(--black)}}
@media (max-width:760px){.site-nav{display:none;position:absolute;top:100%;left:0;right:0;background:rgba(245,241,234,.98);border-bottom:2px solid var(--black);padding:18px var(--pad) 24px;flex-direction:column;align-items:flex-start;gap:10px}.site-nav.open{display:flex}.nav-toggle{display:inline-flex}.grid-3,.grid-4,.gallery,.footer-grid,.field-row,.result-grid{grid-template-columns:1fr}.result.wide{grid-column:span 1}.kv{grid-template-columns:1fr;gap:2px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
:focus-visible{outline:2px solid var(--red);outline-offset:2px}
'''

JS = r'''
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
'''

def S(title, path, eyebrow, lead, body, active=''):
    hero = f"""<div class="detail-hero"><div class="detail-hero-inner"><div class="breadcrumb"><a href="/examples/barbershops/">Home</a> / <span>{esc(title)}</span></div><div class="eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p></div></div>"""
    return page(path, title, lead, hero+body, active)

def cta():
    return """<section class="section section-black"><div class="section-inner" style="display:flex;justify-content:space-between;gap:28px;align-items:end;flex-wrap:wrap"><div style="max-width:680px"><div class="eyebrow">Ready when you are</div><h2>A good cut starts with a good plan.</h2><p class="lead">Pick a service, find a barber, book a chair or join the walk-in queue. All demo, no real appointments.</p></div><div class="btn-row" style="margin-top:0"><a class="btn btn-light" href="/examples/barbershops/booking/">Book a chair</a><a class="btn btn-red" href="/examples/barbershops/queue/">Join walk-in queue</a></div></div></section>"""

def sec_open(cls, eyebrow='', h2='', lead=''):
    inner = '<div class="section-inner">'
    head = ''
    if eyebrow or h2 or lead:
        head = '<div style="max-width:760px;margin-bottom:40px">'
        if eyebrow: head += f'<div class="eyebrow">{esc(eyebrow)}</div>'
        if h2: head += f'<h2>{esc(h2)}</h2>'
        if lead: head += f'<p class="lead">{esc(lead)}</p>'
        head += '</div>'
    return f'<section class="section {cls}">{inner}{head}'

def sec_close():
    return '</div></section>'

def home():
    body = f"""<section class="hero"><div class="hero-inner"><div class="hero-copy">
      <div class="eyebrow">Crown &amp; Coal Barber Co. — fictional demo</div>
      <h1>Sharp work.<br><span style="color:var(--red)">Real character.</span></h1>
      <p class="lead">A contemporary barbershop built on craft, not clichés. Bold cuts, honest pricing, and a booking system that respects your time. Fictional concept by DeployLocal.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/barbershops/booking/">Book a chair</a><a class="btn" href="/examples/barbershops/lookbook/">See the lookbook</a></div>
      <div class="stat-row"><div class="stat"><strong>3</strong><span>Fictional barbers</span></div><div class="stat"><strong>6</strong><span>Style studies</span></div><div class="stat"><strong>2</strong><span>Chairs, managed live</span></div><div class="stat"><strong>0</strong><span>Real appointments</span></div></div>
    </div>
    <div class="hero-media"><div class="poster" style="position:relative;overflow:hidden">
        <canvas id="halftone-hero" aria-hidden="true" style="position:absolute;inset:0;width:100%;height:100%;display:block"></canvas>
        <div class="poster-tag" style="position:relative;z-index:2"><b>Cut Culture</b><span>Concept B — chalk, black, racing red. A poster-led grooming identity. Founder retains final choice.</span></div>
      </div></div>
    </div></section>"""

    body += sec_open('section-white','Services','Cuts with intent.','From tight crops to longer texture and beard work — every service is clear on time, price, and what you get.')
    body += """<div class="grid-4">
      <a class="card-link" href="/examples/barbershops/precision-cuts/"><span class="kicker">01</span><h3>Precision cuts</h3><p>Clean fades, crops, and sharp lines.</p></a>
      <a class="card-link" href="/examples/barbershops/longer-styles/"><span class="kicker">02</span><h3>Longer styles</h3><p>Shape, flow, and movement.</p></a>
      <a class="card-link" href="/examples/barbershops/texture-grooming/"><span class="kicker">03</span><h3>Texture work</h3><p>Curl, coil, and wave-forward grooming.</p></a>
      <a class="card-link" href="/examples/barbershops/beard/"><span class="kicker">04</span><h3>Beard &amp; shave</h3><p>Shape, trim, and classic finish.</p></a>
    </div>"""
    body += sec_close()

    body += sec_open('section-bone','The lookbook','Style, documented.','A poster-style lookbook of fictional grooming studies. Filter by cut or texture, open a look, save inspiration.')
    body += """<div class="gallery">
      <button class="shot" data-label="Tight Crop" data-cat="short" data-texture="straight" data-desc="Clean crop with sharp edges. Fictional style study." data-bg="linear-gradient(160deg,#2a2a2a,#555)"><div class="cap">Tight Crop</div></button>
      <button class="shot" data-label="Textured Fringe" data-cat="short" data-texture="wavy" data-desc="Forward texture with movement. Fictional style study." data-bg="linear-gradient(160deg,#3a2e2a,#6a5a52)"><div class="cap">Textured Fringe</div></button>
      <button class="shot" data-label="Curly Taper" data-cat="short" data-texture="curly" data-desc="Natural curl with a tapered shape. Fictional style study." data-bg="linear-gradient(160deg,#1f1f1f,#4a3a32)"><div class="cap">Curly Taper</div></button>
      <button class="shot" data-label="Classic Side Part" data-cat="medium" data-texture="straight" data-desc="Timeless side part. Fictional style study." data-bg="linear-gradient(160deg,#2d2d2d,#7a6a5a)"><div class="cap">Side Part</div></button>
    </div><div class="btn-row"><a class="btn" href="/examples/barbershops/lookbook/">Open full lookbook</a></div>"""
    body += sec_close()

    body += sec_open('section-black','The system','Built to run the chair.','Booking, walk-ins, and the front desk share one state. No double-booked chairs, no fake wait times.')
    body += """<div class="grid-3">
      <div class="card" style="background:#1c1c1c;border-color:#444"><h3 style="color:#f5f1ea">Book smart</h3><p style="color:#d0c9bf">Service duration, barber hours, and chair capacity checked before confirmation.</p></div>
      <div class="card" style="background:#1c1c1c;border-color:#444"><h3 style="color:#f5f1ea">Walk-in queue</h3><p style="color:#d0c9bf">A transparent waiting range based on real service assumptions — not a promise.</p></div>
      <div class="card" style="background:#1c1c1c;border-color:#444"><h3 style="color:#f5f1ea">Shop desk</h3><p style="color:#d0c9bf">Appointments and walk-ins in one view. Assign, seat, complete, reset.</p></div>
    </div>"""
    body += sec_close()
    body += cta()
    return page('/', 'Sharp Cuts, Real Character', 'Crown & Coal Barber Co. — a fictional contemporary barbershop demo with booking, walk-in queue, lookbook, and shop management.', body, '')

def simple_pages():
    out = []
    def add(slug,title,eyebrow,lead,content,active=''):
        out.append((slug, S(title,slug,eyebrow,lead,content,active)))
    add('/philosophy/','Shop Philosophy','Philosophy','Craft over trend. Character over cliché.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Built on the chair</h2><p>Crown & Coal is a fictional barbershop concept about doing the fundamentals well: a good consultation, a precise cut, a clean shop, and a system that respects people's time.</p><h2>Contemporary heritage</h2><p>We take cues from workwear, print culture, and independent shops — not costume nostalgia. The result should feel lived-in and current.</p><h2>For everyone in the chair</h2><p>Short crops, longer styles, texture-forward work, beard grooming — the shop is built around hair and preference, not stereotypes.</p></div><div class="card"><h3>What we value</h3><ul class="list-line"><li><span>Precision</span><span>Details matter</span></li><li><span>Honesty</span><span>Clear time and price</span></li><li><span>Welcome</span><span>All textures, all styles</span></li><li><span>Craft</span><span>Skill over gimmicks</span></li></ul></div></div>"""+sec_close()+cta())
    add('/services/','Grooming Services','Services','Clear services, clear timing, no surprises.', sec_open('section-white')+"""<div class="grid-3">
      <a class="card-link" href="/examples/barbershops/precision-cuts/"><span class="kicker">Cut</span><h3>Precision cuts</h3><p>Fades, crops, tapers, line work. 45 min.</p></a>
      <a class="card-link" href="/examples/barbershops/longer-styles/"><span class="kicker">Cut</span><h3>Longer styles</h3><p>Scissor work, shape, flow. 60 min.</p></a>
      <a class="card-link" href="/examples/barbershops/texture-grooming/"><span class="kicker">Cut</span><h3>Texture-focused</h3><p>Curl, coil, wave — cut for movement. 45–60 min.</p></a>
      <a class="card-link" href="/examples/barbershops/beard/"><span class="kicker">Grooming</span><h3>Beard styling</h3><p>Shape, trim, condition. 30 min.</p></a>
      <a class="card-link" href="/examples/barbershops/shave/"><span class="kicker">Grooming</span><h3>Shave service</h3><p>Classic finish, fictional demo. 30 min.</p></a>
      <a class="card-link" href="/examples/barbershops/packages/"><span class="kicker">Package</span><h3>Combos</h3><p>Haircut + beard, bundled clearly.</p></a>
    </div>"""+sec_close()+cta(),'/services/')
    for slug,title,eyebrow,lead,copy in [
        ('/signature-cuts/','Signature Haircuts','Lookbook','The cuts that define the shop.','A small set of signature looks — tight crops, textured fringe, classic parts. All fictional style studies.'),
        ('/precision-cuts/','Short & Precision Cuts','Service','Clean lines. Tight work.','Fades, crops, and tapered cuts built on precision. Good for low-maintenance, sharp silhouettes.'),
        ('/longer-styles/','Longer Styles','Service','Shape and movement.','Scissor-led cuts for medium and longer hair. Built for flow, texture, and grow-out.'),
        ('/texture-grooming/','Texture-Focused Grooming','Service','Cut for the hair you have.','Curl, coil, and wave-forward grooming that works with natural texture instead of fighting it.'),
        ('/beard/','Beard Styling','Service','Shape with intention.','From short stubble to fuller beards — trimmed, lined, and conditioned. Fictional demo.'),
        ('/shave/','Shave Service Information','Service','A classic finish.','A traditional shave service concept. General information only — no unsafe procedures or medical claims.'),
        ('/packages/','Grooming Packages','Packages','Bundled, not confusing.','Combined services priced clearly. No double-counted components.'),
    ]:
        add(slug,title,eyebrow,lead, sec_open('section-white')+f"""<div class="grid-2"><div class="prose"><p>{esc(copy)}</p><p>Every service includes a quick consultation to confirm what you want and what fits your hair and routine. All services shown are fictional demonstrations.</p><div class="btn-row"><a class="btn btn-fill" href="/examples/barbershops/booking/">Book this service</a><a class="btn" href="/examples/barbershops/menu/">See pricing</a></div></div><div class="card"><h3>Good to know</h3><ul class="list-line"><li><span>Duration</span><span>30–60 min (demo)</span></li><li><span>Price</span><span>From $35 (fictional)</span></li><li><span>Walk-ins</span><span>When capacity allows</span></li></ul></div></div>"""+sec_close()+cta(), '/services/')
    return out

def barbers_pages():
    cards = [
        ('Marlowe','Precision &amp; fades','Sharp crops, tight fades, line work. Fictional barber.','/examples/barbershops/barbers/marlowe/','M'),
        ('Jett','Texture &amp; longer styles','Scissor work, movement, curl/coil care. Fictional barber.','/examples/barbershops/barbers/jett/','J'),
        ('Sage','Classic &amp; beard','Side parts, beard shaping, classic finishes. Fictional barber.','/examples/barbershops/barbers/sage/','S'),
    ]
    grid = '<div class="grid-3">' + ''.join([f"""<a class="barber-card" href="{u}"><div class="portrait" style="background:linear-gradient(160deg,#1a1a1a,#5a4a42)"><div><div style="font-family:var(--display);font-size:3rem;line-height:.9">{n[0]}</div><div style="font-size:11px;letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Fictional profile</div></div></div><div class="bbody"><span class="role">{role}</span><h3>{n}</h3><p style="color:var(--muted);font-size:14px;line-height:1.7;margin:0">{bio}</p></div></a>""" for n,role,bio,u,ini in cards]) + '</div>'
    index = S('Barber Directory','/barbers/','The team','Three fictional barbers, three points of view. No real staff, no fabricated credentials.', sec_open('section-white')+f'<div class="callout"><strong>Fictional profiles.</strong> All barbers are demo personas. No real licenses, credentials, reviews, or clients.</div>{grid}'+sec_close()+cta(), '/barbers/')
    profiles = []
    for n,role,bio,u,ini in cards:
        profiles.append((u.replace('/examples/barbershops',''), S(n, u.replace('/examples/barbershops',''), 'Fictional barber profile', role, sec_open('section-white')+f"""<div class="grid-2"><div class="card" style="min-height:320px;background:linear-gradient(160deg,#1a1a1a,#5a4a42);color:#fff;display:flex;align-items:end"><div><div style="font-family:var(--display);font-size:5rem;line-height:.85">{ini}</div><p style="margin-top:10px;color:#e8e2d8">Abstract placeholder — not a real person.</p></div></div><div class="prose"><div class="callout"><strong>Fictional profile.</strong> Demo persona only. No real credentials or experience claims.</div><h2>Focus</h2><p>{bio}</p><h2>Services</h2><ul><li>Consultation and cut (demo)</li><li>Styling and finish (demo)</li><li>Maintenance advice (general, non-medical)</li></ul><div class="btn-row"><a class="btn btn-fill" href="/examples/barbershops/booking/">Book with {n}</a></div></div></div>"""+sec_close()+cta(), '/barbers/')))
    return [('/barbers/', index)] + profiles

def lookbook_pages():
    shots = [
        ('Tight Crop','short','straight','linear-gradient(160deg,#2a2a2a,#555)','Clean crop with sharp edges.'),
        ('Textured Fringe','short','wavy','linear-gradient(160deg,#3a2e2a,#6a5a52)','Forward texture with movement.'),
        ('Curly Taper','short','curly','linear-gradient(160deg,#1f1f1f,#4a3a32)','Natural curl with tapered shape.'),
        ('Coil Shape-Up','short','coily','linear-gradient(160deg,#232323,#5a4a44)','Defined shape with natural coils.'),
        ('Classic Side Part','medium','straight','linear-gradient(160deg,#2d2d2d,#7a6a5a)','Timeless side part, controlled volume.'),
        ('Flow Back','long','wavy','linear-gradient(160deg,#3a3330,#8a7a6a)','Longer length with natural movement.'),
    ]
    cards = ''.join([f"""<button class="shot" data-label="{esc(n)}" data-cat="{cat}" data-texture="{tex}" data-desc="{esc(d)} Fictional style study." data-bg="{bg}"><div style="position:absolute;inset:0;background:{bg}"></div><div class="cap">{esc(n)}</div></button>""" for n,cat,tex,bg,d in shots])
    body = sec_open('section-white','Lookbook','Cuts, documented.','Fictional style studies. Filter, open, and save inspiration. No real client photos.')
    body += f"""<div id="lookbook">
      <div class="filter-bar" aria-label="Filter lookbook"><button class="filter-btn active" data-filter="all">All</button><button class="filter-btn" data-filter="short">Short</button><button class="filter-btn" data-filter="medium">Medium</button><button class="filter-btn" data-filter="long">Longer</button><button class="filter-btn" data-filter="curly">Curly</button><button class="filter-btn" data-filter="coily">Coily</button></div>
      <div class="gallery">{cards}</div>
      <dialog id="lb-modal" style="border:2px solid #111;padding:0;max-width:min(760px,92vw);width:100%;background:#f5f1ea"><div style="padding:18px"><div id="lb-modal-img" style="height:320px;background:#333;color:#fff;display:flex;align-items:end;padding:20px;font-family:var(--display);font-size:3rem"></div><p id="lb-modal-text" style="margin:16px 0 0;color:#444"></p><div class="btn-row"><a class="btn btn-fill" href="/examples/barbershops/booking/">Book this vibe</a><button class="btn" id="lb-close" type="button">Close</button></div></div></dialog>
    </div>"""
    body += sec_close()+cta()
    lb = S('Haircut Lookbook','/lookbook/','Lookbook','A poster-style lookbook of fictional grooming studies.', body, '/lookbook/')
    # collection pages
    col1 = S('Lookbook: Short Crops','/lookbook/short-crops/','Collection','Tight, clean, intentional.', sec_open('section-white')+f'<div class="gallery">{cards}</div><p class="note">Showing the full demo collection filtered by short styles on the main lookbook.</p>'+sec_close()+cta(), '/lookbook/')
    col2 = S('Lookbook: Texture & Movement','/lookbook/texture/','Collection','Curl, coil, wave.', sec_open('section-white')+f'<div class="gallery">{cards}</div><p class="note">Showing the full demo collection. Use texture filters on the main lookbook.</p>'+sec_close()+cta(), '/lookbook/')
    return [('/lookbook/',lb), ('/lookbook/short-crops/',col1), ('/lookbook/texture/',col2)]

def explorer_pages():
    body = sec_open('section-white','Style explorer','Find your lane.','Pick a few preferences and see fictional style studies that match. Not a professional assessment.')
    body += """<div id="style-explorer" class="grid-2">
      <div class="form-wrap">
        <div class="field"><label for="sx-length">Preferred length</label><select id="sx-length"><option value="any">Any</option><option value="short">Short</option><option value="medium">Medium</option><option value="long">Longer</option></select></div>
        <div class="field"><label for="sx-texture">Hair texture (general)</label><select id="sx-texture"><option value="any">Any</option><option value="straight">Straight</option><option value="wavy">Wavy</option><option value="curly">Curly</option><option value="coily">Coily</option></select></div>
        <div class="field"><label for="sx-vibe">Style direction</label><select id="sx-vibe"><option value="any">Any</option><option value="clean">Clean / classic</option><option value="contemporary">Contemporary</option></select></div>
        <div class="field"><label for="sx-maint">Maintenance</label><select id="sx-maint"><option value="any">Any</option><option value="low">Low</option><option value="medium">Medium</option><option value="high">Higher</option></select></div>
        <p class="help">No photo upload. No personal analysis. Just inspiration.</p>
      </div>
      <div><div id="sx-out" class="grid-2" style="gap:16px"></div></div>
    </div>"""
    body += sec_close()+cta()
    exp = S('Style Explorer','/explorer/','Interactive explorer','Explore general grooming preferences and see matching fictional style studies.', body, '')

    body2 = sec_open('section-white','Beard studio','Compare the vibe.','Explore general beard categories side by side. Fictional style studies — no guarantees, no medical claims.')
    body2 += """<div id="beard-studio"><div class="compare">
      <div class="compare-box"><div class="field"><label for="beard-a">Option A</label><select id="beard-a"><option value="clean">Clean-shaven</option><option value="stubble">Short stubble</option><option value="short" selected>Short beard</option><option value="medium">Medium beard</option><option value="full">Full beard</option></select></div><div id="beard-a-text"></div></div>
      <div class="compare-box"><div class="field"><label for="beard-b">Option B</label><select id="beard-b"><option value="clean">Clean-shaven</option><option value="stubble">Short stubble</option><option value="short">Short beard</option><option value="medium" selected>Medium beard</option><option value="full">Full beard</option></select></div><div id="beard-b-text"></div></div>
    </div><p class="note">General inspiration only. For skin or health concerns, consult a qualified professional.</p></div>"""
    body2 += sec_close()+cta()
    beard = S('Beard & Grooming Studio','/beard-studio/','Beard studio','Compare general beard styles side by side. Fictional demo.', body2, '')
    return [('/explorer/',exp), ('/beard-studio/',beard)]

def booking_page():
    body = sec_open('section-white','Appointment','Book a chair.','Pick a service, barber, and time. We check barber hours, chairs, and duration before confirming. Fictional demo — no real appointments.')
    body += """<div class="grid-2" id="booking-app">
      <div class="form-wrap">
        <div class="field"><label for="bk-service">Service</label><select id="bk-service"><option>Haircut</option><option>Beard trim</option><option>Haircut + Beard</option><option>Longer style</option><option>Kids cut (demo)</option></select></div>
        <div class="field"><label for="bk-barber">Preferred barber</label><select id="bk-barber"><option value="Any">Any available</option><option value="Marlowe">Marlowe</option><option value="Jett">Jett</option><option value="Sage">Sage</option></select></div>
        <div class="field"><label><input id="bk-addon" type="checkbox" style="width:auto;min-height:auto;margin-right:8px">Add hot towel finish (+10 min, demo)</label><p class="help">Adding/removing this updates duration and rechecks availability (prevents stale-slot booking).</p></div>
        <div class="field-row"><div class="field"><label for="bk-date">Date (demo)</label><input id="bk-date" type="date"></div><div class="field"><label for="bk-time">Available time</label><select id="bk-time"></select></div></div>
        <p class="help" id="bk-note"></p>
        <div class="btn-row"><button class="btn btn-fill" id="bk-book" type="button">Confirm booking (demo)</button><button class="btn" id="bk-reset" type="button">Reset demo</button></div>
        <div id="bk-msg" class="status-msg" aria-live="polite"></div>
        <p class="note">No real appointment, no payment, no personal data collected. Availability is simulated.</p>
      </div>
      <div><h3>Your appointments (local demo)</h3><div id="bk-list"></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Appointment Booking','/booking/','Booking','Book a fictional appointment. Capacity-aware, no real bookings.', body, '/booking/')

def queue_page():
    body = sec_open('section-white','Walk-in queue','Join the queue.','See an illustrative wait range based on service time and people ahead. Not a promise. Fictional demo.')
    body += """<div class="grid-2" id="queue-app">
      <div class="form-wrap">
        <div class="field"><label for="q-service">Service</label><select id="q-service"><option>Haircut</option><option>Beard trim</option><option>Haircut + Beard</option></select></div>
        <div class="field"><label for="q-pref">Barber preference</label><select id="q-pref"><option>Any</option><option>Marlowe</option><option>Jett</option><option>Sage</option></select></div>
        <div class="btn-row"><button class="btn btn-fill" id="q-join" type="button">Join queue (demo)</button><button class="btn" id="q-reset" type="button">Reset</button></div>
        <div id="q-msg" class="status-msg" aria-live="polite"></div>
        <div class="queue-ticket" style="margin-top:20px"><div class="eyebrow">Queue status</div><div class="big-num" id="q-ahead">0</div><p style="margin-top:8px;font-weight:700">people ahead (demo)</p><p class="meta">Estimated wait: <strong id="q-est">—</strong></p><p class="help">Estimate uses average service duration assumptions. Actual waits vary. Not a guarantee.</p></div>
      </div>
      <div><h3>Queue (local demo)</h3><div id="q-list"></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Walk-In Queue','/queue/','Walk-ins','Join a fictional walk-in queue with a transparent wait-range estimate.', body, '/queue/')

def menu_page():
    body = sec_open('section-white','Menu & pricing','Clear prices. No surprises.','Fictional pricing for demonstration. Duration shown so you know what to expect.')
    body += """<div class="grid-2"><div>
      <h3>Services</h3>
      <ul class="list-line">
        <li><span><strong>Haircut</strong><br><span class="meta">45 min · any barber</span></span><span class="price">$42</span></li>
        <li><span><strong>Beard trim</strong><br><span class="meta">30 min · shape &amp; line</span></span><span class="price">$28</span></li>
        <li><span><strong>Haircut + Beard</strong><br><span class="meta">60 min · bundled (not double-counted)</span></span><span class="price">$62</span></li>
        <li><span><strong>Longer style / scissor work</strong><br><span class="meta">60 min</span></span><span class="price">$52</span></li>
        <li><span><strong>Kids cut (demo)</strong><br><span class="meta">30 min</span></span><span class="price">$30</span></li>
      </ul></div>
      <div><h3>Add-ons (optional)</h3>
      <ul class="list-line">
        <li><span><strong>Hot towel finish</strong><br><span class="meta">+10 min</span></span><span class="price">+$10</span></li>
        <li><span><strong>Wash &amp; style</strong><br><span class="meta">+10 min</span></span><span class="price">+$12</span></li>
      </ul>
      <div class="callout" style="margin-top:24px"><strong>Bundle note:</strong> "Haircut + Beard" is a single 60-min package priced at $62. It is not a haircut ($42) plus beard ($28) added together.</div>
      <p class="note">All prices fictional. No real purchases or charges.</p></div></div>"""
    body += sec_close()+cta()
    return S('Service Menu & Pricing','/menu/','Menu','Transparent fictional pricing and durations.', body, '/menu/')

def membership_page():
    body = sec_open('section-white','Membership & loyalty','Come back looking sharp.','A fictional recurring plan. Credits are prepaid — using a credit is not extra revenue. Cancel anytime (demo).')
    body += """<div class="grid-2" id="member-app">
      <div class="form-wrap">
        <div class="field"><label for="mem-plan">Plan</label><select id="mem-plan"><option value="Monthly (2 cuts)">Monthly (2 cuts) — $70/mo</option><option value="Monthly (4 cuts)">Monthly (4 cuts) — $120/mo</option><option value="Cut + Beard monthly">Cut + Beard monthly — $110/mo</option></select></div>
        <p class="help">Demo plan includes a set number of credits. Redeemed credits do not count as new paid revenue.</p>
        <div class="btn-row"><button class="btn btn-fill" id="mem-enroll" type="button">Enroll (demo)</button><button class="btn" id="mem-use" type="button">Use 1 credit</button><button class="btn" id="mem-cancel" type="button">Cancel</button><button class="btn" id="mem-reset" type="button">Reset</button></div>
      </div>
      <div class="card"><h3>Your membership (local demo)</h3><div id="mem-out"></div><p class="note">No real subscription, no real charges. Fictional demo only.</p></div>
    </div>"""
    body += sec_close()+cta()
    return S('Membership & Loyalty','/membership/','Membership','Fictional membership demo with prepaid credits and clear accounting.', body, '')

def dashboard_page():
    body = sec_open('section-white','Customer dashboard','Your chair, your way.','A local demo dashboard showing appointments and membership status. No real account.')
    body += """<div class="grid-2">
      <div class="card"><h3>Appointments</h3><p class="meta">Managed in the booking demo (shared local state).</p><div class="btn-row"><a class="btn btn-fill" href="/examples/barbershops/booking/">Manage bookings</a></div></div>
      <div class="card"><h3>Membership</h3><p class="meta">Managed in the membership demo (shared local state).</p><div class="btn-row"><a class="btn" href="/examples/barbershops/membership/">View membership</a></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Customer Dashboard','/dashboard/','Dashboard','Fictional customer dashboard demo.', body, '')

def desk_page():
    body = sec_open('section-white','Shop operations desk','The front of house.','Manage appointments and walk-ins in one view. Local demo state only — no real staff tools or customer data.')
    body += """<div id="desk-app">
      <div class="btn-row" style="margin-top:0;margin-bottom:20px"><button class="btn" id="desk-reset" type="button">Reset demo data</button></div>
      <div class="grid-2">
        <div class="card"><h3>Appointments</h3><div id="desk-appts"></div></div>
        <div class="card"><h3>Walk-in queue</h3><div id="desk-queue"></div></div>
      </div>
      <p class="note">Demo operations view. No real customer tracking, messages, or dispatch.</p>
    </div>"""
    body += sec_close()+cta()
    return S('Shop Operations Desk','/desk/','Operations','Fictional shop desk managing appointments and walk-ins.', body, '')

def calculator_page():
    body = sec_open('section-white','Business-value calculator','Run the numbers. Honestly.','An editable scenario model for a barbershop. Separates demand, capacity, revenue, contribution, and cash. Not a forecast.')
    body += """<div id="calc-app">
      <div class="grid-2">
        <div class="form-wrap">
          <h3 style="margin-bottom:18px">Demand &amp; conversion</h3>
          <div class="field-row"><div class="field"><label for="k-inq">Extra qualified inquiries / month</label><input id="k-inq" type="number" min="0" value="40"></div><div class="field"><label for="k-conv">Inquiry → booking %</label><input id="k-conv" type="number" min="0" max="100" value="35"></div></div>
          <div class="field-row"><div class="field"><label for="k-attend">Attendance rate %</label><input id="k-attend" type="number" min="0" max="100" value="80"></div><div class="field"><label for="k-walk">Walk-in opportunities / month</label><input id="k-walk" type="number" min="0" value="60"></div></div>
          <div class="field"><label for="k-walkconv">Walk-in → seated %</label><input id="k-walkconv" type="number" min="0" max="100" value="50"></div>
          <h3 style="margin:24px 0 18px">Revenue</h3>
          <div class="field-row"><div class="field"><label for="k-avg">Avg completed haircut value ($)</label><input id="k-avg" type="number" min="0" value="42"></div><div class="field"><label for="k-beardrate">Beard add-on attach %</label><input id="k-beardrate" type="number" min="0" max="100" value="30"></div></div>
          <div class="field-row"><div class="field"><label for="k-beardinc">Incremental beard contribution ($)</label><input id="k-beardinc" type="number" min="0" value="18"></div><div class="field"><label for="k-prodrate">Product attach %</label><input id="k-prodrate" type="number" min="0" max="100" value="15"></div></div>
          <div class="field"><label for="k-prodinc">Product contribution / sale ($)</label><input id="k-prodinc" type="number" min="0" value="14"></div>
          <h3 style="margin:24px 0 18px">Capacity</h3>
          <div class="field-row"><div class="field"><label for="k-barberh">Barber hours available / month</label><input id="k-barberh" type="number" min="0" value="320"></div><div class="field"><label for="k-occ">Already occupied hours / month</label><input id="k-occ" type="number" min="0" value="220"></div></div>
          <div class="field-row"><div class="field"><label for="k-chairs">Chairs</label><input id="k-chairs" type="number" min="0" value="3"></div><div class="field"><label for="k-dur">Avg service duration (min)</label><input id="k-dur" type="number" min="1" value="45"></div></div>
          <div class="field"><label for="k-buffer">Admin buffer per service (min)</label><input id="k-buffer" type="number" min="0" value="10"></div>
          <h3 style="margin:24px 0 18px">Membership &amp; costs</h3>
          <div class="field-row"><div class="field"><label for="k-members">Active members</label><input id="k-members" type="number" min="0" value="25"></div><div class="field"><label for="k-mfee">Membership fee / month ($)</label><input id="k-mfee" type="number" min="0" value="55"></div></div>
          <div class="field-row"><div class="field"><label for="k-credits">Credits included / month</label><input id="k-credits" type="number" min="0" value="2"></div><div class="field"><label for="k-retention">Retention rate % (annualised effect)</label><input id="k-retention" type="number" min="0" max="100" value="70"></div></div>
          <div class="field-row"><div class="field"><label for="k-adminh">Admin hours recovered / month</label><input id="k-adminh" type="number" min="0" value="8"></div><div class="field"><label for="k-avoid">Actual avoidable expense / month ($)</label><input id="k-avoid" type="number" min="0" value="0"></div></div>
          <div class="field-row"><div class="field"><label for="k-setup">Setup investment ($)</label><input id="k-setup" type="number" min="0" value="3500"></div><div class="field"><label for="k-monthly">Monthly service cost ($)</label><input id="k-monthly" type="number" min="0" value="700"></div></div>
          <div class="field"><label for="k-margin">Contribution margin %</label><input id="k-margin" type="number" min="0" max="100" value="60"></div>
          <div class="btn-row"><button class="btn" id="k-reset" type="button">Reset defaults</button></div>
        </div>
        <div><h3 style="margin-bottom:18px">Scenario output</h3><div id="calc-out"></div></div>
      </div>
    </div>"""
    body += sec_close()
    return S('Business-Value Calculator','/calculator/','Calculator','Editable barbershop value model with capacity, membership, and honest accounting.', body, '')

def misc_pages():
    out=[]
    out.append(('/experience/', S('Shop Experience','/experience/','The shop','A place that feels considered.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Walk in or book ahead</h2><p>Some days you plan it. Some days you just need a cut. The system handles both without double-booking the chair.</p><h2>The details</h2><p>Good light, clean tools, a clear menu, and a chair that runs on time. The demo shows how the front-of-house can feel as considered as the cut.</p></div><div class="card"><h3>At a glance</h3><ul class="list-line"><li><span>Bookings</span><span>Capacity-aware</span></li><li><span>Walk-ins</span><span>Transparent queue</span></li><li><span>Pricing</span><span>Posted clearly</span></li><li><span>Vibe</span><span>Contemporary heritage</span></li></ul></div></div>"""+sec_close()+cta(), '')))
    out.append(('/products/', S('Grooming Product Collection','/products/','Products','Original fictional grooming products. No real merchandise, no medical claims.', sec_open('section-white')+"""<div class="grid-3">
      <div class="card"><div style="height:180px;background:linear-gradient(160deg,#1a1a1a,#3a2a24);border:1px solid #333;margin-bottom:18px;display:flex;align-items:end;padding:16px;color:#f5f1ea;font-family:var(--display);font-size:2rem">MATTE PASTE</div><h3>Matte Paste</h3><p>Medium hold, natural finish. Fictional product.</p><p class="price" style="margin-top:14px">$24</p></div>
      <div class="card"><div style="height:180px;background:linear-gradient(160deg,#2a2018,#6a5a4a);border:1px solid #333;margin-bottom:18px;display:flex;align-items:end;padding:16px;color:#f5f1ea;font-family:var(--display);font-size:2rem">BEARD OIL</div><h3>Beard Oil</h3><p>Conditioning blend concept. No medical claims.</p><p class="price" style="margin-top:14px">$22</p></div>
      <div class="card"><div style="height:180px;background:linear-gradient(160deg,#e8e2d8,#b8b0a0);border:1px solid #333;margin-bottom:18px;display:flex;align-items:end;padding:16px;color:#1a1a1a;font-family:var(--display);font-size:2rem">DAILY WASH</div><h3>Daily Wash</h3><p>Simple, clean grooming concept. Fictional product.</p><p class="price" style="margin-top:14px">$18</p></div>
    </div><p class="note">Fictional product concepts. No real orders, checkout, inventory, or payments. No unsupported cosmetic/medical claims.</p>"""+sec_close(), '')))
    out.append(('/journal/', S('Grooming Journal','/journal/','Journal','Notes on style, care, and the chair.', sec_open('section-white')+"""<div class="grid-3">
      <div class="card-link"><span class="kicker">Care</span><h3>How to talk to your barber</h3><p>Bring a reference, describe your routine, be honest about maintenance. General advice only.</p></div>
      <div class="card-link"><span class="kicker">Style</span><h3>Texture is not a problem to solve</h3><p>Good cuts work with what you have. General grooming perspective.</p></div>
      <div class="card-link"><span class="kicker">Shop</span><h3>Why booking systems matter</h3><p>Less waiting, fewer conflicts, better days for everyone. Demo story.</p></div>
    </div><p class="note">Fictional editorial content for demonstration. General information only.</p>"""+sec_close(), '')))
    out.append(('/about/', S('About Crown & Coal','/about/','About','A fictional barbershop built to show what DeployLocal can make.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>A demo with teeth</h2><p>Crown &amp; Coal Barber Co. is a fictional barbershop concept created by DeployLocal. It exists to demonstrate brand, web design, booking logic, queue management, and business tooling for the barbershop industry.</p><p>No real services are offered. No real staff, clients, or appointments exist.</p></div><div class="card"><h3>What this demo includes</h3><ul class="list-line"><li><span>Brand identity</span><span>Original concept</span></li><li><span>Booking</span><span>Capacity-aware demo</span></li><li><span>Walk-in queue</span><span>Transparent queue</span></li><li><span>Calculator</span><span>Honest model</span></li></ul></div></div>"""+sec_close(), '')))
    out.append(('/faq/', S('FAQ','/faq/','FAQ','Straight answers.', sec_open('section-white')+"""<div class="faq-list">
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq1" id="faq1q">Is this a real barbershop?</button><div class="faq-a" id="faq1" role="region" aria-labelledby="faq1q" hidden><p>No. Crown &amp; Coal is a fictional demonstration created by DeployLocal. No real services, appointments, or products are available.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq2" id="faq2q">Can I actually book an appointment?</button><div class="faq-a" id="faq2" role="region" aria-labelledby="faq2q" hidden><p>The booking flow is a local demo. It stores data only in your browser and creates no real appointment.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq3" id="faq3q">How is the wait time calculated?</button><div class="faq-a" id="faq3" role="region" aria-labelledby="faq3q" hidden><p>The queue shows an illustrative range based on the number of people ahead and an average service duration assumption. It is not a guarantee.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq4" id="faq4q">Do you collect personal data?</button><div class="faq-a" id="faq4" role="region" aria-labelledby="faq4q" hidden><p>No. Demo interactions stay in your browser (localStorage). No real customer accounts, payments, or messages.</p></div></div>
    </div>"""+sec_close()+cta(), '')))
    out.append(('/contact/', S('Contact','/contact/','Contact','This is a demo.','<section class="section section-white"><div class="section-inner"><div class="grid-2"><div class="prose"><p>Crown &amp; Coal Barber Co. is a fictional demonstration. To contact DeployLocal, visit the main site.</p><div class="btn-row"><a class="btn btn-fill" href="https://www.deploylocal.app/">DeployLocal</a><a class="btn" href="/industries/barbershops/">Barbershop showcase</a></div></div><div class="card"><h3>Demo note</h3><p>No real shop address, phone number, or booking inbox is provided because this is not a real business.</p></div></div></div></section>', '')))
    return out

def concept_pages():
    a = S('Concept A — Modern Heritage','/concepts/modern-heritage/','Concept A (preserved)','Forest black, tobacco, warm cream, restrained copper. A craft-led heritage direction.',
        sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Modern Heritage</h2><p>A quieter, workshop-led direction: forest black, tobacco leather, warm cream, restrained copper. Bold heritage typography, tactile paper, stamp-like marks. Confident craft without costume nostalgia.</p><p><strong>Status:</strong> preserved concept. Founder retains final choice.</p></div><div class="card" style="background:#1a2a22;color:#f5f1ea;border-color:#1a2a22"><div class="eyebrow" style="color:#d2a06a">Palette study</div><h3 style="color:#f5f1ea">Forest / Tobacco / Cream</h3><p style="color:#d8d2c8">A warmer, material-driven identity for a shop that feels built by hand.</p></div></div>"""+sec_close(), '')
    b = S('Concept B — Cut Culture','/concepts/cut-culture/','Concept B (provisional flagship)','Chalk white, deep black, racing red. Poster energy. Streetwise, sharp, contemporary.',
        sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Cut Culture</h2><p>A louder, poster-led direction: chalk white, deep black, racing red. Condensed type, halftone texture, documentary grooming energy. Independent, confident, contemporary.</p><p><strong>Status:</strong> provisional flagship. Founder retains final choice.</p></div><div class="card" style="background:#111;color:#f5f1ea;border-color:#111"><div class="eyebrow" style="color:#ff766a">Palette study</div><h3 style="color:#f5f1ea">Black / Chalk / Red</h3><p style="color:#d8d2c8">A graphic identity that moves like print — bold, legible, and alive.</p></div></div>"""+sec_close(), '')
    return [('/concepts/modern-heritage/',a), ('/concepts/cut-culture/',b)]

def build():
    # assets
    (EX / 'assets').mkdir(parents=True, exist_ok=True)
    (EX / 'assets' / 'crowncoal.css').write_text(CSS, encoding='utf-8')
    (EX / 'assets' / 'crowncoal.js').write_text(JS, encoding='utf-8')
    print('wrote assets')

    pages = []
    pages.append(('/', home()))
    for slug, html in simple_pages(): pages.append((slug, html))
    for slug, html in barbers_pages(): pages.append((slug, html))
    for slug, html in lookbook_pages(): pages.append((slug, html))
    for slug, html in explorer_pages(): pages.append((slug, html))
    pages.append(('/booking/', booking_page()))
    pages.append(('/queue/', queue_page()))
    pages.append(('/menu/', menu_page()))
    pages.append(('/membership/', membership_page()))
    pages.append(('/dashboard/', dashboard_page()))
    pages.append(('/desk/', desk_page()))
    pages.append(('/calculator/', calculator_page()))
    for slug, html in misc_pages(): pages.append((slug, html))
    for slug, html in concept_pages(): pages.append((slug, html))

    # de-dupe
    seen=set(); uniq=[]
    for s,h in pages:
        if s in seen: continue
        seen.add(s); uniq.append((s,h))
    for slug, html in uniq:
        write_page(slug, html)
    print('total pages:', len(uniq))

    # showcase
    showcase = build_showcase()
    out = ROOT / 'industries' / 'barbershops' / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(showcase, encoding='utf-8')
    print('wrote showcase')

def build_showcase():
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Crown & Coal Barber Co. — DeployLocal Barbershop Showcase</title>
<meta name="description" content="A fictional barbershop demo by DeployLocal: bold brand identity, lookbook, style explorer, capacity-aware booking, walk-in queue, and shop operations.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=DM+Sans:wght@400;500;700&amp;display=swap" rel="stylesheet">
<style>
:root{{--ink:#111;--paper:#f5f1ea;--red:#b52b20;--display:'Bebas Neue','Arial Black',sans-serif;--sans:'DM Sans',Arial,sans-serif}}
*{{box-sizing:border-box}}body{{margin:0;font-family:var(--sans);background:var(--paper);color:var(--ink);line-height:1.7}}
.wrap{{max-width:1200px;margin:0 auto;padding:0 24px}}a{{color:inherit}}
.top{{padding:18px 0;border-bottom:2px solid #111;position:sticky;top:0;background:rgba(245,241,234,.96);backdrop-filter:blur(8px);z-index:10}}
.top .wrap{{display:flex;justify-content:space-between;gap:16px;align-items:center;flex-wrap:wrap}}
.brand{{font-family:var(--display);font-size:2rem;text-decoration:none}}.brand span{{color:var(--red)}}
.btn{{display:inline-flex;padding:14px 22px;border:2px solid #111;text-decoration:none;font-weight:700;font-size:12px;letter-spacing:.1em;text-transform:uppercase}}
.btn-fill{{background:#111;color:#f5f1ea}}
.hero{{padding:56px 0 28px}}.eyebrow{{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--red);margin-bottom:14px}}
h1{{font-family:var(--display);font-size:clamp(2.8rem,7vw,6rem);line-height:.92;margin:0 0 18px;text-transform:uppercase}}h2{{font-family:var(--display);font-size:clamp(1.8rem,4vw,3.2rem);line-height:.95;margin:0 0 14px;text-transform:uppercase}}
.lead{{font-size:1.1rem;color:#444;max-width:760px}} .grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:28px 0}}
.card{{border:2px solid #111;background:#fff;padding:24px}}.card p{{margin:0;color:#555;font-size:15px}}
.preview{{border:2px solid #111;background:#fff;margin:28px 0}}.preview-bar{{padding:12px 16px;border-bottom:2px solid #111;display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
.dot{{width:10px;height:10px;border-radius:50%;background:#111}}.preview-bar .url{{font-size:12px;color:#666;margin-left:auto}}
iframe{{width:100%;height:min(78vh,900px);border:0;display:block;background:#fff}}
.toggle{{font:700 11px var(--sans);letter-spacing:.08em;text-transform:uppercase;padding:10px 14px;border:2px solid #111;background:transparent;cursor:pointer}}
.toggle.active{{background:#111;color:#f5f1ea}}
.note{{font-size:13px;color:#666;margin:16px 0 0}}.section{{padding:44px 0;border-top:1px solid #d8d2c8}}
.footer{{padding:28px 0 48px;border-top:2px solid #111;font-size:13px;color:#555}}
@media(max-width:800px){{.grid{{grid-template-columns:1fr}}iframe{{height:72vh}}}}
</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="https://www.deploylocal.app/">DEPLOY<span>LOCAL</span></a><a class="btn btn-fill" href="/examples/barbershops/" target="_blank" rel="noopener">Open Full Website</a></div></div>
<main>
<section class="hero"><div class="wrap">
  <div class="eyebrow">Barbershop showcase — fictional demo</div>
  <h1>Crown &amp; Coal<br><span style="color:var(--red)">Barber Co.</span></h1>
  <p class="lead">A contemporary barbershop concept by DeployLocal. Bold identity, haircut lookbook, style explorer, capacity-aware booking, walk-in queue, membership, and a shop operations desk — all as a working demo.</p>
  <p class="note"><strong>Fictional concept.</strong> No real barbershop, appointments, products, or services.</p>
</div></section>
<section><div class="wrap">
  <div class="preview">
    <div class="preview-bar"><span class="dot"></span><span class="dot" style="background:#b52b20"></span><span class="dot" style="background:#ccc"></span><span style="font-weight:700;font-size:13px;margin-left:8px">Live demo preview</span><span class="url">/examples/barbershops/</span></div>
    <div style="padding:12px 16px;border-bottom:1px solid #ddd;display:flex;gap:10px;flex-wrap:wrap"><button class="toggle active" data-view="desktop" type="button">Desktop</button><button class="toggle" data-view="mobile" type="button">Mobile</button><a class="btn" href="/examples/barbershops/" target="_blank" rel="noopener" style="margin-left:auto">Open Full Website</a></div>
    <div id="frame-wrap" style="background:#e8e2d8;padding:0;transition:padding .2s ease"><iframe id="preview" src="/examples/barbershops/" title="Crown & Coal Barber Co. demo preview" loading="lazy"></iframe></div>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="eyebrow">What's inside</div><h2>More than a pretty homepage.</h2>
  <div class="grid">
    <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;text-transform:uppercase">Lookbook &amp; explorer</h3><p>Filterable haircut lookbook, style explorer, and beard studio. Fictional style studies.</p></div>
    <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;text-transform:uppercase">Booking &amp; queue</h3><p>Capacity-aware appointments, chair/barber conflict checks, walk-in queue with transparent wait range.</p></div>
    <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;text-transform:uppercase">Shop operations</h3><p>Front-desk view, membership credits, and a business-value calculator with honest assumptions.</p></div>
  </div>
</div></section>
</main>
<div class="footer"><div class="wrap">© 2026 DeployLocal. Crown &amp; Coal Barber Co. is a fictional demonstration. No real barbershop, services, or appointments.</div></div>
<script>
const frame=document.getElementById('preview');const wrap=document.getElementById('frame-wrap');
document.querySelectorAll('[data-view]').forEach(btn=>btn.addEventListener('click',()=>{{
  document.querySelectorAll('[data-view]').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
  if(btn.dataset.view==='mobile'){{wrap.style.padding='24px';wrap.style.display='flex';wrap.style.justifyContent='center';frame.style.width='390px';frame.style.height='780px';frame.style.border='2px solid #111';}}
  else{{wrap.style.padding='0';wrap.style.display='block';frame.style.width='100%';frame.style.height='min(78vh,900px)';frame.style.border='0';}}
}}));
</script>
</body></html>"""

if __name__ == '__main__':
    build()
