#!/usr/bin/env python3
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / 'site-source'
EX = ROOT / 'examples' / 'garage-doors'
BRAND = 'Formline Garage Systems'
DISC = 'Fictional demonstration by DeployLocal. Not a real garage door manufacturer, installer, or service provider. No real orders, quotes, appointments, or services.'

NAV = [('Collections','/collections/'),('Configurator','/configurator/'),('Materials','/materials/'),('Service','/service/'),('Book','/booking/'),('Portal','/portal/')]

def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

def head(title, desc, path, extra=''):
    canon = f'https://www.deploylocal.app/examples/garage-doors{path}'
    return f"""<!doctype html><html lang=\"en\"><head>
<meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">
<title>{esc(title)} — {BRAND} | DeployLocal</title>
<meta name=\"description\" content=\"{esc(desc)}\">
<link rel=\"canonical\" href=\"{canon}\">
<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect fill='%23f4f1eb' width='32' height='32'/%3E%3Crect x='7' y='9' width='18' height='14' fill='none' stroke='%232c2c2a' stroke-width='1.5'/%3E%3Cline x1='7' y1='13' x2='25' y2='13' stroke='%232c2c2a'/%3E%3Cline x1='7' y1='17' x2='25' y2='17' stroke='%232c2c2a'/%3E%3C/svg%3E\">
<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\"><link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>
<link href=\"https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Instrument+Serif:ital@0;1&display=swap\" rel=\"stylesheet\">
<link rel=\"stylesheet\" href=\"/examples/garage-doors/assets/garagedoor.css\">{extra}
</head>"""

def nav_html(active):
    items=[]
    for label,href in NAV:
        cls=' class="active"' if active==href else ''
        items.append(f'<a href="/examples/garage-doors{href}"{cls}>{label}</a>')
    return ''.join(items)

def header_html(active=''):
    return f"""<body>
<a class=\"skip\" href=\"#main\">Skip to content</a>
<div class=\"disclosure\" role=\"region\" aria-label=\"Demonstration notice\">{DISC}</div>
<header class=\"site-header\">
  <a class=\"wordmark\" href=\"/examples/garage-doors/\"><span class=\"wm-icon\" aria-hidden=\"true\"><svg viewBox=\"0 0 32 24\" width=\"34\" height=\"26\" fill=\"none\" xmlns=\"http://www.w3.org/2000/svg\"><rect x=\"1\" y=\"1\" width=\"30\" height=\"22\" stroke=\"currentColor\" stroke-width=\"1.5\"/><line x1=\"1\" y1=\"7\" x2=\"31\" y2=\"7\" stroke=\"currentColor\" stroke-width=\"1\"/><line x1=\"1\" y1=\"13\" x2=\"31\" y2=\"13\" stroke=\"currentColor\" stroke-width=\"1\"/><line x1=\"1\" y1=\"19\" x2=\"31\" y2=\"19\" stroke=\"currentColor\" stroke-width=\"1\"/></svg></span><span class=\"wm-name\">Formline <span class=\"wm-light\">Garage Systems</span></span></a>
  <button class=\"nav-toggle\" aria-controls=\"site-nav\" aria-expanded=\"false\" aria-label=\"Open menu\"><span></span><span></span></button>
  <nav id=\"site-nav\" class=\"site-nav\" aria-label=\"Primary\">{nav_html(active)}<a class=\"nav-cta\" href=\"/examples/garage-doors/consultation/\">Plan a project</a></nav>
</header>"""

def footer_html():
    return f"""<footer class=\"site-footer\">
  <div class=\"footer-grid\">
    <div><div class=\"footer-brand\">Formline</div><p class=\"footer-tag\">Garage systems, considered.</p><p class=\"footer-small\">A fictional architectural garage door demonstration by DeployLocal. No real products, installations, or services.</p></div>
    <div><div class=\"footer-head\">Products</div><ul class=\"footer-links\"><li><a href=\"/examples/garage-doors/collections/\">Collections</a></li><li><a href=\"/examples/garage-doors/configurator/\">3D configurator</a></li><li><a href=\"/examples/garage-doors/materials/\">Materials</a></li><li><a href=\"/examples/garage-doors/comparison/\">Compare</a></li></ul></div>
    <div><div class=\"footer-head\">Services</div><ul class=\"footer-links\"><li><a href=\"/examples/garage-doors/installation/\">Installation</a></li><li><a href=\"/examples/garage-doors/repair/\">Repair</a></li><li><a href=\"/examples/garage-doors/booking/\">Book service</a></li><li><a href=\"/examples/garage-doors/estimator/\">Estimator</a></li></ul></div>
    <div><div class=\"footer-head\">Demo</div><ul class=\"footer-links\"><li><a href=\"/examples/garage-doors/portal/\">Project portal</a></li><li><a href=\"/examples/garage-doors/desk/\">Operations desk</a></li><li><a href=\"/examples/garage-doors/calculator/\">Value calculator</a></li><li><a href=\"/industries/garage-doors/\">Showcase</a></li></ul></div>
  </div>
  <div class=\"footer-bottom\"><span>© 2026 Formline Garage Systems · Fictional concept by <a href=\"https://www.deploylocal.app/\">DeployLocal</a></span><span class=\"footer-bottom-links\"><a href=\"/examples/garage-doors/faq/\">FAQ</a> <a href=\"/examples/garage-doors/contact/\">Contact</a></span></div>
</footer>
<script src=\"/examples/garage-doors/assets/garagedoor.js\" defer></script>
</body></html>"""

def page(path,title,desc,body,active='',extra=''):
    return head(title,desc,path,extra)+header_html(active)+f'<main id="main">{body}</main>'+footer_html()

def write_page(rel, content):
    p = EX / rel.strip('/') / 'index.html' if rel != '/' else EX / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')
    print('wrote', rel)

def sec_open(cls, eyebrow='', h2='', lead=''):
    inner = '<div class="section-inner">'
    headr = ''
    if eyebrow or h2 or lead:
        headr = '<div style="max-width:760px;margin-bottom:40px">'
        if eyebrow: headr += f'<div class="eyebrow">{esc(eyebrow)}</div>'
        if h2: headr += f'<h2>{esc(h2)}</h2>'
        if lead: headr += f'<p class="lead">{esc(lead)}</p>'
        headr += '</div>'
    return f'<section class="section {cls}">{inner}{headr}'
def sec_close(): return '</div></section>'

def S(title, path, eyebrow, lead, body, active=''):
    hero = f"""<div class="detail-hero"><div class="detail-hero-inner"><div class="breadcrumb"><a href="/examples/garage-doors/">Home</a> / <span>{esc(title)}</span></div><div class="eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p></div></div>"""
    return page(path, title, lead, hero+body, active)

def cta():
    return """<section class="section section-dark"><div class="section-inner cta-row"><div style="max-width:700px"><div class="eyebrow">Next step</div><h2>A door that belongs to the house.</h2><p class="lead">Configure a concept, compare options, and plan a fictional consultation. No real quotes or orders.</p></div><div class="btn-row" style="margin-top:0"><a class="btn btn-light" href="/examples/garage-doors/configurator/">Open configurator</a><a class="btn btn-bronze" href="/examples/garage-doors/consultation/">Plan consultation</a></div></div></section>"""
CSS = r'''
:root{--ink:#1f1f1d;--paper:#f4f1eb;--warm:#ece7dd;--white:#faf8f4;--line:#d6d0c4;--muted:#5f5e59;--bronze:#7a5c40;--bronze2:#634a34;--oak:#a57a52;--concrete:#8f8d88;--display:'Instrument Serif',Georgia,serif;--sans:'DM Sans','Avenir Next',Arial,sans-serif;--max:1280px;--pad:clamp(20px,4vw,72px)}
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.75;overflow-x:hidden}
img{max-width:100%;display:block;height:auto}a{color:inherit}p{margin:0 0 1.1em}ul{margin:0 0 1.1em;padding-left:1.3em}
h1,h2,h3,h4{font-family:var(--display);font-weight:400;line-height:1.08;margin:0 0 .5em;color:var(--ink)}h1{font-size:clamp(2.6rem,6vw,5rem);line-height:1.02}h2{font-size:clamp(2rem,4vw,3.4rem)}h3{font-size:clamp(1.2rem,2vw,1.7rem)}
.lead{font-size:clamp(1rem,1.7vw,1.2rem);color:#44433f;max-width:760px;line-height:1.85}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--bronze);display:flex;align-items:center;gap:14px;margin-bottom:18px}.eyebrow::before{content:'';width:28px;height:1px;background:var(--bronze)}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;padding:12px 18px;background:var(--ink);color:#fff;z-index:10000}
.disclosure{background:#1f1f1d;color:#d8d3c9;font-size:12px;padding:10px var(--pad);text-align:center}
.site-header{position:sticky;top:0;z-index:500;background:rgba(244,241,235,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:0 var(--pad);display:flex;align-items:center;justify-content:space-between;min-height:74px;gap:20px}
.wordmark{display:inline-flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink)}.wm-name{font-family:var(--display);font-size:1.7rem}.wm-light{color:var(--muted);font-size:1.1rem;margin-left:4px}
.site-nav{display:flex;align-items:center;gap:20px;flex-wrap:wrap}.site-nav a{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;color:#555;padding:6px 0;border-bottom:1px solid transparent}.site-nav a:hover,.site-nav a.active{color:var(--ink);border-bottom-color:var(--bronze)}
.nav-cta{padding:12px 18px!important;border:1px solid var(--ink)!important;background:var(--ink);color:var(--paper)!important}
.nav-toggle{display:none;background:none;border:1px solid var(--ink);width:46px;height:46px;padding:10px;cursor:pointer;flex-direction:column;justify-content:center;gap:6px}.nav-toggle span{display:block;height:1px;background:var(--ink)}
.section{padding:clamp(52px,7vw,96px) var(--pad)}.section-inner{max-width:var(--max);margin:0 auto}
.section-warm{background:var(--warm)}.section-white{background:var(--white)}.section-dark{background:#1f1f1d;color:#e8e3d9}.section-dark h2,.section-dark h3{color:#f4f1eb}.section-dark .lead{color:#d0cbc1}.section-dark .eyebrow{color:#d0b08a}.section-dark .eyebrow::before{background:#d0b08a}
.grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,60px);align-items:start}.grid-2>*{min-width:0}.grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.grid-3>*{min-width:0}
.btn{display:inline-flex;align-items:center;gap:10px;padding:15px 26px;font:700 12px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;border:1px solid var(--ink);color:var(--ink);background:transparent;cursor:pointer;min-height:48px}.btn:hover{background:var(--ink);color:var(--paper)}.btn-fill{background:var(--ink);color:var(--paper)}.btn-light{border-color:#f4f1eb;color:#f4f1eb}.btn-light:hover{background:#f4f1eb;color:#1f1f1d}.btn-bronze{border-color:#d0b08a;color:#d0b08a}.btn-bronze:hover{background:#d0b08a;color:#1f1f1d}
.btn-row{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
.hero{padding:clamp(30px,4vw,56px) var(--pad) clamp(40px,5vw,80px);border-bottom:1px solid var(--line)}.hero-inner{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,60px);align-items:end}
.hero-copy .lead{margin-top:22px}
.hero-visual{background:#d9d4ca;border:1px solid var(--line);min-height:420px;position:relative;overflow:hidden;display:flex;align-items:end;padding:28px}
.hero-visual .tag{background:rgba(244,241,235,.94);padding:18px 20px;border:1px solid var(--line);max-width:320px;position:relative;z-index:2}
.hero-visual .tag b{display:block;font-family:var(--display);font-size:1.8rem;line-height:1.1;margin-bottom:6px}
.card{background:var(--white);border:1px solid var(--line);padding:28px;min-width:0;max-width:100%;overflow:hidden}.card p{color:var(--muted);font-size:15px;line-height:1.8;margin:0}
.card-link{display:block;text-decoration:none;background:var(--white);border:1px solid var(--line);padding:28px;transition:transform .2s ease}.card-link:hover{transform:translateY(-2px)}
.card-link .kicker{font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--bronze);display:block;margin-bottom:10px}.card-link p{color:var(--muted);font-size:15px;line-height:1.8;margin:0}
.detail-hero{padding:clamp(36px,5vw,72px) var(--pad);border-bottom:1px solid var(--line);background:var(--white)}.detail-hero-inner{max-width:var(--max);margin:0 auto}.breadcrumb{font-size:12px;color:var(--muted);margin-bottom:20px;display:flex;gap:8px;flex-wrap:wrap}.breadcrumb a{color:var(--muted);text-decoration:none}.detail-hero .lead{margin-top:18px}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border:1px solid var(--line);margin-top:30px;background:var(--white)}.stat{padding:22px;border-right:1px solid var(--line)}.stat:last-child{border-right:0}.stat strong{display:block;font-family:var(--display);font-size:2.2rem;line-height:1}.stat span{display:block;font-size:13px;color:var(--muted);margin-top:8px;line-height:1.6}
.list-line{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}.list-line li{padding:16px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px}
.price{font-family:var(--display);font-size:2rem;color:var(--ink);line-height:1}.meta{font-size:12px;color:var(--muted);margin-top:6px}
.form-wrap{background:var(--white);border:1px solid var(--line);padding:clamp(22px,3vw,36px);min-width:0;max-width:100%;overflow:hidden}
.field{margin-bottom:18px}.field label{display:block;font-size:13px;font-weight:700;color:var(--ink);margin-bottom:8px}
.field input,.field select,.field textarea{width:100%;padding:14px 16px;font:15px/1.4 var(--sans);color:var(--ink);background:var(--paper);border:1px solid #c8c1b4;min-height:48px}
.field-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}.help{font-size:12px;color:var(--muted);margin-top:6px;line-height:1.6}
.status-msg{padding:14px 16px;font-size:14px;line-height:1.6;margin-top:16px;border:1px solid var(--line);background:var(--paper);display:none}.status-msg.show{display:block}.status-msg.error{border-color:#e2b7b1;background:#fbf1ef;color:#7a2e22}.status-msg.ok{border-color:#b9cdbf;background:#f1f7f3;color:#234a35}
.table-wrap{display:block;overflow-x:auto;max-width:100%;width:100%}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:700}
.result-grid{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line)}.result{padding:18px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}.result .rlabel{font-size:12px;color:var(--muted);display:block;margin-bottom:6px;line-height:1.5}.result .rval{font-family:var(--display);font-size:1.8rem;color:var(--ink);line-height:1}.result .rval.neg{color:#a33228}
.note{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;margin-top:28px}
.callout{border-left:3px solid var(--bronze);padding:18px 22px;background:#f6f1e8;margin:28px 0;font-size:15px;color:#4a4540}
.pill{display:inline-block;font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:7px 10px;border:1px solid var(--line);background:var(--paper)}.pill.ok{background:#eef6f1;border-color:#bfd6c7;color:#28553a}.pill.warn{background:#fbf3e7;border-color:#ecd8a8;color:#6a4d12}
.kv{display:grid;grid-template-columns:180px 1fr;gap:10px 16px;font-size:14px}.kv dt{color:var(--muted)}.kv dd{margin:0}
.faq-list{border-top:1px solid var(--ink);max-width:900px}.faq-item{border-bottom:1px solid var(--line)}.faq-q{width:100%;text-align:left;padding:22px 48px 22px 0;background:none;border:0;font:400 1.6rem/1.2 var(--display);color:var(--ink);cursor:pointer;position:relative}.faq-q::after{content:'+';position:absolute;right:0;top:18px;font-size:28px;color:var(--bronze);font-family:var(--sans)}.faq-q[aria-expanded="true"]::after{content:'–'}.faq-a{padding:0 0 24px;max-width:760px}.faq-a p{color:var(--muted);font-size:15px;line-height:1.8}.faq-a[hidden]{display:none}
.cta-row{display:flex;justify-content:space-between;gap:28px;align-items:end;flex-wrap:wrap}
/* configurator */
.config-shell{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:24px;align-items:start}.config-shell>*{min-width:0}
.viewer{background:#e7e2d8;border:1px solid var(--line);min-height:420px;position:relative;overflow:hidden}.viewer canvas{width:100%;height:520px;display:block;touch-action:none;cursor:grab}.viewer canvas:active{cursor:grabbing}
.viewer-note{padding:12px 16px;font-size:12px;color:var(--muted);border-top:1px solid var(--line);background:#f7f4ee}
.viewer-fallback{display:none;padding:40px}.viewer-fallback svg{width:100%;height:auto;display:block}
.config-panel{background:var(--white);border:1px solid var(--line);padding:24px}
.swatches{display:flex;gap:10px;flex-wrap:wrap}.swatch{width:34px;height:34px;border-radius:50%;border:2px solid #ccc;cursor:pointer;padding:0}.swatch[aria-pressed="true"]{outline:2px solid var(--ink);outline-offset:2px}
.site-footer{background:#1f1f1d;color:#d8d3c9;padding:56px var(--pad) 28px}.footer-grid{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) repeat(3,minmax(0,.5fr));gap:40px;padding-bottom:36px;border-bottom:1px solid rgba(255,255,255,.15)}.footer-brand{font-family:var(--display);font-size:2.4rem;color:#f4f1eb;line-height:1;margin-bottom:8px}.footer-tag{color:#f4f1eb;margin-bottom:16px}.footer-small{font-size:13px;line-height:1.8;color:#b8b3a9;max-width:340px}.footer-head{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#d0b08a;margin-bottom:16px;font-weight:700}.footer-links{list-style:none;padding:0;margin:0}.footer-links li{margin-bottom:10px}.footer-links a{color:#d8d3c9;text-decoration:none;font-size:14px}.footer-links a:hover{color:#fff}.footer-bottom{max-width:var(--max);margin:22px auto 0;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;color:#b8b3a9}.footer-bottom a{color:#f4f1eb}.footer-bottom-links{display:flex;gap:18px}
@media (max-width:980px){.hero-inner,.grid-2,.config-shell,.footer-grid{grid-template-columns:1fr}.grid-3{grid-template-columns:1fr 1fr}.stat-row{grid-template-columns:repeat(2,minmax(0,1fr))}.stat{border-bottom:1px solid var(--line)}} 
@media (max-width:760px){.site-nav{display:none;position:absolute;top:100%;left:0;right:0;background:rgba(244,241,235,.98);border-bottom:1px solid var(--line);padding:18px var(--pad) 24px;flex-direction:column;align-items:flex-start}.site-nav.open{display:flex}.nav-toggle{display:inline-flex}.grid-3,.field-row,.result-grid{grid-template-columns:1fr}.kv{grid-template-columns:1fr;gap:2px}.viewer canvas{height:360px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
:focus-visible{outline:2px solid var(--bronze);outline-offset:2px}
'''
JS = r'''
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
'''

def home():
    body = f"""<section class="hero"><div class="hero-inner"><div class="hero-copy">
      <div class="eyebrow">Formline Garage Systems — fictional demo</div>
      <h1>The front of the house,<br><em style="font-style:italic;color:var(--bronze)">considered.</em></h1>
      <p class="lead">Architectural garage doors designed as part of the facade, not an afterthought. Configure a concept in 3D, compare materials, and plan installation with a system that keeps the details straight. Fictional concept by DeployLocal.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/garage-doors/configurator/">Configure a door</a><a class="btn" href="/examples/garage-doors/collections/">View collections</a></div>
      <div class="stat-row"><div class="stat"><strong>4</strong><span>Door styles</span></div><div class="stat"><strong>Real</strong><span>3D geometry (WebGL)</span></div><div class="stat"><strong>2</strong><span>Service workflows</span></div><div class="stat"><strong>0</strong><span>Real orders</span></div></div>
    </div>
    <div class="hero-visual"><div class="tag"><b>Architectural Integration</b><span>Concept A — natural materials, calm typography, product-first composition. Founder retains final choice.</span></div></div></div></section>"""
    body += sec_open('section-white','Collections','Doors with character.','Four starting directions, each configurable. Fictional product studies.')
    body += """<div class="grid-3">
      <a class="card-link" href="/examples/garage-doors/collections/contemporary/"><span class="kicker">01 / Contemporary</span><h3>Flush &amp; calm</h3><p>Clean planes for modern facades.</p></a>
      <a class="card-link" href="/examples/garage-doors/collections/traditional/"><span class="kicker">02 / Traditional</span><h3>Panel &amp; proportion</h3><p>Familiar rhythm, refined detail.</p></a>
      <a class="card-link" href="/examples/garage-doors/collections/full-view/"><span class="kicker">03 / Full view</span><h3>Light &amp; structure</h3><p>Glazed sections with architectural presence.</p></a>
    </div>""" + sec_close()
    body += sec_open('section-warm','The configurator','See it before you decide.','A real interactive 3D model — change style, material, color, windows, width, and door position. Concept study, not a manufacturer spec.')
    body += """<div class="grid-2"><div class="card"><h3>Real geometry, real controls</h3><p>Orbit, zoom, and switch views. The model updates when you change configuration. No fake sliders.</p><div class="btn-row"><a class="btn btn-fill" href="/examples/garage-doors/configurator/">Open 3D configurator</a></div></div><div class="card"><h3>From concept to plan</h3><p>Save a configuration, get an illustrative estimate, and book a fictional consultation or service visit.</p><div class="btn-row"><a class="btn" href="/examples/garage-doors/estimator/">See estimator</a></div></div></div>""" + sec_close()
    body += sec_open('section-dark','Service & installation','Built for the work behind the door.','Separate installation and service workflows, capacity-aware scheduling, and a customer portal — all demo, all local.')
    body += """<div class="grid-3"><div class="card" style="background:#2a2a28;border-color:#444"><h3 style="color:#f4f1eb">Installations</h3><p style="color:#d0cbc1">Consultation, estimate, approval, scheduling.</p></div><div class="card" style="background:#2a2a28;border-color:#444"><h3 style="color:#f4f1eb">Repairs</h3><p style="color:#d0cbc1">Safe intake, diagnostic scheduling, follow-up.</p></div><div class="card" style="background:#2a2a28;border-color:#444"><h3 style="color:#f4f1eb">Operations</h3><p style="color:#d0cbc1">Crew/tech capacity, no double-booking.</p></div></div>""" + sec_close()
    body += cta()
    return page('/', 'Architectural Garage Doors, Considered', 'Formline Garage Systems — a fictional architectural garage door demo with a real interactive 3D configurator, estimator, scheduling, and operations.', body, '')

def configurator_page():
    body = sec_open('section-white','3D configurator','Configure the door.','Real interactive 3D geometry (lightweight WebGL). Change style, material, color, windows, width, opening position, and camera view. Concept study only — not manufacturer-accurate or installation-ready.')
    body += """<div class="config-shell">
      <div>
        <div class="viewer" aria-label="3D garage door configurator">
          <canvas id="door3d" aria-label="Interactive 3D garage door model. Drag to orbit, scroll to zoom, use arrow keys." role="img"></canvas>
          <div id="door3d-fallback" class="viewer-fallback">
            <svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Static garage door illustration fallback">
              <rect width="800" height="420" fill="#ece7dd"/>
              <rect x="120" y="70" width="560" height="300" fill="#d8d2c8" stroke="#8f8d88"/>
              <rect x="220" y="110" width="360" height="260" fill="#cfc8bc" stroke="#7a7874"/>
              <line x1="220" y1="175" x2="580" y2="175" stroke="#8a8884"/><line x1="220" y1="240" x2="580" y2="240" stroke="#8a8884"/><line x1="220" y1="305" x2="580" y2="305" stroke="#8a8884"/>
              <text x="400" y="405" font-family="Georgia,serif" font-size="18" fill="#5f5e59" text-anchor="middle">Static fallback — interactive 3D unavailable</text>
            </svg>
          </div>
          <div class="viewer-note" id="door3d-status">Loading 3D study…</div>
        </div>
        <p class="help" style="margin-top:10px">Controls: drag to orbit · scroll/pinch to zoom · arrow keys to adjust view. Reduced-motion users get a static render.</p>
      </div>
      <div class="config-panel">
        <div class="field"><label for="cfg-style">Door style</label><select id="cfg-style"><option value="flush">Flush architectural</option><option value="raised">Raised panel</option><option value="slat">Horizontal slat</option><option value="glass">Full-view glass</option></select></div>
        <div class="field"><label for="cfg-material">Material (illustrative)</label><select id="cfg-material"><option value="painted">Painted steel look</option><option value="timber">Timber look</option><option value="aluminum">Aluminum look</option><option value="composite">Composite look</option></select></div>
        <div class="field"><label for="cfg-color">Color</label><input id="cfg-color" type="color" value="#d8d2c8" style="height:48px;padding:6px"></div>
        <div class="field"><label for="cfg-windows">Window arrangement</label><select id="cfg-windows"><option value="none">No windows</option><option value="top">Top row</option><option value="grid">Grid (top sections)</option><option value="full">Full-view style</option></select></div>
        <div class="field-row"><div class="field"><label for="cfg-width">Opening</label><select id="cfg-width"><option value="double">Double</option><option value="single">Single</option></select></div><div class="field"><label for="cfg-light">Lighting</label><select id="cfg-light"><option value="day">Day</option><option value="night">Evening</option></select></div></div>
        <div class="field"><label for="cfg-open">Door position (open/close study)</label><input id="cfg-open" type="range" min="0" max="100" value="0"></div>
        <div class="field"><label for="cfg-view">Camera view</label><select id="cfg-view"><option value="threeq">Three-quarter</option><option value="front">Front</option><option value="detail">Detail</option><option value="top">Top</option></select></div>
        <div class="btn-row"><button class="btn" id="cfg-reset" type="button">Reset</button><a class="btn btn-fill" href="/examples/garage-doors/estimator/">Estimate this concept</a></div>
        <p class="note">Fictional configurator. Geometry is conceptual only — not engineered, not to scale, not installation-ready. No safety-critical mechanical instructions.</p>
      </div>
    </div>"""
    body += sec_close() + cta()
    return page('/configurator/','3D Garage Door Configurator','Configure a fictional garage door in real interactive 3D. Change style, material, windows, and door position.', body, '/configurator/', extra='<script src="/examples/garage-doors/assets/door3d.js" defer></script>')

def simple_pages():
    out=[]
    def add(slug,title,eyebrow,lead,content,active=''):
        out.append((slug, S(title,slug,eyebrow,lead,content,active)))
    add('/collections/','Door Collections','Collections','A starting point, not a limit.', sec_open('section-white')+"""<div class="grid-3">
      <a class="card-link" href="/examples/garage-doors/collections/contemporary/"><span class="kicker">Contemporary</span><h3>Flush &amp; slat</h3><p>Quiet planes, strong lines.</p></a>
      <a class="card-link" href="/examples/garage-doors/collections/traditional/"><span class="kicker">Traditional</span><h3>Raised panel</h3><p>Classic proportions, updated.</p></a>
      <a class="card-link" href="/examples/garage-doors/collections/full-view/"><span class="kicker">Full view</span><h3>Glass &amp; frame</h3><p>Light, openness, structure.</p></a>
    </div>"""+sec_close()+cta(), '/collections/')
    for slug,title,eyebrow,lead,copy in [
        ('/collections/contemporary/','Contemporary Doors','Collection','Clean lines for modern homes.','Flush panels and horizontal slats that sit quietly in the facade. Configurable in 3D.'),
        ('/collections/traditional/','Traditional Doors','Collection','Familiar, refined.','Raised-panel proportions that suit traditional and transitional homes. Fictional study.'),
        ('/collections/full-view/','Full-View Glass Concepts','Collection','Light and structure.','Glazed sections with architectural framing. Appearance varies by context; illustrative only.'),
        ('/materials/','Materials & Finishes','Materials','The surface matters.','Explore illustrative timber, painted steel, aluminum, and composite looks. Import selections into the configurator.'),
        ('/windows/','Window & Panel Designer','Design','Light, pattern, privacy.','Choose top-row, grid, or full-view window arrangements and see them update in the 3D configurator.'),
        ('/motion-lab/','Mechanical Motion Laboratory','Motion','How it moves.','An illustrative open/close study showing sectional panel movement. Not a mechanical repair guide or safety simulation.'),
        ('/comparison/','Product Comparison','Compare','Side by side, clearly.','Compare fictional configurations by style, material, windows, and illustrative assumptions. No fabricated certifications.'),
        ('/gallery/','Architectural Project Gallery','Gallery','Fictional studies in context.','Four fictional architectural studies showing how door choices change a facade. No real installations.'),
        ('/installation/','Residential Installation','Installation','Planned, not guessed.','A fictional installation journey from consultation to completion. No real contractor services.'),
        ('/service/','Service & Repair','Service','Safe, clear, professional.','General service intake for fictional demo purposes. For hazardous issues (fallen door, broken spring), seek qualified help and avoid operation.'),
        ('/repair/','Garage Door Repair','Repair','Don’t force a bad door.','If a door is unstable, off-track, or a spring is suspected broken, do not operate it. Seek qualified professional service. This demo provides administrative intake only.'),
    ]:
        add(slug,title,eyebrow,lead, sec_open('section-white')+f"""<div class="grid-2"><div class="prose"><p>{esc(copy)}</p><p>All content is a fictional demonstration. No real products, pricing guarantees, or services.</p><div class="btn-row"><a class="btn btn-fill" href="/examples/garage-doors/configurator/">Open configurator</a><a class="btn" href="/examples/garage-doors/consultation/">Plan consultation</a></div></div><div class="card"><h3>Notes</h3><ul class="list-line"><li><span>Status</span><span>Fictional demo</span></li><li><span>Geometry</span><span>Conceptual only</span></li><li><span>Safety</span><span>Professional service required for repairs</span></li></ul></div></div>"""+sec_close()+cta(), '/collections/' if 'collections' in slug else ('/service/' if 'service' in slug or 'repair' in slug else ''))
    return out

def estimator_page():
    body = sec_open('section-white','Illustrative estimator','A rough number, honestly.','Select options to see an illustrative total. Not a quote, not binding, not market pricing.')
    body += """<div class="grid-2" id="estimator">
      <div class="form-wrap">
        <div class="field"><label for="e-width">Opening</label><select id="e-width"><option value="single">Single</option><option value="double" selected>Double</option></select></div>
        <div class="field"><label for="e-style">Style</label><select id="e-style"><option value="flush">Flush</option><option value="raised">Raised panel</option><option value="slat">Horizontal slat</option><option value="glass">Full-view glass</option></select></div>
        <div class="field"><label for="e-material">Material</label><select id="e-material"><option value="painted">Painted steel look</option><option value="timber">Timber look</option><option value="aluminum">Aluminum look</option><option value="composite">Composite look</option></select></div>
        <div class="field"><label for="e-windows">Windows</label><select id="e-windows"><option value="none">None</option><option value="top">Top row</option><option value="grid">Grid</option><option value="full">Full-view</option></select></div>
        <label class="help" style="display:flex;gap:10px;align-items:flex-start;margin-bottom:10px"><input id="e-opener" type="checkbox" style="width:auto;min-height:auto;margin-top:3px"> Add opener (illustrative)</label>
        <label class="help" style="display:flex;gap:10px;align-items:flex-start"><input id="e-removal" type="checkbox" style="width:auto;min-height:auto;margin-top:3px"> Add old door removal (illustrative)</label>
      </div>
      <div><h3>Estimate (illustrative)</h3><div id="e-out"></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Illustrative Price Estimator','/estimator/','Estimator','An illustrative, non-binding estimate. Transparent assumptions.', body, '')

def consultation_page():
    body = sec_open('section-white','Consultation & inquiry','Plan the next step.','A fictional inquiry flow. No real addresses, no real appointments, no real quotes.')
    body += """<div class="grid-2"><div class="form-wrap">
      <div class="field"><label for="q-type">Inquiry type</label><select id="q-type"><option>New installation / replacement</option><option>Repair / service</option></select></div>
      <div class="field"><label for="q-prop">Property category (general)</label><select id="q-prop"><option>Residential (example)</option><option>Commercial (example)</option></select></div>
      <div class="field"><label for="q-notes">General notes (no personal address/access codes)</label><textarea id="q-notes" placeholder="Example: looking for a double flush door in a light finish."></textarea></div>
      <p class="help">Do not include personal addresses, access codes, or sensitive information. For hazardous door conditions, seek qualified professional help.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/garage-doors/booking/">Continue to scheduling (demo)</a></div>
    </div><div class="card"><h3>What happens (demo)</h3><ul class="list-line"><li><span>1</span><span>Inquiry reviewed</span></li><li><span>2</span><span>Consultation scheduled</span></li><li><span>3</span><span>Estimate prepared</span></li><li><span>4</span><span>Synthetic approval</span></li></ul></div></div>"""
    body += sec_close()
    return S('Installation Consultation','/consultation/','Consultation','A fictional consultation inquiry flow.', body, '')

def booking_page():
    body = sec_open('section-white','Service & installation booking','Pick a time.','Capacity-aware demo scheduling for service, consultation, and installation. No real dispatch.')
    body += """<div class="grid-2" id="booking">
      <div class="form-wrap">
        <div class="field"><label for="bk-type">Appointment type</label><select id="bk-type"><option>Service appointment</option><option>Diagnostic assessment</option><option>Installation consultation</option><option>Installation project (illustrative)</option><option>Follow-up visit</option></select></div>
        <div class="field"><label for="bk-team">Team</label><select id="bk-team"><option>Technician A</option><option>Technician B</option><option>Install Crew</option></select></div>
        <div class="field-row"><div class="field"><label for="bk-date">Date</label><input id="bk-date" type="date"></div><div class="field"><label for="bk-time">Time</label><select id="bk-time"><option>08:00</option><option>09:30</option><option>11:00</option><option>13:00</option><option>14:30</option><option>16:00</option></select></div></div>
        <div class="btn-row"><button class="btn btn-fill" id="bk-submit" type="button">Book (demo)</button><button class="btn" id="bk-reset" type="button">Reset</button></div>
        <div id="bk-msg" class="status-msg" aria-live="polite"></div>
        <p class="note">No real booking. Multi-resource/overlap checks are illustrative.</p>
      </div>
      <div><h3>Appointments (local demo)</h3><div id="bk-list"></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Booking','/booking/','Booking','Capacity-aware fictional scheduling.', body, '/booking/')

def portal_page():
    body = sec_open('section-white','Customer project portal','Track the (fictional) project.','A local demo portal. No real account, no real documents.')
    body += """<div class="grid-2" id="portal">
      <div class="card"><h3>Project status</h3><div id="portal-out"></div><div class="btn-row"><button class="btn btn-fill" id="p-advance" type="button">Advance stage (demo)</button><button class="btn" id="p-reset" type="button">Reset</button></div></div>
      <div class="card"><h3>Saved configuration</h3><p class="meta">Use the configurator and estimator to shape a concept. This demo stores status locally only.</p><div class="btn-row"><a class="btn" href="/examples/garage-doors/configurator/">Open configurator</a><a class="btn" href="/examples/garage-doors/estimator/">Estimator</a></div></div>
    </div>"""
    body += sec_close()+cta()
    return S('Customer Project Portal','/portal/','Portal','Fictional project portal demo.', body, '/portal/')

def desk_page():
    body = sec_open('section-white','Operations desk','The back office.','Manage a fictional project and appointments. Local demo only.')
    body += """<div id="desk"><div class="grid-2"><div class="card" id="desk-out"></div><div class="card"><h3>Actions</h3><p class="meta">Demo controls. No real dispatch, orders, or customer contact.</p><div class="btn-row"><button class="btn btn-fill" id="d-approve" type="button">Record synthetic approval</button><button class="btn" id="d-reset" type="button">Reset</button></div></div></div></div>"""
    body += sec_close()+cta()
    return S('Technician & Installation Desk','/desk/','Operations','Fictional operations desk demo.', body, '')

def calculator_page():
    body = sec_open('section-white','Business-value calculator','Run the numbers. Honestly.','Separate installation and service economics. Capacity-constrained. No guaranteed outcomes.')
    body += """<div id="calc" class="grid-2">
      <div class="form-wrap">
        <h3 style="margin-bottom:18px">Installation</h3>
        <div class="field-row"><div class="field"><label for="c-inq">Qualified install inquiries / month</label><input id="c-inq" type="number" min="0" value="20"></div><div class="field"><label for="c-conv">Inquiry → consultation %</label><input id="c-conv" type="number" min="0" max="100" value="50"></div></div>
        <div class="field-row"><div class="field"><label for="c-close">Consultation → completed install %</label><input id="c-close" type="number" min="0" max="100" value="40"></div><div class="field"><label for="c-rev">Avg completed install revenue ($)</label><input id="c-rev" type="number" min="0" value="3200"></div></div>
        <div class="field-row"><div class="field"><label for="c-margin">Install contribution margin %</label><input id="c-margin" type="number" min="0" max="100" value="35"></div><div class="field"><label for="c-installh">Crew hours per install</label><input id="c-installh" type="number" min="0" value="6"></div></div>
        <div class="field-row"><div class="field"><label for="c-crewh">Crew hours available / month</label><input id="c-crewh" type="number" min="0" value="160"></div><div class="field"><label for="c-crewused">Crew hours already committed</label><input id="c-crewused" type="number" min="0" value="80"></div></div>
        <h3 style="margin:24px 0 18px">Service</h3>
        <div class="field-row"><div class="field"><label for="c-svcinq">Service inquiries / month</label><input id="c-svcinq" type="number" min="0" value="30"></div><div class="field"><label for="c-svcconv">Service conversion %</label><input id="c-svcconv" type="number" min="0" max="100" value="60"></div></div>
        <div class="field-row"><div class="field"><label for="c-svc">Avg completed service value ($)</label><input id="c-svc" type="number" min="0" value="280"></div><div class="field"><label for="c-svcmargin">Service contribution margin %</label><input id="c-svcmargin" type="number" min="0" max="100" value="55"></div></div>
        <div class="field-row"><div class="field"><label for="c-techh">Tech hours available / month</label><input id="c-techh" type="number" min="0" value="160"></div><div class="field"><label for="c-techused">Tech hours already committed</label><input id="c-techused" type="number" min="0" value="90"></div></div>
        <div class="field"><label for="c-svcdur">Avg service duration (hours)</label><input id="c-svcdur" type="number" min="0" step="0.25" value="1.5"></div>
        <h3 style="margin:24px 0 18px">Costs</h3>
        <div class="field-row"><div class="field"><label for="c-setup">Setup investment ($)</label><input id="c-setup" type="number" min="0" value="4500"></div><div class="field"><label for="c-monthly">Monthly service cost ($)</label><input id="c-monthly" type="number" min="0" value="900"></div></div>
        <div class="field"><label for="c-avoid">Actual avoidable expenses / month ($)</label><input id="c-avoid" type="number" min="0" value="0"></div>
      </div>
      <div><h3 style="margin-bottom:18px">Scenario output</h3><div id="calc-out"></div></div>
    </div>"""
    body += sec_close()
    return S('Business-Value Calculator','/calculator/','Calculator','Editable garage-door business model with separate install/service economics.', body, '')

def misc_pages():
    out=[]
    out.append(('/about/', S('About Formline','/about/','About','A fictional architectural product demo.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Why this exists</h2><p>Formline Garage Systems is a fictional demonstration by DeployLocal showing how an architectural product brand, a real 3D configurator, and service operations can work together.</p><p>No real manufacturer, installer, products, or services.</p></div><div class="card"><h3>Included</h3><ul class="list-line"><li><span>3D configurator</span><span>Real WebGL</span></li><li><span>Estimator</span><span>Illustrative</span></li><li><span>Scheduling</span><span>Capacity-aware demo</span></li><li><span>Portal/desk</span><span>Shared local state</span></li></ul></div></div>"""+sec_close(), '')))
    out.append(('/faq/', S('FAQ','/faq/','FAQ','Straight answers.', sec_open('section-white')+"""<div class="faq-list">
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq1" id="faq1q">Is this a real garage door company?</button><div class="faq-a" id="faq1" role="region" aria-labelledby="faq1q" hidden><p>No. Formline Garage Systems is a fictional demonstration by DeployLocal.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq2" id="faq2q">Is the 3D configurator real?</button><div class="faq-a" id="faq2" role="region" aria-labelledby="faq2q" hidden><p>Yes — it uses real WebGL geometry rendered in your browser. It is a conceptual study, not manufacturer-accurate or installation-ready.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq3" id="faq3q">Can I get a real quote or book service?</button><div class="faq-a" id="faq3" role="region" aria-labelledby="faq3q" hidden><p>No. Estimates and bookings are local demos only. No real orders, quotes, appointments, or payments.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false" aria-controls="faq4" id="faq4q">My door is stuck or a spring may be broken. What should I do?</button><div class="faq-a" id="faq4" role="region" aria-labelledby="faq4q" hidden><p>Do not operate a door that is unstable, off-track, or may have a broken spring. Seek qualified professional service. If there is an immediate safety threat, contact appropriate emergency services.</p></div></div>
    </div>"""+sec_close()+cta(), '')))
    out.append(('/contact/', S('Contact','/contact/','Contact','Demo only.','<section class="section section-white"><div class="section-inner"><div class="grid-2"><div class="prose"><p>Formline Garage Systems is a fictional demonstration. For DeployLocal, visit the main site.</p><div class="btn-row"><a class="btn btn-fill" href="https://www.deploylocal.app/">DeployLocal</a><a class="btn" href="/industries/garage-doors/">Garage door showcase</a></div></div><div class="card"><h3>Safety note</h3><p>Do not use this demo for real repair decisions. For hazardous garage door conditions, seek qualified professional help.</p></div></div></div></section>', '')))
    return out

def concept_pages():
    a = S('Concept A — Architectural Integration','/concepts/architectural-integration/','Concept A (provisional flagship)','Natural oak, concrete, warm white, graphite, restrained bronze. Calm architectural product design.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Architectural Integration</h2><p>A premium contemporary direction: warm materials, quiet typography, and product geometry that feels part of the facade.</p><p><strong>Status:</strong> provisional flagship. Founder retains final choice.</p></div><div class="card" style="background:#ece7dd"><div class="eyebrow">Palette</div><h3>Oak / Concrete / Bronze</h3><p>Material-led, architectural, calm.</p></div></div>"""+sec_close(), '')
    b = S('Concept B — Precision in Motion','/concepts/precision-motion/','Concept B (preserved)','Brushed aluminum, carbon black, signal yellow. Technical, mechanical, precise.', sec_open('section-white')+"""<div class="grid-2"><div class="prose"><h2>Precision in Motion</h2><p>A more technical direction: industrial contrast, mechanical diagrams, signal yellow accents, engineered motion.</p><p><strong>Status:</strong> preserved concept. Founder retains final choice.</p></div><div class="card" style="background:#1f1f1d;color:#f4f1eb;border-color:#1f1f1d"><div class="eyebrow" style="color:#f2c94c">Palette</div><h3 style="color:#f4f1eb">Carbon / Aluminum / Signal</h3><p style="color:#d0cbc1">Precision-led, technical, kinetic.</p></div></div>"""+sec_close(), '')
    return [('/concepts/architectural-integration/',a),('/concepts/precision-motion/',b)]

def build_showcase():
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Formline Garage Systems — DeployLocal Garage Door Showcase</title>
<meta name="description" content="A fictional architectural garage door demo by DeployLocal: real interactive 3D configurator, estimator, scheduling, portal, and operations.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>
:root{{--ink:#1f1f1d;--paper:#f4f1eb;--bronze:#7a5c40;--display:'Instrument Serif',Georgia,serif;--sans:'DM Sans',Arial,sans-serif}}
*{{box-sizing:border-box}}body{{margin:0;font-family:var(--sans);background:var(--paper);color:var(--ink);line-height:1.7}}
.wrap{{max-width:1200px;margin:0 auto;padding:0 24px}}.top{{padding:18px 0;border-bottom:1px solid #d6d0c4;position:sticky;top:0;background:rgba(244,241,235,.96);backdrop-filter:blur(8px);z-index:10}}
.top .wrap{{display:flex;justify-content:space-between;gap:16px;align-items:center;flex-wrap:wrap}}
.brand{{font-family:var(--display);font-size:2rem;text-decoration:none;color:inherit}}
.btn{{display:inline-flex;padding:14px 22px;border:1px solid #1f1f1d;text-decoration:none;font-weight:700;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:inherit}}
.btn-fill{{background:#1f1f1d;color:#f4f1eb}}
.hero{{padding:56px 0 28px}}.eyebrow{{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--bronze);margin-bottom:14px}}
h1{{font-family:var(--display);font-size:clamp(2.8rem,7vw,5.6rem);line-height:1.0;margin:0 0 18px;font-weight:400}}h2{{font-family:var(--display);font-size:clamp(1.8rem,4vw,3rem);line-height:1.1;margin:0 0 14px;font-weight:400}}
.lead{{font-size:1.1rem;color:#444;max-width:760px}}.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:28px 0}}
.card{{border:1px solid #d6d0c4;background:#fff;padding:24px}}.card p{{margin:0;color:#555;font-size:15px}}
.preview{{border:1px solid #d6d0c4;background:#fff;margin:28px 0}}.preview-bar{{padding:12px 16px;border-bottom:1px solid #d6d0c4;display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
.dot{{width:10px;height:10px;border-radius:50%;background:#1f1f1d}}.url{{font-size:12px;color:#666;margin-left:auto}}
iframe{{width:100%;height:min(78vh,900px);border:0;display:block;background:#fff}}
.toggle{{font:700 11px var(--sans);letter-spacing:.08em;text-transform:uppercase;padding:10px 14px;border:1px solid #1f1f1d;background:transparent;cursor:pointer}}.toggle.active{{background:#1f1f1d;color:#f4f1eb}}
.note{{font-size:13px;color:#666;margin:16px 0 0}}.section{{padding:44px 0;border-top:1px solid #d6d0c4}}.footer{{padding:28px 0 48px;border-top:1px solid #d6d0c4;font-size:13px;color:#555}}
@media(max-width:800px){{.grid{{grid-template-columns:1fr}}iframe{{height:72vh}}}}
</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="https://www.deploylocal.app/">DeployLocal</a><a class="btn btn-fill" href="/examples/garage-doors/" target="_blank" rel="noopener">Open Full Website</a></div></div>
<main>
<section class="hero"><div class="wrap"><div class="eyebrow">Garage door showcase — fictional demo</div><h1>Formline<br><span style="color:var(--bronze)">Garage Systems</span></h1><p class="lead">An architectural garage door concept by DeployLocal. Real interactive 3D configurator (WebGL), materials, estimator, capacity-aware scheduling, customer portal, and operations desk.</p><p class="note"><strong>Fictional concept.</strong> No real products, installations, or services.</p></div></section>
<section><div class="wrap"><div class="preview">
  <div class="preview-bar"><span class="dot"></span><span class="dot" style="background:#7a5c40"></span><span class="dot" style="background:#ccc"></span><span style="font-weight:700;font-size:13px;margin-left:8px">Live demo preview</span><span class="url">/examples/garage-doors/</span></div>
  <div style="padding:12px 16px;border-bottom:1px solid #ddd;display:flex;gap:10px;flex-wrap:wrap"><button class="toggle active" data-view="desktop" type="button">Desktop</button><button class="toggle" data-view="mobile" type="button">Mobile</button><a class="btn" href="/examples/garage-doors/" target="_blank" rel="noopener" style="margin-left:auto">Open Full Website</a></div>
  <div id="frame-wrap" style="background:#e8e2d8;padding:0;transition:padding .2s ease"><iframe id="preview" src="/examples/garage-doors/" title="Formline Garage Systems demo preview" loading="lazy"></iframe></div>
</div></div></section>
<section class="section"><div class="wrap"><div class="eyebrow">What's inside</div><h2>Product, configuration, operations.</h2><div class="grid">
  <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;font-weight:400">Real 3D configurator</h3><p>Lightweight original WebGL geometry. Style, material, windows, open/close, camera orbit.</p></div>
  <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;font-weight:400">Estimate &amp; schedule</h3><p>Illustrative estimator, capacity-aware booking, separate install/service flows.</p></div>
  <div class="card"><h3 style="font-family:var(--display);font-size:1.6rem;margin:0 0 8px;font-weight:400">Portal &amp; desk</h3><p>Shared local-state project portal and operations desk. No real accounts or dispatch.</p></div>
</div></div></section>
</main>
<div class="footer"><div class="wrap">© 2026 DeployLocal. Formline Garage Systems is a fictional demonstration. No real products or services.</div></div>
<script>
const frame=document.getElementById('preview');const wrap=document.getElementById('frame-wrap');
document.querySelectorAll('[data-view]').forEach(btn=>btn.addEventListener('click',()=>{{
  document.querySelectorAll('[data-view]').forEach(b=>b.classList.remove('active'));btn.classList.add('active');
  if(btn.dataset.view==='mobile'){{wrap.style.padding='24px';wrap.style.display='flex';wrap.style.justifyContent='center';frame.style.width='390px';frame.style.height='780px';frame.style.border='1px solid #d6d0c4';}}
  else{{wrap.style.padding='0';wrap.style.display='block';frame.style.width='100%';frame.style.height='min(78vh,900px)';frame.style.border='0';}}
}}));
</script></body></html>"""

def build():
    (EX/'assets').mkdir(parents=True, exist_ok=True)
    (EX/'assets'/'garagedoor.css').write_text(CSS, encoding='utf-8')
    (EX/'assets'/'garagedoor.js').write_text(JS, encoding='utf-8')
    print('wrote assets')
    pages=[('/',home())]
    for slug,html in simple_pages(): pages.append((slug,html))
    pages.append(('/configurator/', configurator_page()))
    pages.append(('/estimator/', estimator_page()))
    pages.append(('/consultation/', consultation_page()))
    pages.append(('/booking/', booking_page()))
    pages.append(('/portal/', portal_page()))
    pages.append(('/desk/', desk_page()))
    pages.append(('/calculator/', calculator_page()))
    for slug,html in misc_pages(): pages.append((slug,html))
    for slug,html in concept_pages(): pages.append((slug,html))
    seen=set(); uniq=[]
    for s,h in pages:
        if s in seen: continue
        seen.add(s); uniq.append((s,h))
    for slug,html in uniq: write_page(slug,html)
    print('total pages:', len(uniq))
    out = ROOT/'industries'/'garage-doors'/'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_showcase(), encoding='utf-8')
    print('wrote showcase')

if __name__=='__main__':
    build()
