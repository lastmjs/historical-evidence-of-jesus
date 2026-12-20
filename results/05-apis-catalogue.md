# APIS catalogue records (descriptions of papyri, including unpublished ones)

- **Dataset:** `papyri/idp.data/APIS`, 38,530 catalogue records. The holding institutions include Michigan, Columbia, Berkeley, Princeton, Yale, Duke, Lund, Oxford (Cairo Museum images) and Wisconsin. Many records describe **unpublished** pieces in the cataloguer's own words.
- **Search:** `python3 -I tools/search_apis.py data/idp.data/APIS results/apis-hits.jsonl` looks for Greek terms and English description words: Jesus, Christ-, Nazar-, Galil-, Pilat-, Jew-, biblical, church, nomina sacra, amulet, magic, and similar.
- **Raw hits:** [`apis-hits.jsonl`](apis-hits.jsonl): 4,066 records with a term, of which 266 have a date overlapping AD 150 or earlier.

## Result

**No new mention.** The early-dated hits are:
- **Already published Christian books.** Chester Beatty / Michigan Pauline codex leaves (𝔓46, P.Mich.inv. 6238 etc., c. AD 200), Princeton Isaiah, and P.Mich. 18.763 (a Christian hortatory text, 2nd–3rd century).
- **Jews in Ptolemaic and Roman Egypt.** These are published Zenon-archive and Gemellus-archive documents (Somoelis, Ismaelos, a Sabbath-keeping brickmaker, Theophilus the Jew in AD 100).
- **False matches on the English word list:**
  - "Monastery of Epiphanius" is the findspot of ostraca that are themselves early.
  - "Biblical Archaeology" is an institute's name.
  - "Christos" is an editor's name (Christos Tsiparis).
  - "Christian-Jürgen" is an author's name.
- **A magical love charm** (Oxford/Cairo 1650, 2nd century). Nothing Jesus-related is recorded in its description.

APIS describes only what cataloguers chose to write down. A fragment whose catalogue entry is just "documentary text, 2nd c." could still carry the name, and only its image would show it.
