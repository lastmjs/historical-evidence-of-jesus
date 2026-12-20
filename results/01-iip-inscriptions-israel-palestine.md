# Inscriptions of Israel/Palestine (Brown IIP), texts dated to AD 150 or earlier

- **Dataset:** [Brown-University-Library/iip-texts](https://github.com/Brown-University-Library/iip-texts), `epidoc-files/`, 5,536 EpiDoc records, cloned 2026-12-20.
- **Search:** `python3 -I tools/search_iip.py data/iip-texts/epidoc-files results/iip-hits-to150.jsonl 150` — keeps every record whose `notBefore` is ≤ AD 150 (or undated) and whose transcription matches a term in [`tools/terms.py`](../tools/terms.py), or whose English translation contains Jesus / Christ / Nazare- / Pilate / Messiah / Yeshua.
- **Raw hits:** [`iip-hits-to150.jsonl`](iip-hits-to150.jsonl) — 60 records.

## Result

**No new mention.** Every hit falls into one of four groups, and none is unknown to scholarship.

### 1. Ossuaries and epitaphs naming someone called Yeshua / Iesous (before AD 70–135)

| IIP | Text | Who |
|---|---|---|
| jeru0005 | ישו / ישוע בר יהוסף "Yeshu; Yeshua son of Yehosef" | Talpiot tomb (1980) ossuary — the "Jesus family tomb" claim; rejected by most |
| jeru0199, jeru0542, jeru0548 | ישוע בר יהוסף "Yeshua son of Yehosef" | Other ossuaries with the same name pair (jeru0548 is Sukenik's 1926/31 ossuary, written ישו then ישוע). Statistical point: the pair is common |
| jeru0033, jeru0069, jeru0070, jeru0207, jeru0476, jeru0519 | Ἰησοῦς … | Greek ossuaries: "Jesus son of Judas", "Jesus Aloth", "Jesus, of Jesus, son of Jesus" (Tomb of Jason) etc. |
| jeru0400 | + Ἰεσοῦς Ἰεσοῦς (Mount of Olives) | The cross-mark ossuaries discussed since Sukenik 1947 / Bagatti–Milik 1958; the "+" is usually read as a mason's mark or *taw* |
| jeru0057, jeru0073, jeru0197, jeru0386, jeru0549, jeru0081, jeru0037, jeru0415 | Yeshua / Yehoshua as father or son | ordinary name |
| jeru0300 | "Miriam daughter of Yeshua son of Caiaphas, priests of Ma'aziah" | published 2011 (Zissu & Goren); a granddaughter of a Caiaphas — the high-priestly family, not of Jesus |
| akld0005 | ישועה / Ἰεσούα (Akeldama) | name |
| masa0414, masa0420, masa0457, masa0613 | Yeshua on Masada ostraca (AD 66–73) | personal names in jar/ration lists |

These are what the name looks like when it is just a name: with a patronym, on a family's bone box. None carries any of the markers that would point to Jesus of Nazareth (Nazarene/Nazareth, Christos/Messiah, a brother James with a father Joseph, crucifixion, Galilee).

### 2. Pontius Pilate
- caes0043 — the Caesarea "Pilate Stone" (known since 1961).
- hero0005 — Πιλάτου on the copper-alloy ring from Herodium (published 2018). Both known; neither names Jesus.

### 3. False positives
- caes0159 χρηστέ "good man" — the ordinary epitaph adjective.
- Nabataean and Sinai names in חרישו / אוישו (Harishu, Owaishu) — substring matches on ישו.
- mger0020 (Mount Gerizim, 4th–1st c. BC) — a Yeshua among dedicants, before his birth.

### 4. Christian inscriptions with wide date ranges
caes0446, caes0660–0670, sina0127–0268, khma0001, khis0081, khis0086, tyre0001: the database gives them ranges like "AD 30–599" or "1–638". They are Byzantine (nomina sacra with crosses, "Christ conquers", Alpha–Omega). Not early.

## What this rules out, and what it does not

The IIP is a corpus of **already published** inscriptions, so it could only yield a new identification, not a new text. It has none. The next places where a genuinely unread text could exist are ones where much is unpublished or unread: documentary papyri (searched next), the Herculaneum scrolls, and graffiti.
