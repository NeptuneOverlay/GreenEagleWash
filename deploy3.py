#!/usr/bin/env python3
# Green Eagle Wash deploy v3: redirect our-work-2..23 -> /pages/our-work (consolidate duplicates,
# fix the few still-hidden paginated pages) + drop them from sitemap. Surgical, reuse all hashes.
import json, gzip, hashlib, subprocess, urllib.request, urllib.parse, urllib.error, re, sys, time
SITE="green-eagle-wash"; BASE="https://firebasehosting.googleapis.com/v1beta1"; ORIGIN="https://greeneaglewash.com"
AT=subprocess.check_output(["gcloud","auth","print-access-token"]).decode().strip()
def api(m,u,d=None,ct="application/json"):
    b=None
    if d is not None: b=json.dumps(d).encode() if ct=="application/json" else d
    r=urllib.request.Request(u,data=b,method=m,headers={"Authorization":"Bearer "+AT,"Content-Type":ct})
    with urllib.request.urlopen(r,timeout=180) as x: raw=x.read(); return json.loads(raw) if raw else {}
def fetch_text(p):
    r=urllib.request.Request(ORIGIN+p,headers={"User-Agent":"ge-deploy"})
    with urllib.request.urlopen(r,timeout=60) as x: return x.read().decode("utf-8","replace")
def st(p):
    try:
        r=urllib.request.Request(ORIGIN+p,headers={"User-Agent":"ge-verify"})
        with urllib.request.urlopen(r,timeout=40) as x: return x.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return "ERR"
print("== deploy v3: consolidate paginated Our Work ==")
rel=api("GET",BASE+"/sites/"+SITE+"/releases?pageSize=1"); relv=rel["releases"][0]["version"]; curver=relv["name"]
ver=api("GET",BASE+"/"+curver); config=ver.get("config") or relv.get("config") or {}
files={}; tok=None
while True:
    u=BASE+"/"+curver+"/files?pageSize=1000"+(("&pageToken="+tok) if tok else ""); r=api("GET",u)
    for f in r.get("files",[]): files[f["path"]]=f["hash"]
    tok=r.get("nextPageToken")
    if not tok: break
orig=len(files); assert orig>300; print("existing files:",orig,"| redirects:",len(config.get("redirects") or []))
# sitemap: drop our-work-N entries
new_files={}
sm=fetch_text("/sitemap.xml")
sm2=re.sub(r'<url>\s*<loc>[^<]*our-work-\d+\.html</loc>.*?</url>\s*', '', sm, flags=re.S)
if sm2!=sm: new_files["/sitemap.xml"]=sm2.encode("utf-8")
print("sitemap our-work-N entries removed:", sm.count("our-work-")-sm2.count("our-work-"))
# config: add redirects
reds=config.get("redirects") or []
keys={(r.get("glob") or r.get("regex")) for r in reds}
added=0
for i in range(2,24):
    for g in ("/pages/our-work-%d.html"%i,"/pages/our-work-%d"%i):
        if g not in keys:
            reds.append({"glob":g,"location":"/pages/our-work","statusCode":301}); keys.add(g); added+=1
config["redirects"]=reds; config["cleanUrls"]=True
print("redirects added:",added,"-> total",len(reds))
# deploy
cbh={}
for p,d in new_files.items():
    gz=gzip.compress(d,9); h=hashlib.sha256(gz).hexdigest(); files[p]=h; cbh[h]=gz
assert len(files)>=orig
nv=api("POST",BASE+"/sites/"+SITE+"/versions",{"config":config}); nvn=nv["name"]
pf=api("POST",BASE+"/"+nvn+":populateFiles",{"files":files}); need=pf.get("uploadRequiredHashes") or []; up=pf.get("uploadUrl")
assert all(h in cbh for h in need), "unknown hash"
for h in need: api("POST",up+"/"+h,cbh[h],ct="application/octet-stream")
api("PATCH",BASE+"/"+nvn+"?update_mask=status",{"status":"FINALIZED"})
api("POST",BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(nvn,safe="/"))
print("RELEASED. uploaded=",len(need))
time.sleep(5)
res={p:st(p) for p in ["/pages/our-work-5.html","/pages/our-work-20.html","/pages/our-work","/index.html","/blog/","/pages/about.html","/commercial-pressure-washing-garner-nc.html"]}
print("VERIFY:",json.dumps(res))
crit=["/pages/our-work","/index.html","/blog/","/pages/about.html"]
if any(res.get(p)!=200 for p in crit):
    print("ROLLBACK"); api("POST",BASE+"/sites/"+SITE+"/releases?versionName="+urllib.parse.quote(curver,safe="/")); sys.exit(1)
print("SUCCESS v3: paginated Our Work pages now redirect to the main catalog.")
