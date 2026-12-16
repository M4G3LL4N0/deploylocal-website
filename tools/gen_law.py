#!/usr/bin/env python3
"""Generate Project 020 — Lockmere Counsel (law firms) OMEGA X demo."""
from pathlib import Path
import json, textwrap

ROOT = Path(__file__).resolve().parents[1] / 'site-source'
EX = ROOT / 'examples' / 'law-firms'
AS = '/assets/omega/lockmere'
BRAND = 'Lockmere Counsel'
DISC = 'Fictional demonstration by DeployLocal. Not a real law firm. No legal advice, no attorney-client relationship, no confidential communication, no representation.'

PAGES = [
    ('/', 'Home', 'home'),
    ('/firm/', 'Firm Philosophy', 'firm'),
    ('/practice/', 'Practice Areas', 'practice'),
    ('/practice/business-corporate/', 'Business & Corporate', 'p-biz'),
    ('/practice/commercial-contracts/', 'Commercial Contracts', 'p-contracts'),
    ('/practice/civil-litigation/', 'Civil Litigation', 'p-litigation'),
    ('/practice/employment/', 'Employment', 'p-employment'),
    ('/practice/real-estate/', 'Real Estate', 'p-realestate'),
    ('/practice/estate-planning/', 'Estate Planning', 'p-estate'),
    ('/practice/intellectual-property/', 'Intellectual Property', 'p-ip'),
    ('/practice/technology-business/', 'Technology & Business', 'p-tech'),
    ('/practice/dispute-resolution/', 'Dispute Resolution', 'p-dispute'),
    ('/industries/', 'Industries Served', 'industries'),
    ('/small-business/', 'Small-Business Legal Needs', 'smallbiz'),
    ('/individuals/', 'Individual Client Information', 'individuals'),
    ('/professionals/', 'Professional Directory', 'professionals'),
    ('/professionals/profile-1/', 'Elena Voss — Practice Profile', 'prof1'),
    ('/professionals/profile-2/', 'Marcus Hale — Practice Profile', 'prof2'),
    ('/professionals/profile-3/', 'Priya Anand — Practice Profile', 'prof3'),
    ('/explorer/', 'Practice-Area Explorer', 'explorer'),
    ('/process/', 'Legal Process Explorer', 'process'),
    ('/library/', 'Knowledge Library', 'library'),
    ('/library/reading-a-contract/', 'Reading a Commercial Contract', 'art-contract'),
    ('/library/business-structure-basics/', 'Business Structure Basics', 'art-structure'),
    ('/library/dispute-options/', 'When a Dispute Arises', 'art-dispute'),
    ('/consultation/', 'Consultation Planner', 'consultation'),
    ('/conflict-review/', 'Conflict-Review Demonstration', 'conflict'),
    ('/fees/', 'Engagement & Fee Structures', 'fees'),
    ('/portal/', 'Client Portal Demonstration', 'portal'),
    ('/matters/', 'Matter-Management Workspace', 'matters'),
    ('/calculator/', 'Business-Value Calculator', 'calculator'),
    ('/about/', 'Firm Information', 'about'),
    ('/faq/', 'Frequently Asked Questions', 'faq'),
    ('/contact/', 'Contact', 'contact'),
]

NAV = [
    ('Practice', '/practice/'),
    ('Explorer', '/explorer/'),
    ('Library', '/library/'),
    ('Professionals', '/professionals/'),
    ('Consultation', '/consultation/'),
    ('Portal', '/portal/'),
]

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

def nav_html(active):
    items = []
    for label, href in NAV:
        cls = ' class="active"' if active == href else ''
        items.append(f'<a href="/examples/law-firms{href}"{cls}>{label}</a>')
    return ''.join(items)

def head(title, desc, path, extra_css=''):
    canon = f'https://www.deploylocal.app/examples/law-firms{path}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} — {BRAND} | DeployLocal</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#13263f">
<link rel="canonical" href="{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect fill='%2313263f' width='32' height='32' rx='6'/%3E%3Ctext x='16' y='21' font-size='16' font-family='Georgia,serif' fill='%23f7f4ef' text-anchor='middle'%3EL%3C/text%3E%3Crect x='9' y='23' width='14' height='1.5' fill='%23c45d48'/%3E%3C/svg%3E">
<meta property="og:title" content="{esc(title)} — {BRAND}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,400;0,500;0,700&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/examples/law-firms/assets/lockmere.css">
{extra_css}
</head>'''

def header_html(active=''):
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<div class="disclosure" role="region" aria-label="Demonstration notice">{DISC}</div>
<header class="site-header">
  <a class="wordmark" href="/examples/law-firms/" aria-label="Lockmere Counsel home">
    <span class="wm-mark" aria-hidden="true"><svg viewBox="0 0 32 32" width="32" height="32" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 6h2.4v17.2H22V26H7V6Z" fill="currentColor"/><path d="M13 6h12v2.2h-9.6v6.2H24v2.2h-8.6V26H13V6Z" fill="currentColor" opacity=".55"/><path d="M6 27.5h20" stroke="#c45d48" stroke-width="1.5"/></svg></span>
    <span class="wm-name">Lockmere <span class="wm-light">Counsel</span></span>
  </a>
  <button class="nav-toggle" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button>
  <nav id="site-nav" class="site-nav" aria-label="Primary">
    {nav_html(active)}
    <a class="nav-cta" href="/examples/law-firms/consultation/">Plan a consultation</a>
  </nav>
</header>'''

def footer_html():
    return f'''<footer class="site-footer">
  <div class="footer-grid">
    <div>
      <div class="footer-brand">Lockmere Counsel</div>
      <p class="footer-tag">Clear counsel. Careful work.</p>
      <p class="footer-small">A fictional professional-services demonstration created by DeployLocal. No real firm, no legal advice, no attorney-client relationship.</p>
    </div>
    <div>
      <div class="footer-head">Practice</div>
      <ul class="footer-links">
        <li><a href="/examples/law-firms/practice/">All practice areas</a></li>
        <li><a href="/examples/law-firms/explorer/">Practice explorer</a></li>
        <li><a href="/examples/law-firms/process/">Process explorer</a></li>
        <li><a href="/examples/law-firms/library/">Knowledge library</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-head">Firm</div>
      <ul class="footer-links">
        <li><a href="/examples/law-firms/firm/">Philosophy</a></li>
        <li><a href="/examples/law-firms/professionals/">Professionals</a></li>
        <li><a href="/examples/law-firms/about/">Firm information</a></li>
        <li><a href="/examples/law-firms/faq/">FAQ</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-head">Demonstration</div>
      <ul class="footer-links">
        <li><a href="/examples/law-firms/consultation/">Consultation planner</a></li>
        <li><a href="/examples/law-firms/conflict-review/">Conflict review</a></li>
        <li><a href="/examples/law-firms/portal/">Client portal</a></li>
        <li><a href="/examples/law-firms/calculator/">Value calculator</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Lockmere Counsel · Fictional concept by <a href="https://www.deploylocal.app/">DeployLocal</a></span>
    <span class="footer-bottom-links"><a href="/industries/law-firms/">Showcase</a> <a href="/examples/law-firms/contact/">Contact</a></span>
  </div>
</footer>
<script src="/examples/law-firms/assets/lockmere.js" defer></script>
</body></html>'''

CSS = r'''
:root{
  --ink:#13263f; --ink2:#1d3452; --paper:#f7f4ef; --paper2:#efeae2; --white:#fcfaf7;
  --graphite:#2b2f33; --muted:#5a6168; --line:#d8d2c8; --line2:#c8c0b2;
  --verm:#a94738; --verm2:#8f3a2d; --verm-soft:#f2e3df;
  --serif:'Source Serif 4','Iowan Old Style','Palatino Linotype','Book Antiqua',Palatino,Georgia,serif;
  --sans:'DM Sans','Avenir Next','Segoe UI',Helvetica,Arial,sans-serif;
  --mono:'SF Mono','IBM Plex Mono',Consolas,monospace;
  --max:1280px; --pad:clamp(20px,4vw,72px);
  --t:220ms cubic-bezier(.2,.7,.2,1);
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--graphite);font-family:var(--sans);font-size:17px;line-height:1.7;overflow-x:hidden;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
p{margin:0 0 1.1em} ul,ol{margin:0 0 1.1em;padding-left:1.3em}
h1,h2,h3,h4{font-family:var(--serif);color:var(--ink);line-height:1.08;letter-spacing:-.02em;margin:0 0 .5em;font-weight:600}
h1{font-size:clamp(2.2rem,5.6vw,4.8rem);line-height:1.0;letter-spacing:-.03em}
h2{font-size:clamp(1.8rem,3.8vw,3.1rem)}
h3{font-size:clamp(1.2rem,2.2vw,1.6rem)}
.lead{font-size:clamp(1.05rem,1.8vw,1.28rem);color:#3f454b;max-width:760px;line-height:1.8}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--verm);display:flex;align-items:center;gap:14px;margin-bottom:18px;font-weight:500}
.eyebrow::before{content:'';width:28px;height:1px;background:var(--verm);flex:0 0 auto}
.eyebrow.center{justify-content:center}.eyebrow.center::after{content:'';width:28px;height:1px;background:var(--verm);flex:0 0 auto}
.skip{position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden}
.skip:focus{left:16px;top:16px;width:auto;height:auto;padding:12px 18px;background:var(--ink);color:#fff;z-index:10000;border-radius:3px}
.disclosure{background:#0f1c2e;color:#d7dce3;font-size:12px;line-height:1.5;padding:10px var(--pad);text-align:center;letter-spacing:.01em;border-bottom:1px solid rgba(255,255,255,.08)}
.disclosure strong{color:#fff;font-weight:500}
/* Header */
.site-header{position:sticky;top:0;z-index:500;background:rgba(247,244,239,.95);backdrop-filter:saturate(120%) blur(10px);border-bottom:1px solid rgba(19,38,63,.1);padding:0 var(--pad);display:flex;align-items:center;justify-content:space-between;min-height:78px;gap:24px}
.wordmark{display:inline-flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink);flex:0 0 auto}
.wm-mark{display:flex;color:var(--ink)}
.wm-name{font-family:var(--serif);font-size:1.35rem;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.wm-light{font-weight:400;color:#4a5563}
.site-nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.site-nav a{font-size:13px;text-decoration:none;color:#3d444b;letter-spacing:.01em;padding:6px 0;border-bottom:1px solid transparent;transition:color var(--t),border-color var(--t)}
.site-nav a:hover,.site-nav a.active{color:var(--ink);border-bottom-color:var(--verm)}
.nav-cta{margin-left:8px;padding:11px 20px !important;border:1px solid var(--ink) !important;color:var(--ink) !important;font-weight:500;background:transparent;transition:background var(--t),color var(--t)}
.nav-cta:hover{background:var(--ink) !important;color:var(--paper) !important}
.nav-toggle{display:none;background:none;border:1px solid var(--line2);width:46px;height:46px;padding:10px;cursor:pointer;flex-direction:column;justify-content:center;gap:6px}
.nav-toggle span{display:block;height:1.5px;background:var(--ink)}
/* Layout */
.section{padding:clamp(56px,7vw,110px) var(--pad)}
.section-inner{max-width:var(--max);margin:0 auto}
.section-ink{background:var(--ink);color:#dbe1e8}
.section-ink h2,.section-ink h3,.section-ink h4{color:#f7f4ef}
.section-ink .lead{color:#c8d2dc}
.section-ink .eyebrow{color:#e8a89a}
.section-ink .eyebrow::before,.section-ink .eyebrow.center::after{background:#e8a89a}
.section-paper{background:var(--paper2)}
.section-white{background:var(--white)}
.grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,4vw,72px);align-items:start}
.grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.grid-4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.v-center{align-items:center}
/* Buttons */
.btn{display:inline-flex;align-items:center;gap:10px;padding:15px 28px;font-family:var(--sans);font-size:13px;font-weight:500;letter-spacing:.04em;text-decoration:none;border:1px solid var(--ink);color:var(--ink);background:transparent;cursor:pointer;transition:background var(--t),color var(--t),border-color var(--t);min-height:48px}
.btn:hover{background:var(--ink);color:var(--paper)}
.btn-fill{background:var(--ink);color:var(--paper)}
.btn-fill:hover{background:var(--ink2)}
.btn-verm{border-color:var(--verm);color:var(--verm)}
.btn-verm:hover{background:var(--verm);color:#fff}
.btn-light{border-color:#f7f4ef;color:#f7f4ef}
.btn-light:hover{background:#f7f4ef;color:var(--ink)}
.btn-row{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}
.arrow{width:18px;height:1px;background:currentColor;position:relative;display:inline-block}
.arrow::after{content:'';position:absolute;right:0;top:-3px;width:6px;height:6px;border-top:1px solid currentColor;border-right:1px solid currentColor;transform:rotate(45deg)}
/* Hero */
.hero{padding:clamp(40px,5vw,72px) var(--pad) clamp(48px,6vw,90px);border-bottom:1px solid var(--line);overflow:hidden}
.hero-inner{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(28px,4vw,64px);align-items:end}
.hero-copy{padding:clamp(10px,2vw,40px) 0}
.hero-copy h1{max-width:760px}
.hero-copy .lead{margin-top:22px;max-width:620px}
.hero-meta{display:flex;gap:28px;flex-wrap:wrap;margin-top:36px;padding-top:28px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
.hero-meta span{display:block}
.hero-meta strong{display:block;font-family:var(--serif);font-size:1.05rem;color:var(--ink);font-weight:600;margin-bottom:2px}
.hero-media{position:relative}
.hero-media img{width:100%;aspect-ratio:4/5;object-fit:cover;filter:saturate(.2) brightness(.97) contrast(1.02)}
.hero-media .frame-tag{position:absolute;left:20px;bottom:20px;background:rgba(247,244,239,.94);padding:14px 18px;font-size:11px;font-family:var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--ink);max-width:260px;line-height:1.7}
.hero-media .frame-tag b{display:block;font-family:var(--serif);font-size:15px;letter-spacing:0;text-transform:none;margin-bottom:4px;font-weight:600}
'''
CSS += r'''
/* Cards / lists */
.card{background:var(--white);border:1px solid var(--line);padding:28px;min-width:0;max-width:100%}
.card h3{margin-bottom:10px}
.card p{color:var(--muted);font-size:15px;line-height:1.75;margin-bottom:0}
.card-link{display:block;text-decoration:none;background:var(--white);border:1px solid var(--line);padding:28px;transition:border-color var(--t),transform var(--t)}
.card-link:hover{border-color:var(--ink);transform:translateY(-2px)}
.card-link .kicker{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--verm);margin-bottom:12px;display:block}
.card-link h3{margin-bottom:10px}
.card-link p{color:var(--muted);font-size:15px;line-height:1.75;margin-bottom:0}
.card-link .more{display:inline-flex;align-items:center;gap:8px;margin-top:18px;font-size:12px;font-weight:500;color:var(--ink);letter-spacing:.03em}
.line-list{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}
.line-list li{padding:18px 0;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:20px;align-items:baseline}
.line-list a{text-decoration:none;color:var(--ink)}
.line-list a:hover{color:var(--verm)}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line);margin-top:36px}
.stat{padding:24px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.stat strong{display:block;font-family:var(--serif);font-size:1.8rem;color:var(--ink);font-weight:600;line-height:1.1}
.stat span{display:block;font-size:13px;color:var(--muted);margin-top:8px;line-height:1.6}
/* Practice index */
.practice-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line)}
.practice-item{padding:28px 28px 24px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);text-decoration:none;display:block;background:transparent;transition:background var(--t)}
.practice-item:hover{background:var(--white)}
.practice-item .num{font-family:var(--mono);font-size:11px;color:var(--verm);letter-spacing:.1em;display:block;margin-bottom:14px}
.practice-item h3{font-size:1.35rem;margin-bottom:10px}
.practice-item p{font-size:14px;color:var(--muted);line-height:1.75;margin:0}
/* Article / prose */
.prose{max-width:820px}
.prose p,.prose li{color:#3f454b}
.prose h2{margin-top:1.6em;margin-bottom:.5em}
.prose h3{margin-top:1.3em;margin-bottom:.4em}
.callout{border-left:2px solid var(--verm);padding:18px 22px;background:var(--verm-soft);margin:28px 0;font-size:15px;color:#4a3f3d}
.callout strong{color:var(--ink)}
.note{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;margin-top:28px}
/* Two-col detail */
.detail-hero{padding:clamp(40px,5vw,72px) var(--pad);border-bottom:1px solid var(--line);background:var(--white)}
.detail-hero-inner{max-width:var(--max);margin:0 auto}
.breadcrumb{font-size:12px;color:var(--muted);margin-bottom:20px;display:flex;gap:8px;flex-wrap:wrap}
.breadcrumb a{color:var(--muted);text-decoration:none}.breadcrumb a:hover{color:var(--ink)}
.detail-hero h1{max-width:900px}
.detail-hero .lead{margin-top:18px}
/* Explorer */
.explorer-wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:28px;align-items:start}
.map-panel{background:var(--white);border:1px solid var(--line);padding:20px}
.map-panel svg{width:100%;height:auto;display:block}
.map-node{cursor:pointer}
.map-node circle,.map-node rect{transition:fill var(--t),stroke var(--t)}
.map-node:hover circle,.map-node:focus circle{fill:#e8eff6}
.map-node.active circle{fill:var(--ink);stroke:var(--ink)}
.map-node.active text.node-label{fill:#f7f4ef}
.map-node:focus{outline:none}
.map-node:focus-visible circle,.map-node:focus-visible rect{outline:2px solid var(--verm);outline-offset:3px}
.node-label{font-family:'DM Sans',sans-serif;font-size:12px;fill:var(--ink);pointer-events:none}
.node-sub{font-family:'DM Sans',sans-serif;font-size:9px;fill:#6a7178;pointer-events:none}
.info-panel{background:var(--white);border:1px solid var(--line);padding:32px;position:sticky;top:96px}
.info-panel .kicker{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--verm);margin-bottom:12px;display:block}
.info-panel h3{margin-bottom:12px}
.info-panel p{color:var(--muted);font-size:15px;line-height:1.75}
.info-panel ul{color:var(--muted);font-size:15px;line-height:1.75}
.info-panel .panel-links{margin-top:20px;display:flex;flex-direction:column;gap:10px}
.info-panel .panel-links a{font-size:14px;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);padding-bottom:10px}
.info-panel .panel-links a:hover{color:var(--verm)}
.filter-bar{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:20px}
.filter-btn{font-family:var(--sans);font-size:12px;padding:10px 16px;border:1px solid var(--line2);background:transparent;color:var(--muted);cursor:pointer;min-height:42px}
.filter-btn:hover{border-color:var(--ink);color:var(--ink)}
.filter-btn.active{background:var(--ink);color:var(--paper);border-color:var(--ink)}
/* Process */
.process-layout{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:32px;align-items:start}
.step-list{list-style:none;padding:0;margin:0;border:1px solid var(--line);background:var(--white)}
.step-btn{width:100%;text-align:left;padding:18px 20px;border:0;border-bottom:1px solid var(--line);background:transparent;cursor:pointer;font-family:var(--sans);display:flex;gap:16px;align-items:flex-start;color:var(--graphite)}
.step-btn:last-child{border-bottom:0}
.step-btn:hover{background:#f9f7f3}
.step-btn.active{background:var(--ink);color:#f7f4ef}
.step-num{font-family:var(--mono);font-size:11px;color:var(--verm);letter-spacing:.1em;min-width:28px;padding-top:3px}
.step-btn.active .step-num{color:#e8a89a}
.step-btn .st-title{display:block;font-weight:500;font-size:15px;margin-bottom:2px}
.step-btn .st-sub{display:block;font-size:12px;color:var(--muted)}
.step-btn.active .st-sub{color:#c8d2dc}
.process-detail{background:var(--white);border:1px solid var(--line);padding:32px}
.process-detail h3{margin-bottom:14px}
.process-detail p{color:var(--muted);font-size:15px;line-height:1.8}
.process-detail .pbox{margin-top:20px;padding:18px;background:var(--paper);border:1px solid var(--line)}
.process-detail .pbox h4{font-size:14px;font-family:var(--sans);font-weight:700;letter-spacing:0;margin-bottom:10px}
.process-detail .pbox ul{margin:0;padding-left:18px;color:var(--muted);font-size:14px;line-height:1.8}
'''
CSS += r'''
/* Forms */
.form-wrap{background:var(--white);border:1px solid var(--line);padding:clamp(24px,3vw,40px)}
.field{margin-bottom:18px}
.field label,.field .flabel{display:block;font-size:13px;font-weight:500;color:var(--ink);margin-bottom:8px}
.field input[type=text],.field input[type=email],.field select,.field textarea{width:100%;padding:14px 16px;font:15px/1.4 var(--sans);color:var(--graphite);background:var(--paper);border:1px solid var(--line2);min-height:48px;border-radius:0}
.field textarea{min-height:110px;resize:vertical}
.field input:focus,.field select:focus,.field textarea:focus{outline:2px solid var(--ink);outline-offset:1px;border-color:var(--ink)}
.field .help{font-size:12px;color:var(--muted);margin-top:6px;line-height:1.6}
.field-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.checks{display:flex;flex-direction:column;gap:10px}
.check{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:#3f454b}
.check input{margin-top:3px;width:18px;height:18px;flex:0 0 auto}
.form-actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px;align-items:center}
.status-msg{padding:14px 16px;font-size:14px;line-height:1.6;margin-top:16px;border:1px solid var(--line);background:var(--paper);display:none}
.status-msg.show{display:block}
.status-msg.error{border-color:#d8b5ad;background:#fbf1ef;color:#7a2e22}
.status-msg.ok{border-color:#b9cdbf;background:#f1f7f3;color:#234a35}
.steps-indicator{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:24px}
.step-pill{font-size:11px;font-family:var(--mono);letter-spacing:.06em;padding:8px 12px;border:1px solid var(--line);color:var(--muted);background:var(--paper)}
.step-pill.current{background:var(--ink);color:#f7f4ef;border-color:var(--ink)}
.step-pill.done{background:#eef2ee;color:#2f5a3e;border-color:#bfd0c2}
/* Directory */
.dir-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.profile-card{background:var(--white);border:1px solid var(--line);padding:0;text-decoration:none;display:flex;flex-direction:column}
.profile-card .pimg{aspect-ratio:4/5;background:#d9dfe6;display:flex;align-items:center;justify-content:center;overflow:hidden}
.profile-card .pimg svg{width:100%;height:100%}
.profile-card .pbody{padding:24px}
.profile-card .role{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--verm);margin-bottom:10px;display:block}
.profile-card h3{margin-bottom:8px}
.profile-card p{font-size:14px;color:var(--muted);line-height:1.7;margin:0}
.profile-card .tags{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.tag{font-size:10px;font-family:var(--mono);letter-spacing:.06em;padding:6px 10px;background:var(--paper);border:1px solid var(--line);color:#4a5158}
/* Library */
.lib-controls{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:24px;align-items:end}
.lib-controls .field{margin:0;flex:1 1 220px}
.lib-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.article-card{background:var(--white);border:1px solid var(--line);padding:28px;text-decoration:none;display:block}
.article-card:hover{border-color:var(--ink)}
.article-card .meta{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--verm);margin-bottom:12px;display:block}
.article-card h3{font-size:1.35rem;margin-bottom:10px}
.article-card p{font-size:14px;color:var(--muted);line-height:1.75;margin:0}
.article-card .read{display:inline-flex;margin-top:16px;font-size:12px;font-weight:500;color:var(--ink);align-items:center;gap:8px}
/* Portal / matters */
.app-shell{display:grid;grid-template-columns:280px minmax(0,1fr);gap:0;border:1px solid var(--line);background:var(--white);min-height:640px;max-width:100%}
.app-side{background:#f3efe9;border-right:1px solid var(--line);padding:24px}
.app-side h3{font-size:14px;font-family:var(--sans);font-weight:700;letter-spacing:0;margin-bottom:16px}
.app-nav{list-style:none;padding:0;margin:0}
.app-nav button,.app-nav a{display:block;width:100%;text-align:left;padding:12px 0;border:0;border-bottom:1px solid var(--line);background:transparent;font:14px var(--sans);color:var(--muted);cursor:pointer;text-decoration:none}
.app-nav button:hover,.app-nav button.active{color:var(--ink);font-weight:500}
.app-main{padding:28px;min-width:0;overflow:hidden}
.pane{display:none}.pane.active{display:block}
.matter-head{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start;margin-bottom:22px;padding-bottom:18px;border-bottom:1px solid var(--line)}
.pill{display:inline-block;font-size:10px;font-family:var(--mono);letter-spacing:.08em;text-transform:uppercase;padding:7px 10px;border:1px solid var(--line);background:var(--paper);color:var(--ink)}
.pill.warn{background:#fbf3e7;border-color:#ecd8a8;color:#6a4d12}
.pill.ok{background:#eef6f1;border-color:#bfd6c7;color:#28553a}
.pill.hold{background:#fbf1ef;border-color:#e3c4bc;color:#7a2e22}
.kv{display:grid;grid-template-columns:180px 1fr;gap:10px 16px;font-size:14px}
.kv dt{color:var(--muted)} .kv dd{margin:0;color:var(--graphite)}
.table-wrap{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;width:100%}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11px;font-family:var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:500}
.msg{padding:16px 0;border-bottom:1px solid var(--line)}
.msg .who{font-size:13px;font-weight:700;color:var(--ink)} .msg .when{font-size:12px;color:var(--muted);margin-left:8px}
.msg p{margin:8px 0 0;font-size:14px;color:#3f454b;line-height:1.7}
/* Calculator */
.calc-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start}
.calc-panel{background:var(--white);border:1px solid var(--line);padding:28px}
.calc-panel h3{margin-bottom:18px}
.result-grid{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--line);border-left:1px solid var(--line)}
.result{padding:18px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.result .rlabel{font-size:12px;color:var(--muted);display:block;margin-bottom:6px;line-height:1.5}
.result .rval{font-family:var(--serif);font-size:1.5rem;color:var(--ink);font-weight:600;line-height:1.1}
.result .rval.neg{color:#8a3428}
.result.wide{grid-column:span 2}
.formula{font-size:12px;color:var(--muted);line-height:1.8;margin-top:20px;padding-top:16px;border-top:1px solid var(--line)}
.formula code{font-family:var(--mono);font-size:11px;background:var(--paper);padding:1px 4px}
/* FAQ */
.faq-list{border-top:1px solid var(--line);max-width:900px}
.faq-item{border-bottom:1px solid var(--line)}
.faq-q{width:100%;text-align:left;padding:22px 48px 22px 0;background:none;border:0;font:500 1.05rem/1.4 var(--serif);color:var(--ink);cursor:pointer;position:relative}
.faq-q::after{content:'+';position:absolute;right:0;top:20px;font-size:24px;color:var(--verm);font-weight:400}
.faq-q[aria-expanded="true"]::after{content:'–'}
.faq-a{padding:0 0 24px;max-width:760px}
.faq-a p{color:var(--muted);font-size:15px;line-height:1.8}
.faq-a[hidden]{display:none}
/* Footer */
.site-footer{background:#0f1c2e;color:#c9d2db;padding:56px var(--pad) 28px}
.footer-grid{max-width:var(--max);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.1fr) repeat(3,minmax(0,.5fr));gap:40px;padding-bottom:36px;border-bottom:1px solid rgba(255,255,255,.12)}
.footer-brand{font-family:var(--serif);font-size:1.6rem;color:#f7f4ef;font-weight:600;margin-bottom:8px}
.footer-tag{color:#d7dce3;margin-bottom:16px}
.footer-small{font-size:13px;line-height:1.8;color:#aeb8c4;max-width:340px}
.footer-head{font-size:11px;font-family:var(--mono);letter-spacing:.16em;text-transform:uppercase;color:#e8a89a;margin-bottom:16px}
.footer-links{list-style:none;padding:0;margin:0}
.footer-links li{margin-bottom:10px}
.footer-links a{color:#c9d2db;text-decoration:none;font-size:14px}
.footer-links a:hover{color:#fff}
.footer-bottom{max-width:var(--max);margin:22px auto 0;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;color:#9aa6b3}
.footer-bottom a{color:#d3dbe3}
.footer-bottom-links{display:flex;gap:18px}
/* Misc */
.banner{padding:18px 22px;background:var(--paper2);border:1px solid var(--line);font-size:14px;color:var(--muted);line-height:1.75}
.banner strong{color:var(--ink)}
.muted{color:var(--muted)}
.small{font-size:13px;color:var(--muted);line-height:1.75}
.divider{height:1px;background:var(--line);margin:28px 0;border:0}
.two-col{columns:2;column-gap:40px}
.badge-row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
/* Responsive */
@media (max-width:1100px){.practice-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.grid-4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:980px){
  .hero-inner,.grid-2,.explorer-wrap,.process-layout,.calc-grid,.app-shell{grid-template-columns:1fr}
  .app-side{border-right:0;border-bottom:1px solid var(--line)}
  .dir-grid,.lib-grid,.grid-3{grid-template-columns:1fr}
  .footer-grid{grid-template-columns:1fr 1fr}
  .stat-row{grid-template-columns:repeat(2,minmax(0,1fr))}
  .hero-media img{aspect-ratio:4/3}
  .info-panel{position:static}
}
@media (max-width:760px){
  .site-nav{display:none;position:absolute;top:100%;left:0;right:0;background:rgba(247,244,239,.98);border-bottom:1px solid var(--line);padding:18px var(--pad) 24px;flex-direction:column;align-items:flex-start;gap:10px}
  .site-nav.open{display:flex}
  .nav-toggle{display:inline-flex}
  .nav-cta{margin-left:0 !important}
  .practice-grid,.grid-4,.footer-grid,.field-row,.result-grid{grid-template-columns:1fr}
  .result.wide{grid-column:span 1}
  .stat-row{grid-template-columns:1fr 1fr}
  .kv{grid-template-columns:1fr;gap:2px}
  .kv dt{margin-top:8px}
  .two-col{columns:1}
}
@media (max-width:420px){.stat-row{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation-duration:.01ms !important;animation-iteration-count:1 !important;transition-duration:.01ms !important;scroll-behavior:auto !important}
}
:focus-visible{outline:2px solid var(--verm);outline-offset:2px}
'''

CONCEPT_A_CSS = r'''
/* Concept A — Institutional Authority (preserved) */
body.concept-a{--ink:#1f3a2f;--ink2:#284a3c;--paper:#f3efe6;--paper2:#ece7db;--white:#faf8f2;--graphite:#2c2c2a;--muted:#5c5d58;--line:#d6d0c2;--line2:#c5bda9;--verm:#7f6030;--verm2:#6b5028;--verm-soft:#f2ede2}
body.concept-a .disclosure{background:#172c24}
body.concept-a .site-footer{background:#172c24}
body.concept-a .eyebrow{color:#7f6030}
body.concept-a .eyebrow::before,body.concept-a .eyebrow.center::after{background:#7f6030}
body.concept-a .section-ink .eyebrow{color:#e6d3a8}
body.concept-a .section-ink .eyebrow::before,body.concept-a .section-ink .eyebrow.center::after{background:#e6d3a8}
body.concept-a .wordmark .wm-mark svg path:last-child{stroke:#a68a52}
'''

JS = r'''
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
'''
JS += r'''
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
'''
JS += r'''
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
'''
JS += r'''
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
'''
JS += r'''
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
'''
JS += r'''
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
'''
JS += r'''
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
        + queue.map((q,i)=>'<tr><td>'+esc(q.id)+'</td><td>'+esc(q.name)+'</td><td>'+esc(q.area)+'</td><td><span class="pill '+(q.status.indexOf('Hold')>-1?'hold':q.status.indexOf('Open')>-1?'ok':'')+'">'+esc(q.status)+'</span></td><td>'+esc(q.conflict)+'</td><td style="white-space:normal"><button class="btn" data-run="'+i+'" style="padding:6px 8px;min-height:32px;font-size:11px;margin:2px">Run check</button><button class="btn" data-open="'+i+'" style="padding:6px 8px;min-height:32px;font-size:11px;margin:2px">Open</button></td></tr>').join('')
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
'''
JS += r'''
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
'''

def page(path, title, desc, body, active='', extra_css=''):
    return head(title, desc, path, extra_css) + header_html(active) + f'<main id="main">{body}</main>' + footer_html()

def write_page(rel, content):
    p = EX / rel.strip('/') / 'index.html' if rel != '/' else EX / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')
    return p

def hero_section(eyebrow, h1, lead, primary_href, primary_label, secondary_href, secondary_label, img, img_alt, tag_title, tag_body, meta=None):
    meta_html = ''
    if meta:
        meta_html = '<div class="hero-meta">' + ''.join(f'<span><strong>{esc(a)}</strong>{esc(b)}</span>' for a,b in meta) + '</div>'
    return f'''<section class="hero">
  <div class="hero-inner">
    <div class="hero-copy">
      <div class="eyebrow">{esc(eyebrow)}</div>
      <h1>{h1}</h1>
      <p class="lead">{esc(lead)}</p>
      <div class="btn-row">
        <a class="btn btn-fill" href="{primary_href}">{esc(primary_label)} <span class="arrow" aria-hidden="true"></span></a>
        <a class="btn" href="{secondary_href}">{esc(secondary_label)}</a>
      </div>
      {meta_html}
    </div>
    <div class="hero-media">
      <img src="{img}" alt="{esc(img_alt)}" width="1200" height="1500" loading="eager" fetchpriority="high" decoding="async">
      <div class="frame-tag"><b>{esc(tag_title)}</b>{esc(tag_body)}</div>
    </div>
  </div>
</section>'''

def section_open(cls='', inner=True, eyebrow='', h2='', lead='', center=False):
    e = f'<div class="eyebrow{" center" if center else ""}">{esc(eyebrow)}</div>' if eyebrow else ''
    h = f'<h2>{h2}</h2>' if h2 else ''
    l = f'<p class="lead{" " if not center else " "}" style="{ "margin-left:auto;margin-right:auto;" if center else ""}">{esc(lead)}</p>' if lead else ''
    head_block = (e+h+l) if (e or h or l) else ''
    if head_block and not center:
        head_block = f'<div style="max-width:760px;margin-bottom:40px">{head_block}</div>'
    elif head_block and center:
        head_block = f'<div style="max-width:760px;margin:0 auto 44px;text-align:center">{head_block}</div>'
    inner_open = '<div class="section-inner">' if inner else ''
    return f'<section class="section {cls}">{inner_open}{head_block}'

def section_close(inner=True):
    return ('</div>' if inner else '') + '</section>'

def cta_band():
    return f'''<section class="section section-ink">
  <div class="section-inner" style="display:flex;justify-content:space-between;gap:28px;align-items:end;flex-wrap:wrap">
    <div style="max-width:680px">
      <div class="eyebrow">A considered first conversation</div>
      <h2>Clarity begins with the right questions.</h2>
      <p class="lead">Use the consultation planner to organize a general inquiry, or explore the practice map to find the right starting point. Every step is a demonstration — no real advice, no relationship formed.</p>
    </div>
    <div class="btn-row" style="margin-top:0">
      <a class="btn btn-light" href="/examples/law-firms/consultation/">Plan a consultation <span class="arrow" aria-hidden="true"></span></a>
      <a class="btn" style="border-color:#aeb8c4;color:#dbe1e8" href="/examples/law-firms/contact/">Contact</a>
    </div>
  </div>
</section>'''

def build_home():
    body = hero_section(
        'A modern counsel practice — fictional demonstration',
        'Law, made<br><span style="color:var(--verm)">legible.</span>',
        'Lockmere Counsel is a fictional law-practice concept by DeployLocal. It demonstrates how a firm can present complex work with clarity, editorial care, and responsible client pathways — without noise, clichés, or false promises.',
        '/examples/law-firms/consultation/', 'Plan a consultation',
        '/examples/law-firms/practice/', 'Explore practice areas',
        AS + '/meeting-room.jpg', 'Contemporary meeting room with warm white walls, dark shelving, and oak table in soft daylight',
        'The Modern Counsel', 'Concept B — editorial clarity, deep ink, controlled vermilion.',
        [('Practice focus','Business, property, disputes'), ('Built for','Clarity and careful work'), ('Status','Fictional demonstration')]
    )

    body += section_open('section-white', True, 'Practice areas', 'Structured around real decisions.', 'A practice built for moments that matter — formation, agreements, property, work, and disputes. Each area is explained in plain language, with clear next steps and responsible boundaries.', False)
    body += '''<div class="practice-grid">
      <a class="practice-item" href="/examples/law-firms/practice/business-corporate/"><span class="num">01</span><h3>Business &amp; Corporate</h3><p>Formation, governance, ownership, and the structures that support growth.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/commercial-contracts/"><span class="num">02</span><h3>Commercial Contracts</h3><p>Agreements drafted and reviewed with attention to risk, timing, and leverage.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/civil-litigation/"><span class="num">03</span><h3>Civil Litigation</h3><p>Disputes approached with preparation, proportion, and clear-eyed strategy.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/employment/"><span class="num">04</span><h3>Employment</h3><p>Workplace policies, agreements, and disputes handled with care and precision.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/real-estate/"><span class="num">05</span><h3>Real Estate</h3><p>Transactions, leases, and property matters grounded in document detail.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/estate-planning/"><span class="num">06</span><h3>Estate Planning</h3><p>Wills, trusts, and decision-making documents for individuals and families.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/intellectual-property/"><span class="num">07</span><h3>Intellectual Property</h3><p>Ownership, licensing, and confidentiality for brands, content, and ideas.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/technology-business/"><span class="num">08</span><h3>Technology &amp; Business</h3><p>Practical counsel for digital products, data practices, and growing companies.</p></a>
      <a class="practice-item" href="/examples/law-firms/practice/dispute-resolution/"><span class="num">09</span><h3>Dispute Resolution</h3><p>Negotiation, mediation, and structured paths toward resolution.</p></a>
    </div>'''
    body += section_close()

    # Signature: practice map teaser
    body += section_open('section-paper', True, 'Interactive practice map', 'See how matters connect.', 'Legal questions rarely sit in one box. The practice explorer maps relationships between topics so visitors can orient themselves before a conversation — educational only, never a legal assessment.', False)
    body += '''<div class="grid-2 v-center">
      <div>
        <div class="card" style="padding:0;overflow:hidden;background:var(--white)">
          <svg viewBox="0 0 720 420" role="img" aria-label="Abstract relationship map showing connected legal practice areas" style="width:100%;height:auto;display:block;background:#fbf9f5">
            <defs><style>.ml{font:500 12px 'DM Sans',sans-serif;fill:#13263f}.ms{font:400 9px 'DM Sans',sans-serif;fill:#6a7178}</style></defs>
            <g stroke="#c8c0b2" stroke-width="1" fill="none">
              <line x1="360" y1="210" x2="160" y2="110"/><line x1="360" y1="210" x2="560" y2="110"/>
              <line x1="360" y1="210" x2="150" y2="300"/><line x1="360" y1="210" x2="570" y2="300"/>
              <line x1="360" y1="210" x2="360" y2="70"/><line x1="360" y1="210" x2="360" y2="350"/>
              <line x1="160" y1="110" x2="360" y2="70"/><line x1="560" y1="110" x2="360" y2="70"/>
              <line x1="150" y1="300" x2="360" y2="350"/><line x1="570" y1="300" x2="360" y2="350"/>
              <line x1="160" y1="110" x2="150" y2="300"/><line x1="560" y1="110" x2="570" y2="300"/>
            </g>
            <g fill="#f7f4ef" stroke="#13263f" stroke-width="1.2">
              <circle cx="360" cy="210" r="46"/><circle cx="160" cy="110" r="38"/><circle cx="560" cy="110" r="38"/>
              <circle cx="150" cy="300" r="38"/><circle cx="570" cy="300" r="38"/><circle cx="360" cy="70" r="34"/><circle cx="360" cy="350" r="34"/>
            </g>
            <circle cx="360" cy="210" r="46" fill="#13263f" stroke="#13263f"/>
            <text x="360" y="206" text-anchor="middle" class="ml" fill="#f7f4ef">Your</text><text x="360" y="222" text-anchor="middle" class="ml" fill="#f7f4ef">matter</text>
            <text x="160" y="106" text-anchor="middle" class="ml">Business</text><text x="160" y="122" text-anchor="middle" class="ms">structure</text>
            <text x="560" y="106" text-anchor="middle" class="ml">Contracts</text><text x="560" y="122" text-anchor="middle" class="ms">agreements</text>
            <text x="150" y="296" text-anchor="middle" class="ml">Property</text><text x="150" y="312" text-anchor="middle" class="ms">leases &amp; deals</text>
            <text x="570" y="296" text-anchor="middle" class="ml">Disputes</text><text x="570" y="312" text-anchor="middle" class="ms">resolution</text>
            <text x="360" y="66" text-anchor="middle" class="ml">Employment</text><text x="360" y="82" text-anchor="middle" class="ms">workplace</text>
            <text x="360" y="346" text-anchor="middle" class="ml">Planning</text><text x="360" y="362" text-anchor="middle" class="ms">estate &amp; IP</text>
            <circle cx="360" cy="210" r="58" fill="none" stroke="#c45d48" stroke-width="1" stroke-dasharray="4 4" opacity=".7"/>
          </svg>
        </div>
      </div>
      <div>
        <h3 style="font-size:1.8rem;margin-bottom:14px">A map, not a maze.</h3>
        <p class="muted">The explorer connects practice areas, related topics, and educational resources in one navigable view. It helps visitors ask better questions — and helps your team start from context.</p>
        <ul style="margin-top:20px;color:var(--muted);line-height:1.9">
          <li>Browse by practice area or relationship</li>
          <li>Read plain-language explanations</li>
          <li>Follow links to relevant resources</li>
          <li>Prepare for a consultation with the planner</li>
        </ul>
        <div class="btn-row"><a class="btn" href="/examples/law-firms/explorer/">Open the explorer <span class="arrow" aria-hidden="true"></span></a></div>
      </div>
    </div>'''
    body += section_close()

    # Process teaser
    body += section_open('section-white', True, 'How the process works', 'A clear path, without false certainty.', 'Legal matters vary by facts, jurisdiction, and agreement. This educational overview shows common administrative stages so clients know what to expect — not a universal procedure or timeline.', False)
    body += '''<div class="grid-4">
      <div class="card"><div class="eyebrow" style="margin-bottom:12px">01</div><h3>Consultation</h3><p>A focused conversation to understand the general topic, parties, and timing.</p></div>
      <div class="card"><div class="eyebrow" style="margin-bottom:12px">02</div><h3>Review &amp; conflicts</h3><p>Administrative conflict check and human review before any engagement decision.</p></div>
      <div class="card"><div class="eyebrow" style="margin-bottom:12px">03</div><h3>Engagement</h3><p>Scope, responsibilities, and fee structure agreed in writing.</p></div>
      <div class="card"><div class="eyebrow" style="margin-bottom:12px">04</div><h3>The work</h3><p>Research, documents, communication, and resolution — with status kept visible.</p></div>
    </div>
    <div class="btn-row"><a class="btn" href="/examples/law-firms/process/">Explore the full process <span class="arrow" aria-hidden="true"></span></a></div>'''
    body += section_close()

    # Editorial/library teaser
    body += section_open('section-ink', True, 'Knowledge library', 'Writing that respects the reader.', 'Practical legal education, written plainly. No jargon for its own sake, no sensational claims — just clear explanations that help people prepare for informed conversations.', False)
    body += '''<div class="grid-3">
      <a class="article-card" style="background:#1a304d;border-color:#2a4464" href="/examples/law-firms/library/reading-a-contract/">
        <span class="meta" style="color:#e8a89a">Commercial Contracts</span>
        <h3 style="color:#f7f4ef">How to read a commercial contract before you sign</h3>
        <p style="color:#c8d2dc">Key clauses, common risks, and the questions worth asking before committing.</p>
        <span class="read" style="color:#f7f4ef">Read article <span class="arrow" aria-hidden="true"></span></span>
      </a>
      <a class="article-card" style="background:#1a304d;border-color:#2a4464" href="/examples/law-firms/library/business-structure-basics/">
        <span class="meta" style="color:#e8a89a">Business &amp; Corporate</span>
        <h3 style="color:#f7f4ef">Business structure basics: what formation choices affect</h3>
        <p style="color:#c8d2dc">A plain-language overview of liability, taxes, ownership, and records.</p>
        <span class="read" style="color:#f7f4ef">Read article <span class="arrow" aria-hidden="true"></span></span>
      </a>
      <a class="article-card" style="background:#1a304d;border-color:#2a4464" href="/examples/law-firms/library/dispute-options/">
        <span class="meta" style="color:#e8a89a">Disputes</span>
        <h3 style="color:#f7f4ef">When a dispute arises: options before escalation</h3>
        <p style="color:#c8d2dc">Negotiation, mediation, and formal proceedings — how they differ in practice.</p>
        <span class="read" style="color:#f7f4ef">Read article <span class="arrow" aria-hidden="true"></span></span>
      </a>
    </div>'''
    body += section_close()

    # Firm / image section
    body += section_open('section-white', True, 'The firm', 'Measured counsel. Modern practice.', 'Lockmere Counsel is a fictional demonstration of a practice built on clarity, preparation, and respect for the client\'s time. The work is serious; the experience doesn\'t have to be opaque.', False)
    body += f'''<div class="grid-2 v-center">
      <div>
        <img src="{AS}/still-life.jpg" alt="Refined desk still life with blank paper, capped fountain pen, linen folder, and stone paperweight" width="1200" height="900" loading="lazy" decoding="async" style="aspect-ratio:4/3;object-fit:cover;filter:saturate(.15) brightness(.98)">
      </div>
      <div>
        <p class="muted" style="font-size:16px">Good legal work is often quiet: a contract that prevents a dispute, a structure that holds up, a conversation that makes the next step obvious.</p>
        <p class="muted" style="font-size:16px">This concept site demonstrates how a firm can communicate that value — through editorial design, useful tools, and honest boundaries.</p>
        <div class="stat-row" style="margin-top:28px">
          <div class="stat"><strong>9</strong><span>Practice areas explained</span></div>
          <div class="stat"><strong>3</strong><span>Knowledge articles</span></div>
          <div class="stat"><strong>100%</strong><span>Fictional demonstration</span></div>
          <div class="stat"><strong>0</strong><span>Real legal claims</span></div>
        </div>
        <div class="btn-row"><a class="btn" href="/examples/law-firms/firm/">Our philosophy <span class="arrow" aria-hidden="true"></span></a></div>
      </div>
    </div>'''
    body += section_close()

    body += cta_band()
    return page('/', 'Modern Counsel for Clear Decisions', 'Lockmere Counsel is a fictional law firm demonstration by DeployLocal. Modern legal practice concept with practice explorer, knowledge library, consultation planner, and matter management demo.', body, '')

def practice_page(slug, title, eyebrow, lead, who, helps, expect, related):
    who_li = ''.join(f'<li>{esc(x)}</li>' for x in who)
    helps_li = ''.join(f'<li>{esc(x)}</li>' for x in helps)
    expect_li = ''.join(f'<li>{esc(x)}</li>' for x in expect)
    rel_html = ''.join(f'<a class="card-link" href="{href}"><span class="kicker">Related</span><h3>{esc(label)}</h3><p>Learn more in this related area.</p><span class="more">View <span class="arrow" aria-hidden="true"></span></span></a>' for label, href in related)
    body = f"""<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <a href="/examples/law-firms/practice/">Practice Areas</a> / <span>{esc(title)}</span></div>
      <div class="eyebrow">{esc(eyebrow)}</div>
      <h1>{esc(title)}</h1>
      <p class="lead">{esc(lead)}</p>
    </div></div>"""
    body += section_open('section-white', True)
    body += f"""<div class="grid-2">
      <div class="prose">
        <h2>Who this is for</h2>
        <p>This is a general educational overview for people and organizations facing {esc(title.lower())} questions. It is not legal advice and does not address any specific situation.</p>
        <ul>{who_li}</ul>
        <h2>How counsel can help</h2>
        <ul>{helps_li}</ul>
        <div class="callout"><strong>Demonstration only.</strong> Lockmere Counsel is a fictional concept. This page provides general information, not legal advice. Laws and outcomes depend on jurisdiction and facts. Consult a qualified attorney for your situation.</div>
      </div>
      <div>
        <div class="card" style="margin-bottom:24px">
          <h3>What to expect</h3>
          <ul style="color:var(--muted);font-size:15px;line-height:1.85;margin:0;padding-left:18px">{expect_li}</ul>
        </div>
        <div class="card">
          <h3>Start here</h3>
          <p style="margin-bottom:16px">Use the consultation planner to organize a general inquiry (no confidential facts).</p>
          <a class="btn" href="/examples/law-firms/consultation/">Plan a consultation <span class="arrow" aria-hidden="true"></span></a>
        </div>
      </div>
    </div>"""
    body += section_close()
    body += section_open('section-paper', True, 'Related areas', 'Connected topics.')
    body += f'<div class="grid-3">{rel_html}</div>'
    body += section_close()
    body += cta_band()
    return page(slug, title, lead, body, '/practice/')


def build_practices():
    pages = []
    pages.append(('/practice/business-corporate/','Business & Corporate','Practice Area','General guidance on formation, governance, and ownership structures for businesses. Educational overview only, not legal advice.',
        ['Founders choosing an entity structure','Owners documenting governance and roles','Businesses planning for growth or investment','Partners formalizing decision-making'],
        ['Explain common entity and governance concepts','Review formation and ownership documents (in a real engagement)','Identify issues for accountant/tax coordination','Prepare clear internal records and agreements'],
        ['Clarify goals and constraints','Review documents and applicable jurisdiction','Coordinate with tax and financial advisors','Document decisions in writing'],[
        ('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/'),('Small-Business Needs','/examples/law-firms/small-business/'),('Technology & Business','/examples/law-firms/practice/technology-business/')]))
    pages.append(('/practice/commercial-contracts/','Commercial Contracts','Practice Area','How commercial agreements allocate risk, define obligations, and prevent misunderstandings. Educational overview only.',
        ['Businesses entering vendor or customer agreements','Teams reviewing service, licensing, or supply contracts','Owners negotiating terms before signing','Companies updating standard templates'],
        ['Identify key terms: scope, payment, term, termination','Flag risk allocation and liability provisions','Clarify confidentiality and IP ownership','Support negotiation priorities'],
        ['Identify the business goal','Review the draft and context','Flag issues and options','Negotiate and document final terms'],[
        ('Reading a Contract (Article)','/examples/law-firms/library/reading-a-contract/'),('Business & Corporate','/examples/law-firms/practice/business-corporate/'),('Dispute Resolution','/examples/law-firms/practice/dispute-resolution/')]))
    pages.append(('/practice/civil-litigation/','Civil Litigation','Practice Area','An educational overview of civil disputes, from early assessment to resolution or proceedings. Not legal advice.',
        ['Individuals or businesses facing a contract dispute','Parties receiving a demand or claim','Organizations considering formal action','Clients needing a clear risk assessment'],
        ['Assess claims and defenses at a high level','Preserve documents and evidence','Explore negotiation or ADR options','Represent clients in proceedings when engaged'],
        ['Fact and document review','Strategy and forum considerations','Pleadings / responses (matter-specific)','Discovery, motions, resolution or hearing'],[
        ('Dispute Resolution','/examples/law-firms/practice/dispute-resolution/'),('When a Dispute Arises (Article)','/examples/law-firms/library/dispute-options/'),('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/')]))
    pages.append(('/practice/employment/','Employment','Practice Area','Workplace agreements, policies, and disputes - explained plainly for employers and individuals. Educational only.',
        ['Employers drafting policies or agreements','Employees reviewing an offer or separation terms','Teams handling contractor classification questions','Organizations responding to workplace concerns'],
        ['Review employment and contractor agreements','Draft policies and handbooks (real engagement)','Advise on process and documentation','Assist with dispute resolution'],
        ['Understand the relationship and documents','Identify applicable rules (jurisdiction-specific)','Evaluate options and risks','Document next steps'],[
        ('Business & Corporate','/examples/law-firms/practice/business-corporate/'),('Small-Business Needs','/examples/law-firms/small-business/'),('Civil Litigation','/examples/law-firms/practice/civil-litigation/')]))
    pages.append(('/practice/real-estate/','Real Estate','Practice Area','Property transactions and leases depend on documents, deadlines, and due diligence. Educational overview only.',
        ['Buyers or sellers in a property transaction','Landlords or tenants negotiating a lease','Small businesses securing a location','Owners reviewing property rights or obligations'],
        ['Review purchase agreements and leases','Flag due diligence and title issues','Coordinate with brokers and lenders','Document contingencies and deadlines'],
        ['Review the deal terms','Conduct/coordinate due diligence','Negotiate documents','Support closing or lease execution'],[
        ('Small-Business Needs','/examples/law-firms/small-business/'),('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/'),('Estate Planning','/examples/law-firms/practice/estate-planning/')]))
    pages.append(('/practice/estate-planning/','Estate Planning','Practice Area','Organizing decisions and assets for the future with clear documents. Educational overview only, not tax or legal advice.',
        ['Individuals planning wills or trusts','Families updating documents after life changes','Business owners considering succession','People appointing decision-makers'],
        ['Explain common documents (wills, trusts, POAs)','Coordinate with tax/financial advisors','Draft and review documents (real engagement)','Plan for updates over time'],
        ['Inventory assets and goals','Choose decision-makers','Draft documents','Execute and store safely'],[
        ('Individual Clients','/examples/law-firms/individuals/'),('Business & Corporate','/examples/law-firms/practice/business-corporate/'),('Real Estate','/examples/law-firms/practice/real-estate/')]))
    pages.append(('/practice/intellectual-property/','Intellectual Property','Practice Area','Protecting names, content, software, and confidential information through clear ownership and agreements. Educational only.',
        ['Founders naming a product or brand','Creators licensing content or software','Businesses protecting confidential information','Teams clarifying IP ownership in contracts'],
        ['Review ownership and assignment terms','Draft NDAs and licensing terms','Coordinate with registration specialists when needed','Align IP terms with business goals'],
        ['Identify the asset','Confirm ownership chain','Choose protection/licensing approach','Document and monitor'],[
        ('Technology & Business','/examples/law-firms/practice/technology-business/'),('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/'),('Business & Corporate','/examples/law-firms/practice/business-corporate/')]))
    pages.append(('/practice/technology-business/','Technology & Business','Practice Area','Practical counsel for digital products, data practices, and growing technology-enabled businesses. Educational only.',
        ['SaaS and digital product founders','Businesses adopting new technology vendors','Teams handling customer data and terms','Companies scaling operations'],
        ['Review SaaS/vendor/customer agreements','Advise on terms, privacy policies (coordination)','Support product and commercial launches','Align contracts with operations'],
        ['Understand the product and data flows','Review key contracts','Identify risk and compliance questions','Implement practical documents'],[
        ('Intellectual Property','/examples/law-firms/practice/intellectual-property/'),('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/'),('Business & Corporate','/examples/law-firms/practice/business-corporate/')]))
    pages.append(('/practice/dispute-resolution/','Dispute Resolution','Practice Area','Negotiation, mediation, arbitration, and litigation are different tools. Educational overview only.',
        ['Parties seeking to resolve a disagreement efficiently','Businesses evaluating mediation or arbitration clauses','Clients weighing cost, time, and risk','Anyone needing a structured next step'],
        ['Assess the dispute and goals','Evaluate resolution options','Prepare for negotiation/mediation','Document settlements clearly'],
        ['Gather facts and documents','Choose an appropriate forum/process','Negotiate in good faith','Formalize the outcome'],[
        ('Civil Litigation','/examples/law-firms/practice/civil-litigation/'),('When a Dispute Arises (Article)','/examples/law-firms/library/dispute-options/'),('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/')]))
    return pages
def build_practice_index():
    cards = [
        ('Business & Corporate','/examples/law-firms/practice/business-corporate/','Formation, governance, ownership, and operating structures.','01'),
        ('Commercial Contracts','/examples/law-firms/practice/commercial-contracts/','Drafting, review, negotiation, and risk allocation.','02'),
        ('Civil Litigation','/examples/law-firms/practice/civil-litigation/','Disputes handled with preparation and proportion.','03'),
        ('Employment','/examples/law-firms/practice/employment/','Policies, agreements, and workplace issues.','04'),
        ('Real Estate','/examples/law-firms/practice/real-estate/','Leases, purchases, and property document review.','05'),
        ('Estate Planning','/examples/law-firms/practice/estate-planning/','Wills, trusts, and decision-making documents.','06'),
        ('Intellectual Property','/examples/law-firms/practice/intellectual-property/','Ownership, confidentiality, and licensing basics.','07'),
        ('Technology & Business','/examples/law-firms/practice/technology-business/','Digital products, data practices, and growth.','08'),
        ('Dispute Resolution','/examples/law-firms/practice/dispute-resolution/','Negotiation, mediation, and structured resolution.','09'),
    ]
    items = ''.join(f"""<a class="practice-item" href="{href}"><span class="num">{num}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>""" for t,href,d,num in cards)
    body = f"""<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Practice Areas</span></div>
      <div class="eyebrow">Practice Areas</div>
      <h1>Focused where it counts.</h1>
      <p class="lead">Nine practice areas, explained clearly. Each page is a general educational overview - not legal advice - designed to help you ask better questions before a conversation.</p>
    </div></div>"""
    body += section_open('section-white', True)
    body += f'<div class="practice-grid">{items}</div>'
    body += section_close()
    body += cta_band()
    return page('/practice/', 'Practice Areas', 'Explore Lockmere Counsel practice areas: business, contracts, litigation, employment, real estate, estate planning, IP, technology, and dispute resolution. Fictional demonstration.', body, '/practice/')

def build_simple(title, path, eyebrow, lead, sections_html, active=''):
    body = f"""<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>{esc(title)}</span></div>
      <div class="eyebrow">{esc(eyebrow)}</div>
      <h1>{esc(title)}</h1>
      <p class="lead">{esc(lead)}</p>
    </div></div>"""
    body += sections_html
    body += cta_band()
    return page(path, title, lead, body, active)

def build_explorer():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Practice-Area Explorer</span></div>
      <div class="eyebrow">Interactive practice map</div>
      <h1>See how matters connect.</h1>
      <p class="lead">Legal issues often overlap. Use this map to explore relationships between common practice areas, then follow links to plain-language resources. This is educational only - not legal advice and not a case assessment.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div id="practice-explorer">
      <div class="filter-bar" aria-label="Filter topics">
        <button class="filter-btn active" data-group="all">All topics</button>
        <button class="filter-btn" data-group="business">Business</button>
        <button class="filter-btn" data-group="people">Individuals &amp; work</button>
        <button class="filter-btn" data-group="property">Property &amp; assets</button>
        <button class="filter-btn" data-group="disputes">Disputes</button>
      </div>
      <div class="explorer-wrap">
        <div class="map-panel">
          <svg viewBox="0 0 760 520" role="group" aria-label="Interactive map of legal practice areas. Select a node to read details.">
            <defs>
              <style>
                .nlabel{font:500 13px 'DM Sans',sans-serif; fill:#13263f; pointer-events:none}
                .nsub{font:400 9px 'DM Sans',sans-serif; fill:#6a7178; pointer-events:none}
                .linkline{stroke:#cfc7ba;stroke-width:1}
              </style>
            </defs>
            <g class="linkline">
              <line x1="380" y1="260" x2="170" y2="130"/><line x1="380" y1="260" x2="590" y2="130"/>
              <line x1="380" y1="260" x2="150" y2="360"/><line x1="380" y1="260" x2="610" y2="360"/>
              <line x1="380" y1="260" x2="380" y2="90"/><line x1="380" y1="260" x2="380" y2="430"/>
              <line x1="170" y1="130" x2="380" y2="90"/><line x1="590" y1="130" x2="380" y2="90"/>
              <line x1="170" y1="130" x2="150" y2="360"/><line x1="590" y1="130" x2="610" y2="360"/>
              <line x1="150" y1="360" x2="380" y2="430"/><line x1="610" y1="360" x2="380" y2="430"/>
              <line x1="590" y1="130" x2="610" y2="360"/>
            </g>
            <g class="map-node" data-key="business" data-group="business" tabindex="0" role="button" aria-pressed="false" aria-label="Business formation">
              <circle cx="170" cy="130" r="52" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="170" y="126" text-anchor="middle">Business</text>
              <text class="node-sub nsub" x="170" y="142" text-anchor="middle">formation</text>
            </g>
            <g class="map-node" data-key="contracts" data-group="business" tabindex="0" role="button" aria-pressed="false" aria-label="Contracts agreements">
              <circle cx="590" cy="130" r="52" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="590" y="126" text-anchor="middle">Contracts</text>
              <text class="node-sub nsub" x="590" y="142" text-anchor="middle">agreements</text>
            </g>
            <g class="map-node" data-key="employment" data-group="people" tabindex="0" role="button" aria-pressed="false" aria-label="Employment workplace">
              <circle cx="380" cy="90" r="48" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="380" y="86" text-anchor="middle">Employment</text>
              <text class="node-sub nsub" x="380" y="102" text-anchor="middle">workplace</text>
            </g>
            <g class="map-node" data-key="property" data-group="property" tabindex="0" role="button" aria-pressed="false" aria-label="Property real estate">
              <circle cx="150" cy="360" r="52" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="150" y="356" text-anchor="middle">Property</text>
              <text class="node-sub nsub" x="150" y="372" text-anchor="middle">real estate</text>
            </g>
            <g class="map-node" data-key="disputes" data-group="disputes" tabindex="0" role="button" aria-pressed="false" aria-label="Disputes resolution">
              <circle cx="610" cy="360" r="52" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="610" y="356" text-anchor="middle">Disputes</text>
              <text class="node-sub nsub" x="610" y="372" text-anchor="middle">resolution</text>
            </g>
            <g class="map-node" data-key="estate" data-group="property" tabindex="0" role="button" aria-pressed="false" aria-label="Estate planning">
              <circle cx="380" cy="430" r="48" fill="#f7f4ef" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="380" y="426" text-anchor="middle">Estate</text>
              <text class="node-sub nsub" x="380" y="442" text-anchor="middle">planning</text>
            </g>
            <g class="map-node" data-key="ip" data-group="business" tabindex="0" role="button" aria-pressed="false" aria-label="IP &amp; Technology ownership">
              <circle cx="380" cy="260" r="58" fill="#13263f" stroke="#13263f" stroke-width="1.2"/>
              <text class="node-label nlabel" x="380" y="252" text-anchor="middle" style="fill:#f7f4ef">IP &amp;</text>
              <text class="node-label nlabel" x="380" y="270" text-anchor="middle" style="fill:#f7f4ef">Technology</text>
              <text class="node-sub nsub" x="380" y="286" text-anchor="middle" style="fill:#c8d2dc">ownership</text>
            </g>
            <circle cx="380" cy="260" r="74" fill="none" stroke="#c45d48" stroke-width="1" stroke-dasharray="5 4" opacity=".7"/>
            <text x="380" y="500" text-anchor="middle" style="font:11px 'DM Sans',sans-serif;fill:#6a7178">Select a node to explore. This map is educational, not a legal assessment.</text>
          </svg>
        </div>
        <div class="info-panel" aria-live="polite">
          <span class="kicker" id="exp-kicker">Business &amp; Corporate</span>
          <h2 id="exp-title" style="font-size:clamp(1.4rem,2.4vw,1.9rem);margin-bottom:12px">Business formation and structure</h2>
          <p id="exp-body">Select a topic on the map.</p>
          <h3 style="font-size:13px;font-family:'DM Sans',sans-serif;font-weight:700;margin:18px 0 8px;letter-spacing:0">Common considerations</h3>
          <ul id="exp-list" style="color:var(--muted);font-size:14px;line-height:1.8;margin:0;padding-left:18px"></ul>
          <div class="panel-links" id="exp-links"></div>
        </div>
      </div>
    </div>
    <div class="note" style="margin-top:24px"><strong>Educational only.</strong> This explorer provides general information to help you navigate topics. It does not determine legal claims, jurisdiction, applicable law, case merit, or appropriate representation. Consult a qualified attorney for advice about your situation.</div>'''
    body += section_close()
    body += cta_band()
    return page('/explorer/', 'Practice-Area Explorer', 'Interactive educational map of legal practice areas and how they connect. Fictional demonstration by Lockmere Counsel.', body, '/explorer/')

def build_process():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Legal Process Explorer</span></div>
      <div class="eyebrow">Legal process explorer</div>
      <h1>What the process can look like.</h1>
      <p class="lead">Every matter is different. This explorer shows common administrative and legal stages so you can understand the shape of the work - not a universal procedure, timeline, or promise.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div id="process-explorer" class="process-layout">
      <div>
        <div class="step-list" role="tablist" aria-label="Process stages">
          <button class="step-btn active" data-step="intake" role="tab" aria-selected="true"><span class="step-num">01</span><span><span class="st-title">Initial consultation</span><span class="st-sub">Understand the question</span></span></button>
          <button class="step-btn" data-step="conflict" role="tab" aria-selected="false"><span class="step-num">02</span><span><span class="st-title">Conflict review</span><span class="st-sub">Administrative check + human review</span></span></button>
          <button class="step-btn" data-step="engagement" role="tab" aria-selected="false"><span class="step-num">03</span><span><span class="st-title">Engagement discussion</span><span class="st-sub">Scope, fees, responsibilities</span></span></button>
          <button class="step-btn" data-step="gather" role="tab" aria-selected="false"><span class="step-num">04</span><span><span class="st-title">Information gathering</span><span class="st-sub">Documents and facts</span></span></button>
          <button class="step-btn" data-step="research" role="tab" aria-selected="false"><span class="step-num">05</span><span><span class="st-title">Legal research &amp; analysis</span><span class="st-sub">Law applied to facts</span></span></button>
          <button class="step-btn" data-step="communicate" role="tab" aria-selected="false"><span class="step-num">06</span><span><span class="st-title">Communication &amp; negotiation</span><span class="st-sub">Correspondence and strategy</span></span></button>
          <button class="step-btn" data-step="resolution" role="tab" aria-selected="false"><span class="step-num">07</span><span><span class="st-title">Negotiation or proceedings</span><span class="st-sub">Path depends on the matter</span></span></button>
          <button class="step-btn" data-step="closure" role="tab" aria-selected="false"><span class="step-num">08</span><span><span class="st-title">Review &amp; closure</span><span class="st-sub">Finalize and document</span></span></button>
        </div>
      </div>
      <div class="process-detail" aria-live="polite">
        <div class="eyebrow" style="margin-bottom:10px">Stage detail</div>
        <h3 id="proc-title">Initial consultation</h3>
        <p id="proc-body"></p>
        <div class="pbox"><h4>The firm's administrative steps</h4><ul id="proc-admin"></ul></div>
        <div class="pbox"><h4>How you can prepare</h4><ul id="proc-client"></ul></div>
        <div class="note" style="margin-top:20px"><strong>Important:</strong> Actual processes vary by matter, jurisdiction, agreement, and professional judgment. This is not a timeline, deadline calculator, or legal strategy.</div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/process/', 'Legal Process Explorer', 'An educational overview of common legal matter stages, from consultation to closure. Fictional demonstration - not a universal procedure or legal advice.', body, '')

def build_library():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Knowledge Library</span></div>
      <div class="eyebrow">Knowledge library</div>
      <h1>Plain language. Real structure.</h1>
      <p class="lead">Educational articles written to help readers understand common legal topics before a conversation. No jurisdiction-specific advice, no sensational claims - just clear explanations with responsible boundaries.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div id="library-app">
      <div class="lib-controls">
        <div class="field"><label for="lib-q">Search articles</label><input id="lib-q" type="text" placeholder="Search by topic or keyword" autocomplete="off"></div>
        <div class="field"><label for="lib-cat">Category</label>
          <select id="lib-cat">
            <option value="all">All categories</option>
            <option value="contracts">Commercial Contracts</option>
            <option value="business">Business &amp; Corporate</option>
            <option value="disputes">Disputes</option>
          </select>
        </div>
      </div>
      <div class="lib-grid">
        <a class="article-card" data-cat="contracts" href="/examples/law-firms/library/reading-a-contract/">
          <span class="meta">Commercial Contracts</span>
          <h3>How to read a commercial contract before you sign</h3>
          <p>Key clauses, common risks, and the questions worth asking before you commit your business.</p>
          <span class="read">Read article <span class="arrow" aria-hidden="true"></span></span>
        </a>
        <a class="article-card" data-cat="business" href="/examples/law-firms/library/business-structure-basics/">
          <span class="meta">Business &amp; Corporate</span>
          <h3>Business structure basics: what formation choices affect</h3>
          <p>A plain-language overview of liability, taxes, ownership, and records for new businesses.</p>
          <span class="read">Read article <span class="arrow" aria-hidden="true"></span></span>
        </a>
        <a class="article-card" data-cat="disputes" href="/examples/law-firms/library/dispute-options/">
          <span class="meta">Disputes</span>
          <h3>When a dispute arises: options before escalation</h3>
          <p>Negotiation, mediation, and formal proceedings - how they differ and what to consider.</p>
          <span class="read">Read article <span class="arrow" aria-hidden="true"></span></span>
        </a>
      </div>
      <p id="lib-empty" class="small" style="display:none;margin-top:18px">No articles match that search. Try a different term or category.</p>
    </div>
    <div class="note" style="margin-top:28px"><strong>Editorial note.</strong> Articles are general educational content written for this fictional demonstration. They are not legal advice, not a substitute for counsel, and may not reflect the law of any particular jurisdiction. For matter-specific guidance, consult a qualified attorney.</div>'''
    body += section_close()
    body += cta_band()
    return page('/library/', 'Knowledge Library', 'Plain-language legal education articles from Lockmere Counsel, a fictional demonstration. Not legal advice.', body, '/library/')

def article_shell(path, title, cat, dek, body_html, related):
    rel = ''.join(f'<li><a href="{href}">{esc(label)}</a></li>' for label,href in related)
    body = f'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <a href="/examples/law-firms/library/">Knowledge Library</a> / <span>{esc(title)}</span></div>
      <div class="eyebrow">{esc(cat)}</div>
      <h1>{esc(title)}</h1>
      <p class="lead">{esc(dek)}</p>
      <p class="small" style="margin-top:18px">By Lockmere Counsel Editorial (fictional) · General information only · Not legal advice</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2">
      <article class="prose">{body_html}
        <div class="note"><strong>Disclaimer:</strong> This article is general educational information for a fictional demonstration. It is not legal advice, does not create an attorney-client relationship, and may not apply to your jurisdiction or facts. Consult a qualified attorney for advice about your situation.</div>
      </article>
      <aside>
        <div class="card" style="margin-bottom:24px"><h3>Related reading</h3><ul class="line-list">{rel}</ul></div>
        <div class="card"><h3>Need a starting point?</h3><p style="margin-bottom:16px">The consultation planner helps you organize a general inquiry. No confidential facts, no real submission.</p><a class="btn" href="/examples/law-firms/consultation/">Plan a consultation <span class="arrow" aria-hidden="true"></span></a></div>
      </aside>
    </div>'''
    body += section_close()
    body += cta_band()
    return page(path, title, dek, body, '/library/')

def build_articles():
    a1 = article_shell('/library/reading-a-contract/','How to read a commercial contract before you sign','Commercial Contracts','A contract is a risk map. Before you sign, understand what you are promising, what you are receiving, and what happens when things go wrong.', r'''
      <p>Most contract problems do not come from exotic legal language. They come from ordinary terms that were never read closely: unclear scope, one-sided termination rights, automatic renewals, or vague payment triggers.</p>
      <h2>Start with the business deal</h2>
      <p>Before reading clauses, write down the deal in plain words: who does what, by when, for how much, and what "done" means. Then check whether the contract actually says that.</p>
      <h2>Key clauses to review</h2>
      <ul>
        <li><strong>Scope and deliverables.</strong> Are responsibilities specific? What is excluded?</li>
        <li><strong>Payment and timing.</strong> When is payment due, what triggers it, and what happens if it is late?</li>
        <li><strong>Term and termination.</strong> How long does it last? Can either party exit? What notice is required?</li>
        <li><strong>Liability and indemnity.</strong> Who bears which risks, and are there caps?</li>
        <li><strong>Confidentiality and IP.</strong> Who owns work product? What information must be protected?</li>
        <li><strong>Disputes.</strong> How are disputes handled - negotiation, mediation, arbitration, court? Where?</li>
      </ul>
      <h2>Red flags worth pausing on</h2>
      <p>Be cautious when terms are missing, definitions are circular, obligations are one-sided, or the document says "standard" but affects core business risk. A short review before signing is often less costly than a dispute after.</p>
      <div class="callout"><strong>Practical tip:</strong> Keep a redline and a summary of changes. If you cannot explain a clause in plain language, ask about it before signing.</div>
      <p class="small"><em>Sources for general concepts: Uniform Commercial Code (UCC) general framework; American Bar Association public business-law resources (general). No jurisdiction-specific advice provided.</em></p>
    ''', [('Commercial Contracts practice','/examples/law-firms/practice/commercial-contracts/'),('Dispute options','/examples/law-firms/library/dispute-options/'),('Consultation planner','/examples/law-firms/consultation/')])

    a2 = article_shell('/library/business-structure-basics/','Business structure basics: what formation choices affect','Business & Corporate','Choosing a business structure affects liability, taxes, ownership, and paperwork. The right choice depends on your goals and jurisdiction.', r'''
      <p>Formation is not just a filing. The structure you choose shapes who is responsible for debts, how profits are taxed, how decisions are made, and what happens when an owner leaves.</p>
      <h2>Common concepts (general)</h2>
      <ul>
        <li><strong>Sole proprietorship.</strong> Simple to start; the owner and business are not legally separate in the usual case.</li>
        <li><strong>Partnership.</strong> Two or more people carrying on a business; terms should be documented.</li>
        <li><strong>LLC.</strong> A flexible entity that can separate owners from business liabilities, depending on law and formalities.</li>
        <li><strong>Corporation.</strong> A formal entity with governance requirements; useful in some growth/investment contexts.</li>
      </ul>
      <h2>What to think through</h2>
      <p>Consider liability exposure, tax treatment, management control, investor expectations, administrative burden, and what happens on exit. Coordinate legal and tax advice - the best structure is fact-specific.</p>
      <h2>Documents that matter</h2>
      <p>Beyond formation filings, owners often need operating agreements, bylaws, shareholder agreements, and clear records. Good documents prevent expensive ambiguity later.</p>
      <div class="callout"><strong>Practical tip:</strong> Do not choose a structure based only on filing cost. Consider the full picture: liability, taxes, ownership, and future changes.</div>
      <p class="small"><em>Sources for general concepts: IRS business structures overview (general); SBA choose-a-business-structure guidance (general). Jurisdiction-specific rules vary.</em></p>
    ''', [('Business & Corporate practice','/examples/law-firms/practice/business-corporate/'),('Small-business needs','/examples/law-firms/small-business/'),('Consultation planner','/examples/law-firms/consultation/')])

    a3 = article_shell('/library/dispute-options/','When a dispute arises: options before escalation','Disputes','Not every dispute needs a courtroom. Understanding your options early can save time, cost, and relationships.', r'''
      <p>When a business or personal dispute surfaces, the first instinct is often to escalate. But escalation has costs. A structured look at options usually leads to a better decision.</p>
      <h2>Common options (general)</h2>
      <ul>
        <li><strong>Direct negotiation.</strong> Parties communicate to reach agreement. Fastest and most flexible when possible.</li>
        <li><strong>Mediation.</strong> A neutral third party helps parties negotiate. Non-binding unless an agreement is reached.</li>
        <li><strong>Arbitration.</strong> A private decision-maker hears the dispute. Often binding; rules depend on the agreement.</li>
        <li><strong>Litigation.</strong> Court proceedings. Public, formal, and can be necessary when other paths fail.</li>
      </ul>
      <h2>What to consider</h2>
      <p>Look at the contract (does it require a process?), the relationship, the amount at stake, the evidence, confidentiality needs, time, and cost. Also consider what you actually need: money, performance, an exit, or clarity.</p>
      <h2>Preserve your position</h2>
      <p>Before acting, preserve documents and communications. Avoid informal admissions. Be mindful of deadlines - limitation periods and contractual notice requirements can be jurisdiction- and contract-specific.</p>
      <div class="callout"><strong>Important:</strong> Deadlines and limitation periods vary by jurisdiction and claim type. Do not rely on general information to calculate deadlines. Seek qualified legal advice promptly.</div>
      <p class="small"><em>Sources for general concepts: American Bar Association dispute resolution public resources (general); Federal Arbitration Act / court ADR programs (general context only). Not jurisdiction-specific advice.</em></p>
    ''', [('Dispute Resolution practice','/examples/law-firms/practice/dispute-resolution/'),('Civil Litigation practice','/examples/law-firms/practice/civil-litigation/'),('Process explorer','/examples/law-firms/process/')])
    return [a1,a2,a3]

def build_consultation():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Consultation Planner</span></div>
      <div class="eyebrow">Structured consultation planner</div>
      <h1>Organize the conversation.</h1>
      <p class="lead">A calm, structured way to prepare a general inquiry. No confidential facts, no real submission, no attorney-client relationship - just a clear starting point for a real conversation with qualified counsel.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-2">
      <div>
        <div class="callout"><strong>Important boundaries.</strong> This is a fictional demonstration. Do not enter confidential or sensitive information. Submitting this form does not create an attorney-client relationship, does not schedule a real consultation, and does not mean the firm accepts representation. For urgent legal matters, contact a qualified attorney or appropriate emergency service promptly. This tool does not monitor deadlines.</div>
        <div class="form-wrap" id="consultation-planner">
          <div class="steps-indicator">
            <span class="step-pill current">1. Topic</span>
            <span class="step-pill">2. Context</span>
            <span class="step-pill">3. Status</span>
            <span class="step-pill">4. Preferences</span>
            <span class="step-pill">5. Review</span>
            <span class="step-pill">6. Done</span>
          </div>
          <div class="plan-step">
            <div class="field"><label for="pl-category">General inquiry category</label>
              <select id="pl-category"><option value="">Select a category</option><option>Business formation or structure</option><option>Contract review or drafting</option><option>Dispute or conflict</option><option>Employment matter</option><option>Property or lease</option><option>Estate planning</option><option>Intellectual property</option><option>General question</option></select>
            </div>
            <p class="help">Choose the closest general category. Do not describe confidential facts.</p>
          </div>
          <div class="plan-step" style="display:none">
            <div class="field-row">
              <div class="field"><label for="pl-who">I am asking as</label>
                <select id="pl-who"><option value="">Select</option><option>Business owner / founder</option><option>Company representative</option><option>Individual</option><option>Other (general)</option></select></div>
              <div class="field"><label for="pl-area">General practice area</label>
                <select id="pl-area"><option value="">Select</option><option>Business & Corporate</option><option>Commercial Contracts</option><option>Civil Litigation</option><option>Employment</option><option>Real Estate</option><option>Estate Planning</option><option>Intellectual Property</option><option>Technology & Business</option><option>Dispute Resolution</option></select></div>
            </div>
          </div>
          <div class="plan-step" style="display:none">
            <div class="field-row">
              <div class="field"><label for="pl-existing">Existing representation status</label>
                <select id="pl-existing"><option value="">Select</option><option>I do not currently have a lawyer for this matter</option><option>I have a lawyer and want a second perspective (general)</option><option>I am not sure</option><option>Prefer not to say</option></select></div>
              <div class="field"><label for="pl-jurisdiction">Illustrative jurisdiction (demo only)</label>
                <select id="pl-jurisdiction"><option value="">Select</option><option>California (illustrative)</option><option>New York (illustrative)</option><option>Texas (illustrative)</option><option>Other / not sure</option></select>
                <p class="help">For demonstration only. Real jurisdiction affects legal analysis.</p></div>
            </div>
          </div>
          <div class="plan-step" style="display:none">
            <div class="field"><label for="pl-urgency">Administrative urgency preference</label>
              <select id="pl-urgency"><option value="">Select</option><option>General - no immediate deadline known</option><option>Soon - within the next few weeks</option><option>Time-sensitive - I should seek prompt legal attention</option></select>
              <p class="help">This is not a deadline calculation. If you face a legal deadline, contact a qualified attorney immediately.</p></div>
            <div class="field-row">
              <div class="field"><label for="pl-pref">Consultation preference</label>
                <select id="pl-pref"><option value="">Select</option><option>Video call (illustrative)</option><option>Phone call (illustrative)</option><option>In-person (illustrative)</option></select></div>
              <div class="field"><label for="pl-window">Preferred window</label>
                <select id="pl-window"><option value="">Select</option><option>Weekday morning</option><option>Weekday afternoon</option><option>This week (general)</option><option>Next week (general)</option></select></div>
            </div>
          </div>
          <div class="plan-step" style="display:none">
            <h3 style="margin-bottom:14px">Review your demonstration request</h3>
            <div id="plan-review"></div>
            <div class="field" style="margin-top:18px">
              <label class="check"><input type="checkbox" id="pl-ack"> <span>I understand this is a fictional demonstration. No attorney-client relationship is formed, no real consultation is scheduled, and I have not submitted confidential information.</span></label>
            </div>
          </div>
          <div class="plan-step" style="display:none">
            <div id="plan-result" class="status-msg"></div>
          </div>
          <div id="plan-error" class="status-msg" style="display:none"></div>
          <div class="form-actions">
            <button type="button" class="btn" id="plan-prev" style="display:none">Back</button>
            <button type="button" class="btn btn-fill" id="plan-next">Continue</button>
          </div>
        </div>
      </div>
      <div>
        <div class="card" style="margin-bottom:24px">
          <h3>What this does</h3>
          <ul style="color:var(--muted);font-size:15px;line-height:1.85;margin:0;padding-left:18px">
            <li>Organizes a general inquiry by topic</li>
            <li>Uses predefined options only (no free-text confidential facts)</li>
            <li>Creates a local demonstration reference</li>
            <li>Shows what a responsible intake flow can feel like</li>
          </ul>
        </div>
        <div class="card" style="margin-bottom:24px">
          <h3>What this does not do</h3>
          <ul style="color:var(--muted);font-size:15px;line-height:1.85;margin:0;padding-left:18px">
            <li>Does not create an attorney-client relationship</li>
            <li>Does not schedule a real consultation</li>
            <li>Does not accept or reject representation</li>
            <li>Does not monitor deadlines or provide legal advice</li>
            <li>Does not transmit or store data on a server</li>
          </ul>
        </div>
        <img src="''' + AS + r'''/stone.jpg" alt="Pale stone architectural detail with a sharp shadow line" width="1200" height="900" loading="lazy" decoding="async" style="aspect-ratio:4/3;object-fit:cover;filter:saturate(.1) brightness(.98);border:1px solid var(--line)">
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/consultation/', 'Consultation Planner', 'A structured, fictional consultation planning demo. No confidential facts, no real scheduling, no attorney-client relationship.', body, '/consultation/')

def build_conflict():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Conflict-Review Demonstration</span></div>
      <div class="eyebrow">Human-reviewed conflict screening</div>
      <h1>Check. Flag. Hold for review.</h1>
      <p class="lead">An administrative conflict-check demonstration using entirely synthetic records. It shows how potential matches can be flagged for human review - never automatically cleared, never a legal determination.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-2">
      <div>
        <div class="form-wrap" id="conflict-app">
          <h3 style="margin-bottom:8px">Run an administrative check (synthetic)</h3>
          <p class="small" style="margin-bottom:18px">Try "North Pier Trading Ltd" for an exact match, "North Pier Trading" for a similarity flag, or any other name for no automated match.</p>
          <div class="field"><label for="conf-name">Synthetic party name</label><input id="conf-name" type="text" placeholder="e.g. North Pier Trading Ltd" autocomplete="off"></div>
          <div class="field"><label for="conf-role">Party role</label>
            <select id="conf-role"><option value="">Select role</option><option>Prospective client</option><option>Adverse party</option><option>Related entity</option><option>Other (synthetic)</option></select></div>
          <div class="form-actions">
            <button type="button" class="btn btn-fill" id="conf-run">Run administrative check</button>
            <button type="button" class="btn" id="conf-reset">Reset demo</button>
          </div>
          <div id="conf-result" class="status-msg" aria-live="polite"></div>
          <div class="callout" style="margin-top:20px"><strong>Boundary:</strong> No automated match is not conflict clearance. A real conflict check requires complete information, multiple systems, and qualified human review. This demo uses synthetic records only and makes no legal determination.</div>
        </div>
      </div>
      <div>
        <div class="card" style="margin-bottom:24px">
          <h3>Known synthetic records</h3>
          <div class="table-wrap"><table><thead><tr><th>ID</th><th>Name</th><th>Role</th></tr></thead><tbody>
            <tr><td>P-1001</td><td>North Pier Trading Ltd</td><td>Current client (synthetic)</td></tr>
            <tr><td>P-1002</td><td>Elena Marrow</td><td>Former client (synthetic)</td></tr>
            <tr><td>P-1003</td><td>Cobalt Ridge Properties LLC</td><td>Adverse party (synthetic)</td></tr>
            <tr><td>P-1004</td><td>Juniper &amp; Co. Studio</td><td>Current client (synthetic)</td></tr>
            <tr><td>P-1005</td><td>Samuel Kerr</td><td>Related party (synthetic)</td></tr>
          </tbody></table></div>
        </div>
        <div class="card">
          <h3>Human review queue</h3>
          <div id="conf-queue"></div>
        </div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/conflict-review/', 'Conflict-Review Demonstration', 'Administrative conflict-check demo with synthetic records and mandatory human review. No automated legal clearance.', body, '')

def build_fees():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Engagement &amp; Fee Structures</span></div>
      <div class="eyebrow">Engagement &amp; fee structures</div>
      <h1>Clear terms. No surprises.</h1>
      <p class="lead">An educational overview of common fee structures. These examples are illustrative only - not quotes, not estimates for your matter, and not engagement terms.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-2">
      <div>
        <div class="form-wrap" id="fee-app">
          <h3 style="margin-bottom:18px">Illustrative fee explorer</h3>
          <div class="field"><label for="fee-type">Fee structure (illustrative)</label>
            <select id="fee-type"><option value="hourly">Hourly</option><option value="fixed">Fixed fee</option><option value="staged">Staged / project fee</option><option value="limited">Limited-scope fixed fee</option></select></div>
          <div class="field-row" id="row-hours"><div class="field"><label for="fee-hours">Estimated hours (example)</label><input id="fee-hours" type="number" min="0" step="0.5" value="10"></div>
          <div class="field" id="row-rate"><label for="fee-rate">Illustrative hourly rate (USD)</label><input id="fee-rate" type="number" min="0" step="25" value="350"></div></div>
          <div class="field" id="row-fixed" style="display:none"><label for="fee-fixed">Illustrative fixed/staged fee (USD)</label><input id="fee-fixed" type="number" min="0" step="100" value="3500"></div>
          <div class="field"><label for="fee-costs">Explicit optional costs (illustrative, USD)</label><input id="fee-costs" type="number" min="0" step="25" value="150"><p class="help">Examples: filing fees, copies, third-party charges. Actual costs vary; many may not apply.</p></div>
          <div id="fee-out" style="margin-top:20px"></div>
        </div>
      </div>
      <div>
        <div class="card" style="margin-bottom:20px"><h3>Hourly</h3><p>You pay for time spent at agreed rates. Common when scope is uncertain. You receive itemized billing (in a real engagement).</p></div>
        <div class="card" style="margin-bottom:20px"><h3>Fixed fee</h3><p>A defined scope for a defined price. Works well when the work is predictable. Changes in scope may change the fee.</p></div>
        <div class="card" style="margin-bottom:20px"><h3>Staged / limited scope</h3><p>Work is broken into phases or a narrow scope. Useful for budgeting and for discrete tasks like a contract review.</p></div>
        <div class="callout"><strong>Not a quote.</strong> Examples are hypothetical. Actual fees depend on facts, jurisdiction, complexity, and a written engagement agreement. This demo does not accept payments, retainers, or deposits.</div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/fees/', 'Engagement & Fee Structures', 'Illustrative legal fee structures explained plainly. Not a quote or engagement term. Fictional demonstration.', body, '')

def build_portal():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Client Portal Demonstration</span></div>
      <div class="eyebrow">Client portal (simulated)</div>
      <h1>Your matter, visible.</h1>
      <p class="lead">A fictional client portal showing how matter status, documents, messages, and billing can be organized in one place. All data is synthetic and stored only in your browser for this demo.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="banner" style="margin-bottom:20px"><strong>Simulated demo.</strong> No real accounts, no real documents, no real messages, no payments. Do not enter confidential information. Browser storage is not secure client-portal infrastructure.</div>
    <div id="portal-app" class="app-shell">
      <aside class="app-side">
        <h3>Portal</h3>
        <ul class="app-nav" data-pane-group>
          <li><button class="active" data-pane="p-overview">Overview</button></li>
          <li><button data-pane="p-documents">Documents</button></li>
          <li><button data-pane="p-messages">Messages</button></li>
          <li><button data-pane="p-billing">Billing</button></li>
        </ul>
        <div style="margin-top:24px;display:flex;flex-direction:column;gap:10px">
          <button class="btn" id="p-advance" style="width:100%;justify-content:center">Advance stage (demo)</button>
          <button class="btn" id="p-reset" style="width:100%;justify-content:center">Reset demo</button>
        </div>
      </aside>
      <div class="app-main">
        <div class="matter-head">
          <div><div class="eyebrow" style="margin-bottom:8px">Synthetic matter</div><h2 style="margin-bottom:6px;font-size:1.6rem" id="p-title">North Pier Trading Ltd - Vendor Agreement Review</h2><p class="small" style="margin:0">Fictional client and matter. For demonstration only.</p></div>
          <span class="pill ok" id="p-status">Active (demonstration)</span>
        </div>
        <div class="pane active" id="p-overview"><div id="p-meta"></div></div>
        <div class="pane" id="p-documents"><h3>Document checklist</h3><p class="small">Simulated checklist. No files are uploaded.</p><div id="p-docs"></div></div>
        <div class="pane" id="p-messages"><h3>Messages (simulated)</h3><p class="small">These messages are fictional and stored locally in your browser. No real communication occurs.</p><div id="p-msgs" style="margin:16px 0"></div>
          <div class="field"><label for="p-msg-text">Add a simulated message (no confidential info)</label><textarea id="p-msg-text" placeholder="Type a general message for demo purposes only"></textarea></div>
          <button class="btn" id="p-send">Add simulated message</button></div>
        <div class="pane" id="p-billing"><h3>Billing summary (illustrative)</h3><p class="small">Illustrative entries only. No real invoices, payments, or trust funds.</p><div id="p-bills"></div></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/portal/', 'Client Portal Demonstration', 'A simulated client portal for a fictional legal matter. No real accounts, documents, or messages.', body, '/portal/')

def build_matters():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Matter-Management Workspace</span></div>
      <div class="eyebrow">Matter-management workspace</div>
      <h1>The work, organized.</h1>
      <p class="lead">A fictional operations view showing intake, conflict checks, human review gates, tasks, and matter status. Shared local demo state with the client portal.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="banner" style="margin-bottom:20px"><strong>Operations demo.</strong> Synthetic records only. Conflict checks require human review before a matter can open. No automated legal determinations.</div>
    <div id="matter-app">
      <div class="grid-2" style="margin-bottom:24px">
        <div class="card">
          <h3>Intake queue</h3>
          <p class="small">Run a conflict check, then record human review before opening a matter. "North Pier Trading Ltd" will trigger a hold.</p>
          <div id="w-queue"></div>
          <div class="btn-row"><button class="btn" id="w-human">Record human review (demo)</button><button class="btn" id="w-reset">Reset workspace</button></div>
        </div>
        <div class="card">
          <h3>Active matter (synthetic)</h3>
          <div id="w-meta"></div>
          <div class="btn-row"><button class="btn" id="w-close">Close matter (demo)</button></div>
          <hr class="divider">
          <h3>Notes</h3>
          <div id="w-notes"></div>
        </div>
      </div>
      <div class="card">
        <h3>Tasks</h3>
        <div id="w-tasks"></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/matters/', 'Matter-Management Workspace', 'A fictional legal operations workspace with intake queue, conflict-review gates, and matter tasks.', body, '')

def build_calculator():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Business-Value Calculator</span></div>
      <div class="eyebrow">Business-value calculator</div>
      <h1>Model the economics. Honestly.</h1>
      <p class="lead">An editable planning model for a law practice considering better intake and operations. It separates billed, earned, and collected revenue, caps by capacity, and shows negative outcomes. Not a forecast or guarantee.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div id="calc-app" class="calc-grid">
      <div class="calc-panel">
        <h3>Inputs</h3>
        <div class="field-row">
          <div class="field"><label for="c-inquiries">Additional qualified inquiries / month</label><input id="c-inquiries" type="number" min="0" value="8"></div>
          <div class="field"><label for="c-conv-consult">Inquiry → consultation (%)</label><input id="c-conv-consult" type="number" min="0" max="100" value="60"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-attend">Consultation attendance (%)</label><input id="c-attend" type="number" min="0" max="100" value="80"></div>
          <div class="field"><label for="c-conv-eng">Consultation → engagement (%)</label><input id="c-conv-eng" type="number" min="0" max="100" value="45"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-fixed-fee">Avg illustrative fixed-fee engagement (USD)</label><input id="c-fixed-fee" type="number" min="0" value="3500"></div>
          <div class="field"><label for="c-hourly-mix">Hourly engagement mix (%)</label><input id="c-hourly-mix" type="number" min="0" max="100" value="40"><p class="help">Fixed-fee mix is the remainder.</p></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-billed-hours">Avg billed hours (hourly matters)</label><input id="c-billed-hours" type="number" min="0" value="12"></div>
          <div class="field"><label for="c-hourly-rate">Illustrative hourly rate (USD)</label><input id="c-hourly-rate" type="number" min="0" value="350"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-collect">Expected collection rate (%)</label><input id="c-collect" type="number" min="0" max="100" value="92"></div>
          <div class="field"><label for="c-margin">Contribution margin (%)</label><input id="c-margin" type="number" min="0" max="100" value="55"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-avail-hours">Available professional hours / month</label><input id="c-avail-hours" type="number" min="0" value="120"></div>
          <div class="field"><label for="c-committed">Existing committed hours / month</label><input id="c-committed" type="number" min="0" value="72"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-matter-hours">Avg matter workload (hours total)</label><input id="c-matter-hours" type="number" min="0" value="18"></div>
          <div class="field"><label for="c-duration">Avg matter duration (months)</label><input id="c-duration" type="number" min="1" value="3"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-admin-hours">Admin hours recovered / month (not cash)</label><input id="c-admin-hours" type="number" min="0" value="6"></div>
          <div class="field"><label for="c-avoidable">Actual avoidable admin expenses / month (USD)</label><input id="c-avoidable" type="number" min="0" value="0"></div>
        </div>
        <div class="field-row">
          <div class="field"><label for="c-setup">Setup investment (USD)</label><input id="c-setup" type="number" min="0" value="4500"></div>
          <div class="field"><label for="c-monthly">Monthly service costs (USD)</label><input id="c-monthly" type="number" min="0" value="900"></div>
        </div>
        <div class="form-actions"><button type="button" class="btn" id="c-reset">Reset to defaults</button></div>
        <p class="small" style="margin-top:14px">All values are hypothetical. Adjust to model your own scenario. No data leaves your browser.</p>
      </div>
      <div class="calc-panel">
        <h3>Results (illustrative)</h3>
        <div id="calc-out"></div>
      </div>
    </div>
    <div class="note" style="margin-top:24px"><strong>Limitations:</strong> This is a planning model, not a forecast or guarantee. It does not count settlements/damages as firm revenue, does not treat trust funds as revenue, and does not assume signed engagements are immediately earned. Fixed and hourly work are modeled separately. Capacity caps matter starts. Recovered admin hours are not cash savings unless you enter actual avoidable expenses.</div>'''
    body += section_close()
    body += cta_band()
    return page('/calculator/', 'Business-Value Calculator', 'An honest, editable law-practice value model. Separates billed/earned/collected revenue, caps by capacity, shows negative outcomes.', body, '')

def build_firm():
    body = f'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Firm Philosophy</span></div>
      <div class="eyebrow">Firm philosophy</div>
      <h1>Serious work. Clear language.</h1>
      <p class="lead">Lockmere Counsel is a fictional demonstration of a modern law practice: careful thinking, plain communication, and systems that respect the client's time and trust.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2 v-center">
      <div class="prose">
        <h2>Clarity is a form of respect</h2>
        <p>Legal work is complex. The experience of it doesn't have to be. We believe clients deserve plain explanations, clear next steps, and honest boundaries about what is known and what isn't.</p>
        <h2>Preparation over performance</h2>
        <p>Good outcomes usually come from quiet preparation: reading carefully, asking the right questions, documenting decisions, and avoiding avoidable surprises.</p>
        <h2>Systems that support judgment</h2>
        <p>Technology should organize work, not replace professional judgment. Our demonstration shows how intake, conflict checks, matter tracking, and client communication can be structured - with humans making the decisions that matter.</p>
      </div>
      <div>
        <img src="{AS}/office.jpg" alt="Contemporary professional office with warm white walls, dark shelving, and a clean desk" width="1200" height="900" loading="lazy" decoding="async" style="aspect-ratio:4/3;object-fit:cover;filter:saturate(.15) brightness(.98);border:1px solid var(--line)">
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/firm/', 'Firm Philosophy', 'The philosophy behind Lockmere Counsel, a fictional modern law practice demonstration.', body, '')

def build_about():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Firm Information</span></div>
      <div class="eyebrow">Firm information</div>
      <h1>About Lockmere Counsel.</h1>
      <p class="lead">Lockmere Counsel is a fictional law firm concept created by DeployLocal to demonstrate a high-quality, responsible legal-practice website. It is not a real firm and does not provide legal services.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-2">
      <div class="prose">
        <h2>What this is</h2>
        <p>This website is a design and software demonstration. It shows how a modern law practice could present its services, educate visitors, structure intake, and manage matters - all with responsible boundaries.</p>
        <h2>What this is not</h2>
        <ul>
          <li>Not a real law firm or legal referral service</li>
          <li>Not legal advice or a substitute for counsel</li>
          <li>No attorney-client relationship is created by using this site</li>
          <li>No real consultations, filings, or representation</li>
          <li>No real client data is collected</li>
        </ul>
        <div class="callout"><strong>DeployLocal.</strong> This concept was designed and built by DeployLocal as part of the OMEGA portfolio. If you want a website like this for your real business, visit <a href="https://www.deploylocal.app/#contact">deploylocal.app</a>.</div>
      </div>
      <div>
        <div class="card" style="margin-bottom:20px"><h3>Practice areas (demo)</h3><p>Business, contracts, litigation, employment, real estate, estate planning, IP, technology, dispute resolution.</p></div>
        <div class="card" style="margin-bottom:20px"><h3>Demonstration tools</h3><p>Practice explorer, process explorer, knowledge library, consultation planner, conflict review, fee explorer, client portal, matter workspace, business-value calculator.</p></div>
        <div class="card"><h3>Responsible boundaries</h3><p>No confidential data collected. No automated legal decisions. Human review required for conflict checks. All data local to your browser.</p></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/about/', 'Firm Information', 'About Lockmere Counsel - a fictional law firm demonstration by DeployLocal. Not a real firm, no legal advice.', body, '')

def build_industries():
    items = ['Technology & software','Professional services','Real estate & construction','Healthcare (administrative)','Retail & e-commerce','Manufacturing & logistics','Creative & media','Nonprofits & community organizations']
    li = ''.join(f'<li>{esc(x)}</li>' for x in items)
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Industries Served</span></div>
      <div class="eyebrow">Industries served</div>
      <h1>Context matters.</h1>
      <p class="lead">Legal issues don't exist in a vacuum. We show how a practice can communicate industry familiarity without making false claims or guarantees. Fictional demonstration.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2">
      <div class="prose">
        <h2>Sectors we illustrate (demo)</h2>
        <p>These are example industries for demonstration purposes. A real firm should only list industries it actually serves.</p>
        <ul>{li}</ul>
      </div>
      <div class="card">
        <h3>Why industry context helps</h3>
        <p>Contracts, regulations, and risk profiles differ by sector. A useful law firm website helps visitors see that the firm understands their world - without overclaiming.</p>
        <div class="btn-row"><a class="btn" href="/examples/law-firms/practice/">View practice areas <span class="arrow" aria-hidden="true"></span></a></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/industries/', 'Industries Served', 'Example industries served by Lockmere Counsel, a fictional law firm demonstration.', body, '')

def build_smallbiz():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Small-Business Legal Needs</span></div>
      <div class="eyebrow">Small-business legal needs</div>
      <h1>Built for the business you're building.</h1>
      <p class="lead">Small businesses face legal questions early - formation, contracts, hiring, leases. This page shows how a firm can make those topics approachable. Educational only.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-3">
      <div class="card"><h3>Starting up</h3><p>Entity choice, founder agreements, registrations, and basic compliance concepts.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/business-corporate/" style="color:var(--ink);font-size:14px">Business &amp; Corporate →</a></p></div>
      <div class="card"><h3>Contracts &amp; customers</h3><p>Service agreements, terms, vendor contracts, and getting paid on clear terms.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/commercial-contracts/" style="color:var(--ink);font-size:14px">Commercial Contracts →</a></p></div>
      <div class="card"><h3>Hiring &amp; team</h3><p>Offer letters, contractor agreements, policies, and workplace basics.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/employment/" style="color:var(--ink);font-size:14px">Employment →</a></p></div>
      <div class="card"><h3>Space &amp; leases</h3><p>Commercial leases, build-outs, and understanding your obligations before signing.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/real-estate/" style="color:var(--ink);font-size:14px">Real Estate →</a></p></div>
      <div class="card"><h3>Brand &amp; IP</h3><p>Protecting your name, content, and confidential information from day one.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/intellectual-property/" style="color:var(--ink);font-size:14px">Intellectual Property →</a></p></div>
      <div class="card"><h3>When disputes happen</h3><p>Options for resolving disagreements without losing focus on the business.</p><p style="margin-top:12px"><a href="/examples/law-firms/practice/dispute-resolution/" style="color:var(--ink);font-size:14px">Dispute Resolution →</a></p></div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/small-business/', 'Small-Business Legal Needs', 'Common legal topics for small businesses - formation, contracts, hiring, leases. Educational demo.', body, '')

def build_individuals():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Individual Client Information</span></div>
      <div class="eyebrow">For individuals</div>
      <h1>Personal matters deserve clear counsel.</h1>
      <p class="lead">Estate planning, property questions, employment concerns, or a dispute - this page shows how a firm can support individuals with the same clarity and care. Educational only.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += r'''<div class="grid-2">
      <div class="prose">
        <h2>Common personal legal topics</h2>
        <ul>
          <li><strong>Estate planning.</strong> Wills, trusts, powers of attorney, and planning for the unexpected.</li>
          <li><strong>Real estate.</strong> Buying, selling, or leasing property with clear document review.</li>
          <li><strong>Employment.</strong> Reviewing an offer, agreement, or separation terms.</li>
          <li><strong>Disputes.</strong> Understanding options when a conflict arises.</li>
        </ul>
        <p>Every situation is fact-specific. General information helps you prepare, but it does not replace advice from a qualified attorney in your jurisdiction.</p>
      </div>
      <div class="card">
        <h3>Start with a conversation</h3>
        <p>The consultation planner helps you organize your thoughts before speaking with a lawyer. No confidential details required.</p>
        <div class="btn-row"><a class="btn" href="/examples/law-firms/consultation/">Plan a consultation <span class="arrow" aria-hidden="true"></span></a></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/individuals/', 'Individual Client Information', 'Legal topics for individuals: estate planning, property, employment, disputes. Educational demo by Lockmere Counsel.', body, '')

def person_svg(initials, tone):
    # abstract avatar, no real person
    return f'''<svg viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Abstract portrait placeholder for a fictional team member">
  <defs><linearGradient id="g{initials}" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{tone}"/><stop offset="100%" stop-color="#13263f"/></linearGradient></defs>
  <rect width="400" height="500" fill="url(#g{initials})"/>
  <circle cx="200" cy="185" r="78" fill="#f7f4ef" opacity="0.12"/>
  <circle cx="200" cy="175" r="52" fill="#f7f4ef" opacity="0.10"/>
  <path d="M100 430c0-70 45-115 100-115s100 45 100 115" fill="#f7f4ef" opacity="0.10"/>
  <text x="200" y="468" text-anchor="middle" font-family="DM Sans,sans-serif" font-size="13" fill="#f7f4ef" opacity="0.55" letter-spacing="4">{initials}</text>
  <text x="24" y="40" font-family="DM Sans,sans-serif" font-size="9" fill="#f7f4ef" opacity="0.35" letter-spacing="2">FICTIONAL PROFILE</text>
</svg>'''

def build_professionals():
    cards = [
        ('Elena Voss','Practice Lead - Business &amp; Contracts (fictional)','Focuses on business structure, commercial agreements, and practical risk management.','Business &amp; Corporate, Commercial Contracts','/examples/law-firms/professionals/profile-1/','EV','#3a5a78'),
        ('Marcus Hale','Practice Lead - Disputes &amp; Employment (fictional)','Focuses on dispute strategy, employment matters, and clear resolution paths.','Civil Litigation, Employment, Dispute Resolution','/examples/law-firms/professionals/profile-2/','MH','#5a4a3a'),
        ('Priya Anand','Practice Lead - Property &amp; Planning (fictional)','Focuses on real estate transactions, estate planning, and individual client matters.','Real Estate, Estate Planning, IP','/examples/law-firms/professionals/profile-3/','PA','#3a5a4a'),
    ]
    grid = ''
    for name, role, bio, focus, href, ini, tone in cards:
        grid += f'''<a class="profile-card" href="{href}">
          <div class="pimg">{person_svg(ini,tone)}</div>
          <div class="pbody">
            <span class="role">{role}</span>
            <h3>{name}</h3>
            <p>{bio}</p>
            <div class="tags"><span class="tag">Fictional</span><span class="tag">{focus}</span></div>
          </div>
        </a>'''
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Professional Directory</span></div>
      <div class="eyebrow">Professional directory</div>
      <h1>The people behind the work.</h1>
      <p class="lead">Fictional team profiles for demonstration purposes. No real attorneys, no fabricated credentials, no bar admissions, no case results. In a real site, this directory would feature verified professionals.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="callout" style="margin-bottom:28px"><strong>Fictional profiles.</strong> All profiles below are invented for this demonstration. Names, roles, and backgrounds are not real. No bar admissions, degrees, licenses, or experience claims are made.</div><div class="dir-grid">{grid}</div>'''
    body += section_close()
    body += cta_band()
    return page('/professionals/', 'Professional Directory', 'Fictional professional directory for Lockmere Counsel demo. No real attorneys or credentials.', body, '/professionals/')

def build_profile(slug, name, role, focus, bio, approach, areas, matters, initials, tone):
    areas_li = ''.join(f'<li>{esc(x)}</li>' for x in areas)
    matters_li = ''.join(f'<li>{esc(x)}</li>' for x in matters)
    body = f'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <a href="/examples/law-firms/professionals/">Professionals</a> / <span>{esc(name)}</span></div>
      <div class="eyebrow">Fictional profile</div>
      <h1>{esc(name)}</h1>
      <p class="lead">{esc(role)}</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2">
      <div>
        <div style="max-width:420px;border:1px solid var(--line)">{person_svg(initials,tone)}</div>
        <p class="small" style="margin-top:10px">Abstract placeholder. Not a real person or photograph.</p>
      </div>
      <div class="prose">
        <div class="callout"><strong>Fictional profile.</strong> This is a demonstration persona. No real credentials, bar admissions, education, or case history are claimed.</div>
        <h2>About (fictional)</h2>
        <p>{esc(bio)}</p>
        <h2>Approach</h2>
        <p>{esc(approach)}</p>
        <h2>General focus areas</h2>
        <ul>{areas_li}</ul>
        <h2>Illustrative matter types (demo)</h2>
        <ul>{matters_li}</ul>
        <div class="btn-row"><a class="btn" href="/examples/law-firms/consultation/">Plan a consultation <span class="arrow" aria-hidden="true"></span></a></div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page(slug, f'{name} - Profile', f'Fictional professional profile for {name} at Lockmere Counsel demo.', body, '/professionals/')

def build_profiles():
    return [
        build_profile('/professionals/profile-1/','Elena Voss','Practice Lead - Business & Contracts (fictional)','Business & Corporate, Commercial Contracts',
            'Elena Voss is a fictional practice lead in this demonstration. Her profile illustrates how a firm might present a business-focused lawyer: clear scope, practical communication, and attention to the details that prevent future disputes.',
            'Elena\'s fictional approach emphasizes plain-language advice, careful document review, and aligning legal structure with business goals. She values preparation and direct communication.',
            ['Business formation and governance','Commercial contract drafting and review','Founder and ownership agreements','Vendor and customer agreements'],
            ['Reviewing a services agreement for a growing company','Structuring a founder ownership arrangement','Updating contract templates for a product launch'],'EV','#3a5a78'),
        build_profile('/professionals/profile-2/','Marcus Hale','Practice Lead - Disputes & Employment (fictional)','Civil Litigation, Employment, Dispute Resolution',
            'Marcus Hale is a fictional practice lead in this demonstration. His profile illustrates a disputes-and-employment focus: calm assessment, strategic options, and proportionate responses.',
            'Marcus\'s fictional approach prioritizes early case assessment, document preservation, and exploring resolution before escalation when appropriate. He communicates options and tradeoffs clearly.',
            ['Contract and business disputes','Employment agreements and policies','Mediation and negotiation','Civil litigation process'],
            ['Assessing a contract dispute before formal action','Reviewing an employment agreement','Preparing for a mediation session'],'MH','#5a4a3a'),
        build_profile('/professionals/profile-3/','Priya Anand','Practice Lead - Property & Planning (fictional)','Real Estate, Estate Planning, IP',
            'Priya Anand is a fictional practice lead in this demonstration. Her profile illustrates a property-and-planning focus: careful document work, long-term thinking, and practical guidance for individuals and families.',
            'Priya\'s fictional approach centers on thorough document review, clear explanations of tradeoffs, and making sure clients understand what they are signing and why.',
            ['Residential and commercial real estate','Leases and property agreements','Estate planning documents','Intellectual property basics'],
            ['Reviewing a commercial lease for a small business','Planning a will and decision-making documents','Advising on a brand name ownership question'],'PA','#3a5a4a'),
    ]

def build_faq():
    faqs = [
        ('Is Lockmere Counsel a real law firm?','No. Lockmere Counsel is a fictional demonstration created by DeployLocal to show what a high-quality law firm website could look like. It does not provide legal services.'),
        ('Does using this site create an attorney-client relationship?','No. Browsing this site, using the consultation planner, or submitting a demo form does not create an attorney-client relationship or any duty of confidentiality.'),
        ('Is the information on this site legal advice?','No. All content is general educational information for demonstration purposes. It is not legal advice and may not apply to your jurisdiction or facts. Consult a qualified attorney for your situation.'),
        ('Do you collect confidential information?','No. The demo forms use predefined options and do not accept free-text confidential facts. Nothing is transmitted to a server; demo state is stored locally in your browser only.'),
        ('What happens when I use the consultation planner?','It creates a local demonstration reference in your browser. No real consultation is scheduled, no one is notified, and no attorney-client relationship is formed.'),
        ('How does the conflict check work?','It compares a synthetic name against a small set of fictional records. Exact or similar matches are flagged for human review. No automated match is never treated as conflict clearance.'),
        ('Are the fee examples real quotes?','No. All fee figures are illustrative. Actual fees depend on the matter, scope, jurisdiction, and a written engagement agreement.'),
        ('Is the client portal real?','No. It is a simulated interface with fictional data stored in your browser. It is not secure client infrastructure and should not be used for real matters.'),
        ('Can I get legal help from this site?','No. This is a demonstration. If you need legal help, contact a qualified attorney licensed in your jurisdiction.'),
        ('Who built this website?','This demonstration was designed and built by DeployLocal. Visit deploylocal.app to learn more.'),
    ]
    items = ''
    for i,(q,a) in enumerate(faqs):
        items += f'''<div class="faq-item">
  <button class="faq-q" aria-expanded="false" aria-controls="faq-{i}" id="faq-q-{i}">{esc(q)}</button>
  <div class="faq-a" id="faq-{i}" role="region" aria-labelledby="faq-q-{i}" hidden><p>{esc(a)}</p></div>
</div>'''
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Frequently Asked Questions</span></div>
      <div class="eyebrow">FAQ</div>
      <h1>Questions, answered plainly.</h1>
      <p class="lead">Common questions about this demonstration site, its boundaries, and how to use the interactive tools responsibly.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'<div class="faq-list">{items}</div>'
    body += section_close()
    body += cta_band()
    return page('/faq/', 'Frequently Asked Questions', 'FAQ about the Lockmere Counsel fictional law firm demonstration. Not legal advice.', body, '')

def build_contact():
    body = r'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Contact</span></div>
      <div class="eyebrow">Contact</div>
      <h1>Start a conversation.</h1>
      <p class="lead">This is a fictional demonstration. No real messages are sent. To plan a general inquiry, use the consultation planner. To contact DeployLocal about a real website, use the link below.</p>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2">
      <div>
        <div class="card" style="margin-bottom:24px">
          <h3>Demonstration office (fictional)</h3>
          <p style="margin-bottom:8px"><strong>Lockmere Counsel</strong> (fictional)</p>
          <p class="muted" style="margin-bottom:4px">100 Example Avenue, Suite 400 (fictional)</p>
          <p class="muted" style="margin-bottom:4px">San Francisco, CA 00000 (fictional)</p>
          <p class="muted" style="margin-bottom:4px">hello@lockmere.example (non-functional)</p>
          <p class="muted">(000) 000-0000 (non-functional)</p>
          <div class="note" style="margin-top:16px">This is not a real office, email, or phone number.</div>
        </div>
        <div class="card">
          <h3>Want a site like this?</h3>
          <p>This concept was built by DeployLocal. For a real website for your business, start here.</p>
          <div class="btn-row"><a class="btn btn-fill" href="https://www.deploylocal.app/#contact">Contact DeployLocal <span class="arrow" aria-hidden="true"></span></a></div>
        </div>
      </div>
      <div>
        <div class="form-wrap">
          <h3 style="margin-bottom:8px">Send a demo message (non-functional)</h3>
          <p class="small" style="margin-bottom:18px">This form does not send anything. It demonstrates layout only. Do not enter confidential information.</p>
          <div class="field"><label for="c-name">Name (demo)</label><input id="c-name" type="text" placeholder="Your name" disabled></div>
          <div class="field"><label for="c-email">Email (demo)</label><input id="c-email" type="email" placeholder="you@example.com" disabled></div>
          <div class="field"><label for="c-topic">Topic</label><select id="c-topic" disabled><option>General inquiry (demo)</option></select></div>
          <div class="field"><label for="c-msg">Message (disabled)</label><textarea id="c-msg" disabled placeholder="This demo form is disabled. Use the consultation planner instead."></textarea></div>
          <div class="btn-row"><a class="btn" href="/examples/law-firms/consultation/">Use consultation planner instead <span class="arrow" aria-hidden="true"></span></a></div>
        </div>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/contact/', 'Contact', 'Contact page for Lockmere Counsel fictional demo. No real messages sent.', body, '')

def build_concept_a():
    # Preserved Concept A — Institutional Authority
    body = f'''<div class="detail-hero" style="background:var(--paper)"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <a href="/examples/law-firms/concepts/institutional-authority/">Concepts</a> / <span>Institutional Authority</span></div>
      <div class="eyebrow">Concept A (preserved) - Institutional Authority</div>
      <h1>Tradition, with composure.</h1>
      <p class="lead">An alternative creative direction for Lockmere Counsel: deep evergreen, antique parchment, restrained brass, and a quieter editorial rhythm. Preserved for founder review. Concept B (Modern Counsel) is the current flagship.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/law-firms/">View flagship (Concept B)</a></div>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2 v-center">
      <div>
        <img src="{AS}/stone.jpg" alt="Pale stone architectural detail with a sharp shadow line" width="1200" height="900" loading="lazy" decoding="async" style="aspect-ratio:4/3;object-fit:cover;filter:saturate(.05) sepia(.15) brightness(.96);border:1px solid var(--line)">
      </div>
      <div class="prose">
        <h2>Institutional Authority</h2>
        <p>This direction leans into permanence: deep green, parchment, brass rules, and a measured serif voice. It communicates discretion, stability, and professional seriousness without resorting to gavels or courthouse clichés.</p>
        <ul>
          <li>Deep evergreen and antique parchment palette</li>
          <li>Restrained brass accents and fine rules</li>
          <li>Distinguished serif typography</li>
          <li>Architectural photography and editorial grids</li>
          <li>Slower, more ceremonial motion (reduced-motion safe)</li>
        </ul>
        <p class="small">This concept page is preserved as part of the OMEGA X creative process. The founder retains final concept selection.</p>
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    html = page('/concepts/institutional-authority/', 'Concept A - Institutional Authority', 'Preserved Concept A for Lockmere Counsel: institutional authority direction.', body, '')
    # inject concept-a class
    html = html.replace('<body>', '<body class="concept-a">', 1)
    return html

def build_concept_b():
    body = f'''<div class="detail-hero"><div class="detail-hero-inner">
      <div class="breadcrumb"><a href="/examples/law-firms/">Home</a> / <span>Concept B - The Modern Counsel</span></div>
      <div class="eyebrow">Concept B (flagship) - The Modern Counsel</div>
      <h1>Clarity is the advantage.</h1>
      <p class="lead">The flagship direction: deep ink blue, warm architectural white, controlled vermilion, and modernist editorial typography. Built to make complex legal work feel navigable.</p>
      <div class="btn-row"><a class="btn btn-fill" href="/examples/law-firms/">View the full site</a><a class="btn" href="/examples/law-firms/concepts/institutional-authority/">Compare Concept A</a></div>
    </div></div>'''
    body += section_open('section-white', True)
    body += f'''<div class="grid-2 v-center">
      <div class="prose">
        <h2>The Modern Counsel</h2>
        <p>This direction treats a law firm like a modern knowledge practice: structured, legible, and confident. The vermilion accent is used sparingly - a signal, not a shout.</p>
        <ul>
          <li>Deep ink blue and warm architectural white</li>
          <li>Controlled vermilion accent</li>
          <li>Source Serif 4 + DM Sans typography</li>
          <li>Interactive relationship diagrams and process explorers</li>
          <li>Editorial knowledge library with real structure</li>
        </ul>
      </div>
      <div>
        <img src="{AS}/meeting-room.jpg" alt="Contemporary meeting room with warm white walls and dark shelving" width="1200" height="900" loading="lazy" decoding="async" style="aspect-ratio:4/3;object-fit:cover;filter:saturate(.2) brightness(.97);border:1px solid var(--line)">
      </div>
    </div>'''
    body += section_close()
    body += cta_band()
    return page('/concepts/modern-counsel/', 'Concept B - The Modern Counsel', 'Flagship Concept B for Lockmere Counsel: modern counsel direction.', body, '')


def build_showcase():
    p = ROOT / 'industries' / 'law-firms' / 'index.html'
    return p.read_text(encoding='utf-8') if p.exists() else '<!-- missing -->'

def main():
    # write css/js
    assets = EX / 'assets'
    assets.mkdir(parents=True, exist_ok=True)
    (assets / 'lockmere.css').write_text(CSS + "\n" + CONCEPT_A_CSS, encoding='utf-8')
    (assets / 'lockmere.js').write_text(JS, encoding='utf-8')

    pages = []
    pages.append(('/', build_home()))
    pages.append(('/firm/', build_firm()))
    pages.append(('/practice/', build_practice_index()))
    for slug,title,eyebrow,lead,who,helps,expect,related in build_practices():
        pages.append((slug, practice_page(slug,title,eyebrow,lead,who,helps,expect,related)))
    pages.append(('/industries/', build_industries()))
    pages.append(('/small-business/', build_smallbiz()))
    pages.append(('/individuals/', build_individuals()))
    pages.append(('/professionals/', build_professionals()))
    profs = build_profiles()
    prof_slugs = ['/professionals/profile-1/','/professionals/profile-2/','/professionals/profile-3/']
    for slug, html in zip(prof_slugs, profs):
        pages.append((slug, html))
    pages.append(('/explorer/', build_explorer()))
    pages.append(('/process/', build_process()))
    pages.append(('/library/', build_library()))
    arts = build_articles()
    art_slugs = ['/library/reading-a-contract/','/library/business-structure-basics/','/library/dispute-options/']
    for slug, html in zip(art_slugs, arts):
        pages.append((slug, html))
    pages.append(('/consultation/', build_consultation()))
    pages.append(('/conflict-review/', build_conflict()))
    pages.append(('/fees/', build_fees()))
    pages.append(('/portal/', build_portal()))
    pages.append(('/matters/', build_matters()))
    pages.append(('/calculator/', build_calculator()))
    pages.append(('/about/', build_about()))
    pages.append(('/faq/', build_faq()))
    pages.append(('/contact/', build_contact()))
    pages.append(('/concepts/institutional-authority/', build_concept_a()))
    pages.append(('/concepts/modern-counsel/', build_concept_b()))

    for rel, html in pages:
        write_page(rel, html)
        print('wrote', rel)

    # showcase
    showcase = ROOT / 'industries' / 'law-firms' / 'index.html'
    showcase.parent.mkdir(parents=True, exist_ok=True)
    showcase.write_text(build_showcase(), encoding='utf-8')
    print('wrote showcase')

    (EX / 'favicon.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect fill="#13263f" width="32" height="32" rx="6"/><text x="16" y="21" font-size="16" font-family="Georgia,serif" fill="#f7f4ef" text-anchor="middle">L</text><rect x="9" y="23" width="14" height="1.5" fill="#c45d48"/></svg>''', encoding='utf-8')
    print('total pages:', len(pages))

if __name__ == '__main__':
    main()
