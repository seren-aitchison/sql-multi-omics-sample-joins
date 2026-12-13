
# Multi-Omics Sample Joins & Completeness Audit in SQL

Relational join queries auditing **sample alignment**, **batch provenance**, and **assay completeness** across matched transcriptomic and proteomic tables.

```bash
python3 scripts/run_all.py

```


## Data & caveats

* **Data: illustrative fixture.** The input is a handful of hand-written rows defined in `scripts/run_all.py` and loaded into an in-memory SQLite database. It describes no real cohort, assay or study.
* The fixture is small enough to check the query output by hand, which is the point: it shows the SQL logic is correct, not that any result generalises.
* This is a **supporting** repository: a compact, single-language version of a method. Its evidence level is listed in the [evidence ledger](https://github.com/seren-aitchison/seren-aitchison/blob/main/EVIDENCE.md). Flagship repositories add claim tests and CI under the [repository standard](https://github.com/seren-aitchison/seren-aitchison/blob/main/STANDARDS.md).

## Licence

Code is released under the [MIT Licence](LICENSE). To cite this repository, use [`CITATION.cff`](CITATION.cff).
