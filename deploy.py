#!/usr/bin/env python3
# Green Eagle Wash - surgical hosting fix (redirects + commercial pages + luxury + homepage)
# Runs in Cloud Shell. Reuses ALL existing live files by hash; only changes config + new files.
import json, gzip, hashlib, subprocess, urllib.request, urllib.parse, urllib.error, sys, time

SITE = "green-eagle-wash"
BASE = "https://firebasehosting.googleapis.com/v1beta1"
ORIGIN = "https://greeneaglewash.com"
PHONE = "(919) 951-9225"
TEL = "9199519225"

def gtoken():
    return subprocess.check_output(["gcloud","auth","print-access-token"]).decode().strip()
AT = gtoken()

def api(method, url, data=None, ctype="application/json"):
    body = None
    if data is not None:
        body = json.dumps(data).encode() if ctype=="application/json" else data
    req = urllib.request.Request(url, data=body, method=method,
        headers={"Authorization":"Bearer "+AT, "Content-Type":ctype})
    with urllib.request.urlopen(req, timeout=180) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}

def fetch_text(path):
    req = urllib.request.Request(ORIGIN+path, headers={"User-Agent":"ge-deploy"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8","replace")

def live_status(path):
    try:
        req = urllib.request.Request(ORIGIN+path, method="GET", headers={"User-Agent":"ge-verify"})
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return "ERR"

print("== Green Eagle Wash surgical deploy ==")

rel = api("GET", BASE+"/sites/"+SITE+"/releases?pageSize=1")
relv = rel["releases"][0]["version"]
curver = relv["name"]
ver = api("GET", BASE+"/"+curver)
config = ver.get("config") or relv.get("config") or {}
assert config.get("cleanUrls") is not None or config.get("rewrites") or config.get("redirects"), \
    "Refusing to deploy: current config looks empty (would drop cleanUrls/rewrites)."
print("current version:", curver.split("/")[-1], "| cleanUrls:", config.get("cleanUrls"),
      "| live redirects:", len(config.get("redirects") or []))

files = {}
tok = None
while True:
    u = BASE+"/"+curver+"/files?pageSize=1000" + (("&pageToken="+tok) if tok else "")
    r = api("GET", u)
    for f in r.get("files", []):
        files[f["path"]] = f["hash"]
    tok = r.get("nextPageToken")
    if not tok:
        break
orig_count = len(files)
assert orig_count > 300, "Only %d existing files found - aborting to avoid a wipe." % orig_count
print("existing live files:", orig_count)

new_files = {}

idx = fetch_text("/index.html")
OLD_H1 = '''<h1 class="hero-title">
        Your Home Deserves<br>
        <span class="highlight">A Fresh Start</span>
      </h1>'''
NEW_H1 = '''<h1 class="hero-title">
        Raleigh's #1<br>
        <span class="highlight">Pressure Washing Company</span>
      </h1>'''
OLD_SUB = '<p class="hero-subtitle">Professional pressure washing and soft wash services for homes across Raleigh, NC and surrounding areas. Trusted by 1,000+ homeowners with a perfect 5-star rating.</p>'
NEW_SUB = '<p class="hero-subtitle">Professional pressure washing and soft washing for commercial properties and homes across Raleigh, NC and the surrounding areas. Trusted by 1,000+ customers with a perfect 5-star rating.</p>'
OLD_NAV = '    <a href="#areas">Areas</a>\n    <a href="/pages/about.html">About</a>'
NEW_NAV = '    <a href="#areas">Areas</a>\n    <a href="/pages/luxury.html">Luxury</a>\n    <a href="/pages/about.html">About</a>'
for label,(a,b) in {"h1":(OLD_H1,NEW_H1),"sub":(OLD_SUB,NEW_SUB),"nav":(OLD_NAV,NEW_NAV)}.items():
    assert idx.count(a) == 1, "homepage anchor not found exactly once: "+label
    idx = idx.replace(a, b)
new_files["/index.html"] = idx.encode("utf-8")
print("homepage patched")

lux = fetch_text("/pages/gel-luxury-home-pressure-washing.html")
lux = lux.replace("gel-luxury-home-pressure-washing", "luxury")
new_files["/pages/luxury.html"] = lux.encode("utf-8")
print("luxury.html restored (%d bytes)" % len(new_files["/pages/luxury.html"]))

REDIRECTS = json.loads(r'''
[{"glob": "/pressure-washing-house-raleigh-nc", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/book-online", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/raleigh-house-washing", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/house-softwashing-raleigh", "location": "/pages/house-softwashing-raleigh", "statusCode": 301}, {"glob": "/driveway-and-sidewalk-cleaning-in-raleigh-nc", "location": "/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/housewashing-in-raleigh", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/service-page/pressure-washing-raleigh", "location": "/pages/service-page-pressure-washing-raleigh", "statusCode": 301}, {"glob": "/concrete-cleaning-in-raleigh-nc", "location": "/pages/concrete-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/pressure-washing-water-bills-in-nc", "location": "/blog/", "statusCode": 301}, {"glob": "/house-washing-in-clayton-nc", "location": "/pages/house-washing-in-clayton-nc", "statusCode": 301}, {"glob": "/pressure-cleaning-raleigh-nc", "location": "/pages/best-pressure-washing-raleigh-nc.html", "statusCode": 301}, {"glob": "/pressure-washing-raleigh-nc", "location": "/pages/best-pressure-washing-raleigh-nc.html", "statusCode": 301}, {"glob": "/house-wash-in-clayton-nc", "location": "/pages/house-washing-in-clayton-nc", "statusCode": 301}, {"glob": "/moving-out-house-wash-in-raleigh-nc", "location": "/pages/moving-out-house-wash-in-raleigh-nc", "statusCode": 301}, {"glob": "/best-pressure-washing-raleigh-nc", "location": "/pages/best-pressure-washing-raleigh-nc.html", "statusCode": 301}, {"glob": "/pages/green-eagle-pressure-washing-llc", "location": "/pages/about.html", "statusCode": 301}, {"glob": "/pages/pressure-washing-projects", "location": "/pages/our-work.html", "statusCode": 301}, {"glob": "/pages/book-online", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/pressure-washing-garner-nc", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/pages/pressure-washing-garner-nc.html", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/pages/deals-specials", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/interesting-topics-pressure-washing-nc", "location": "/blog/", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-garner,-nc", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/faq", "location": "/pages/faq.html", "statusCode": 301}, {"glob": "/house-wash-and-deck-cleaning-in-knightdale-nc", "location": "/pages/city-quote-pages-knightdale.html", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-clayton,-nc", "location": "/pages/city-quote-pages-clayton.html", "statusCode": 301}, {"glob": "/big-house-wash-and-deck-cleaning-in-chapel-hill-nc", "location": "/pages/city-quote-pages-chapel-hill.html", "statusCode": 301}, {"glob": "/why-dirty-siding-can-lead-to-hoa-fines", "location": "/blog/hoa-pressure-washing-wake-county.html", "statusCode": 301}, {"glob": "/commercial-pressure-washing-holly-springs-nc", "location": "/pages/city-quote-pages-holly-springs.html", "statusCode": 301}, {"glob": "/service-page/roof-cleaning-raleigh", "location": "/blog/roof-cleaning-soft-washing-guide.html", "statusCode": 301}, {"glob": "/commercial-pressure-washing-garner-nc.html", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-holly-springs,-nc", "location": "/pages/city-quote-pages-holly-springs.html", "statusCode": 301}, {"glob": "/raleigh-nc/concrete-cleaning-battle-ridge-raleigh-nc", "location": "/pages/concrete-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-wake-forest,-nc", "location": "/pages/city-quote-pages-wake-forest.html", "statusCode": 301}, {"glob": "/commercial-pressure-washing-garner-nc", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-fuquay-varina,-nc", "location": "/pages/city-quote-pages-fuquay-varina.html", "statusCode": 301}, {"glob": "/driveway-cleaning-pressure-washing", "location": "/pages/driveway-cleaning-pressure-washing", "statusCode": 301}, {"glob": "/interesting-topics-pressure-washing-nc", "location": "/blog/", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-wendell,-nc", "location": "/pages/city-quote-pages-wendell.html", "statusCode": 301}, {"glob": "/raleigh-nc/house-washing-idlewood-village-raleigh-nc", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-zebulon,-nc", "location": "/pages/city-quote-pages-zebulon.html", "statusCode": 301}, {"glob": "/house-soft-washing", "location": "/pages/house-softwashing-raleigh", "statusCode": 301}, {"glob": "/house-and-gutter-whitening-garner-nc", "location": "/pages/city-quote-pages-garner.html", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-morrisville,-nc", "location": "/pages/city-quote-pages-morrisville.html", "statusCode": 301}, {"glob": "/commercial-pressure-washing-fuquay-varina-nc", "location": "/pages/city-quote-pages-fuquay-varina.html", "statusCode": 301}, {"glob": "/raleigh-nc/house-washing-battle-ridge-raleigh-nc", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/house-wash-in-knightdale-nc", "location": "/pages/city-quote-pages-knightdale.html", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-house-washing-in-golden-plantation,-clayton,-nc", "location": "/pages/city-quote-pages-clayton.html", "statusCode": 301}, {"glob": "/deals-specials", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/commercial-pressure-washing-holly-springs-nc.html", "location": "/pages/city-quote-pages-holly-springs.html", "statusCode": 301}, {"glob": "/city-quote-pages/pressure-washing-holly-springs-nc", "location": "/pages/city-quote-pages-holly-springs.html", "statusCode": 301}, {"glob": "/raleigh-nc/driveway-cleaning-idlewood-village-raleigh-nc", "location": "/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/raleigh-nc/driveway-cleaning-edge-of-auburn-raleigh-nc", "location": "/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/terms", "location": "/pages/terms-of-service", "statusCode": 301}, {"glob": "/raleigh-nc/surface-cleaning-neuse-river-trail-raleigh-nc", "location": "/pages/concrete-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/raleigh-nc/house-washing-edge-of-auburn-raleigh-nc", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/raleigh-nc/house-washing-auburn-raleigh-nc", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"glob": "/raleigh-nc/driveway-cleaning-auburn-raleigh-nc", "location": "/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/raleigh-nc/concrete-cleaning-white-oak-crossing-raleigh-nc", "location": "/pages/concrete-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-knightdale,-nc", "location": "/pages/city-quote-pages-knightdale.html", "statusCode": 301}, {"regex": "^(?i)^/best-pressure-washing-raleigh-nc/?$", "location": "/pages/best-pressure-washing-raleigh-nc.html", "statusCode": 301}, {"regex": "^(?i)^/pressure-washing-house-raleigh-nc/?$", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"regex": "^(?i)^/raleigh-house-washing/?$", "location": "/pages/housewashing-in-raleigh", "statusCode": 301}, {"regex": "^(?i)^/house-washing-in-clayton-nc/?$", "location": "/pages/house-washing-in-clayton-nc", "statusCode": 301}, {"regex": "^(?i)^/concrete-cleaning-in-raleigh-nc/?$", "location": "/pages/concrete-cleaning-in-raleigh-nc", "statusCode": 301}, {"glob": "/pages/booking-services", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/booking-services.html", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/courses", "location": "/", "statusCode": 301}, {"glob": "/pages/courses.html", "location": "/", "statusCode": 301}, {"glob": "/pages/get-a-quote", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/get-a-quote.html", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/green-eagle-pressure-washing-llc-about-us", "location": "/pages/about.html", "statusCode": 301}, {"glob": "/pages/green-eagle-pressure-washing-llc-contact-us", "location": "/pages/contact.html", "statusCode": 301}, {"glob": "/pages/green-eagle-pressure-washing-llc-free-quote", "location": "/pages/instant-quote.html", "statusCode": 301}, {"glob": "/pages/members-area", "location": "/", "statusCode": 301}, {"glob": "/pages/our-services", "location": "/pages/our-work", "statusCode": 301}, {"glob": "/pages/pages-about", "location": "/pages/about.html", "statusCode": 301}, {"glob": "/pages/pages-blog", "location": "/blog/", "statusCode": 301}, {"glob": "/pages/pages-contact-us", "location": "/pages/contact.html", "statusCode": 301}, {"glob": "/pages/pages-faq", "location": "/pages/faq.html", "statusCode": 301}, {"glob": "/pages/portfolio-collections", "location": "/pages/our-work", "statusCode": 301}, {"glob": "/pages/portfolio-projects", "location": "/pages/our-work", "statusCode": 301}, {"glob": "/pages/pressure-washing-apex-nc", "location": "/pages/city-quote-pages-apex.html", "statusCode": 301}, {"glob": "/pages/pressure-washing-cary-nc", "location": "/pages/city-quote-pages-cary.html", "statusCode": 301}, {"glob": "/pages/pressure-washing-fast-track-course", "location": "/", "statusCode": 301}, {"glob": "/pages/pressure-washing-job-board", "location": "/", "statusCode": 301}, {"glob": "/pages/pressure-washing-jobs", "location": "/", "statusCode": 301}, {"glob": "/pages/privacy-policy", "location": "/privacy-policy", "statusCode": 301}, {"glob": "/pages/project-pages", "location": "/pages/our-work", "statusCode": 301}, {"glob": "/pages/project-pictures", "location": "/pages/our-work", "statusCode": 301}, {"glob": "/pages/yard-signs", "location": "/", "statusCode": 301}, {"glob": "/pages/privacy.html", "location": "/privacy-policy", "statusCode": 301}, {"glob": "/pages/services.html", "location": "/pages/our-work", "statusCode": 301}]
''')

# ---- 4. Commercial pages (self-contained, on-brand) ----
TEMPLATE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__CANON__">
<meta property="og:type" content="website">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:url" content="__CANON__">
<meta name="theme-color" content="#1B7A2B">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GENJ1BYKL9"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-GENJ1BYKL9');</script>
<script type="text/javascript">(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","vzz9b0tgcl");</script>
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','431690326430403');fbq('track','PageView');</script>
<style>
:root{--g:#1B7A2B;--gd:#145F20;--gl:#4CAF50;--o:#ED5829;--ink:#1a2b1f;--mut:#5b6b60;--bg:#f6f9f5;--line:#e3ece1}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;color:var(--ink);background:#fff;line-height:1.65}
h1,h2,h3{font-family:Sora,sans-serif;line-height:1.15;color:var(--ink)}
a{color:var(--gd);text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.nav{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:14px 20px;flex-wrap:wrap;gap:10px}
.nav-logo{font-family:Sora;font-weight:800;color:var(--gd);font-size:1.15rem;display:flex;align-items:center;gap:8px}
.nav-logo i{color:var(--g)}
.nav-links{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.nav-links a{color:var(--ink);font-weight:500;font-size:.95rem}
.nav-links a:hover{color:var(--g)}
.nav-cta{background:var(--g);color:#fff!important;padding:9px 16px;border-radius:8px;font-weight:600}
.nav-cta:hover{background:var(--gd)}
.hero{background:linear-gradient(135deg,#0f3d18,#1B7A2B);color:#fff;padding:64px 0 56px}
.hero .eyebrow{display:inline-block;background:rgba(255,255,255,.15);padding:6px 14px;border-radius:30px;font-weight:600;font-size:.85rem;letter-spacing:.04em;text-transform:uppercase;margin-bottom:18px}
.hero h1{font-size:2.5rem;font-weight:800;color:#fff;margin-bottom:14px}
.hero p{font-size:1.15rem;max-width:760px;color:#eafaef}
.btns{margin-top:26px;display:flex;gap:14px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:8px;padding:14px 24px;border-radius:10px;font-weight:700;font-size:1.02rem}
.btn-p{background:#fff;color:var(--gd)}
.btn-o{background:var(--o);color:#fff}
.btn:hover{transform:translateY(-1px)}
.trust{background:var(--bg);border-bottom:1px solid var(--line)}
.trust .wrap{display:flex;flex-wrap:wrap;gap:26px;justify-content:center;padding:18px 20px;color:var(--gd);font-weight:600}
.trust i{color:var(--g);margin-right:7px}
section{padding:48px 0}
section h2{font-size:1.7rem;font-weight:700;margin-bottom:16px;color:var(--gd)}
.lead{font-size:1.08rem;color:#33483b;max-width:840px}
.lead p{margin-bottom:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:24px}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px}
.card i{color:var(--g);font-size:1.4rem;margin-bottom:10px}
.card h3{font-size:1.12rem;margin-bottom:7px}
.card p{color:var(--mut);font-size:.96rem}
.alt{background:var(--bg)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:22px}
.step{background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;position:relative}
.step:before{counter-increment:s;content:counter(s);position:absolute;top:-14px;left:20px;background:var(--g);color:#fff;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-family:Sora}
.cta{background:linear-gradient(135deg,#145F20,#1B7A2B);color:#fff;text-align:center}
.cta h2{color:#fff}
.cta p{max-width:640px;margin:0 auto 22px;color:#eafaef}
.foot{background:#0f1f14;color:#cfe3d4;padding:40px 0 28px;font-size:.94rem}
.foot a{color:#cfe3d4}
.foot .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:24px;margin-bottom:22px}
.foot h4{color:#fff;font-family:Sora;margin-bottom:10px;font-size:1rem}
.foot ul{list-style:none}
.foot li{margin-bottom:6px}
.foot .bot{border-top:1px solid #20402a;padding-top:16px;color:#9fb6a6;font-size:.86rem}
@media(max-width:760px){.hero h1{font-size:2rem}.nav-links{gap:12px}.nav-links a:not(.nav-cta){font-size:.9rem}}
</style>
</head>
<body>
<nav class="nav">
  <a href="/" class="nav-logo"><i class="fas fa-leaf"></i> Green Eagle Pressure Washing</a>
  <div class="nav-links">
    <a href="/index.html#services">Services</a>
    <a href="/pages/our-work.html">Our Work</a>
    <a href="/index.html#areas">Areas</a>
    <a href="/pages/luxury.html">Luxury</a>
    <a href="/pages/about.html">About</a>
    <a href="/pages/faq.html">FAQ</a>
    <a href="tel:9199519225"><i class="fas fa-phone"></i> (919) 951-9225</a>
    <a href="/pages/instant-quote.html" class="nav-cta">Get Free Quote</a>
  </div>
</nav>
<header class="hero">
  <div class="wrap">
    <span class="eyebrow">Commercial Pressure Washing</span>
    <h1>__H1__</h1>
    <p>__SUB__</p>
    <div class="btns">
      <a href="/pages/instant-quote.html" class="btn btn-o"><i class="fas fa-bolt"></i> Get a Free Commercial Quote</a>
      <a href="tel:9199519225" class="btn btn-p"><i class="fas fa-phone"></i> (919) 951-9225</a>
    </div>
  </div>
</header>
<div class="trust"><div class="wrap">
  <span><i class="fas fa-shield-halved"></i>Licensed &amp; Insured</span>
  <span><i class="fas fa-star"></i>4.9-Star Rated</span>
  <span><i class="fas fa-building"></i>Storefronts to Warehouses</span>
  <span><i class="fas fa-calendar-check"></i>After-Hours Scheduling</span>
</div></div>
<section><div class="wrap">
  <div class="lead">__INTRO__</div>
</div></section>
<section class="alt"><div class="wrap">
  <h2>Commercial Services We Provide</h2>
  <p class="lead">__SVCINTRO__</p>
  <div class="grid">
    <div class="card"><i class="fas fa-store"></i><h3>Storefronts &amp; Facades</h3><p>Bright, welcoming entrances. We remove grime, cobwebs, and mildew from siding, brick, stucco, and signage.</p></div>
    <div class="card"><i class="fas fa-square-parking"></i><h3>Parking Lots &amp; Decks</h3><p>Surface cleaning that lifts oil, gum, rust, and tire marks so your lot looks maintained and safe.</p></div>
    <div class="card"><i class="fas fa-road"></i><h3>Sidewalks &amp; Entrances</h3><p>Walkways, breezeways, and entry concrete cleaned to remove slip hazards and ground-in dirt.</p></div>
    <div class="card"><i class="fas fa-dumpster"></i><h3>Dumpster Pads &amp; Docks</h3><p>Degreasing and sanitizing for dumpster corrals, loading docks, and back-of-house concrete.</p></div>
    <div class="card"><i class="fas fa-building"></i><h3>Building Exteriors (Soft Wash)</h3><p>Low-pressure soft washing that safely removes algae and oxidation from multi-story exteriors.</p></div>
    <div class="card"><i class="fas fa-truck-fast"></i><h3>Drive-Thrus &amp; Fleet</h3><p>Drive-thru lanes, gas-station canopies, and fleet vehicles cleaned on a schedule that fits your hours.</p></div>
  </div>
</div></section>
<section><div class="wrap">
  __LOCAL__
</div></section>
<section class="alt"><div class="wrap">
  <h2>Industries We Serve</h2>
  <div class="grid">
    <div class="card"><i class="fas fa-utensils"></i><h3>Restaurants &amp; Retail</h3><p>Health-conscious cleaning for patios, sidewalks, dumpster areas, and storefronts.</p></div>
    <div class="card"><i class="fas fa-briefcase"></i><h3>Offices &amp; Medical</h3><p>Professional first impressions for office parks, clinics, and professional buildings.</p></div>
    <div class="card"><i class="fas fa-people-roof"></i><h3>HOAs &amp; Property Managers</h3><p>Documented, scheduled cleaning for common areas, amenities, and multiple properties.</p></div>
    <div class="card"><i class="fas fa-warehouse"></i><h3>Industrial &amp; Warehouse</h3><p>Loading docks, equipment pads, concrete floors, and large building exteriors.</p></div>
  </div>
</div></section>
<section><div class="wrap">
  <h2>How Our Commercial Service Works</h2>
  <div class="steps">
    <div class="step"><h3>Walkthrough &amp; Quote</h3><p>We assess your property and surfaces, then send a clear written quote with no surprises.</p></div>
    <div class="step"><h3>Schedule Around You</h3><p>Early morning, after-hours, or weekend service so we never disrupt your customers or staff.</p></div>
    <div class="step"><h3>Soft Wash or Pressure</h3><p>We match the right method and pressure to each surface to protect your property.</p></div>
    <div class="step"><h3>Recurring Plans</h3><p>Monthly, quarterly, or seasonal maintenance keeps your property consistently sharp.</p></div>
  </div>
</div></section>
<section class="cta"><div class="wrap">
  <h2>Get a Free Commercial Quote</h2>
  <p>Tell us about your property and we will send a fast, no-obligation estimate. Licensed, insured, and trusted across the Triangle.</p>
  <div class="btns" style="justify-content:center">
    <a href="/pages/instant-quote.html" class="btn btn-o"><i class="fas fa-bolt"></i> Get Your Free Quote</a>
    <a href="tel:9199519225" class="btn btn-p"><i class="fas fa-phone"></i> (919) 951-9225</a>
  </div>
</div></section>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div>
      <h4>Green Eagle Pressure Washing LLC</h4>
      <p>Commercial &amp; residential pressure washing and soft washing across Raleigh and Wake County, NC.</p>
      <p style="margin-top:8px">6712 Vernie Drive, Raleigh, NC 27603<br>(919) 951-9225</p>
    </div>
    <div><h4>Services</h4><ul>
      <li><a href="/commercial-pressure-washing.html">Commercial Pressure Washing</a></li>
      <li><a href="/pages/house-washing-in-raleigh-nc.html">House Washing</a></li>
      <li><a href="/pages/concrete-cleaning-in-raleigh-nc.html">Concrete Cleaning</a></li>
      <li><a href="/pages/luxury.html">Luxury Homes</a></li>
    </ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="/pages/about.html">About</a></li>
      <li><a href="/pages/our-work.html">Our Work</a></li>
      <li><a href="/blog/">Blog</a></li>
      <li><a href="/pages/contact.html">Contact</a></li>
    </ul></div>
    <div><h4>Get Started</h4><ul>
      <li><a href="/pages/instant-quote.html">Instant Quote</a></li>
      <li><a href="tel:9199519225">Call (919) 951-9225</a></li>
      <li><a href="/pages/faq.html">FAQ</a></li>
    </ul></div>
  </div>
  <div class="bot">&copy; 2026 Green Eagle Pressure Washing LLC. All rights reserved. | <a href="/pages/privacy">Privacy Policy</a> | <a href="/pages/terms">Terms of Service</a></div>
</div></footer>
</body>
</html>'''

def build_page(path, title, desc, h1, sub, intro_html, svcintro, local_html):
    html = TEMPLATE
    repl = {"__TITLE__":title,"__DESC__":desc,"__CANON__":ORIGIN+path,
            "__H1__":h1,"__SUB__":sub,"__INTRO__":intro_html,"__SVCINTRO__":svcintro,"__LOCAL__":local_html}
    for k,v in repl.items():
        html = html.replace(k, v)
    assert "__" not in html.replace("__/","" ), "unfilled token in "+path
    return html

COMMERCIAL_PAGES = []

# Hub
COMMERCIAL_PAGES.append(dict(
  path="/commercial-pressure-washing.html",
  title="Commercial Pressure Washing in Raleigh, NC | Green Eagle",
  desc="Commercial pressure washing & soft washing for Raleigh-area businesses: storefronts, parking lots, dumpster pads, building exteriors. Licensed, insured. (919) 951-9225.",
  h1="Commercial Pressure Washing in Raleigh, NC",
  sub="Professional pressure washing and soft washing for storefronts, parking lots, sidewalks, and building exteriors across Raleigh and the Triangle.",
  intro_html="<p>A clean exterior is the first thing your customers notice. Green Eagle Pressure Washing helps Raleigh businesses, property managers, and facility teams keep storefronts, sidewalks, parking areas, and building exteriors looking sharp and safe year-round.</p><p>We are fully licensed and insured, carry commercial liability coverage, and schedule around your hours so cleaning never interrupts your operations. From a single storefront to a multi-building portfolio, we bring the right equipment and the right cleaning method to every surface.</p>",
  svcintro="One crew for every commercial surface, from glass-front retail to back-of-house concrete.",
  local_html="<h2>Trusted by Triangle Businesses</h2><div class='lead'><p>We serve commercial clients throughout Raleigh, Cary, Apex, Garner, Holly Springs, Fuquay-Varina, Wake Forest, and the surrounding Wake County area. Whether you manage a retail center, restaurant, office park, HOA community, or warehouse, we build a maintenance plan that fits your property and budget.</p><p>Ask about recurring service agreements with documented before-and-after photos for your records and your property management reporting.</p></div>"
))

# Niche pages
COMMERCIAL_PAGES.append(dict(
  path="/parking-lot-pressure-washing-raleigh-nc.html",
  title="Parking Lot Pressure Washing in Raleigh, NC | Green Eagle",
  desc="Parking lot & garage pressure washing in Raleigh, NC. We remove oil, gum, rust & tire marks. After-hours service, licensed & insured. Free quote: (919) 951-9225.",
  h1="Parking Lot Pressure Washing in Raleigh, NC",
  sub="Surface cleaning for parking lots, decks, and garages that lifts oil stains, gum, and grime without shutting down your business.",
  intro_html="<p>Your parking lot is the first and last thing every customer sees. Oil drips, gum, rust, and red-clay buildup make even a well-run business look neglected. Green Eagle uses commercial surface cleaners and hot-water pressure washing to restore parking lots, parking decks, and garages across Raleigh.</p><p>We work after hours and overnight to keep your lot open during business hours, and we can set up a recurring schedule so it always looks maintained.</p>",
  svcintro="Complete exterior care for the property around your lot, too.",
  local_html="<h2>Why Raleigh Businesses Choose Us for Lots</h2><div class='lead'><p>From North Hills retail to Capital Boulevard commercial corridors, we clean lots of every size. We pre-treat oil and grease, surface-clean the concrete or asphalt aprons, and post-treat stubborn stains so the results last.</p><p>Need striping to stand out again? A clean surface is the first step. Ask about pairing lot cleaning with sidewalk, dumpster pad, and storefront service for one efficient visit.</p></div>"
))
COMMERCIAL_PAGES.append(dict(
  path="/restaurant-pressure-washing-raleigh-nc.html",
  title="Restaurant Pressure Washing in Raleigh, NC | Green Eagle",
  desc="Restaurant pressure washing in Raleigh, NC: sidewalks, patios, dumpster pads & grease removal. Health-ready & curb-appeal clean. Licensed, insured. (919) 951-9225.",
  h1="Restaurant Pressure Washing in Raleigh, NC",
  sub="Grease, grime, and odor control for restaurant sidewalks, patios, dumpster pads, and entrances, scheduled around your service hours.",
  intro_html="<p>Restaurants live and die on first impressions and cleanliness. Grease-stained sidewalks, dirty patios, and smelly dumpster areas turn customers away and can raise health concerns. Green Eagle keeps Raleigh restaurants guest-ready with degreasing and sanitizing pressure washing.</p><p>We clean before opening or after close so your dining room and patio are never disrupted, and we can service you weekly, biweekly, or monthly.</p>",
  svcintro="A full back-of-house and front-of-house cleaning program for food service.",
  local_html="<h2>Built for Raleigh's Restaurant Scene</h2><div class='lead'><p>From Glenwood South and downtown Raleigh to North Hills and the suburbs, we help restaurants, breweries, and cafes stay spotless. We focus on the high-grease, high-traffic zones inspectors and customers notice: sidewalks, patios, drive-thrus, grease-trap areas, and dumpster corrals.</p><p>Recurring service keeps odors and pests down and your curb appeal up.</p></div>"
))
COMMERCIAL_PAGES.append(dict(
  path="/warehouse-pressure-washing-raleigh-nc.html",
  title="Warehouse Pressure Washing in Raleigh, NC | Green Eagle",
  desc="Warehouse & industrial pressure washing in Raleigh, NC: loading docks, concrete floors, building exteriors & equipment pads. Licensed, insured. (919) 951-9225.",
  h1="Warehouse & Industrial Pressure Washing in Raleigh, NC",
  sub="Loading docks, concrete floors, equipment pads, and large building exteriors cleaned safely and on your schedule.",
  intro_html="<p>Warehouses and industrial facilities take a beating: forklift traffic, oil and hydraulic fluid, dust, and weathered exteriors. Green Eagle provides heavy-duty pressure washing and soft washing for warehouses, distribution centers, and industrial properties across Raleigh and Wake County.</p><p>We handle large square footage efficiently with commercial equipment, and we schedule around shifts and shipping windows to keep your operation moving.</p>",
  svcintro="Industrial-grade cleaning for the surfaces that take the most abuse.",
  local_html="<h2>Industrial Cleaning Done Right</h2><div class='lead'><p>We degrease and clean loading docks, dock levelers, equipment and dumpster pads, interior and exterior concrete, and metal or masonry building exteriors. Soft washing safely removes algae and oxidation from tall facades without damage.</p><p>Property managers and facility teams across the Triangle rely on us for documented, recurring service that supports safety and appearance standards.</p></div>"
))

# City commercial pages
CITY_COMM = [("Apex","apex"),("Cary","cary"),("Garner","garner"),("Holly Springs","holly-springs"),("Fuquay-Varina","fuquay-varina"),("Wake Forest","wake-forest")]
for name, slug in CITY_COMM:
    COMMERCIAL_PAGES.append(dict(
      path="/commercial-pressure-washing-"+slug+"-nc.html",
      title="Commercial Pressure Washing in "+name+", NC | Green Eagle",
      desc="Commercial pressure washing for "+name+", NC businesses: storefronts, parking lots, dumpster pads & sidewalks. Licensed & insured. Free quote: (919) 951-9225.",
      h1="Commercial Pressure Washing in "+name+", NC",
      sub="Storefronts, parking lots, sidewalks, and building exteriors cleaned for "+name+" businesses, scheduled around your hours.",
      intro_html="<p>"+name+" businesses count on clean, welcoming exteriors to win customers and pass inspections. Green Eagle Pressure Washing provides commercial pressure washing and soft washing for retail, restaurants, offices, and industrial properties throughout "+name+" and the surrounding Wake County area.</p><p>We are licensed and insured, schedule around your operating hours, and offer recurring maintenance plans so your property always looks its best.</p>",
      svcintro="Every commercial surface at your "+name+" property, handled by one trusted local crew.",
      local_html="<h2>Local Commercial Cleaning in "+name+"</h2><div class='lead'><p>As a locally based company, we know "+name+" and the Triangle. We help property managers and business owners keep storefronts, common areas, sidewalks, parking lots, and dumpster pads consistently clean and safe.</p><p>From a single location to a portfolio of properties, we deliver documented, dependable service with photos for your records. Call (919) 951-9225 or request a free quote online.</p></div>"
    ))

for p in COMMERCIAL_PAGES:
    html = build_page(p["path"], p["title"], p["desc"], p["h1"], p["sub"], p["intro_html"], p["svcintro"], p["local_html"])
    new_files[p["path"]] = html.encode("utf-8")
print("commercial pages built:", len(COMMERCIAL_PAGES))

# ---- 5. Merge redirects into the LIVE config (preserve everything else) ----
new_paths = set(new_files.keys())
blocked = set()
for p in new_paths:
    blocked.add(p)
    if p.endswith(".html"):
        blocked.add(p[:-5])           # clean-URL variant must not be shadowed by a redirect

def key_of(r):
    return r.get("glob") or r.get("regex")

existing_redirects = config.get("redirects") or []
seen = set()
final_redirects = []
dropped_shadow = 0
for r in (REDIRECTS + existing_redirects):
    k = key_of(r)
    if not k or k in seen:
        continue
    if k in blocked:
        dropped_shadow += 1
        continue
    seen.add(k)
    if r.get("location") == "/privacy-policy":   # dead target -> live privacy page
        r = dict(r); r["location"] = "/pages/privacy"
    final_redirects.append(r)
config["redirects"] = final_redirects
config["cleanUrls"] = True  # site serves clean URLs; never drop this
print("redirects: final=%d (dropped %d that would shadow new commercial pages)" % (len(final_redirects), dropped_shadow))

# ---- 6. Hash new files, merge into manifest ----
content_by_hash = {}
for path, data in new_files.items():
    gz = gzip.compress(data, 9)
    h = hashlib.sha256(gz).hexdigest()
    files[path] = h
    content_by_hash[h] = gz
assert len(files) >= orig_count, "FATAL: file count dropped (%d < %d)" % (len(files), orig_count)
print("manifest: orig=%d final=%d (added %d) ; files to upload=%d" %
      (orig_count, len(files), len(files)-orig_count, len(new_files)))

# ---- 7. Create version, populate (reuse all existing hashes), upload only new ----
nv = api("POST", BASE+"/sites/"+SITE+"/versions", {"config": config})
nvname = nv["name"]
print("created version:", nvname.split("/")[-1])

pf = api("POST", BASE+"/"+nvname+":populateFiles", {"files": files})
need = pf.get("uploadRequiredHashes") or []
uploadUrl = pf.get("uploadUrl")
print("server requires %d uploads (expected ~%d new files)" % (len(need), len(new_files)))
unknown = [h for h in need if h not in content_by_hash]
assert not unknown, "ABORT before release: server wants %d hashes we don't have" % len(unknown)

for h in need:
    api("POST", uploadUrl+"/"+h, content_by_hash[h], ctype="application/octet-stream")
print("uploaded:", len(need))

api("PATCH", BASE+"/"+nvname+"?update_mask=status", {"status": "FINALIZED"})
print("finalized")

api("POST", BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(nvname, safe="/"))
print("RELEASED new version live.")

# ---- 8. Verify + auto-rollback if any existing page broke ----
def status_retry(path, tries=3):
    s = None
    for _ in range(tries):
        s = live_status(path)
        if s == 200:
            return 200
        time.sleep(2)
    return s

time.sleep(5)
checks = ["/faq","/book-online","/pressure-washing-house-raleigh-nc","/raleigh-house-washing",
  "/concrete-cleaning-in-raleigh-nc","/deals-specials","/house-softwashing-raleigh",
  "/commercial-pressure-washing.html","/commercial-pressure-washing-apex-nc.html",
  "/commercial-pressure-washing-garner-nc.html","/commercial-pressure-washing-wake-forest-nc.html",
  "/parking-lot-pressure-washing-raleigh-nc.html","/restaurant-pressure-washing-raleigh-nc.html",
  "/warehouse-pressure-washing-raleigh-nc.html","/pages/luxury.html",
  "/index.html","/pages/about.html","/pages/city-quote-pages-raleigh.html","/blog/","/pages/our-work.html"]
res = {p: status_retry(p) for p in checks}
print("VERIFY:")
for p in checks:
    print("  ", res[p], p)

existing_critical = ["/index.html","/pages/about.html","/pages/city-quote-pages-raleigh.html","/blog/","/pages/our-work.html"]
wipe = any(res.get(p) != 200 for p in existing_critical)
if wipe:
    print("!! CRITICAL EXISTING PAGE FAILED -> ROLLING BACK")
    api("POST", BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(curver, safe="/"))
    print("ROLLED BACK to previous version:", curver.split("/")[-1])
    sys.exit(1)

bad = [p for p in checks if res.get(p) != 200]
print("SUCCESS. All critical existing pages intact. Non-200 remaining:", bad if bad else "none")
