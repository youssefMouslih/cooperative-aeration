# Blind audit — instructions for the three authors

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

The rest of this file explains the design, the files and the failure cases.

## Files

| File | What it is |
|---|---|
| `audit_blind_part1.csv`, `part2.csv`, `part3.csv` | the 235 sampled records, split by `record_id` order into 78 / 78 / 79 rows. Columns: `record_id, title, authors, year, venue, abstract_or_snippet, doi_or_url, reviewer_decision, reviewer_reason`. The assistant's decision and reason are **not** in these files, and neither is anything derived from them. |
| `audit_key.csv` | `record_id, ai_decision, ai_reason` — the decisions being audited. Do not open before your part is returned. |
| `compute_kappa.py` | reads the three parts plus the key, prints raw agreement, Cohen's kappa for keep/reject, and the confusion matrix. `--selftest` runs a toy example (po = 0.8, kappa = 0.6). |

Sample provenance: 10 % of the 2,346 screened records, drawn with seed 20261210, as stated in the
article. The sample is unchanged.

## Who screens what

- Part 1 → first author.
- Part 2 → second author.
- Part 3 → third author.

Each author screens exactly one part, **independently and blind to the assistant's decision**: do not
open `audit_key.csv`, `screening_sheet.csv`, `charting_sheet.csv` or the repository history, and do not
discuss a record with the colleague who screened another part before all three parts are returned.

## How to screen

1. Open your part in a spreadsheet. Do not open `audit_key.csv`.
2. For each row, decide whether the record should be **kept for full text** or **rejected at title and
   abstract**, applying the inclusion criteria I1–I4 and the exclusion codes of Table IV:
   `OUT` (out of scope), `NDL` (no decision layer), `NPUB` (not a formally published text), `X4` (not
   in English).
3. Fill `reviewer_decision` with `keep` or `reject` (lowercase). Fill `reviewer_reason` with one of
   `OUT`, `NDL`, `NPUB`, `X4` when rejecting, and leave it empty when keeping.
4. Do not edit any other column, do not reorder rows, do not delete rows. A row you cannot judge is
   left blank and reported as such — it is not counted as agreement.

**Screen on title and abstract, as the assistant did.** Each row now carries `doi_or_url`, the link
that was logged when the record was opened. Open that link and read the abstract before deciding; the
`abstract_or_snippet` column stays empty because no abstract text was stored. If the page asks for a
login, use the institutional access; if the abstract still cannot be read, write `no abstract` in
`reviewer_reason` and decide on the title. One row has `not logged` in `doi_or_url`: search it by title.
Do not record anything else in `reviewer_reason` — the code (or `no abstract`) only.

## Returning

Send your completed CSV to the corresponding author with the subject line `audit part N`. Do not send
the key. When all three parts are back:

```bash
cd lit_search/audit
python3 compute_kappa.py
```

The script prints: number of scored rows, raw agreement, Cohen's kappa (keep/reject), and the
confusion matrix (rows = reviewer, columns = assistant). It also lists the record_ids that have not
been returned.

## Then, and only then

- Report raw agreement and Cohen's kappa in the article's `Audit agreement` cell, replacing the red
  `TBD`.
- For every disagreement, write one sentence in the audit log saying which decision prevails and why.
  Disagreements are resolved by discussion.
- Do **not** edit `screening_sheet.csv` after the audit unless a disagreement is resolved against the
  assistant, in which case record the change in the log and recompute the counts it affects.

## What not to do

- Do not fill `audit_key.csv` yourself: it is the object of the audit.
- Do not report an agreement figure computed on a subset of rows without saying which rows are missing.
