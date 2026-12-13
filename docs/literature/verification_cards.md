# Verification cards — the 13 charted records (Table XXII)

Run: 2026-12-12. Each card compares what **Table XXII prints** with what the **publisher page or the
Crossref record** displayed when it was opened on that date. Pages were opened in the browser; where a
page returned a bot gate (Cloudflare "Just a moment…"), the record is marked `publisher page blocked`
and the fields come from the Crossref record of the same DOI, which is stated per card.

> **This is a consistency check by the same assistant that built Table XXII. It is not the
> independent spot-check by the authors, which is described in `SPOTCHECK_PROTOCOL.md` and is still
> to be done.**

Legend: `match` = same content (abbreviations allowed); `omission` = the table prints less than the
page, nothing false; `mismatch` = different content, must be corrected.

---

## 1. Q3-031-spr — match

| Field | Page (nature.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | An aquaculture simulator for rainbow trout (*Oncorhynchus mykiss*) based on a fish schooling behavioral model and a dynamic energy budget | — (not printed) |
| authors | Takahashi, Yuki; Yoshida, Taishu; Yamazaki, Yuto; Takahashi, Eisuke; Yamaha, Etsurou; Komeyama, Kazuyoshi (6) | Takahashi et al., 6 |
| year | 2026-02-07 | 2026 |
| venue | Scientific Reports 16, article 7706 | Scientific Reports 16, art. 7706 |
| DOI | 10.1038/s41598-026-39028-y | 10.1038/s41598-026-39028-y |

**Diff:** match on every printed field.

## 2. Q3-096 — match

| Field | Page (tandfonline.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Agent-Based Simulation Models in Fisheries Science | — |
| authors | Kevin Haase; Oliver Reinhardt; Wolf-Christian Lewin; Marc Simon Weltersbach; Harry V. Strehlow; Adelinde M. Uhrmacher (6) | Haase et al., 6 |
| year | 2023 | 2023 |
| venue | Reviews in Fisheries Science & Aquaculture, Vol. 31, No. 3 | Rev. Fisheries Sci. & Aquaculture 31(3) |
| DOI | 10.1080/23308249.2023.2201635 | 10.1080/23308249.2023.2201635 |

**Diff:** match. The page reached after a Cloudflare challenge; the meta tags carried the journal and
the author list.

## 3. Q2-072 — match (publisher page blocked)

| Field | Crossref record for 10.1155/jece/4595088 | Table XXII |
|---|---|---|
| title | A Data-Driven LSTM Framework for Real-Time Monitoring and Prediction of Aquaculture Water Quality Dynamics | — |
| authors | Phat Nguyen Huu (1) | Nguyen Huu, 1 |
| year | 2026 | 2026 |
| venue | Journal of Electrical and Computer Engineering, vol. 2026 | J. Electr. Comput. Eng. |
| DOI | 10.1155/jece/4595088 | 10.1155/jece/4595088 |

**Diff:** match on every printed field. Wiley returned HTTP 403 (bot gate) on 2026-12-10 and again on
2026-12-12, so the Crossref record was used.

## 4. Q1-001-ieee — match

| Field | Page (ieeexplore.ieee.org/document/11633207, 2026-12-12) | Table XXII |
|---|---|---|
| title | Model-Based Control of Dissolved Oxygen in Recirculating Aquaculture Systems: An Energy Efficiency Approach for Red Tilapia Growth Optimization | — |
| authors | Gonzalo Alberto Alvarez Garcia; Ramiro Arango; Jose Bestier Padilla Bejarano (3) | Alvarez Garcia et al., 3 |
| year | 2026 (conference 06–09 July 2026) | 2026 |
| venue | 2026 6th International Conference on Electrical, Computer and Energy Technologies (ICECET) | ICECET (IEEE) |
| DOI | no DOI displayed; landing page address printed | no DOI displayed; ieeexplore.ieee.org/document/11633207 |

**Diff:** match. The abstract rendered on 2026-12-12 (it did not on 2026-12-10); see the article's
Appendix A note.

## 5. Q1-046-spr — match

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | AI-Powered Generative Models for Predictive and Optimized Aquaculture Water Management | — |
| authors | Akhter, Md. Shoeab; Ratul, Sakibul Islam; Chowdhury, Upoma; Miah, M. Shohidullah; Mirza, M. Jabed Ali; Hossain, Ahamad (6) | Akhter et al., 6 |
| year | 2026 | 2026 |
| venue | Springer book chapter, pp. 113–133 | Springer book chapter |
| DOI | 10.1007/978-3-032-19012-3_8 | 10.1007/978-3-032-19012-3_8 |

**Diff:** match; the table omits the page range, which is an omission, not an error.

## 6. Q6-074-spr — match

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | On Stability and Learning of Competitive Equilibrium in Generalized Fisher Market Models: A Variational Inequality Approach | — |
| authors | Datar, Mandar (1) | Datar, 1 |
| year | 2026 | 2026 |
| venue | Springer book chapter (GameNets), pp. 42–60 | GameNets (Springer) |
| DOI | 10.1007/978-3-032-12915-4_3 | 10.1007/978-3-032-12915-4_3 |

**Diff:** match.

## 7. Q1-098 — match

| Field | Page (aiche.onlinelibrary.wiley.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | A simulation based water quality parameter control of aquaponic system employing model predictive control strategy incorporation with optimization technique | — |
| authors | Pragnaleena Debroy; Priyanka Majumder; Lalu Seban (3) | Debroy et al., 3 |
| year | 2025-01-01 | 2025 |
| venue | Environmental Progress & Sustainable Energy 44, e14530 | Environ. Prog. Sustain. Energy |
| DOI | 10.1002/ep.14530 | 10.1002/ep.14530 |

**Diff:** match; the table omits volume and article number (omission).

## 8. Q2-032 — match

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Time-series-decomposition model combined with pre-trained LSTM: real-time prediction of dissolved oxygen concentration suitable for automated aquaculture feeding system | — |
| authors | Kim, Woojae; Jun, Myoungjae; Cho, Yeong-Jun; Jeong, Hieyong (4) | Kim et al., 4 |
| year | 2025-11 | 2025 |
| venue | International Journal of Data Science and Analytics 20, 6375–6389 | Int. J. Data Sci. Anal. |
| DOI | 10.1007/s41060-025-00826-8 | 10.1007/s41060-025-00826-8 |

**Diff:** match.

## 9. Q3-036 — match

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Agent-Based Modeling Approach in Single Fish Population Management | — |
| authors | Anh, Tran Thi Quynh; Nguyen-Huu, Tri; Nguyen-Ngoc, Doanh (3) | Anh et al., 3 |
| year | 2025 | 2025 |
| venue | Springer book chapter, pp. 302–316 | Springer book chapter |
| DOI | 10.1007/978-981-96-6389-7_27 | 10.1007/978-981-96-6389-7_27 |

**Diff:** match.

## 10. Q4-056 — match

| Field | Page (mdpi.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Modeling and Control Strategies for Energy Management in a Wastewater Center: A Review on Aeration | — |
| authors | Jamaludin, Mukhammad; Tsai, Yao-Chuan; Lin, Hao-Ting; Huang, Chi-Yung; Choi, Wonjung; Chen, Jiang-Gu; Sean, Wu-Yang (7) | Jamaludin et al., 7 |
| year | 2024-07 | 2024 |
| venue | Energies 17(13), article 3162 | Energies 17(13), art. 3162 |
| DOI | 10.3390/en17133162 | 10.3390/en17133162 |

**Diff:** match.

## 11. Q3-041 — match

| Field | Page (tandfonline.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | An intelligent control system for building aquaculture based on model-free adaptive control | — |
| authors | Haohua Qin; Yuhua Dong; Lantian Guo; Luxin Man; Sheng Chai (5) | Qin et al., 5 |
| year | 2023 | 2023 |
| venue | Ferroelectrics, Vol. 609, No. 1 | Ferroelectrics |
| DOI | 10.1080/00150193.2023.2198956 | 10.1080/00150193.2023.2198956 |

**Diff:** match; volume and issue are omitted from the table (omission).

## 12. Q3-016 — match, with a reported omission

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Optimal fish densities and farm locations in Norwegian fjords: a framework to use a PSO algorithm to optimize an agent-based model to simulate fish disease dynamics | — |
| authors | Alaliyat, Saleh; Yndestad, Harald; Davidsen, Pål I. (3) | Alaliyat et al., 3 |
| year | 2019-06 | 2019 |
| venue | Aquaculture International 27, 747–770 | Aquaculture International 27 |
| DOI | 10.1007/s10499-019-00366-6 | 10.1007/s10499-019-00366-6 |

**Diff:** match on the printed fields. **Reported:** the table prints the volume but not the page range
747–770. This is an omission, not a wrong field, so Table XXII was **not** changed; the authors may add
it (one-line edit) if they want the reference complete.

## 13. Q1-042-spr — match

| Field | Page (link.springer.com, 2026-12-12) | Table XXII |
|---|---|---|
| title | Development and Experimental Validation of a Cyber-Physical System for Adaptive Control in Pond Aquaculture | — |
| authors | Borzin, Roman; Kravets, Alla (2) | Borzin & Kravets, 2 |
| year | 2027 | 2027 |
| venue | Springer book chapter, pp. 347–360 | Springer book chapter |
| DOI | 10.1007/978-3-032-35010-7_28 | 10.1007/978-3-032-35010-7_28 |

**Diff:** match.

---

## Summary

| Outcome | Count | Records |
|---|---|---|
| match on every printed field | 13 | all |
| omission (nothing false printed) | 4 | Q1-046-spr, Q1-098, Q3-041, Q3-016 |
| mismatch | **0** | — |
| publisher page blocked, Crossref used | 1 | Q2-072 |
| Cloudflare challenge passed | 3 | Q3-096, Q1-098, Q3-041 |

No field of Table XXII was wrong, so no field of Table XXII was changed. The four omissions are
reported for the authors to decide on.
