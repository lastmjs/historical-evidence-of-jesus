"""Search Sefaria Hebrew text exports (txt) for rabbinic code-names of Jesus and his followers.
usage: python3 -I tools/search_rabbinic.py <dir of .txt> <out.jsonl>"""
import json, os, re, sys
src, out = sys.argv[1], sys.argv[2]
NIQQUD = re.compile(r"[֑-ׇ]")
TERMS = {
    "yeshu": r"(?<![א-ת])(?:ו|ל|ד|ב|ש)?ישו(?![א-ת])",
    "notsri": r"נוצרי|הנוצרי|נצרי(?![א-ת])|נוצרים|נצרים",
    "pandera": r"פנדירא|פנטירא|פנטרא|פנטירי|פנדרא|פנטורי|פנדירה",
    "stada": r"בן\s+סטדא|בן\s+סטדה|בן\s+סוטדא",
    "kefar-sekhania": r"כפר\s+סכני[אה]|כפר\s+סכנין|כפר\s+סמא|כפר\s+סימאי",
    "talui": r"(?<![א-ת])תלאוהו|תלאוה(?![א-ת])",
    "otho-ha-ish": r"אותו\s+(?:ה)?איש",
    "evangelion": r"און\s+גליון|עון\s+גליון|אוונגליון|גליונים",
    "bilaam-ish": r"פלוני",
}
out_f = open(out, "w")
for fn in sorted(os.listdir(src)):
    if not fn.endswith(".txt"):
        continue
    raw = open(os.path.join(src, fn), encoding="utf-8", errors="replace").read()
    title = raw.split("\n", 1)[0].strip()
    t = NIQQUD.sub("", re.sub(r"<[^>]+>", "", raw))
    for k, rx in TERMS.items():
        if k == "bilaam-ish":
            continue
        for m in re.finditer(rx, t):
            out_f.write(json.dumps(dict(file=fn, title=title, term=k, ctx=" ".join(t[max(0, m.start()-160): m.end()+160].split())), ensure_ascii=False) + "\n")
