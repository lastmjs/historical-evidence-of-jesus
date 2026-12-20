"""Search any directory of EpiDoc files (EDH, etc.) for Jesus-related terms, filtered by origDate.
usage: python3 -I tools/search_epidoc.py <dir> <out.jsonl> <maxNotBefore>"""
import json, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import hits

T = "{http://www.tei-c.org/ns/1.0}"
src, out, maxnb = sys.argv[1], sys.argv[2], int(sys.argv[3])

def year(s):
    m = re.match(r"(-?\d+)", s or "")
    return int(m.group(1)) if m else None

def edition_text(r):
    txt = ""
    for d in r.iter(T + "div"):
        if d.get("type") != "edition":
            continue
        for el in d.iter():
            if el.tag == T + "lb" and el.get("break") != "no":
                txt += " "
            if el.text and el.tag not in (T + "note", T + "head"):
                txt += el.text
            if el.tail:
                txt += el.tail
    return " ".join(txt.split())

n = kept = 0
with open(out, "w") as fo:
    for dp, _, fs in os.walk(src):
        if "/.git" in dp:
            continue
        for fn in fs:
            if not fn.endswith(".xml"):
                continue
            try:
                r = ET.parse(os.path.join(dp, fn)).getroot()
            except ET.ParseError:
                continue
            n += 1
            ys = [year(d.get(a)) for d in r.iter(T + "origDate") for a in ("notBefore", "notAfter", "when", "notBefore-custom", "notAfter-custom")]
            ys = [y for y in ys if y is not None]
            nb, na = (min(ys), max(ys)) if ys else (None, None)
            if nb is not None and nb > maxnb:
                continue
            txt = edition_text(r)
            h = hits(txt)
            if h:
                kept += 1
                op = r.find(f".//{T}origPlace")
                place = " ".join(" ".join(op.itertext()).split()) if op is not None else ""
                fo.write(json.dumps(dict(id=fn[:-4], notBefore=nb, notAfter=na, place=place, hits=h, text=txt[:1500]),
                                    ensure_ascii=False) + "\n")
print(f"{n} files, {kept} hits", file=sys.stderr)
