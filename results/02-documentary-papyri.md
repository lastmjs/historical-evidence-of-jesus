# Documentary papyri (DDbDP + HGV dates), texts dated to AD 150 or earlier

- **Dataset:** [papyri/idp.data](https://github.com/papyri/idp.data), `DDbDP/` (67,980 EpiDoc texts) joined to `HGV_meta_EpiDoc/` (68,688 date/place records) on the HGV id. Cloned 2026-12-20.
- **Search:** `python3 -I tools/search_papyri.py data/idp.data results/papyri-hits-to150.jsonl 150`. Keeps texts whose earliest HGV date is ≤ AD 150, plus 1,726 texts with no HGV date.
- **Raw hits:** [`papyri-hits-to150.jsonl`](papyri-hits-to150.jsonl), 533 texts.

## Result

**No new mention.** Almost all of the 533 hits are false positives from the deliberately loose patterns:
- ποιήσω / ποιήσομεν contain ιησ-;
- χρυ-σός and ἥμ-ισυ, split at a line end, look like nomina sacra;
- ἐλαιοχρίστης ("oil-anointer" at the gymnasium) contains χριστ-;
- χρηστός ("good") and χρηστία ("use") match chrest-.

Every true occurrence of the name is listed below. All are published, and each names an identifiable, unrelated person.

| Text | Date | Place | Reading | Assessment |
|---|---|---|---|---|
| P.Oxy. 4.816 | 6–5 BC (HGV) | Oxyrhynchus | "…s of Isidoros and Iesous" | A Jewish **Iesous in Egypt during Jesus' infancy**. Not him: the fragment is a two-name scrap of an adult transaction, and the name was common. Interesting only next to Matt 2:13–15 |
| SB 30.17294 | 1st c. BC – 1st c. AD | unknown | accounts of a (Jewish?) association: Iosepos, Iakoub, Rebekka, Sambathion, Iesous son of Alexas | association members |
| Stud.Pal. 13 (several ostraca), O.Edfou 1.166 | 99–110 | Apollonopolis (Edfu) | "Sambathion also called Iesous son of Papios": Jewish-tax receipts | an Edfu Jew |
| O.Claud. 4.872 | 115 | Mons Claudianus | letter of Iesous to Vernas about a column | quarry worker |
| P.Babatha 5, 11, 14, 15, 17, 19, 27; P.Hever 65 | 110–132 | Maoza / En-gedi | Babatha's son Iesous, her husband Iesous son of Iesous, neighbours named Iesous | Babatha archive (Yadin, Lewis) |
| P.Mur. 89, 91, 94; SB 26.16695 | 2nd c. | Murabba'at, Nahal Se'elim | name lists: "Iesous son of Iakkobos", "Iesous son of Leou" | Bar Kokhba-era lists. "Jesus son of James" is the reverse of the gospel relationship |

Other strong-term hits, all explained:
- **T.Varie 66** (undated): an account with "λόγος Πιλάτου", Ioannes and Onnophris. Pilatus is a personal name here; the names point to the Byzantine period.
- **C.Epist.Lat. 236** (undated): Latin Christian letter, "gratia domini Iesu", with *canem Arii* ("the dog Arius"), so 4th century or later.
- **SB 22.15478** (2nd c.): account fragment with χριστος in a list of items or names, probably [ἐλαιο]χριστος or the personal name Christos. Not a reference.
- **P.Oxy. 2.242** (AD 77): προς χρηστίαν "for the use of" Sarapis.

## Caveat

Only *transcribed, published* papyri are searchable. Many thousands of fragments in Oxford, Berlin, Vienna, Florence and Michigan remain unpublished and are not open. A dated, unpublished text is where a genuinely new find would have to come from.
