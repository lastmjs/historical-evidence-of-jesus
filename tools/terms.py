"""Search terms and text normalisation shared by all searches."""
import re
import unicodedata

def norm(s: str) -> str:
    """Strip accents and breathings, lower-case, unify sigma, drop editorial brackets."""
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace("ς", "σ").replace("ϲ", "σ")
    s = re.sub(r"[\[\]\(\)⟦⟧⟨⟩{}<>\.̣·;:,\-?!]", "", s)
    return s

# (label, regex over normalised text). Greek is unaccented lower-case with σ for all sigmas.
TERMS = [
    ("greek-iesous", r"\bιησο[υυ]?[σνυ]?\b|\bιησου\b|\bιησουν\b|\bιησουσ\b|\bιησοι\b"),
    ("greek-iesous-any", r"ιησ[οω]"),
    ("greek-christ", r"χρ[ιει]+στ"),
    ("greek-chrest", r"χρηστ[οουεω]"),
    ("greek-christianos", r"χρ[ιηει]+στιαν"),
    ("greek-nazar", r"ναζ[αω]ρ"),
    ("greek-pilatos", r"πιλατ"),
    ("greek-galilaios", r"γαλιλαι"),
    ("greek-kaiaphas", r"καιαφ"),
    ("greek-nomina-sacra", r"\bι[ησ]σ\b|\bι[ησ]υ\b|\bχ[ρ]?σ\b|\bχ[ρ]?υ\b"),
    ("latin-iesus", r"\bi[eh]?esu[sm]?\b|\biesu\b"),
    ("latin-christ", r"\bchrist|chrest|crest[ui]an|christian"),
    ("latin-nazar", r"nazar"),
    ("latin-pilatus", r"\bpilat"),
    ("latin-galilaeus", r"galilae"),
    ("hebrew-yeshua", r"ישוע|יהושע|ישו\b|יהושוע"),
    ("hebrew-notsri", r"נוצרי|נצרי|נצרת|נצרין"),
    ("hebrew-mashiah", r"משיח|משיחא"),
    ("syriac-yeshu", r"ܝܫܘܥ"),
]
COMPILED = [(k, re.compile(v)) for k, v in TERMS]

def hits(text: str):
    t = norm(text)
    return sorted({k for k, rx in COMPILED if rx.search(t)})
