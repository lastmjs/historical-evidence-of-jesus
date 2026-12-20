# Berlin Papyrus Database (BerlPap) and Herculaneum, 2026-12-20

## Berliner Papyrusdatenbank (berlpap.smb.museum)

The museum catalogue of the Berlin papyrus collection, including pieces that have never been published, mostly with images. We ran polite keyword queries (one request a second) with [`tools/berlpap_search.py`](../tools/berlpap_search.py). The keywords were:

> christlich, jüdisch, Bibel, Psalm, Evangelium, Amulett, magisch, Gebet, Jesus, Christus, Septuaginta, Theologisch, unbekannt; and across all fields: Nomina sacra, Nomen sacrum, unpubliziert

The result lists are kept in `data/berlpap/` and not committed.

**Result: no lead.**

- **The keyword "Jesus" (11 records)** returns:
  - Coptic and late Christian items. For example, P. 8107 is a Sahidic parchment codex leaf "mentioning Jesus and a city", already published as BKU I 187.
  - P. 12537, the poll-tax receipt of a Jew from Apollonopolis, AD 104 (known, Edfu Jewish community).
- **Nomina sacra (85 records):** all 3rd–8th century. The earliest are the Hermas and baptismal-prayer papyri.
- **Early items tagged Jewish, magical or prayer:** published Ptolemaic and Roman documents, plus the magical P. 7504 R and P. 10802. None mentions Jesus in its catalogue description.
- **Records flagged "unpublished":** only 8. The early ones are P. 7180, a loan contract from Soknopaiou Nesos dated 7 August AD 7 (Egyptian village names), and P. 16036 V, a 2nd-century copy book of documents. Neither has a lead in its description.

**Limitation:** the catalogue only knows what its cataloguers wrote. Checking unpublished, undescribed fragments for a single name would mean reading thousands of images by hand. That is a papyrologist's job and cannot be done reliably by machine yet (see results/09 on OCR quality).

## Herculaneum, status at December 2026

- **PHerc. 1667:** the only scroll read end to end. It is a Stoic ethical treatise.
- **PHerc. Paris. 4 and PHerc. 139:** partly read. PHerc. 139 is Philodemus, *On Gods* Book 8.
- **No Jewish or Christian content** has been reported in any scroll ([scrollprize.org/firstscroll](https://scrollprize.org/firstscroll); [ESRF](https://www.esrf.fr/home/news/general/content-news/general/the-day-the-herculaneum-scrolls-began-speaking-again.html)).
- **Why we can't do more ourselves:** reading new scrolls requires the Challenge's segmentation and ink-detection pipeline running on GPUs over terabyte CT volumes. We will re-check each time the Challenge publishes new transcriptions.
