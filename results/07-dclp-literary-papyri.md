# DCLP: literary, subliterary, magical and Christian papyri, dated to AD 200 or earlier

- **Dataset:** `papyri/idp.data/DCLP`, 14,849 EpiDoc files.
- **Search:** `python3 -I tools/search_epidoc.py data/idp.data/DCLP results/dclp-hits-to200.jsonl 200`.
- **Raw hits:** [`dclp-hits-to200.jsonl`](dclp-hits-to200.jsonl), 117 hits.

**No new mention.** The real references are all well-known Christian manuscripts:

| TM | Date | Text |
|---|---|---|
| 61624 | c. 125–175 | 𝔓52 (P.Ryl. 3.457), John 18, with Pilate |
| 62838 | 151–300 | P.Oxy. 1.1, Gospel of Thomas |
| 140276 | 175–225 | gospel fragment, an exorcism story |
| 112358 | 3rd c. | John 1 (Elijah, "the prophet") |
| 63986 | 3rd c. | prayer ending Ἰησοῦ Χρηστοῦ: the Chrestos spelling inside a Christian text |
| 64255 | 3rd c. | Christian prayer from Hermopolis |

Everything else is a false positive:
- medical περίχριστος / διάχριστον ("ointment");
- Philodemus' εὐχρηστία in the Herculaneum papyri (*On Poems*, *On Music*);
- καὶ ἀφ- read as "kaiaph-".
