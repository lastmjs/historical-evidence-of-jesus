"""Download one Yale photo at full resolution (IIIF) for close reading by eye; also writes a 1/4-scale preview
so that region coordinates can be measured (multiply preview coordinates by 4 for tools/crop.py).
usage: python3 -I tools/hires.py <index.jsonl> <apis id> <canvas#> <outdir>"""
import json, os, sys, urllib.request, io
from PIL import Image
idx, iid, k, outdir = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
os.makedirs(outdir, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (research; historical-evidence-of-jesus)"}
rec = [json.loads(l) for l in open(idx)]
rec = next(r for r in rec if r.get("id") == iid and "oid" in r)
man = json.load(urllib.request.urlopen(urllib.request.Request(f"https://collections.library.yale.edu/manifests/{rec['oid']}", headers=UA)))
svc = man["items"][k]["items"][0]["items"][0]["body"]["service"][0]; sid = svc.get("id") or svc.get("@id")
data = urllib.request.urlopen(urllib.request.Request(f"{sid}/full/full/0/default.jpg", headers=UA), timeout=180).read()
im = Image.open(io.BytesIO(data)).convert("RGB")
full = os.path.join(outdir, f"{iid}_{k}_full.jpg"); im.save(full, quality=95)
im.resize((im.width // 4, im.height // 4)).save(os.path.join(outdir, f"{iid}_{k}_q.jpg"), quality=90)
print(full, im.size)
