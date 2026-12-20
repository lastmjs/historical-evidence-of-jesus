# EDCS (Clauss-Slaby): Latin inscriptions, including Pompeii and Herculaneum graffiti (CIL IV)

- **Dataset:** SDAM cleaned EDCS JSON, `EDCS_text_cleaned_2022-09-12.json` ([Zenodo 7072337](https://zenodo.org/records/7072337)), 537,262 records. Downloaded 2026-12-20; not committed (465 MB).
- **Search:** `python3 -I tools/search_edcs.py data/edcs/EDCS_text_cleaned_2022-09-12.json results/edcs-hits-to150.jsonl 150`.
- **Dating:** this export has **no date fields**, so every record was searched. CIL IV (Pompeii and Herculaneum) is dated by the eruption of AD 79 and was examined in full.
- **Raw hits:** [`edcs-hits-to150.jsonl`](edcs-hits-to150.jsonl), 1,287 records.

## Pompeii / Herculaneum (CIL IV, all before AD 79)

There are 8 hits:
- **CIL IV 679**: *Bovios audi(t) Christianos s(a)evos o[s]ores*. This is the famous charcoal graffito, now lost, and the reading is a reconstruction. Known; see Cook, *NTS* 2023, and Wayment & Grey, *JJMJS* 2015.
- **CIL IV 1233, 2457, 3030, 3340.59, 3987, 5023, 9564**: *Chrestus* / *Chreste* / *Chrestalio* as personal names. For example, 2457: "Methe … loves *Chrestus* with all her heart." Not references to Christ.

No other CIL IV text matches any Jesus-, Christ-, Nazareth-, Galilee- or Pilate- term.

## Rest of the Latin West

- **The other 1,279 hits are almost all late-antique and medieval Christian inscriptions.** They use *in pace*, *famulus Christi*, *IHS*, and *Iesus Nazarenus rex Iudaeorum* on Visigothic and medieval Spanish crosses.
- **Pilatus as an ordinary Roman cognomen:**
  - CIL XI 4396: a *Pilatus*, quattuorvir quinquennalis at Ameria in Umbria.
  - EDCS-46400719 (Narbonne, *CAG* 11.1 p. 392): the stamp-like text *Pilat() / Crest(i) Secund(i)*. "Pilatus" and "Chrestus" on one object is a coincidence of two common names. **Not** a reference, and it is undated.
- **Ex-pilatos ("plundered")** in the Carthage curse tablet DefTab 248. Not a name.
- **The Caesarea Pilate stone** (also in EDH and IIP).

## Baseline: Chrestus / Christos as a personal name

Across EDH, EDCS and the papyri, *Chrestus / Chreste / Χρῆστος* is a common slave and freedman name in the 1st century. *Christos* spelled with iota also occurs as a pagan personal name: Ti. Claudius Χρῖστος on a sarcophagus at Nicopolis in Epirus (AE 2002, 1299; AD 101–130), and the high priest Gn. Papeirius Christos at Nicopolis ad Istrum.

This matters for every claimed early "Christ" hit, such as the Alexandria "dia Chrestou" bowl or Suetonius' *Chresto*. The default reading of an isolated Chrestos/Christos is a person of that name.
