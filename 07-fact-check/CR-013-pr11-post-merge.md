# CHECK REPORT CR-013: PR #11 post-merge check (figure round 3)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | PERTH-08 PR #11 (`perth-08/infographics-round-3`, merge commit `3689075`, already on `origin/main`). Changes in `08-visuals/` only. Captions from the scripts, exported SVGs and `08-visuals/README.md`. CR-013 was free; CR-009, CR-011 and CR-012 are reserved for other work. |
| **Date** | 22 Nov 2026, 7:48 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | No new research. Values re-derived from the cleared section text on `origin/main` (`f8d59b8`): Section 7 from `05-left-landscape/section-7-left-landscape.md`; Sections 3–6, 8, Table 4.1, Appendix B and Appendix J from `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` and the matching working files where those are the live source (Tables 8.9b and J.1–J.2; Section 5.4). Amendment A1 checked against Figure 7.1. Amendment A3 (no [S020] or [S021]) applied to every figure caption and source line. S-IDs checked in `sources/source-log.csv`. `tools/check_study.py --all --report` run on this tree, which is `origin/main` after PR #11 and later A3 commits. |

## Verdict: **FIXES REQUIRED** (0 Critical · 2 Major · 0 Minor)

Every plotted value in PR #11 matches the cleared section text and cards. Derived amounts in Figure 6.3 are labelled derived. Remainders in Figure 7.2 are used for bar length only and are not printed. Census shares are labelled 2021. Scope is the 29 LGAs. The people rule and E-D2 hold: organisations and public roles only; no private individuals; no named individual donors; corporate donors are named by entity, amount and AEC source only. Figure 7.1 meets Amendment A1 and leaves Note 1.18 unchanged (35 organisations, 12 public-event squares, Table 7.10b link counts unchanged at 78, drawn as 57 lines). Captions carry sources. Every cited S-ID exists in the source log.

Two published captions still cite **[S021]**, which Amendment A3 withdraws. That is a Major fix for PERTH-08. No figure cites S020. The plotted data themselves are not Edition 4 figures.

Severity count: **Critical 0 · Major 2 · Minor 0**.

---

## Fixes required (PERTH-08)

1. **Figure 5.1 — drop [S021] from the source line.** Remove `[S021]` from the caption in `fig_5_1_gap_matrix.py`, regenerate `fig-5-1-gap-matrix.png`, `.svg` and `-greyscale.png`, and drop S021 from the figure-list S-ID column in `08-visuals/README.md`. Keep [S009][S010][S237][S175][S012][S013][S180][S236][S014][S015][S184]. Do not invent a replacement ID; Section 5.4 still cites S021 for some gap evidence, and re-sourcing that text is A3 author work, not a figure-data defect. **Major.**

2. **Figure 8.1 — drop [S021] from the source line.** Remove `[S021]` from the caption in `fig_8_1_start_here_timeline.py`, regenerate the three exports, and drop S021 from the README figure-list column. Keep [S167][S003][S236][S009][S221][S222][S180][S237][S010][S175]. The timeline values come from Table 8.9b and Appendix J, not from the withdrawn Edition 4 volunteering rate that [S021] supported in the SH-01 confidence line. **Major.**

---

## 1. Figure 7.1 — left-side connection network (checked first, against A1 and Note 1.18)

Round 3 change: co-hosting is drawn as organisation-to-event lines (12 event squares from Table 7.10a: E1–E11 and E6b). Re-derivation: **35 organisations**, **78 distinct organisation-to-organisation links** in Table 7.10b and `data/fig-7-1-edges.csv` (66 co-hosted, 11 formal/structural, 1 money: ETU WA to The Greens (WA), $2,500), and **57 drawn lines** (12 non-co-host edges + 45 host-to-event lines in `data/fig-7-1-event-hosts.csv`). The script's asserts against Table 7.10b, and the check that Table 7.10a's host lists reproduce every 7.10b co-host partner set, hold. Promotion-only links, venue-only links and the MUA WA / Stop AUKUS WA divergence are not drawn. The sidebar still reports Table 7.10b organisation-level counts on the shared 0–14 scale. The caption states that Section 6 did not record co-hosted events, so link counts are not comparable with Figure 6.1.

Cited S-IDs all exist and match 7.10: events S035, S081, S049, S109, S042, S075, S034, S116, S033, S099, S032, S043, S113; ties S089, S149, S044, S088, S030, S156, S123, S127, S087, S073. None is S020 or S021.

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 7.1-A1 | Organisation level; no person nodes; no centrality measures | Holds. Nodes are organisations plus the 12 public events. Ranking is the organisation-level link count from Table 7.10b, which A1 allows. | — | None |
| 7.1-A2 | Neutral node fills, the same as Fig 6.1 | Holds. Shared `network_common.py`. | — | None |
| 7.1-A3 | No targeting marks or framing | Holds. No watch, monitoring or recommendation element. Note 1.18 unchanged. | — | None |
| 7.1-A4 | Descriptive caption; required wording | Holds, including the incomparability note and “Inclusion is not a label (Section 7 scope note).” | — | None |
| 7.1-A5 | Only the links Section 7.10 counts; 35 / 78 / 57 / 12 | Holds, re-derived as above. | — | None |
| 7.1-A6 | S-IDs exist, match the section, and are not S020/S021 | Holds. | — | None |

---

## 2. Figure 6.1 — right-side connection network

16 organisations and 14 links (formal, money and rivalry) still match the 6.6 table, with amounts from 6.10 as previously cleared in CR-010. The member for Nedlands is a footnote only (“Independent since 25 June 2026” [S190][S191]), a public role, not a node and not named on the figure. Caption sources: [S073][S188][S196][S026][S185]. The incomparability note with Figure 7.1 is present. No S020 or S021.

---

## 3. Figure 6.3 — right-side funding, FY2024–25

Panel (a) totals and panel (b) itemised lines match Section 6.10, including individuals $591,985 (18 lines; not named), E-D1, and the ALP comparison $15,476,384. Derived values are labelled and recomputed: other itemised organisations $854,000 = $7,483,847 − $6,629,847 (“derived balance”); unitemised $10,321,373 = $17,805,220 − $7,483,847 (“derived: total less itemised”), with a distinct hatch and legend. Source [S073] only. The new comparability note (AEC vs WAEC) is accurate. Corporate names are entities only.

---

## 4. Figure 7.2 — left-side funding, disclosed only

Panel (a) matches 7.12 (WAEC 2024–25), including the Greens split ($1,699,577 = $224,203.90 + $645,252.82 + $830,120.28) and WA Socialists $0. Panels (b) Legal and (c) Climate match 7.12 and the Section 7.11 categories. The headline holds: five of the six legal-sector charities are funded mainly by government; CARAD is not ($0.15m of $1,619,521); both climate charities are funded mainly by donations. Remainders are hatched and “not printed.” National totals (EDO, HRLC, CFMEU) are omitted. Sources [S087][S073][S027] exist and fit (S158 is in the 7.12 note for a WAEC expenditure line that is not plotted). Individual donors are never named. The WAEC/AEC comparability note is accurate.

---

## 5. Figure 2.2 — reader's guide, and Figure H.1 — KQ coverage audit

`kq_common.py` recount, using the same text as the scripts: subsection counts 3=10, 4=3, 5=8, 6=14, 7=14, 8=10. Section 7 KQ6 is **13/14**. Each Key Question is tagged in five of the six evidence sections; only Section 8 tags all nine. The printed matrices and the H.1 headline match. Short forms in `KQ_SHORT` are shortened from the approved 15 Nov 2026 Section 2.1 wording and do not change the meaning; the 2.2 caption says so. Rings mark the highest share among Sections 3–7 (any within 0.05 of the top share). No external S-ID is used or required.

---

## 6. Figure 3.2 — sub-region at a glance

Card values for ERP, growth (including the highlighted LGA rates), born overseas, Christian, ever ADF, contests (uncontested) and turnout ranges match cards 3.10.1–3.10.6 exactly. Populations sum to Table 2.1's 2,284,706. Area km² remains omitted, correctly, because the 3.10 fact-row note still names no source for it. The two new rows match the source text: non-pitch venues per 10,000 from Table 4.1 (6.8, 6.8, 2.8, 4.9, 4.3, 4.4), parsed at run time; Liberal Party (WA) presence from the 6.8 Coverage assessment, as in Figure 6.2 (Thin / Strong / Partial / Partial / Thin / Thin, with One Nation's one foothold noted for sub-region 6). The headline is correct: Northern suburbs is the largest sub-region and has the fewest non-pitch venues per resident (2.8); only the Western suburbs are Strong. Census 2021 shares are labelled 2021. Sources [S002][S003][S009][S167][S073][S186][S198][S026][S196] exist and fit. No S020 or S021.

---

## 7. Figures 5.1, 6.2, 8.1 and B.0

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 5.1-01 | 19 gaps: rank, Depth, Breadth, total /25 | Holds against the Section 5.4 table. | — | None |
| 5.1-A3 | Source line must not cite S020 or S021 | Fails. The caption (and README S-ID list) still includes [S021]. The matrix values are study assessments, not Edition 4 counts. | Major | Fix 1 |
| 6.2-01 | Liberal, Nationals and One Nation coverage bands | Holds against the 6.8 Coverage column and 6.9 wording. Nedlands is not counted as Liberal. Sources [S073][S186][S198][S026][S196]. | — | None |
| 8.1-01 | Ranks, scores, windows and milestones | Holds against Table 8.9b and Appendix J (J.1, J.2), including SH-03 “Canning, Armadale” after the review-1 line and “target 6 of 10” in July 2027. Top five unchanged. Caption: “none targets any group.” | — | None |
| 8.1-A3 | Source line must not cite S020 or S021 | Fails. The caption (and README S-ID list) still includes [S021]. | Major | Fix 2 |
| B.0-01 | 15 seats, margins, band shading, rounding note | Holds against Table B.0. Eleven of 15 sit within 3.5 points; Kalamunda (82 votes) is closest. Secret Harbour vote counts remain labelled unverified. Rounding note present, word for word. Burgundy ▲ / ◐ marks replaced by neutral greys; caption: “Shading shows only whether a margin is inside the band” and “not as targets.” Nedlands note is a public role, not a name. Sources [S004][S005][S008]. | — | None |

Figure 2.1 was not re-run in PR #11 and was not re-checked here.

---

## 8. `check_study.py --all --report`

On this tree (`origin/main`, `f8d59b8`, which already includes PR #11): **476 errors, 151 warnings**, 61 files. 20 errors are the same pre-existing S7-ADDR (8) and S7-WATCH (12) hits in `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` reported in CR-010. The other 456 are PAST-ED hits under Amendment A3, still open in author folders and the assembled draft. The checker reads only `.md` files and exempts `08-visuals/README.md`, so it raises **no error from `08-visuals/`**. The [S021] cites in Figures 5.1 and 8.1 are a hand-check finding.

---

## 9. Notes for PERTH-01 (not figure-data defects)

1. Section 5.4 (G12, and some other gap evidence) and the SH-01 confidence line in Table 8.9b still cite [S021]. That is A3 re-sourcing work for the section authors. Once those lines are re-sourced or removed, the figures may need a caption refresh (Fixes 1 and 2 already drop the withdrawn ID).
2. The assembled draft still embeds the old Figure 5.1 source line, including [S021]. Replace the figure files and source lines at reassembly.
3. The CR-010 text notes (6.10 WASA gifts missing from 6.6; 7.10 name inconsistencies; Socialist Alternative–Red Flag tie has no type; 7.8 has no KQ tag; 3.10 Area km² has no source) still hold. The figures continue to follow the text as it stands.
