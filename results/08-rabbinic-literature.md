# Rabbinic literature (Mishnah, Tosefta, Bavli, Yerushalmi, midrash): Period 2–3 traditions

- **Dataset:** the Sefaria public export (GCS bucket `sefaria-export`, index `books.json` dated 2026-12-02). We took the Hebrew `txt` of 350 base texts: Mishnah, Tosefta (Vilna and Lieberman editions), Talmud Bavli, Talmud Yerushalmi, halakhic and aggadic midrash, plus Second Temple works in Hebrew translation. Downloaded 2026-12-20; not committed.
- **Search:** `python3 -I tools/search_rabbinic.py data/rabbinic results/rabbinic-hits.jsonl` (vowel points are stripped first). Code-names searched:
  - ישו (Yeshu)
  - (ה)נוצרי / נוצרים ("the Nazarene" / "Nazarenes")
  - בן פנדירא and its variant spellings (Ben Pandera)
  - בן סטדא (Ben Stada)
  - יעקב איש כפר סכניא / סמא (Jacob of Kefar Sekhania / Sama)
  - תלאוהו ("they hanged him")
  - אותו האיש ("that man")
  - און גליון / גליונים (evangelion, "gospels")
- **Raw hits:** [`rabbinic-hits.jsonl`](rabbinic-hits.jsonl).

## Result

**No new passage.** The Sefaria Bavli restores the censored passages (marked "הוספה מחסרונות הש"ס", "addition from the omissions of the Talmud"). Every real hit is already in the standard catalogues: J. Maier, *Jesus von Nazareth in der talmudischen Überlieferung* (1978), and P. Schäfer, *Jesus in the Talmud* (2007).

| Passage | Content |
|---|---|
| b. Sanh. 43a | "On Passover eve they hanged Yeshu… a herald went out for 40 days… because he practised sorcery and enticed Israel"; "he was close to the government"; five disciples: Mattai, Naqai, Netser, Buni, Todah |
| b. Sanh. 103a; b. Ber. 17b | "a son or disciple who burns his food in public, like Yeshu ha-Notsri" |
| b. Sanh. 67a; b. Shab. 104b (uncensored) | Ben Stada = Ben Pandera; hanged in Lod on Passover eve; "brought spells from Egypt in a cut on his flesh" |
| y. Shab. 12:4 (13d); y. Yev. 16:6; t. Shab. 11:15 | Ben Stada, the same traditions |
| t. Hul. 2:22–24; b. AZ 16b–17a, 27b; y. AZ 2:2 (40d); y. Shab. 14:4 (14d); Qoh. Rab. 1:8; 10:5 | R. Eliezer arrested for *minut*; Jacob of Kefar Sekhania, a disciple of Yeshu ha-Notsri, quoting a teaching on Mic 1:7; R. Ishmael forbids his nephew Ben Dama to be healed "in the name of Yeshu ben Pandera" |
| Qoh. Rab. 10:5 | a grandson of R. Joshua b. Levi healed by someone "of Ben Pandera's people" |
| b. Sot. 47a; b. Sanh. 107b (uncensored) | Yehoshua ben Perahiah "pushed away Yeshu ha-Notsri with both hands" (anachronistically set c. 100 BC) |
| b. Ta'an. 27b | no fasting on Sunday "because of the Notsrim" |
| b. Shab. 116a–b; t. Shab. 13:5; t. Yad. 2:13 | *gilyonim* / *aven gillayon*: books of the *minim*, the "gospel" pun; the judge and Matt 5:17 |
| Kallah Rabbati 1:16; Pesiqta Rabbati 21 | the bastard-child story and "the son of the harlot" sayings, linked with Jesus by Schäfer and earlier scholars |

**False positives:**
- נצרים "wicker" baskets (Mishnah Bikkurim 3:8 and its parallels);
- נוצרי בריתו "keepers of his covenant" (Ps 25:10);
- שישו "rejoice!" (Isa 66:10);
- בדישו "in his threshing" (Deut 25:4).

## Note

The rabbinic material has been combed for this question for more than 400 years: Christian censors, apologists, and modern scholars. A computational search confirms that list; it does not add to it. Where something could still be added is in **manuscript variants**, for example Munich 95, Florence, Yad Harav Herzog and Genizah fragments, which can name Yeshu where the printed text does not. These are searchable in the Friedberg *Hachi Garsinan* database, which requires a login. A later pass could check each known passage's variants for additional *Yeshu* readings in *other* passages.
