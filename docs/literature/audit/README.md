# Blind audit — repository copy

This folder holds the three blind parts and the instructions for the audit
described in Section III-A of the article. The **audit key is not here**: it
holds the assistant's decisions, which are the object of the audit, and the
corresponding author releases it only after all three parts are returned.

## Checklist (half a page)

| # | Step | Done |
|---|---|---|
| 1 | Take your part in author-line order: part 1 = Zakaria Jounir, part 2 = Salaheddine Naji, part 3 = Youssef Mouslih. | ☐ |
| 2 | Open **only** your `audit_blind_partN.csv`. Do not open `screening_sheet.csv`, `audit_key.csv`, `charting_sheet.csv`, or the repository history, until your part is returned. | ☐ |
| 3 | For each of the 78/78/79 rows, open `doi_or_url` and read the abstract, then write `keep` or `reject` in `reviewer_decision`. | ☐ |
| 4 | When rejecting, write one code in `reviewer_reason`: `OUT`, `NDL`, `NPUB` or `X4`; write `no abstract` if the abstract could not be opened. Leave it empty for `keep`. | ☐ |
| 5 | Do not edit other columns, reorder rows or delete rows. Leave a row blank if you cannot judge it. | ☐ |
| 6 | Return your CSV to the corresponding author by **2026-12-26** (proposed date; the corresponding author may move it). | ☐ |
| 7 | After all three parts are back, run `python3 compute_kappa.py` in this folder. | ☐ |
| 8 | Copy raw agreement and Cohen's kappa into the `Audit agreement` row of Table VI. Do not fill it before step 7. | ☐ |

Screen on **title and abstract**, as the assistant did: each row carries `doi_or_url`, the link logged
when the record was opened. If the abstract needs a login, use the institutional access; if it still
cannot be read, write `no abstract` in `reviewer_reason`. One row has `not logged` and must be searched
by title. `AUDIT_INSTRUCTIONS.md` gives the full design, the screening rules and the failure cases. `compute_kappa.py` reads the three parts plus `audit_key.csv`
(placed here temporarily at step 7) and prints raw agreement, Cohen's kappa and
the confusion matrix; `--selftest` runs without the key.

## Why `screening_sheet.csv` is masked

The public `screening_sheet.csv` replaces the decision and reason cells of the
235 sampled rows with `WITHHELD_UNTIL_AUDIT`, so the parts can be screened
blind. Older commits of this repository still contain the unmasked sheet; do
not browse the history before returning your part.
