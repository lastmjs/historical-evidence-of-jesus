"""Search the Duke Databank of Documentary Papyri (papyri/idp.data) for Jesus-related terms,
dated by the HGV metadata.  usage: python3 -I tools/search_papyri.py <idp.data> <out.jsonl> <maxNotBefore>"""
import json, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import hits

T = "{http://www.tei-c.org/ns/1.0}"
root_dir, out, maxnb = sys.argv[1], sys.argv[2], int(sys.argv[3])

def year(s):
    m = re.match(r"(-?\d+)", s or "")
    return int(m.group(1)) if m else None

# 1. HGV dates and places: hgv id -> (notBefore, notAfter, when, place, title)
hgv = {}
for dp, _, fs in os.walk(os.path.join(root_dir, "HGV_meta_EpiDoc")):
    for fn in fs:
        if not fn.endswith(".xml"):
            continue
        try:
            r = ET.parse(os.path.join(dp, fn)).getroot()
        except ET.ParseError:
            continue
        ys = []
        for d in r.iter(T + "origDate"):
            for a in ("notBefore", "notAfter", "when"):
                y = year(d.get(a))
                if y is not None:
                    ys.append(y)
        place = " ".join("".join(p.itertext()).split()) if (p := r.find(f".//{T}origPlace")) is not None else ""
        title = " ".join("".join(t.itertext()).split()) if (t := r.find(f".//{T}title")) is not None else ""
        hgv[fn[:-4]] = (min(ys) if ys else None, max(ys) if ys else None, place, title)
print(f"HGV records: {len(hgv)}", file=sys.stderr)

# 2. DDbDP texts
n = kept = undated = 0
with open(out, "w") as fo:
    for dp, _, fs in os.walk(os.path.join(root_dir, sys.argv[4] if len(sys.argv) > 4 else "DDbDP")):
        for fn in fs:
            if not fn.endswith(".xml"):
                continue
            path = os.path.join(dp, fn)
            try:
                r = ET.parse(path).getroot()
            except ET.ParseError:
                continue
            n += 1
            ids = {i.get("type"): (i.text or "").strip() for i in r.iter(T + "idno")}
            hg = [h for h in ids.get("HGV", "").split() if h]
            nb = na = None; place = title = ""
            for h in hg:
                if h in hgv:
                    a, b, place, title = hgv[h]
                    nb = a if nb is None or (a is not None and a < nb) else nb
                    na = b if na is None or (b is not None and b > na) else na
            if nb is None:
                undated += 1
            elif nb > maxnb:
                continue
            ed = [d for d in r.iter(T + "div") if d.get("type") == "edition"]
            # keep word separation: put a space at each lb
            txt = ""
            for d in ed:
                for el in d.iter():
                    if el.tag == T + "lb":
                        txt += " "
                    if el.text and el.tag not in (T + "note",):
                        txt += el.text
                    if el.tail:
                        txt += el.tail
            txt = " ".join(txt.split())
            h = hits(txt)
            if h:
                kept += 1
                fo.write(json.dumps(dict(ddb=ids.get("ddb-hybrid", fn[:-4]), hgv=hg, tm=ids.get("TM", ""),
                                         notBefore=nb, notAfter=na, place=place, title=title, hits=h,
                                         text=txt[:3000]), ensure_ascii=False) + "\n")
print(f"{n} DDbDP texts, {undated} undated, {kept} hits", file=sys.stderr)
