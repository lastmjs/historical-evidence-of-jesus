# Plan

Periods are worked in order. A period's datasets are searched before moving on; anything found later that belongs to an earlier period is added back to it.

## Period 1 — his lifetime and the generation after (c. 4 BC – AD 70)

Why this period stops at 70: the fall of Jerusalem sharply changes what survives (Masada ostraca close in 73/74; Pompeii and Herculaneum close in 79 and are treated here as the end of this horizon).

| Dataset | Why it is promising | Access | Status |
|---|---|---|---|
| Documentary papyri (DDbDP via `papyri/idp.data`) with HGV dates ≤ AD 79 | ~60k documents, mostly Egypt, large Jewish population in Alexandria and the Fayum; read by papyrologists for their own questions, rarely for this one | open (GitHub, EpiDoc XML) | done — results/02, 05, 07 |
| Inscriptions of Israel/Palestine (Brown IIP) — ossuaries, Jerusalem epitaphs, Temple-era inscriptions | the one place a Jerusalem burial of a follower or relative could name him | open (GitHub, EpiDoc XML) | done — results/01 |
| Pompeii / Herculaneum graffiti (CIL IV) | the lost "Christianos" graffito (CIL IV 679) shows the genre can carry this | EDCS JSON | done — results/06 |
| Herculaneum papyri newly read (Vesuvius Challenge) | the only Roman library buried in 79 that is being read for the first time now | to check | queued |
| Greek & Latin inscriptions dated ≤ AD 79 (EDH, PHI/I.PHI, EDCS) | hundreds of thousands of texts, overwhelmingly read for other questions | EDH, EDCS open; PHI scrape-only | EDH, EDCS done — results/03, 06; PHI queued |
| Judean Desert documents & ostraca (Masada, Murabba'at, Nahal Hever) | Judean, Aramaic/Hebrew/Greek, within living memory | to check | queued |

## Period 2 — AD 70 – 150

Documentary papyri, inscriptions and graffiti dated 70–150; Greek Magical Papyri and curse tablets (the name used as a power-name); Judean Desert archives (Babatha, Bar Kokhba letters); pagan literature in Perseus / First1KGreek / Latin corpora searched for Χριστ-, Χρηστ-, Ναζ-, Ἰησ-, *Christ-*, *Chrest-*.

## Period 3 — AD 150 – 300

Same corpora, later dates; then manuscripts (Sinai palimpsests, Syriac and Coptic collections).

## Search method (all periods)

1. Pull every text whose date range overlaps the period.
2. Normalise (strip accents, lower-case, unify sigma, expand abbreviations where marked up) and search a term list: Ἰησοῦς and all case forms and nomina sacra (ΙΣ, ΙΥ, ΙΗΣ, ΧΣ, ΧΡΣ), Χριστ-/Χρηστ-/Χρειστ-, Ναζαρ-/Ναζωρ-/Ναζαρην-, Γαλιλαι-, Ἰωσήφ + Ἰησοῦς, Μαρι(α)μ + Ἰησοῦς, Πιλᾶτ-, Καϊάφ-, σταυρ-; Latin *Iesus, Christ-, Chrest-, Nazar-, Pilat-*; Hebrew/Aramaic ישוע, יהושע, ישו, נצר, משיח.
3. For each hit, read the text in full and score it: names in context (father Joseph? mother Mary? brother James?), place (Galilee, Nazareth, Jerusalem), titles (Christos, Nazarenos, teacher, crucified), date fit.
4. Write up every non-trivial hit in `results/`, including the ones that turn out to be someone else.
