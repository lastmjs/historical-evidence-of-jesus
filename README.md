# Historical evidence of Jesus of Nazareth

A search for **mentions of Jesus of Nazareth in ancient sources that have not yet been noticed** — starting with material from his own lifetime (c. 4 BC – AD 30/33) and moving forward in time only after the earlier material has been worked through.

Public domain (CC0 1.0). See [LICENSE](LICENSE).

## Ground rules

1. **Earliest first.** Material from his lifetime is searched before anything later. Each period is closed only after its promising datasets have been gone through.
2. **Under-read data first.** Priority goes to datasets that are large, machine-readable and little read by people looking for this question: documentary papyri, ostraca, inscriptions, ossuaries, graffiti, magical texts, newly read scrolls.
3. **Honest results.** Ἰησοῦς / יֵשׁוּעַ (Yeshua) was one of the most common Jewish names of the period. A hit on the name is not a hit on *him*. Every candidate is written up with its text, date, provenance, the reading, and the reasons for and against identifying it with Jesus of Nazareth. A candidate already discussed in scholarship is marked as known, not novel. Nothing is overstated.
4. **Reproducible.** Every search is a script in [`tools/`](tools/), run against a named public dataset at a named commit or download date, with its raw hit list kept in [`results/`](results/).

## Layout

- [`PLAN.md`](PLAN.md) — the periods, the datasets for each, and their status.
- [`known/`](known/) — the mentions already known to scholarship, so that a "new" hit can be checked against them.
- [`tools/`](tools/) — search scripts.
- [`results/`](results/) — raw hit lists and write-ups of every candidate, per dataset.
- [`LOG.md`](LOG.md) — running research log.
