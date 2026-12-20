"""Search APIS catalogue records (papyri/idp.data/APIS) — many describe UNPUBLISHED papyri — for
Christian / Jewish / Jesus-related descriptions or transcribed words.
usage: python3 -I tools/search_apis.py <idp.data/APIS> <out.jsonl>"""
import json, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import hits

T = "{http://www.tei-c.org/ns/1.0}"
src, out = sys.argv[1], sys.argv[2]
EN = re.compile(r"\b(jesus|christ\w*|chrest\w*|nazar\w*|galil\w*|pilat\w*|messiah|jew\w*|judae\w*|hebrew|nomina sacra|nomen sacrum|biblical|gospel|apostle|church|bishop|deacon|presbyter|monk|monaster\w*|psalm|septuagint|amulet|magic\w*)\b", re.I)

def year(s):
    m = re.match(r"(-?\d+)", s or "")
    return int(m.group(1)) if m else None

n = kept = 0
with open(out, "w") as fo:
    for dp, _, fs in os.walk(src):
        for fn in fs:
            if not fn.endswith(".xml"):
                continue
            try:
                r = ET.parse(os.path.join(dp, fn)).getroot()
            except ET.ParseError:
                continue
            n += 1
            full = " ".join(" ".join(r.itertext()).split())
            ys = [year(d.get(a)) for d in r.iter(T + "origDate") for a in ("notBefore", "notAfter", "when")]
            ys = [y for y in ys if y is not None]
            datetxt = " ".join(" ".join(" ".join(d.itertext()).split()) for d in r.iter(T + "origDate"))
            pub = [" ".join(b.itertext()).strip() for b in r.iter(T + "bibl")]
            en = sorted({m.group(1).lower() for m in EN.finditer(full)})
            gk = hits(full)
            if en or gk:
                kept += 1
                fo.write(json.dumps(dict(id=fn[:-4], notBefore=min(ys) if ys else None, notAfter=max(ys) if ys else None,
                                         date=datetxt, en=en, greek=gk, published=pub[:3], text=full[:1500]),
                                    ensure_ascii=False) + "\n")
print(f"{n} APIS records, {kept} with terms", file=sys.stderr)
