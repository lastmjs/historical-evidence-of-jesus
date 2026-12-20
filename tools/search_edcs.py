"""Search the EDCS (Clauss-Slaby) cleaned JSON (SDAM, Zenodo 7072337) for Jesus-related terms.
Keeps records dated (if dated) to <= maxNotBefore, and ALL records from CIL IV (Pompeii/Herculaneum, < AD 79).
usage: python3 -I tools/search_edcs.py <EDCS.json> <out.jsonl> <maxNotBefore>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import hits

src, out, maxnb = sys.argv[1], sys.argv[2], int(sys.argv[3])
data = json.load(open(src))
print(f"{len(data)} records; keys example: {sorted(data[1].keys())}", file=sys.stderr)

def num(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None

n = kept = 0
with open(out, "w") as fo:
    for r in data:
        n += 1
        nb = num(r.get("dating_from") or r.get("dating from"))
        na = num(r.get("dating_to") or r.get("dating to"))
        pub = r.get("publication", "") or ""
        cil4 = bool(re.search(r"CIL 04,", pub))
        if nb is not None and nb > maxnb and not cil4:
            continue
        txt = " ".join(str(r.get(k, "")) for k in ("inscription", "inscription_interpretive_cleaning"))
        h = hits(txt)
        if h:
            kept += 1
            fo.write(json.dumps(dict(id=r.get("EDCS-ID"), pub=pub, province=r.get("province"), place=r.get("place"),
                                     notBefore=nb, notAfter=na, cil4=cil4, hits=h, text=r.get("inscription", "")[:1200]),
                                ensure_ascii=False) + "\n")
print(f"{n} records, {kept} hits", file=sys.stderr)
