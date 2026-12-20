# Greek and Latin literature (Perseus canonical-greekLit, canonical-latinLit, First1KGreek)

- **Datasets:** [PerseusDL/canonical-greekLit](https://github.com/PerseusDL/canonical-greekLit), [PerseusDL/canonical-latinLit](https://github.com/PerseusDL/canonical-latinLit) and [OpenGreekAndLatin/First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek). That is 3,325 TEI files (some are English translations), cloned 2026-12-20.
- **Search:** `python3 -I tools/search_literary.py data/<corpus> data/lit-<corpus>.jsonl`. The raw hit files are kept locally only, because they are large: 48k hits, mostly Christian authors and the Septuagint.
- **Method:** Christian authors, the Septuagint (where Ἰησοῦς means Joshua) and Josephus (already well known) were set aside. Every hit in the **non-Christian** authors was then read in context.

## Result

**No new mention.** In non-Christian authors writing before about AD 200, the only real references are the ones in [`../known/`](../known/):

| Author | Passage | Status |
|---|---|---|
| Tacitus | *Ann.* 15.44 *Christianos … Christus … Pontium Pilatum* | known |
| Suetonius | *Claud.* 25.4 *Chresto*; *Nero* 16.2 *Christiani* | known |
| Pliny the Younger | *Ep.* 10.96–97 | known |
| Lucian | *Peregr.* 11–13, 16; *Alex.* 25, 38 (Christians) | known |
| Marcus Aurelius | 11.3 ὡς οἱ Χριστιανοί | known; often called a gloss |
| Galen | Μωυσοῦ καὶ Χριστοῦ διατριβή ("the school of Moses and Christ") | known |
| Philo | *Legatio* 299–305 (Pilate, the shields) | known, does not mention Jesus |

Everything else is a false positive or a later addition:
- **False positives:**
  - ἐπίχριστος / περίχριστος / διάχριστος: medical "rubbed-on" preparations in Galen, Dioscorides, Strabo and Aretaeus.
  - εὐχρηστία / ἀχρηστία, "usefulness" (in more than 15 authors).
  - *Chrestus* / *Chreste*: personal names in Martial and Pliny the Elder; Pliny's *panchrestos*.
  - *(ex)pilatus / depilatus*: Latin "robbed", "plucked".
- **Later Christian additions inside pagan texts:**
  - a Byzantine scribe's prayer Χριστὲ προηγοῦ in a manuscript of Nicomachus;
  - a scribe's prayer ὦ Χριστέ μου βοήθει in the margin of a Babrius manuscript;
  - "before the coming of Christ" in the Byzantine *Hero* tradition;
  - Χριστὲ Ἰησοῦ in the late magical *Cyranides*.

## Gap to close

The term list did not include Γαλιλαῖ-. Epictetus 4.7.6 ("the Galileans") and Julian's usage show that Christians could be called *Galileans*. The term has been added for later runs.
