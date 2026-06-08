#!/usr/bin/env python3
# Green Eagle Wash deploy v2: commercial pages CLONED from real site template (logo/nav/footer/CSS),
# + Our Work cards unhidden and given real photo thumbnails. Surgical, reuses all existing files by hash.
import json, gzip, hashlib, subprocess, urllib.request, urllib.parse, urllib.error, re, sys, time
from concurrent.futures import ThreadPoolExecutor

SITE="green-eagle-wash"; BASE="https://firebasehosting.googleapis.com/v1beta1"; ORIGIN="https://greeneaglewash.com"
def gtoken(): return subprocess.check_output(["gcloud","auth","print-access-token"]).decode().strip()
AT=gtoken()
def api(method,url,data=None,ctype="application/json"):
    body=None
    if data is not None: body=json.dumps(data).encode() if ctype=="application/json" else data
    req=urllib.request.Request(url,data=body,method=method,headers={"Authorization":"Bearer "+AT,"Content-Type":ctype})
    with urllib.request.urlopen(req,timeout=180) as r:
        raw=r.read(); return json.loads(raw) if raw else {}
def fetch_text(path):
    req=urllib.request.Request(ORIGIN+path,headers={"User-Agent":"ge-deploy"})
    with urllib.request.urlopen(req,timeout=60) as r: return r.read().decode("utf-8","replace")
def live_status(path):
    try:
        req=urllib.request.Request(ORIGIN+path,headers={"User-Agent":"ge-verify"})
        with urllib.request.urlopen(req,timeout=40) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return "ERR"

print("== Green Eagle Wash deploy v2 ==")
rel=api("GET",BASE+"/sites/"+SITE+"/releases?pageSize=1"); relv=rel["releases"][0]["version"]; curver=relv["name"]
ver=api("GET",BASE+"/"+curver); config=ver.get("config") or relv.get("config") or {}
assert config.get("cleanUrls") is not None or config.get("redirects"), "empty config guard"
print("current:",curver.split("/")[-1],"| live redirects:",len(config.get("redirects") or []))
files={}; tok=None
while True:
    u=BASE+"/"+curver+"/files?pageSize=1000"+(("&pageToken="+tok) if tok else ""); r=api("GET",u)
    for f in r.get("files",[]): files[f["path"]]=f["hash"]
    tok=r.get("nextPageToken")
    if not tok: break
orig_count=len(files); assert orig_count>300, "too few files, abort"; print("existing files:",orig_count)
new_files={}

# ---------- COMMERCIAL PAGES: clone the real city template ----------
TPL=fetch_text("/pages/city-quote-pages-garner.html")
assert "nav-logo" in TPL and "Pressure Washing in Garner" in TPL, "template anchor missing"

SERVICES_LI=("<li>Storefronts &amp; building facades</li>"
"<li>Parking lots, decks &amp; garages (oil, gum, rust)</li>"
"<li>Sidewalks, walkways &amp; entrances</li>"
"<li>Dumpster pads &amp; loading docks (degrease)</li>"
"<li>Building exteriors via low-pressure soft washing</li>"
"<li>Drive-thrus, gas-station canopies &amp; awnings</li>"
"<li>Fleet &amp; equipment washing</li>"
"<li>Recurring maintenance for property managers</li>")

def sections(p):
    return ('<section class="content-section"><div class="container">'
    '<h2>'+p["introH2"]+'</h2>'+p["introP"]+
    '<h2>Commercial Services We Provide</h2><p>'+p["svcIntro"]+'</p><ul>'+SERVICES_LI+'</ul>'
    '</div></section>'
    '<section class="content-section"><div class="container">'
    '<h2>'+p["localH2"]+'</h2>'+p["localP"]+
    '<h2>Why Businesses Choose Green Eagle</h2>'
    '<p>We are fully licensed and insured, carry commercial liability coverage, and schedule around your '
    'hours so cleaning never interrupts your customers or staff. From a single storefront to a multi-building '
    'portfolio, we bring the right equipment and the right cleaning method to protect every surface, and we '
    'document the work with before-and-after photos for your records. Call '
    '<a href="tel:9199519225">(919) 951-9225</a> or '
    '<a href="/pages/instant-quote.html">request a free commercial quote</a>.</p>'
    '</div></section>')

def build_commercial(path, title, desc, h1, city, secs):
    html=TPL
    canon=ORIGIN+path[:-5] if path.endswith(".html") else ORIGIN+path
    def sub1(pat,val,s,fl=re.S,req=True):
        new,n=re.subn(pat,lambda m:(m.group(1)+val+m.group(2)) if m.groups() else val,s,count=1,flags=fl)
        if req: assert n==1, "replace failed: "+pat[:40]+" in "+path
        return new
    html=sub1(r"<title>.*?</title>", "<title>"+title+"</title>", html)
    html=sub1(r'(<meta name="description" content=")[^"]*(")', desc, html, fl=0)
    html=sub1(r'(<link rel="canonical" href=")[^"]*(")', canon, html, fl=0)
    html=re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m:m.group(1)+canon+m.group(2), html, count=1)
    html=re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m:m.group(1)+title+m.group(2), html, count=1)
    html=re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m:m.group(1)+desc+m.group(2), html, count=1)
    html=sub1(r"(<h1[^>]*>).*?(</h1>)", h1, html)
    html=sub1(r'<section class="content-section">.*?(?=<section class="cta-banner)', secs, html)
    # swap residual template-city mentions (breadcrumb, cta-banner) to this page's city
    if city!="Garner": html=html.replace("Garner", city)
    assert "nav-logo" in html and h1 in html, "post-build sanity failed: "+path
    return html.encode("utf-8")

PAGES=[]
PAGES.append(("/commercial-pressure-washing.html",
  "Commercial Pressure Washing in Raleigh, NC | Green Eagle",
  "Commercial pressure washing & soft washing for Raleigh-area businesses: storefronts, parking lots, dumpster pads, building exteriors. Licensed, insured. (919) 951-9225.",
  "Commercial Pressure Washing in Raleigh, NC","Raleigh",
  sections(dict(
   introH2="Commercial Pressure Washing Across Raleigh & the Triangle",
   introP="<p>A clean exterior is the first thing your customers notice. Green Eagle helps Raleigh businesses, property managers, and facility teams keep storefronts, sidewalks, parking areas, and building exteriors looking sharp and safe year-round.</p>",
   svcIntro="One crew for every commercial surface, from glass-front retail to back-of-house concrete:",
   localH2="Trusted by Triangle Businesses",
   localP="<p>We serve commercial clients throughout Raleigh, Cary, Apex, Garner, Holly Springs, Fuquay-Varina, Wake Forest, and the surrounding Wake County area, including retail centers, restaurants, office parks, HOA communities, and warehouses. Ask about recurring service agreements with documented before-and-after photos.</p>"))))

NICHE=[
 ("/parking-lot-pressure-washing-raleigh-nc.html","Parking Lot Pressure Washing in Raleigh, NC | Green Eagle",
  "Parking lot & garage pressure washing in Raleigh, NC. Remove oil, gum, rust & tire marks. After-hours service, licensed & insured. (919) 951-9225.",
  "Parking Lot Pressure Washing in Raleigh, NC","Raleigh",
  dict(introH2="Restore Your Parking Lot's Curb Appeal",
   introP="<p>Your parking lot is the first and last thing customers see. Oil drips, gum, rust, and red-clay buildup make even a well-run business look neglected. Green Eagle uses commercial surface cleaners and hot-water pressure washing to restore lots, decks, and garages across Raleigh, working overnight so your lot stays open during business hours.</p>",
   svcIntro="Full exterior care for the property around your lot, too:",
   localH2="Parking Lot Cleaning Across Raleigh",
   localP="<p>From North Hills retail to Capital Boulevard commercial corridors, we pre-treat oil and grease, surface-clean the concrete or asphalt, and post-treat stubborn stains so results last. Pair lot cleaning with sidewalk, dumpster pad, and storefront service in one efficient visit.</p>")),
 ("/restaurant-pressure-washing-raleigh-nc.html","Restaurant Pressure Washing in Raleigh, NC | Green Eagle",
  "Restaurant pressure washing in Raleigh, NC: sidewalks, patios, dumpster pads & grease removal. Health-ready, curb-appeal clean. Licensed, insured. (919) 951-9225.",
  "Restaurant Pressure Washing in Raleigh, NC","Raleigh",
  dict(introH2="Guest-Ready Cleaning for Restaurants",
   introP="<p>Restaurants live on first impressions and cleanliness. Grease-stained sidewalks, dirty patios, and smelly dumpster areas turn customers away and raise health concerns. Green Eagle keeps Raleigh restaurants spotless with degreasing and sanitizing pressure washing, before opening or after close so service is never disrupted.</p>",
   svcIntro="A full front-of-house and back-of-house cleaning program:",
   localH2="Built for Raleigh's Restaurant Scene",
   localP="<p>From Glenwood South and downtown to North Hills and the suburbs, we focus on the high-grease, high-traffic zones inspectors and customers notice: sidewalks, patios, drive-thrus, grease-trap areas, and dumpster corrals. Recurring service keeps odors and pests down and curb appeal up.</p>")),
 ("/warehouse-pressure-washing-raleigh-nc.html","Warehouse Pressure Washing in Raleigh, NC | Green Eagle",
  "Warehouse & industrial pressure washing in Raleigh, NC: loading docks, concrete floors, building exteriors & equipment pads. Licensed, insured. (919) 951-9225.",
  "Warehouse & Industrial Pressure Washing in Raleigh, NC","Raleigh",
  dict(introH2="Heavy-Duty Cleaning for Warehouses",
   introP="<p>Warehouses and industrial facilities take a beating: forklift traffic, oil and hydraulic fluid, dust, and weathered exteriors. Green Eagle provides heavy-duty pressure washing and soft washing for warehouses, distribution centers, and industrial properties across Raleigh and Wake County, scheduled around shifts and shipping windows.</p>",
   svcIntro="Industrial-grade cleaning for the surfaces that take the most abuse:",
   localH2="Industrial Cleaning Done Right",
   localP="<p>We degrease and clean loading docks, dock levelers, equipment and dumpster pads, interior and exterior concrete, and metal or masonry building exteriors. Soft washing safely removes algae and oxidation from tall facades. Property managers across the Triangle rely on us for documented, recurring service.</p>")),
]
for path,title,desc,h1,city,d in NICHE:
    PAGES.append((path,title,desc,h1,city,sections(d)))

CITY_COMM=[("Apex","apex"),("Cary","cary"),("Garner","garner"),("Holly Springs","holly-springs"),("Fuquay-Varina","fuquay-varina"),("Wake Forest","wake-forest")]
for name,slug in CITY_COMM:
    d=dict(introH2="Commercial Pressure Washing for "+name+" Businesses",
     introP="<p>"+name+" businesses count on clean, welcoming exteriors to win customers and pass inspections. Green Eagle provides commercial pressure washing and soft washing for retail, restaurants, offices, and industrial properties throughout "+name+" and the surrounding Wake County area, scheduled around your operating hours.</p>",
     svcIntro="Every commercial surface at your "+name+" property, handled by one trusted local crew:",
     localH2="Local Commercial Cleaning in "+name,
     localP="<p>As a locally based company, we know "+name+" and the Triangle. We keep storefronts, common areas, sidewalks, parking lots, and dumpster pads consistently clean and safe, from a single location to a portfolio of properties, with photos for your records.</p>")
    PAGES.append(("/commercial-pressure-washing-"+slug+"-nc.html",
      "Commercial Pressure Washing in "+name+", NC | Green Eagle",
      "Commercial pressure washing for "+name+", NC businesses: storefronts, parking lots, dumpster pads & sidewalks. Licensed & insured. Free quote: (919) 951-9225.",
      "Commercial Pressure Washing in "+name+", NC", name, sections(d)))

for path,title,desc,h1,city,secs in PAGES:
    new_files[path]=build_commercial(path,title,desc,h1,city,secs)
print("commercial pages cloned from template:",len(PAGES))

# ---------- OUR WORK: aggregate all ~290 cards, real photo thumbs, unhide ----------
MED="https://static.wixstatic.com/media/"
IMG={"house":MED+"c78053_b361d54e841a4a87a54c5fbd152053d3~mv2.jpg",
 "concrete":MED+"c78053_bd698826b2074ae8ad990b4c4347576f~mv2.jpg",
 "deck":MED+"c78053_28d3254d5b43408b81efa7fa0b32e851~mv2.jpg",
 "roof":MED+"c78053_94c0b7af422b480a81f4f8725a213b52~mv2.jpg",
 "commercial":MED+"c78053_6e03daacee7543bfb01fa083766104f4~mv2.jpg",
 "default":MED+"c78053_02ecf2215dfc4e908e25d074dfd71fcb~mv2.jpg"}
def pick(href):
    h=href.lower()
    if "roof" in h: return IMG["roof"]
    if any(k in h for k in ["concrete","driveway","sidewalk","patio","paver","surface"]): return IMG["concrete"]
    if any(k in h for k in ["deck","fence","wood"]): return IMG["deck"]
    if any(k in h for k in ["commercial","hoa","business","storefront","vendor","real-estate","listing","retail"]): return IMG["commercial"]
    if any(k in h for k in ["house","home","siding","soft","vinyl","wash","gutter","window"]): return IMG["house"]
    return IMG["default"]

CARD_RE=re.compile(r'<div class="work-card [^"]*"[^>]*>.*?</a>\s*</div>\s*</div>', re.S)
HREF_RE=re.compile(r'href="([^"]+)"')
THUMB_RE=re.compile(r"background-image:url\('/assets/thumbnails/[^']+'\)")
def fix_card(block):
    m=HREF_RE.search(block); href=m.group(1) if m else ""
    photo=pick(href)
    if THUMB_RE.search(block):
        block=THUMB_RE.sub("background-image:url('"+photo+"')", block, count=1)
    elif "background-image" not in block:
        block=block.replace('<div class="work-card-thumb"','<div class="work-card-thumb" style="background-image:url(\''+photo+'\')"',1)
    return block, (href.split("?")[0])

pages_ow=["/pages/our-work.html"]+["/pages/our-work-%d.html"%i for i in range(2,24)]
def getp(u):
    try: return (u, fetch_text(u))
    except Exception: return (u,"")
raw_by={}
with ThreadPoolExecutor(max_workers=8) as ex:
    for u,txt in ex.map(getp, pages_ow): raw_by[u]=txt

seen=set(); all_cards=[]
for u in pages_ow:
    for block in CARD_RE.findall(raw_by.get(u,"")):
        fixed,key=fix_card(block)
        if key and key in seen: continue
        if key: seen.add(key)
        all_cards.append(fixed)
ALL_CARDS="".join(all_cards)
assert len(all_cards)>=200, "only %d cards aggregated (abort)" % len(all_cards)

css='<style id="ge-fix">.reveal{opacity:1 !important;transform:none !important}.work-card-thumb{background-size:cover;background-position:center}</style>'
main=raw_by["/pages/our-work.html"]
new_main,n=re.subn(r'(<div class="[^"]*work-grid[^"]*"[^>]*>)', r'\1__GECARDS__', main, count=1)
assert n==1, "grid open tag not found"
new_main=CARD_RE.sub('', new_main)
new_main=new_main.replace('__GECARDS__', ALL_CARDS, 1)
assert '__GECARDS__' not in new_main and 'work-card reveal' in new_main, "card insert failed"
new_main=re.sub(r'<(div|nav|ul)[^>]*class="[^"]*pagination[^"]*"[^>]*>.*?</\1>', '', new_main, flags=re.S)
assert "</head>" in new_main; new_main=new_main.replace("</head>", css+"</head>", 1)
new_files["/pages/our-work.html"]=new_main.encode("utf-8")
print("our-work main: aggregated %d unique cards" % len(all_cards))

fixedpg=0
for i in range(2,24):
    u="/pages/our-work-%d.html"%i; t=raw_by.get(u,"")
    if not t: continue
    t=CARD_RE.sub(lambda mm: fix_card(mm.group(0))[0], t)
    if "</head>" in t: t=t.replace("</head>", css+"</head>", 1)
    new_files[u]=t.encode("utf-8"); fixedpg+=1
print("paginated our-work pages fixed+thumbed:", fixedpg)

# ---------- CONFIG: preserve live redirects, drop commercial shadows, add privacy ----------
redirects=config.get("redirects") or []
blocked=set()
for p in new_files:
    if any(p.startswith(x) for x in ("/commercial-pressure-washing","/parking-lot","/restaurant-","/warehouse-")):
        blocked.add(p)
        if p.endswith(".html"): blocked.add(p[:-5])
redirects=[r for r in redirects if (r.get("glob") or r.get("regex")) not in blocked]
keys={(r.get("glob") or r.get("regex")) for r in redirects}
if "/privacy-policy" not in keys:
    redirects.append({"glob":"/privacy-policy","location":"/pages/privacy","statusCode":301})
config["redirects"]=redirects; config["cleanUrls"]=True
print("config: redirects=%d cleanUrls=True" % len(redirects))

# ---------- DEPLOY (reuse all existing hashes) ----------
content_by_hash={}
for path,data in new_files.items():
    gz=gzip.compress(data,9); h=hashlib.sha256(gz).hexdigest(); files[path]=h; content_by_hash[h]=gz
assert len(files)>=orig_count, "file count dropped"
print("manifest: orig=%d final=%d changed/added=%d" % (orig_count,len(files),len(new_files)))
nv=api("POST",BASE+"/sites/"+SITE+"/versions",{"config":config}); nvname=nv["name"]
pf=api("POST",BASE+"/"+nvname+":populateFiles",{"files":files})
need=pf.get("uploadRequiredHashes") or []; up=pf.get("uploadUrl")
unknown=[h for h in need if h not in content_by_hash]
assert not unknown, "abort: server wants %d unknown hashes" % len(unknown)
for h in need: api("POST",up+"/"+h,content_by_hash[h],ctype="application/octet-stream")
api("PATCH",BASE+"/"+nvname+"?update_mask=status",{"status":"FINALIZED"})
api("POST",BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(nvname,safe="/"))
print("RELEASED. uploaded=%d" % len(need))

# ---------- VERIFY + ROLLBACK ----------
def st(p):
    for _ in range(3):
        s=live_status(p)
        if s==200: return 200
        time.sleep(2)
    return s
time.sleep(6)
garner=""; ow=""
try: garner=fetch_text("/commercial-pressure-washing-garner-nc.html")
except Exception as e: garner="ERR"
try: ow=fetch_text("/pages/our-work.html")
except Exception as e: ow="ERR"
checks={
 "commercial_has_logo": "nav-logo" in garner,
 "commercial_h1": "Commercial Pressure Washing in Garner" in garner,
 "ourwork_unhidden": "ge-fix" in ow,
 "ourwork_photos": "static.wixstatic.com" in ow,
 "ourwork_cardcount_ok": ow.count("work-card ")>=200,
}
existing={p:st(p) for p in ["/index.html","/pages/about.html","/pages/city-quote-pages-raleigh.html","/blog/","/pages/our-work.html","/commercial-pressure-washing-garner-nc.html"]}
print("CONTENT CHECKS:", json.dumps(checks))
print("STATUS:", json.dumps(existing))
wipe=any(existing.get(p)!=200 for p in ["/index.html","/pages/about.html","/pages/city-quote-pages-raleigh.html","/blog/"])
contentbad = not (checks["commercial_has_logo"] and checks["commercial_h1"] and checks["ourwork_unhidden"] and checks["ourwork_cardcount_ok"])
if wipe or contentbad:
    print("!! VERIFY FAILED -> ROLLING BACK")
    api("POST",BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(curver,safe="/"))
    print("ROLLED BACK to", curver.split("/")[-1]); sys.exit(1)
print("SUCCESS v2: commercial pages match theme + Our Work shows %d articles with photo thumbnails." % len(all_cards))
