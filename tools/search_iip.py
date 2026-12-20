"""Search the Inscriptions of Israel/Palestine (Brown IIP EpiDoc) for Jesus-related terms.
usage: python3 -I tools/search_iip.py <iip-texts/epidoc-files> <out.jsonl> [maxNotBefore]"""
import json, os, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import hits

NS = {"t": "http://www.tei-c.org/ns/1.0"}
src, out = sys.argv[1], sys.argv[2]
maxnb = int(sys.argv[3]) if len(sys.argv) > 3 else 150

def text_of(el):
    return " ".join("".join(el.itertext()).split()) if el is not None else ""

n = kept = 0
with open(out, "w") as fo:
    for fn in sorted(os.listdir(src)):
        if not fn.endswith(".xml"):
            continue
        n += 1
        try:
            root = ET.parse(os.path.join(src, fn)).getroot()
        except ET.ParseError:
            continue
        d = root.find(".//t:origDate/t:date", NS) or root.find(".//t:origin//t:date", NS)
        nb = na = None
        for dd in root.iter("{http://www.tei-c.org/ns/1.0}date"):
            if dd.get("notBefore") or dd.get("notAfter"):
                nb, na = dd.get("notBefore"), dd.get("notAfter")
                break
        try:
            nbi = int(nb) if nb else None
        except ValueError:
            nbi = None
        if nbi is not None and nbi > maxnb:
            continue
        place = text_of(root.find(".//t:origPlace", NS))
        trans = " ".join(text_of(e) for e in root.iter("{http://www.tei-c.org/ns/1.0}div")
                         if e.get("type") == "edition" and e.get("subtype") in ("transcription", "diplomatic"))
        transl = " ".join(text_of(e) for e in root.iter("{http://www.tei-c.org/ns/1.0}div") if e.get("type") == "translation")
        langs = sorted({e.get("{http://www.w3.org/XML/1998/namespace}lang") for e in root.iter() if e.get("{http://www.w3.org/XML/1998/namespace}lang")})
        h = hits(trans)
        ht = [x for x in ("jesus", "christ", "nazare", "pilate", "messiah", "yeshua") if x in transl.lower()]
        if h or ht:
            kept += 1
            fo.write(json.dumps(dict(id=fn[:-4], notBefore=nb, notAfter=na, place=place, langs=langs,
                                     hits=h, translation_hits=ht, text=trans[:600], translation=transl[:600]),
                                ensure_ascii=False) + "\n")
print(f"{n} files, {kept} hits", file=sys.stderr)
