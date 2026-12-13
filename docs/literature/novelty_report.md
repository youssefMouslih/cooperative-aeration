> **v7 note (2026-12-12).** The identifiers below are those of the *first export* and no longer match
> Table II of the article. The remap, and the four queries added in v7 (N7 redefined, N9, N10, N11),
> are in the section **"v7 revision"** at the end of this file, which supersedes the numbering used
> above. Read the v7 section first.

# Novelty checks N1–N7

Run date: 2026-12-10. Source actually used: **Google Scholar only** (as_ylo=2010, as_yhi=2026,
sort=relevance, hl=en). **Scopus was not available** (public "Scopus Preview", no subscription) and
**ScienceDirect and ACM DL were blocked** (access-error page / Cloudflare bot check). No N-query was
run on Scopus, so every statement below is limited to Google Scholar.

Depth: first 30 records per query were read (title + snippet + venue), not just titles — except N5,
which has only 19 records in total and was read in full.

Engine counts are Google Scholar estimates, recorded verbatim in `search_log.csv`. They are not
stable across sessions and must not be treated as exact.

**No gap is declared "open" or "closed" here.** Each entry ends with a recommendation marked
"for authors' decision".

---

## N1 — `"deep reinforcement learning" aeration aquaculture`
Gap tested: **G4** (learned coordination for aeration under a budget).
Count as displayed: *About 216 results (0.07 sec)*. Read: 30.
Raw records: `n1_scholar_raw.csv`.

Records that could weaken the claim:

1. **"Reinforcement learning-based control framework for wastewater treatment process aeration
   control"**, SoutheastCon 2025, IEEE. RL is applied to aeration control, but on a wastewater
   treatment process, not an aquaculture pond, and with no shared power budget. Two-sentence note:
   the paper closes an RL loop around aeration actuation in a single process. It therefore removes
   "RL for aeration" as a novelty by itself, but not "RL for aeration in aquaculture under a shared
   generator".
2. **"Adaptive smart aquaculture environmental control using deep reinforcement learning on TinyML
   platform"**, Aquacultural Engineering, 2026, Elsevier. DRL on an embedded edge device for
   aquaculture environmental control. Note: it shows DRL at the edge is already demonstrated in
   aquaculture; the control target is environmental management rather than a rationed power budget.
3. **"A deep deterministic policy gradient approach for optimizing feeding rates and water quality
   management"**, Aquaculture International, 2025, Springer. DDPG for feeding and water-quality
   management. Note: learned control of a water-quality objective in aquaculture is established;
   there is no multi-pond allocation or budget constraint.
4. **"Designing aquaculture monitoring system based on data fusion through deep reinforcement
   learning"**, Electronics (MDPI), 2023. DRL used for data fusion in monitoring. Note: adjacent,
   no control of actuated power.

Recommendation (for authors' decision): **rewrite G4 narrowly.** The honest residual claim is "no
multi-agent learned policy is evaluated under a hard shared power budget in aquaculture", not "DRL
has not been applied to aeration". As written, G4 is the most exposed gap of the six.

---

## N2 — `("energy-constrained" OR "power-constrained") ("multi-agent" OR multiagent) aquaculture`
Gap tested: **G1** (farm-level feasible set under one generator).
Count as displayed: *About 55 results (0.27 sec)*. Read: 30.
Raw records: `n2_scholar_raw.csv`.

Closest records: all are underwater-robotics or UAV energy papers. The nearest is **"Energy
Constrained Hierarchical Underwater Monitoring via Local Multi-Agent RAG"** (arXiv 2607.24313,
2026), which is an energy-constrained multi-agent monitoring architecture with no aquaculture pond
and no generator cap. Nothing in the 30 results allocates a shared generator budget across culture
units.

Recommendation (for authors' decision): **keep G1 as written.** The literal result is "no relevant
record found in the first 30 results of Google Scholar on 2026-12-10", which is not the same as the
gap being open — and the other sources could not be searched.

---

## N3 — `"safe reinforcement learning" ("water quality" OR aquaculture)`
Gap tested: **G5** (safety-case status of learned coordination).
Count as displayed: *About 122 results (0.22 sec)*. Read: 30.
Raw records: `n3_scholar_raw.csv`.

Records that could weaken the claim:

1. **"Deep Deterministic Policy Gradient for Simulation-Based Control of Water Quality in Nano
   Aquatics"**, J. Applied Data Science, 2026. DDPG controls a water-quality objective in an
   aquaculture setting. Note: closest aquaculture hit, but it is simulation-based and reports no
   constraint-violation accounting, so it does not supply a safety case.
2. **"Water age control for water distribution networks via safe reinforcement learning"**, IEEE
   Trans. Control Systems Technology, 2024, and **"Safe reinforcement learning control for water
   distribution networks"**, IEEE, 2021. Note: safe RL for a water *network* exists and is mature
   enough to have several papers; this weakens any claim that "water + safe RL" is untouched, while
   leaving aquaculture untouched in this set.

Recommendation (for authors' decision): **keep G5, but keep the rewritten wording** ("absence to be
confirmed by Q-CNP, N5, N6"). N3 shows safe RL for water systems exists outside aquaculture.

---

## N4 — `("price of anarchy" OR "Nash equilibrium") (aeration OR aquaculture)`
Gap tested: **G2** (efficiency loss from rationing).
Count as displayed: *About 956 results (0.14 sec)*. Read: 30.
Raw records: `n4_scholar_raw.csv`.

Records that could weaken the claim:

1. **"Application progress and prospect of game theory on aquaculture: from the perspectives of
   ..."**, 2024, Taylor & Francis. A review of game theory in aquaculture. Note: it establishes
   that game theory is used in aquaculture, mostly for business, policy and commons problems. It
   weakens "game theory has not been brought to aquaculture" but not "no PoA/PoS of a coupled power
   constraint".
2. **"Generalized Nash equilibrium-based optimal configuration of hydrogen energy storage in
   islanded ..."**, Applied Energy, 2026. GNE used for energy-storage sizing with coupled
   constraints. Note: shows the GNE formalism transferring to islanded energy systems; no
   aquaculture, no price-of-anarchy measurement.
3. **"A Spatially Explicit Multi-objective Nash Equilibrium for Adaptive Water Allocation"**, 2026,
   Springer. Nash equilibrium used for water allocation. Note: water allocation, not power, and no
   efficiency-loss ratio.

Recommendation (for authors' decision): **keep G2 with a narrower subject**: "no price-of-anarchy /
price-of-stability pair is computed for a coupled power-budget constraint in aquaculture". The
current phrasing should not be read as "game theory is absent from aquaculture" — item 1 refutes
that.

---

## N5 — `"contract net" (aquaculture OR aeration)`
Gap tested: **G3** (contract net for task allocation under a shared budget).
Count as displayed: *19 results (0.16 sec)* — exact, not an estimate. Read: all 19.
Raw records: `n5_scholar_raw.csv`.

No record in the 19 applies a contract net to aquaculture or to aeration. The nearest is a
multi-agent fish-disease diagnosis expert system (2012) which uses agents but not a contract net for
power.

Recommendation (for authors' decision): **keep G3's contract-net limb.** This is the strongest
single piece of novelty evidence in the whole campaign: the intersection is 19 records in total and
none of them is on the claim.

---

## N6 — `"contract net" ("shared power" OR "power budget" OR generator)`
Gap tested: **G3 / P1** (contract net under a generator cap, plus formal fault analysis).
Count as displayed: *About 832 results (0.40 sec)*. Read: 30.
Raw records: `n6_scholar_raw.csv`.

Records that could weaken the claim:

1. **"A MAS based energy-coordination by contract net protocol for connecting the production
   units"**, 2016, IEEE. A multi-agent energy-coordination scheme built on the contract net protocol.
   Note: contract net is already used for energy coordination between production units, so
   "contract net has never allocated energy" is false. It is still not a hard generator cap over
   aquaculture ponds.
2. **"Stochastic Petri net-based modeling and formal analysis of fault tolerant Contract Net
   Protocol"**, Web Intelligence, 2016, SAGE. Formal fault analysis of the contract net protocol.
   Note: this directly weakens any claim that the CNP has not been formally analysed under faults.
   Our contribution must be located in the *budget invariant plus lease*, not in "first formal
   analysis of CNP".

Recommendation (for authors' decision): **rewrite G3.** Accept that CNP-for-energy and CNP fault
modelling both exist; claim only the combination (aquaculture ponds, one generator, hard cap, lease
invariant).

---

## N7 — `consensus aeration pond`
Gap tested: **G2**, consensus limb (a price/consensus signal over ponds).
Count as displayed: *About 7,760 results (0.14 sec)*. Read: 30.
Raw records: `n7_scholar_raw.csv`.

The query is too loose: the 30 results are dominated by wastewater-treatment microbiology, Legionella
outbreaks and aerator metrology. Nothing in them computes a consensus or price signal over aeration
units. Closest is a CFD study of aerator placement in a waste stabilisation pond (2013) and a
stereo-vision measurement of aerator foam (2026) — neither is a coordination mechanism.

Recommendation (for authors' decision): **keep the consensus limb, but do not cite N7 as evidence.**
A 7,760-hit query that returns zero on-topic records in its top 30 is a precision failure, not a
gap measurement. Either narrow the string (e.g. `consensus "multi-agent" aeration`) or drop it from
the evidence base and keep N5/N6 as the CNP evidence.

---

## Summary table

| N | Gap | GS count (verbatim) | Read | Candidates that weaken | Net effect on our wording |
|---|---|---|---|---|---|
| N1 | G4 | About 216 | 30 | 3 (RL aeration; DRL aquaculture edge; DDPG feeding) | rewrite: narrow to multi-agent + budget |
| N2 | G1 | About 55 | 30 | 0 aquaculture | keep |
| N3 | G5 | About 122 | 30 | 2 (safe RL water networks; DDPG nano-aquatics) | keep rewritten wording |
| N4 | G2 | About 956 | 30 | 3 (game theory in aquaculture review; GNE storage; Nash water) | narrow subject to PoA/PoS of a power cap |
| N5 | G3 | 19 (exact) | 19 | 0 | keep |
| N6 | G3/P1 | About 832 | 30 | 2 (CNP energy coordination; CNP fault Petri net) | rewrite: claim the combination only |
| N7 | G2 | About 7,760 | 30 | 0 on-topic | do not use as evidence; narrow or drop |

**Missing source coverage.** The brief asked for these checks in Google Scholar *and* Scopus. Scopus
was unavailable. N1–N7 are therefore single-source, and the article must not describe them as
multi-database novelty checks.

---

# v7 revision (2026-12-12)

## Remap

| first export | v7 (Table II) | string | gap |
|---|---|---|---|
| N1 | **N8** | `"deep reinforcement learning" aeration aquaculture` | P1 |
| N2 | **N1** | `("energy-constrained" OR "power-constrained") ("multi-agent" OR multiagent) aquaculture` | G1 |
| N3 | **N4** | `"safe reinforcement learning" ("water quality" OR aquaculture)` | P1 |
| N4 | **N2** | `("price of anarchy" OR "Nash equilibrium") (aeration OR aquaculture)` | G2 |
| N5 | **N5** | `"contract net" (aquaculture OR aeration)` | G5 |
| N6 | **N6** | `"contract net" ("shared power" OR "power budget" OR generator)` | G5 |
| N7 | **N3** | `consensus aeration pond` | G3 |

Two mapping errors are corrected. The first export attached N1 (`"deep reinforcement learning"`) to
G4 and N3 (`"safe reinforcement learning"`) to G4 as well; neither tests failure semantics inside a
consensus loop, and both are better read as tests of P1, the learned strand. G4 therefore had no
valid query at all, which is why three new strings were run for it.

## New queries

### N7 — `"dissolved oxygen" (forecast OR prediction) (aeration OR aerator) (control OR allocation OR scheduling) (fuel OR energy OR cost)`
G6. Displayed: *About 17,900 results (0.17 sec)*. Read: 30 (`n7b_scholar_raw.csv`).

Candidate records (title level only — abstracts not read, so these are candidates and not closing
records): "Optimization of renewable energy-integrated recirculating aquaculture systems under
dissolved oxygen constraints" (2026), "A two-stage hybrid model for dissolved oxygen prediction and
control in aquaculture" (2025), "Optimizing aeration efficiency and forecasting dissolved oxygen in
brackish water aquaculture" (2024), "Quantification of energy and cost reduction from decreasing
dissolved oxygen levels in full-scale wastewater treatment" (2021).

Consequence for the article: G6 can no longer be presented as untouched. Several records pair a DO
predictor with an energy or cost objective at title level, so the G6 status in Table VIII now reads
"candidate records found, title level only", and the claim of the article is narrowed to the statement
that those records score the predictor on error rather than on the decision — which has not been
checked, because the abstracts were not opened in this pass. For authors' decision: open these four
abstracts before the G6 sentence is finalised.

### N9 — `("fault tolerance" OR "failure") ("multi-agent" OR consensus) (aeration OR aquaculture OR "fish farm")`
G4, form 1. Displayed: *About 18,900 results (0.17 sec)*. Read: 30 (`n9_scholar_raw.csv`).

**Not informative.** Google Scholar cannot nest Boolean groups, so the string reduces to a flat
disjunction and the first 30 records are medical "consensus" statements on lung ultrasound and
respiratory failure, fish-welfare consensus statements, and blockchain consensus protocols. The
result set measures the imprecision of the query, not the state of the gap.

### N10 — `"multi-agent" "fault tolerance" aeration`
G4, form 2 (AND-only, so the adaptation is exact). Displayed: *About 781 results (0.19 sec)*.
Read: 10 (`n10_scholar_raw.csv`).

The first page returns fault-tolerant control of dissolved oxygen in **wastewater** plants: "Neural
network-based adaptive fault-tolerant control of dissolved oxygen and nitrate concentrations in
wastewater" (2024), "Fuzzy neural network-based robust model-free adaptive fault-tolerant control for
wastewater treatment process" (2025), "Robust trajectory tracking and fault-tolerant control for
hyperbaric oxygen chambers" (2025). No record places failure semantics inside a negotiation under a
shared budget. For authors' decision: these are the closest records to G4 and one of them should
probably be cited in Section IV-G as the single-loop counterpart of the lease.

### N11 — `"multi-agent" "fault tolerance" aquaculture`
G4, form 3. Displayed: *About 167 results (0.21 sec)*. Read: 10 (`n11_scholar_raw.csv`).

Returns ROV/net-pen inspection, RAS control and fish-disease diagnosis. No record handles participant
failure inside a cooperative allocation.

## Revised status table

| Gap | Query | Status as read (Google Scholar, 2026-12-10) |
|---|---|---|
| G1 | N1 | no closing record in first 30 |
| G2 | N2 | no closing record in first 30 |
| G3 | N3 | not informative: precision failure; narrow string still to be run |
| G4 | N9, N10, N11 | no closing record in first 10 of N10/N11; N9 not informative |
| G5 | N5, N6 | no closing record; N5 exhausted at 19 |
| G6 | N7 | candidate records found, title level only |
| P1 | N4, N8 | no closing record in first 30 |

None of these is a statement that no work exists. All are single-source.

---

# v8 corrections and evidence (2026-12-12)

## C1 — N1 count restored to 55

Table II of v7 printed **216** for N1, which is the N8 count. The log row and the raw export
(`n2_scholar_raw.csv`, which holds N1's results) give:

- `search_log.csv` N1: *About 55 results (0.27 sec)*, 30 read, 2026-12-10.
- Re-run on 2026-12-12 with the same string and filters: *About 55 results (0.28 sec)*.

So N1 = 55 and N8 = 216; the two strings are different and they are not expected to agree. The
article, the log and this file now carry 55 / 216. The 2026-12-10 raw export is the source; the
2026-12-12 re-run is a confirmation, not a replacement.

## C2 — Records read

The sum of `depth_screened` over the eleven N rows is **279**, not 249:

```
N1 30 + N2 30 + N3 30 + N4 30 + N5 19 + N6 30 + N7 30 + N8 30 + N9 30 + N10 10 + N11 10
= 30*8 + 19 + 10 + 10 = 240 + 39 = 279
```

The earlier figure 249 was an arithmetic slip (30x7 + 19 + 30 + 10 + 10 = 279, not 249). No number in
the article depends on it: the article states per-query read depths in Table II and never a total.

## C3 — N7 candidate abstracts (F8)

Four candidates were opened on 2026-12-12. Each entry says whether the work measures forecast value
**downstream** (fuel, energy or cost at an equal oxygen outcome) or only the forecast's own error.
No decision is taken here about G6.

### 1. Nakadomari, Fukunaga, Ueda & Senju (2026)
*Optimization of renewable energy-integrated recirculating aquaculture systems under dissolved oxygen
constraints*, Sustainable Energy Technologies and Assessments 91, 105029,
`10.1016/j.seta.2026.105029` (abstract read from the OpenAlex record).

The authors build a species-specific DO estimation model and embed it in an economic MPC that
schedules aerators under a lower-bound DO constraint, solving a mixed-integer linear program over
aeration, on-site renewables, battery and grid. The reported outcomes are decision-level: 17.8\%
lower annual electricity use and 31.9\% lower CO2 than a baseline, with DO above the safety margin.

**Downstream?** Yes, in the weak sense that matters here: the prediction is scored by the cost of the
schedule it produces at a DO constraint, not by RMSE. Whether a *better* forecast would change that
cost is not tested, so the record does not attribute the saving to forecast quality.

### 2. Chen, Hu, Liu et al. (2025)
*A two-stage hybrid model for dissolved oxygen prediction and control in aquaculture*, Aquaculture
International 33, 113, `10.1007/s10499-024-01791-y` (abstract read from the Springer page).

A hybrid predictor (improved snake optimiser + BiLSTM + multi-head attention) feeds a neural-network
MPC. The reported metrics are RMSE 1.72\%, MAE 1.05\%, MAPE 12.57\%, plus a 5.2\% reduction of ITAE
against a conventional MPC.

**Downstream?** No. The evaluated objects are the prediction error and the tracking error; there is
no energy, fuel or cost outcome and no equal-oxygen comparison.

### 3. Ramesh, Jasmin, Tanveer et al. (2024)
*Optimizing aeration efficiency and forecasting dissolved oxygen in brackish water aquaculture:
insights from paddle wheel aerator*, J. Taiwan Inst. Chem. Eng. 156, 105353,
`10.1016/j.jtice.2024.105353` (abstract read from the Google Scholar record, 2026-12-12).

A 96-day field study relates oxygen-transfer rate to season, aerator placement, TDS and TSS, and
reports mixing rates of 27.05 down to 14.22 m3/kWh, with water velocity 0.45-1.67 m/s. Forecasting is
a parallel exercise on the same system.

**Downstream?** Partly. The m3/kWh figure is an energy-per-oxygen-transfer metric, which is the right
kind of denominator, but there is no controller allocating a scarce resource and no test of whether
the forecast improves the decision.

### 4. Pasini, Garrido-Baserba, Sprague, Cambiaso & Rosso (2021)
*Quantification of energy and cost reduction from decreasing dissolved oxygen levels in full-scale
water resource recovery facilities*, Water Environment Research, `10.1002/wer.1660` (abstract read
from the Crossref record).

A year-long full-scale characterisation of aeration dynamics shows that lowering DO set points
improves oxygen-transfer efficiency and that energy savings up to 20\% are feasible, at plant scale.

**Downstream?** It measures energy and cost of a DO decision, but there is no forecast and it is a
wastewater plant, not a farm.

### Recommendation (for authors' decision)

Record 1 is the only one that reports a cost outcome for a schedule built on a DO predictor, and
record 3 is the only one that normalises energy by oxygen transferred. Neither isolates the value of
the forecast. The G6 sentence can therefore be kept only in the narrow form "no retained record
attributes a cost difference to the quality of the forecast at equal oxygen outcome"; the broader
form "no retained record scores a predictor on the decision" is **not** supported by record 1 and
should not be used. Opening the full texts of records 1 and 3 is the remaining step, and it is left
to the authors.

---

## v9 re-check of the four G6 candidates (2026-12-12)

The four records above were opened again on 2026-12-12, because the draft's G6 sentence had generalised
from them further than they support. This note records what each page displayed, in the form the article
now uses: no percentage, RMSE or other result of these records appears in the article body.

| Record | Page opened 2026-12-12 | Outcome actually scored | Forecast in the loop? | Ablation attributing a cost difference to forecast quality? |
|---|---|---|---|---|
| Nakadomari et al. 2026, `10.1016/j.seta.2026.105029` | OpenAlex record (ScienceDirect returned HTTP 400 on 2026-12-10 and 2026-12-12) | Annual electricity use and CO2 of the schedule, under a lower-bound DO constraint | Yes: species-specific DO model inside an economic MPC | **No.** The saving is reported against a baseline case, not against a worse forecast |
| Chen et al. 2025, `10.1007/s10499-024-01791-y` | link.springer.com article page | Prediction error (RMSE, MAE, MAPE) and tracking error (ITAE) | Yes: neural-network MPC fed by the predictor | **No.** No energy or cost outcome is reported |
| Ramesh et al. 2024, `10.1016/j.jtice.2024.105353` | Google Scholar record (Elsevier full text closed; Unpaywall `is_oa = false`) | Oxygen-transfer rate per unit energy, over a 96-day field study | No controller; forecasting is a parallel exercise | **No** |
| Pasini et al. 2021, `10.1002/wer.1660` | OpenAlex record (Crossref abstract also carries it) | Energy and cost of lowering DO set points, full scale, one year | No forecast | **No** |

**Consequence for the manuscript.** Record 1 does score a schedule on cost, so the broad sentence
"the predictor is scored on error, not on the decision" is false and was removed. The narrow sentence
that replaced it — *among the records read, none reports the fuel or energy consequence of a better
forecast at equal oxygen outcome* — is consistent with all four: none of them varies forecast quality
and holds the oxygen outcome fixed. Table VIII's G6 cell states the narrow form and points here.

**Not done.** Full texts of records 1 and 3 were not opened (paywalled, no institutional access from this
session). The methods section of record 1 may contain a sensitivity analysis on the DO model; until it is
read, the narrow sentence is the strongest claim the evidence supports.
