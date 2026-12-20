"""Search a CTS/TEI literary corpus (Perseus canonical-greekLit / canonical-latinLit, First1KGreek)
for Jesus-related terms, printing context.  usage: python3 -I tools/search_literary.py <repo> <out.jsonl>"""
import json, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from terms import norm, COMPILED

T = "{http://www.tei-c.org/ns/1.0}"
src, out = sys.argv[1], sys.argv[2]
SKIP = {"greek-iesous-any", "greek-nomina-sacra", "hebrew-mashiah", "hebrew-yeshua", "hebrew-notsri", "syriac-yeshu"}

n = kept = 0
with open(out, "w") as fo:
    for dp, _, fs in os.walk(os.path.join(src, "data")):
        for fn in sorted(fs):
            if not fn.endswith(".xml") or fn == "__cts__.xml":
                continue
            p = os.path.join(dp, fn)
            try:
                r = ET.parse(p).getroot()
            except ET.ParseError:
                continue
            n += 1
            author = " ".join("".join(a.itertext()).split()) if (a := r.find(f".//{T}titleStmt/{T}author")) is not None else ""
            title = " ".join("".join(a.itertext()).split()) if (a := r.find(f".//{T}titleStmt/{T}title")) is not None else ""
            body = r.find(f".//{T}body")
            if body is None:
                continue
            raw = " ".join("".join(t for t in body.itertext()).split())
            t = norm(raw)
            for k, rx in COMPILED:
                if k in SKIP:
                    continue
                for m in rx.finditer(t):
                    kept += 1
                    fo.write(json.dumps(dict(file=os.path.relpath(p, src), author=author, title=title, term=k,
                                             ctx=t[max(0, m.start()-200): m.end()+200]), ensure_ascii=False) + "\n")
print(f"{n} files, {kept} hits", file=sys.stderr)
