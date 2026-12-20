# Epigraphic Database Heidelberg (EDH), texts dated to AD 150 or earlier

- **Dataset:** [epigraphic-database-heidelberg/data](https://github.com/epigraphic-database-heidelberg/data), `inscriptions/`: 79,201 EpiDoc files. Frozen since 2021; cloned 2026-12-20.
- **Search:** `python3 -I tools/search_epidoc.py data/edh/inscriptions results/edh-hits-to150.jsonl 150`. EDH dates are in `notBefore-custom` / `notAfter-custom`.
- **Raw hits:** [`edh-hits-to150.jsonl`](edh-hits-to150.jsonl), 104 records: 42 dated ≤ AD 150, 62 undated.

## Result

**No new mention.**

- **Chrestus / Chreste / Chrestio / Χρῆστος as a personal name** (about 25 records, mostly freedmen and freedwomen in Italy, 1st c. BC – 2nd c. AD). The name was common, which is the baseline needed to judge Suetonius' *impulsore Chresto*.
- **Χρηστέ "good one"** in Greek epitaphs: Terenouthis, Rheneia, Thessalonica.
- **Pontius Pilatus**: HD004074, the Caesarea stone (AD 26–36), known.
- **Dating errors in EDH that make late Christian texts look early.** These should not be cited as early:
  - HD048859, London pewter ingot *Spes in deo Christo / Syagri*. EDH gives AD 51–200; the editors (Tomlin & Hassall, *Britannia* 29, 1998, no. 24; AE 1998, 812) treat the Syagrius ingots as late Roman.
  - HD029078 and HD029084, Corduba epitaphs of a *famulus Christi*. EDH gives AD 1–70, but the texts are dated by the Spanish era (*era DCC…*), i.e. the 7th century.
  - HD000218, Portus verse epitaph with *Christi*. EDH gives AD 101–200; the text is a Christian verse epitaph, so later.
- The undated hits are late-antique Christian inscriptions (Crete, Africa, Pannonia, Rome).
