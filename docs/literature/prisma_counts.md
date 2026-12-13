# PRISMA counts — v7 (recomputed 2026-12-12)

Every number here is derived from `search_log.csv` and `screening_sheet.csv`, which are the audit files.
Nothing is estimated, rounded or carried over from the article. Where a count is a Google Scholar
*engine estimate* it is marked as such and is never used as an exact figure.

Search date: **2026-12-10**. Sources searched: **Google Scholar, IEEE Xplore, Springer Nature Link**.
Not searched: **Scopus** (public preview only), **ScienceDirect** (access-error page), **ACM DL**
(Cloudflare bot check). See `state.md`.

## Stage 1 — Identification

| Source | Query rows | Sum of displayed hits | Nature of the count |
|---|---|---|---|
| Google Scholar, Q1–Q9 | 9 | **139,840** | engine estimate ("About N results") |
| IEEE Xplore, Q1–Q9 | 9 | **1,400** | exact ("Showing 1-x of N results") |
| Springer Nature Link, Q1–Q9 | 9 | **39,183** | exact ("Showing 1-20 of N results") |
| **Total displayed** | 27 | **180,423** | mixed; 77.5 % of it is an estimate |

Formula: sum of the `hits_displayed` field over the 27 main rows, parsed verbatim.
139,840 / 180,423 = **77.50 %**. This total is *not* "records identified" and the article no longer
presents it as such.

## Stage 2 — Records opened, de-duplication and screening

| Stage | Count | Formula |
|---|---|---|
| Records opened (depth-capped) | **2,346** | sum of `depth_screened` over the 27 rows = 880 + 566 + 900; equals the row count of `screening_sheet.csv` |
| Duplicates removed | **248** | rows with `duplicate_of` non-empty (identical to rows with `reason_code = DUP`) |
| After duplicate removal | **2,098** | 2,346 − 248 |
| Screened at title/abstract | **2,098** | the de-duplicated set |
| Excluded at title/abstract | **1,429** | OUT 1,308 + NDL 113 + NPUB 8 |
| Kept for full text | **669** | 2,098 − 1,429 |
| **Check** | | 2,346 − 248 = 2,098; 2,098 − 1,429 = 669 |

The previous version of this file counted the 248 duplicates *inside* the exclusion total
(1,677 = 1,429 + 248), which double-counted them: they were removed before screening, so they never
reached a screening decision. That is the arithmetic error corrected in v7.

### Reason codes

| Code | Meaning | Count |
|---|---|---|
| OUT | out of the scope of I1–I4 | **1,308** |
| NDL | no decision layer (monitoring, forecasting, biology only) | **113** |
| NPUB | not a formally published text (book, thesis, reference-work entry, preprint record) — fails I1 | **8** |
| X4 | not written in English | **0** (no record triggered it) |
| DUP | duplicate — removed at de-duplication, **not** a screening decision | **248** |

The code for the eight was `I1` in the first export. It is **NPUB** (not a formally published text)
from v8 on, because `I1` is an *inclusion* criterion in Table IV of the article, so "excluded: I1"
could be misread as "passed I1"; the intermediate label `NFT` was dropped because it collides with
"no full text", i.e. with X3. One-line mapping: **I1 → NPUB**.
The eight record_ids, as listed in the article:

```
Q1-007  Q1-011  Q1-012-spr  Q1-095  Q3-027-spr  Q3-093  Q4-064  Q9-084-spr
```

The rename is applied in `screening_sheet.csv` (8 rows) and in `audit_sample.csv`, which contains one
of the eight (Q1-095); `audit_sample.csv` therefore still resolves against the sheet.

## Stage 3 — Full-text assessment

Scope decision: all 669 kept records were scored 0–10 with the rubric; the **top 40** were attempted.

| Stage | Count | Formula |
|---|---|---|
| Full text attempted | **40** | `fulltext_batch.csv` |
| Excluded at full text | **27** | X3 21 + NDL 4 + OUT 2 |
| — of which X3 (no full text accessible) | 21 | 15 ScienceDirect access-error pages, 3 empty/unreadable landing pages, 1 ProQuest view with no abstract, 1 institutional-access wall, 1 FAO AGRIS 404 |
| Retained for charting | **13** | `title_abstract_decision = keep` **and** `fulltext_decision = retain` |
| Kept but not assessed at full text | **629** | 669 − 40 |
| Merged into the comparative matrix | **0** | Table VII of the article is drawn from the reference list, not from this flow |
| Snowballed additions | **0** | not executed, not claimed |

The 40-record cap is a documented truncation. Because 21 of the 27 exclusions at this stage are
access failures, the retained set may be biased towards openly accessible work; this is stated in the
article (§III-B, limitations of the search).

## Stage 4 — Novelty checks (not part of the main flow)

| N | String (as executed) | Gap | Displayed | Type | Read |
|---|---|---|---|---|---|
| N1 | `("energy-constrained" OR "power-constrained") ("multi-agent" OR multiagent) aquaculture` | G1 | About 55 | estimate | 30 |
| N2 | `("price of anarchy" OR "Nash equilibrium") (aeration OR aquaculture)` | G2 | About 956 | estimate | 30 |
| N3 | `consensus aeration pond` | G3 | About 7,760 | estimate | 30 |
| N4 | `"safe reinforcement learning" ("water quality" OR aquaculture)` | P1 | About 122 | estimate | 30 |
| N5 | `"contract net" (aquaculture OR aeration)` | G5 | **19** | exact | 19 |
| N6 | `"contract net" ("shared power" OR "power budget" OR generator)` | G5 | About 832 | estimate | 30 |
| N7 | `"dissolved oxygen" (forecast OR prediction) (aeration OR aerator) (control OR allocation OR scheduling) (fuel OR energy OR cost)` | G6 | About 17,900 | estimate | 30 |
| N8 | `"deep reinforcement learning" aeration aquaculture` | P1 | About 216 | estimate | 30 |
| N9 | `("fault tolerance" OR "failure") ("multi-agent" OR consensus) (aeration OR aquaculture OR "fish farm")` | G4 | About 18,900 | estimate | 30 |
| N10 | `"multi-agent" "fault tolerance" aeration` | G4 | About 781 | estimate | 10 |
| N11 | `"multi-agent" "fault tolerance" aquaculture` | G4 | About 167 | estimate | 10 |

Sum displayed, N1–N11: **About 33,789** (all but N5 are estimates; not a claim about the literature).
Records actually read: **279** = 30 × 8 + 19 + 10 + 10, i.e. the sum of `depth_screened` over the eleven N rows (N5 is exhausted at 19; N10 and N11 were read to 10).

### Identifier remap

The first export numbered the seven novelty queries in the order they were typed, which was not the
order of the article's table. v7 relabels the log so that `query_id` in `search_log.csv` is the same
identifier as in Table II of the article:

| first export | v7 | string |
|---|---|---|
| N1 | **N8** | `"deep reinforcement learning" aeration aquaculture` |
| N2 | **N1** | `("energy-constrained" OR "power-constrained") ("multi-agent" OR multiagent) aquaculture` |
| N3 | **N4** | `"safe reinforcement learning" ("water quality" OR aquaculture)` |
| N4 | **N2** | `("price of anarchy" OR "Nash equilibrium") (aeration OR aquaculture)` |
| N5 | **N5** | unchanged |
| N6 | **N6** | unchanged |
| N7 | **N3** | `consensus aeration pond` |

N7, N9, N10 and N11 are new in v7; their raw exports are `n7b_scholar_raw.csv`, `n9_scholar_raw.csv`,
`n10_scholar_raw.csv`, `n11_scholar_raw.csv`. Because Scholar cannot nest Boolean groups, N9 collapses
to a flat disjunction and its first 30 records are dominated by medical "consensus" guidelines; N10 and
N11 are the AND-only replacements and are the ones that carry evidential weight.

### What the checks do and do not establish

- N5 is exhausted (19 records, all read): none applies a contract net to aquaculture or to aeration.
- N1, N2, N6, N8: no closing record among the first 30.
- N3, N9: **not informative** — the string, not the literature, produced the result set.
- N7: **candidate** records whose titles pair DO forecasting with energy/cost optimisation. Titles
  only, abstracts not read, so they are reported as candidates and not as closing records.
- All checks are single-source (Google Scholar). Scopus was unavailable, so no gap status is a
  statement about the literature; each is a statement about one engine on 2026-12-10.

## Counts that must NOT be written into the article

- 180,423 as "records identified".
- 33,789 as "records screened" for the novelty checks.
- 669 as "full-text assessed" — it is "kept for full text".
- 13 as "in the comparative matrix" — it is "charted"; the matrix is drawn from the reference list.
