#!/usr/bin/env python3
"""Discover DTAA treaty/protocol PDF links on incometaxindia.gov.in (read-only; strict TLS; no downloads of PDFs).
Writes JSON to argv[1]. Uses default certificate verification."""
import json, re, sys, time, urllib.request, urllib.error, html
BASE = "https://www.incometaxindia.gov.in"
UA = {"User-Agent": "Mozilla/5.0 (Exhibit law collector; official public documents)"}
COUNTRIES = sys.argv[2].split(",") if len(sys.argv) > 2 else ["mauritius","singapore","usa","uk","uae","netherlands","japan","germany","france","cyprus"]
out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pages": [], "api": []}
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, u, ""
    except Exception as e:
        return None, u, repr(e)[:200]
def links(body):
    found = set()
    for h in re.findall(r'(?:href|src|data-url)=["\']([^"\']+)["\']', body) + re.findall(r'(/documents/[^\s"\'<>\\]+)', body):
        h = html.unescape(h)
        if ".pdf" in h.lower() or "/documents/" in h:
            found.add(h if h.startswith("http") else BASE + h)
    return sorted(found)
pages = [BASE + "/dtaa"]
for c in COUNTRIES:
    pages += [f"{BASE}/w/{c}-comprehensive-agreements-1", f"{BASE}/w/{c}-comprehensive-agreements"]
for u in pages:
    st, fu, body = get(u)
    out["pages"].append({"url": u, "status": st, "final_url": fu, "links": links(body) if st == 200 else [], "error": body if st is None else None})
    time.sleep(2)
for u in [BASE + "/o/headless-delivery/v1.0/document-folders/42998/documents?pageSize=500",
          BASE + "/o/headless-delivery/v1.0/sites/20117/documents?search=Comprehensive-Agreements&pageSize=500"]:
    st, fu, body = get(u)
    items = []
    if st == 200:
        try:
            items = [{"title": i.get("title"), "contentUrl": BASE + i["contentUrl"] if i.get("contentUrl","").startswith("/") else i.get("contentUrl"), "dateModified": i.get("dateModified")} for i in json.loads(body).get("items", [])]
        except Exception as e:
            items = [{"parse_error": repr(e)[:200]}]
    out["api"].append({"url": u, "status": st, "items": items})
json.dump(out, open(sys.argv[1], "w"), indent=2)
print(json.dumps({p["url"]: [p["status"], len(p["links"])] for p in out["pages"]}, indent=1))
print([(a["url"], a["status"], len(a["items"])) for a in out["api"]])
