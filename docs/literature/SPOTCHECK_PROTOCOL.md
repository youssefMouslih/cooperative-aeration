# Spot-check protocol — 5 of the 13 charted records

Purpose: an independent check that the bibliographic fields printed in Table XXII (Appendix A of the
article) match the publisher pages. This is the authors' check. The assistant has produced a
consistency check of its own (`verification_cards.md`); that file is not a substitute for this one,
because the same assistant read both the page and the table.

## Draw

- Universe: the 13 records of `charting_sheet.csv`, in file order (the order of Table XXII).
- Method: `python3 -c "import csv,random; ids=[r['record_id'] for r in csv.DictReader(open('charting_sheet.csv'))]; random.seed(20261212); print(random.sample(ids,5))"`
- Seed: **20261212**
- Result (one draw, 2026-12-12):

| # | record_id | short description |
|---|---|---|
| 1 | Q1-046-spr | Akhter et al., Springer chapter, generative AI for water management |
| 2 | Q1-042-spr | Borzin & Kravets, Springer chapter, cyber-physical pond control |
| 3 | Q3-016 | Alaliyat et al., *Aquaculture International* 27, PSO over an agent-based disease model |
| 4 | Q3-096 | Haase et al., *Reviews in Fisheries Science & Aquaculture* 31(3), agent-based fisheries models |
| 5 | Q2-072 | Nguyen Huu, *Journal of Electrical and Computer Engineering*, LSTM water-quality framework |

Do not substitute a record. If one is inaccessible, record "not accessible" and keep the draw as is;
replacing it would break the randomness of the check.

## Fields to compare

For each of the five, open the DOI (or the URL in the sheet) and compare, field by field, against
Table XXII:

1. title (exact wording, including subtitle);
2. all author names, in order, and the author count;
3. year (use the issue year if the page prints one; note an online-first year separately);
4. venue (journal or book title, volume, issue, pages or article number);
5. DOI, as displayed on the page;
6. the limitation code (D or I) and whether the page supports it.

## Recording a discrepancy

Write one line per record in a copy of `verification_cards.md`, in this form:

```
Q3-016 | field=pages | table=— | page=747-770 | action=add pages to Table XXII
Q2-072 | field=year | table=2026 | page=2026 | match
```

Rules:

- A field that the page does not display is `not displayed`, not `mismatch`.
- A mismatch is only a mismatch if the two strings differ in content, not in abbreviation. "Rev.
  Fisheries Sci. & Aquaculture" against "Reviews in Fisheries Science & Aquaculture" is a match.
- Any `mismatch` line is sent to the corresponding author, who either corrects Table XXII or records
  why the table is right and the page is ambiguous. Nothing is changed silently.
- Return the five lines to the corresponding author; they are kept with the audit material.

## What this check does not cover

The 13 charted records are the corroboration set only: they are not merged into the comparative
matrix (Table VII), so a discrepancy here does not affect any count of the article. It affects only
Table XXII.
