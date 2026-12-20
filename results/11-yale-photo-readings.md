# 11 — Reading photos of unpublished early Yale papyri, one by one

Source: APIS records for Yale (P.CtYBR) items dated by the catalogue no later than AD 150 that have photos and whose
inventory number matches no published edition in papyri.info (about 1,950 items; list built from `data/yale-early-status.json`).
Photos are fetched from Yale's IIIF server by `tools/fetch_yale_images.py`, ordered so name lists, letters and
anything described as Jewish come first.

**Method.** I look at every photo myself, individually, zooming into regions with `tools/crop.py` until each line is
either read or judged illegible. No script screens or skips images. I am looking for ΙΗΣΟΥ-, ΧΡΗΣΤ-/ΧΡΙΣΤ-,
ΝΑΖΑΡ-/ΝΑΖΩΡ-, ΓΑΛΙΛ-, ΠΙΛΑΤ-, nomina sacra (ΙΣ, ΙΥ, ΧΣ, ΧΥ with a bar above), and Jewish names in general.
My readings of documentary cursive are partial; they are screening notes, not editions.

| Item | Catalogue | What I can see | Verdict |
|---|---|---|---|
| P.CtYBR inv. 1266(A) (yale.apis.0012664100) | Account, I AD; list of names with check marks | Right column: three entries, each name + patronymic (fathers Πετ-, Ναι-/Ναμ-, Παπου-), each followed by a smaller line, probably γεωργ(ός) + figure. Left column faded, only traces. | No relevant name or sign. |
| P.CtYBR inv. 4295 (yale.apis.0042950000) | Account, Roman; date then list of names, check marks | Front: one column of ~10 line-beginnings, dots (check marks) in the left margin. First line Θ-… (probably the month Thoth = the date). Other lines begin with Egyptian/Greek name openings (Πα-, Ἀμ-/Ἁρ-, Ὀρ-, Πε-…). One line begins with a tall stroke + open λ/α-shaped letter: checked at full resolution (4085 px); the second letter is not the h-shaped cursive η, so not ΙΗΣ-. Back: blank apart from a red stain and traces. | No relevant name or sign. |
| P.CtYBR inv. 2544(A) (yale.apis.0002544100) | Account, AD 75–99; names followed by land taxes in grain | Read in 5 bands at full resolution. Register of about 20 lines: entries opened by a large loop sign, a name line (Egyptian names: Πετεσοῦχ-, Ἁρπ-/Ἁρπαῆσις(?), Σωκρ-…), then lines with (γίνονται) sums and grain figures, bracketed by braces. Left margin and a second column on the right hold only traces and a few letters. | No ΙΗΣ-, ΧΡ-, nomina sacra or Jewish names seen. |
| P.CtYBR inv. 677 (yale.apis.0006770000) | Document or literary work, Roman; property, perhaps inheritance; regular "literary" hand | Bookhand capitals, 13 lines, read in full: …σχοιν[ι-] (land measure)…, …καὶ Σαραπίωνι καθὼς πρ[…], …ἕκαστ[ον]…, …καὶ Ἀπολλωνίῳ τὸν…, …ἕκαστον αὐτῶν καὶ τὰς…, …ἐγγόνοις(?)…, …χωρὶς…. Legal/testamentary language about dividing land between Sarapion and Apollonios. Back: blank, a few ink specks. | Nothing relevant. |
| P.CtYBR inv. 4280(A) (yale.apis.0042804100) | Document, Roman | Badly abraded strip; ink survives only as scattered strokes and a few letter groups (…γεων…?), no word legible. | Illegible; no recognisable sign or name. |
| P.CtYBR inv. 661 (yale.apis.0006610000) | Oracle of Demeter, II–III AD | Three lines, read at full resolution. Begins with a large Δ (Δημήτηρ…/Δημητρ-), …τοῦτον…λήμψῃ(?) δὲ φίλον / τὸν πατρὸς…(-)ου χρήσιμον…θυμόν(?)… / περὶ…καὶ…τύχ-…. The ΧΡΗϹ- group in l. 2 is ΧΡΗϹΙΜΟΝ (χρήσιμον, "useful"), checked letter by letter: iota then mu, not τ. An oracle answer. Back: faint abraded traces only. | Not relevant (χρήσιμον, not χρηστ-/χριστ-). |
| P.CtYBR inv. 5996 (yale.apis.0059960000) | Document, I–III AD | Small scrap, read at full resolution (5616 px): line 1 Νερ… or Νεφ… with abbreviation stroke, line 2 a row of abbreviations/numerals, two further lines of abbreviated entries further down (…τοπ(?)…), then traces. Back: blank. | Nothing relevant. |
| P.CtYBR inv. 716(B) (yale.apis.0007164200) | Account, I AD; names with check marks and figures (photo labelled "716 BACK") | Very dark, faded cursive; read in three regions at full resolution. Two columns of name entries with check marks and figures; legible fragments are Egyptian name forms (Θοτ-/Θαι-, Ὀρσ-, Ἁρπ-, Νεχθ-(?)) and abbreviations; right column has Θ-names and sums. Many letters uncertain. | No ΙΗΣ-, ΧΡ- or nomina sacra seen; reading partial. |
