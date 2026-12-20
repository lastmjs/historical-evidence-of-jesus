"""Fetch photos of early (<= AD 150), apparently unpublished Yale papyri listed in APIS, via Yale's IIIF service,
politely (about one request a second), and crop each photo to the papyrus.
usage: python3 -I tools/fetch_yale_images.py <apis-unpub-early-with-images.json> <outdir> [max_records]"""
import io, json, os, re, sys, time, urllib.request
from PIL import Image, ImageOps

src, outdir = sys.argv[1], sys.argv[2]
maxn = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
UA = {"User-Agent": "Mozilla/5.0 (research; historical-evidence-of-jesus)"}
os.makedirs(outdir, exist_ok=True)
done_path = os.path.join(outdir, "index.jsonl")
done = set()
if os.path.exists(done_path):
    for l in open(done_path):
        j = json.loads(l)
        if "error" not in j:
            done.add(j["id"])

def get(url, binary=False):
    for i in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90)
            data = r.read()
            return (data if binary else data.decode("utf-8", "replace")), r.geturl()
        except Exception as e:
            err = e
            time.sleep(3 * (i + 1))
    raise err

def crop(img):
    g = ImageOps.grayscale(img).point(lambda p: 255 if p < 200 else 0)  # dark = papyrus/ink
    # ignore the top label strip
    w, h = g.size
    box = g.crop((0, int(h * 0.15), w, h)).getbbox()
    if not box:
        return img
    x0, y0, x1, y1 = box
    y0 += int(h * 0.15); y1 += int(h * 0.15)
    pad = 20
    return img.crop((max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad)))

recs = [r for r in json.load(open(src)) if r["id"].startswith("yale.")]
n = 0
with open(done_path, "a") as idx:
    for r in recs:
        if r["id"] in done:
            continue
        if n >= maxn:
            break
        n += 1
        try:
            h = r["imgs"][0].split("hdl.handle.net/")[-1]
            final = get("https://hdl.handle.net/api/handles/" + h)[0]
            m = re.search(r"catalog/(\d+)", final)
            if not m:
                idx.write(json.dumps(dict(id=r["id"], error="no catalog id", final=final)) + "\n"); continue
            oid = m.group(1)
            man = json.loads(get(f"https://collections.library.yale.edu/manifests/{oid}")[0]); time.sleep(1)
            files = []
            for k, canvas in enumerate(man.get("items", [])):
                try:
                    svc = canvas["items"][0]["items"][0]["body"]["service"][0]
                    iid = svc.get("id") or svc.get("@id")
                except (KeyError, IndexError):
                    continue
                data = get(f"{iid}/full/2000,/0/default.jpg", binary=True)[0]; time.sleep(1)
                img = crop(Image.open(io.BytesIO(data)).convert("RGB"))
                fn = f"{r['id']}_{k}.jpg"
                img.save(os.path.join(outdir, fn), quality=88)
                files.append(fn)
            abstract = ""
            for md in man.get("metadata", []):
                if "Abstract" in json.dumps(md.get("label")):
                    abstract = " ".join(sum(md["value"].values(), []))
            idx.write(json.dumps(dict(id=r["id"], oid=oid, nb=r["nb"], na=r["na"], label=man.get("label"),
                                      abstract=abstract, files=files), ensure_ascii=False) + "\n")
            idx.flush()
        except Exception as e:
            idx.write(json.dumps(dict(id=r["id"], error=str(e))) + "\n")
print(f"fetched {n}", file=sys.stderr)
