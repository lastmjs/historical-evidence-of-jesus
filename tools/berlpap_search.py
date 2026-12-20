"""Politely query the Berliner Papyrusdatenbank (berlpap.smb.museum) keyword search and list results
(inventory no., title, date, provenance, thumbnail). One request per second.
usage: python3 -I tools/berlpap_search.py <keyword> <out.jsonl>"""
import html, json, re, sys, time, urllib.parse, urllib.request

kw, out = sys.argv[1], sys.argv[2]
BASE = "https://berlpap.smb.museum/result/?"
FIELDS = ["Nummernsuche", "Inventar", "Standort", "Publikation", "Inhalt-Stichworte", "Textgattung", "Startdatum",
          "Enddatum", "Herkunft", "Bezugsorte", "Sprache", "Material", "Schriftrichtung", "Form", "Schreibweise",
          "Erwerbung", "Erwerbungsjahr", "Fundort", "Alle", "Suchtext"]

def fetch(page):
    q = {f: "" for f in FIELDS}
    q[sys.argv[3] if len(sys.argv) > 3 else "Inhalt-Stichworte"] = kw
    url = BASE + urllib.parse.urlencode(q) + (f"&page={page}" if page > 1 else "")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research; historical-evidence-of-jesus)"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")

def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())

rows, page = [], 1
while True:
    s = fetch(page)
    m = re.search(r"(\d+) Suchergebnisse", s)
    total = int(m.group(1)) if m else 0
    trs = re.findall(r'<tr[^>]*id="row\d+"[^>]*>(.*?)</tr>', s, re.S)
    for tr in trs:
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(tds) < 4:
            continue
        rec = re.search(r'href="(http[^"]*record/[^"]*)"', tr)
        img = re.search(r'src="([^"]*Thumbnail[^"]*)"', tr)
        rows.append(dict(inv=clean(tds[0]), title=clean(tds[1]), date=clean(tds[2]), place=clean(tds[3]),
                         record=html.unescape(rec.group(1)) if rec else "", thumb=img.group(1) if img else ""))
    if not trs or len(rows) >= total or page > 60:
        break
    page += 1
    time.sleep(1)
with open(out, "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{kw}: {total} results, {len(rows)} rows", file=sys.stderr)
