# Literature archive (supporting material for the article)

This folder holds the search and screening record behind Section III of

> Z. Jounir, S. Naji, Y. Mouslih, *Cooperative Aeration Control in Connected
> Fish Farms: Utility-Based Agents under a Shared Power Budget*.

The article points here from Table VIII for the G6 gap, and the counts of
Table VI can be recomputed from these files.

| File | Content |
|---|---|
| `novelty_report.md` | the eleven novelty queries, what each gap test read, and the four G6 candidate abstracts |
| `search_log.csv` | one row per query: string as executed, source, date, displayed hits, depth, screenshot reference |
| `prisma_counts.md` | the PRISMA arithmetic and the reason-code definitions (OUT, NDL, NPUB, DUP) |
| `screening_sheet.csv` | all 2,346 opened records with the decision and reason code used for Table VI |
| `charting_sheet.csv` | the 13 records retained at full text, with the fields printed in Table XXII |
| `verification_cards.md` | a field-by-field consistency check of those 13 records against the publisher pages (assistant's check, not the authors' spot-check) |
| `reference_verification.csv` | one row per bibliography entry: Crossref/publisher check result |
| `SPOTCHECK_PROTOCOL.md` | the authors' independent spot-check: seed, five drawn records, fields, discrepancy format |
| `audit/` | the blind audit package: three parts of 78/78/79 records, the instructions, and `compute_kappa.py` |

## 235 screening decisions are withheld until the audit

The blind audit draws 235 of the 2,346 records (10 %, seed 20261210). For those
235 rows, `screening_sheet.csv` replaces the decision and reason cells
(`title_abstract_decision`, `reason_code`, `fulltext_decision`,
`criteria_failed`) and the fields that would reveal them (`duplicate_of`,
`relevance_score`, `score_justification`) with `WITHHELD_UNTIL_AUDIT`. The
three authors can therefore screen their parts without seeing what the
assistant decided. The full sheet is kept privately and will be committed
after the three parts are returned and kappa is computed.

The PRISMA counts in `prisma_counts.md` and in the article were computed on the
full 2,346-row sheet, before this masking; they are not recomputable from the
public copy alone, which is the point. No count was changed by the masking.

## The audit key is not in this repository

`audit/` deliberately does **not** contain `audit_key.csv`, which holds the
assistant's decisions — the object being audited. It is held by the
corresponding author and released only after all three parts are returned.
`compute_kappa.py` therefore expects the file to be placed in `audit/` at that
point; its `--selftest` runs without it.

## Scope

No credentials, no personal e-mail addresses and no full copyrighted text are
stored here: `screening_sheet.csv` and `charting_sheet.csv` hold titles,
author strings, years, venues and DOIs, not article bodies. The archive is
simulation-independent: it records a literature search, not an experiment.
