# CHECK REPORT CR-001: Section 3 (Area profile)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Section** | Section 3: Area profile (PMESII-PT), `02-area-profile/section-3-area-profile.md` plus `02-area-profile/data/*` and Source Log rows S002–S021 |
| **Commit checked** | `7a2268c` (the PERTH-02 handoff). Re-read against `c802e9d`, the latest Section 3 text at `488c474`. See "Changes since 7a2268c". |
| **Date** | 15 Nov 2026 (AWST, UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Version under check** | Version 1.2-draft-PERTH-02-2026-11-15 |

## Verdict: **PASS WITH FIXES** (not yet cleared for the Editor)

There are no Critical findings. Every headline number we re-added or re-checked against a primary source holds. That includes the **11 of 102** uncontested count, which the WAEC primary report now confirms. Five Major findings must be fixed and re-checked by PERTH-07 before Section 3 goes to PERTH-01:
- F01: the 11/102 wording and sourcing
- F07 and F09: overlaps missing from Table 3.1
- F17: a REIWA figure wrongly withdrawn
- F21: facts that rest only on Edition 4

The 21 Minor findings can be fixed in the same pass.

Severity count: **Critical 0 · Major 5 · Minor 21** (26 findings).

### Changes since 7a2268c (c802e9d), and what they address
- c802e9d marks the 11-of-102 figure as "unverified until checked against the WAEC 2025 local government report". **Superseded by F01.** The figure is now verified against WAEC, so remove the flag and re-source it as F01 sets out.
- c802e9d adds a bold sentence on why Forrestfield and Riverton replace Dawesville and Murray-Wellington. **This settles the scope reason** (both dropped seats have no in-scope LGA; verified in F05). It does not touch the overlap errors (F06–F09). It also partly repeats note (b) in different words; see F10.
- No other finding is addressed by c802e9d. Commits `f86c385` and `488c474` do not change Section 3 or its data files.
- Source IDs: Section 3 cites only S001–S021. Those rows are byte-identical between `7a2268c` and `HEAD`, apart from the line-ending normalisation in `6badbbd`, which is not a content change. There are no duplicate IDs in the log. All of Section 3's citations still point to the intended sources. PERTH-05's S022–S166 and PERTH-02's Section 4 rows S167–S171 do not collide with anything Section 3 cites.
- Housekeeping note for PERTH-01, not checked here: commit `6badbbd` (PERTH-02) also carries PERTH-04's `04-right-network/v1.2-draft-04-2026-11-15.md` (6.14 text), because the working tree is shared. 6.14 is not part of this check.

---

## 1. Priority checks

### 1.1 The "11 of 102 uncontested council contests" figure: VERIFIED against the primary source; wording and sourcing need fixing
**Primary source:** WAEC, *2025 Local Government Ordinary Elections – Statewide Report* (PDF created 6 Jul 2026, 120 pp.), https://www.elections.wa.gov.au/sites/default/files/LGE2025/Report/2025-Local-Government-Election-Report.pdf. Downloaded 15 Nov 2026 (HTTP 200) and parsed in full. This is already **S009**, so no new S-number is needed.

**What WAEC counts as a contest.** WAEC's unit is an *election* (a "separate election process"). Each mayoral or Lord Mayor election, each ward councillor election and each whole-of-district councillor election counts as one, no matter how many vacancies it fills. Statewide: "Of the 221 possible elections, 167 were contested and 54 were uncontested", and an election is uncontested when "the number of nominations received was equal to or fewer than the number of vacancies" (report p.10). PERTH-07's parse of Appendix 9 (Results) reproduces 221 elections and 54 uncontested, which confirms the method.

**In-scope result (29 LGAs), from Appendix 9 (pp.46–107):**
- **102 elections, of which 11 were uncontested.** The numerator and denominator are both correct.
- Of the 102, 10 are mayoral or Lord Mayor elections and 92 are councillor elections. Nine councillor elections are whole-of-council, not ward: Perth, Claremont, Cottesloe, Mosman Park, Peppermint Grove, Bassendean, Gosnells, East Fremantle and Kwinana. **"Ward or mayoral contests" is therefore inaccurate.**
- The 11 uncontested elections:
  - Subiaco (Mayor; North)
  - Cambridge (Coast)
  - Mosman Park (Mayor)
  - Peppermint Grove (whole council: every vacancy filled unopposed, so the council did not go to a poll)
  - Wanneroo (North)
  - Mundaring (South)
  - Canning (Beeliar; Nicholson)
  - Armadale (Minnawarra)
  - Fremantle (Central)
- Nedlands held no election: WAEC p.7 says 2 LGs "did not proceed to an election (Nedlands, Port Hedland)". It counts as 0 elections.
- Alternative measure, positions: **15 of 149 positions filled in the 29 councils were elected unopposed.**
- Sub-region split: 15 (2) / 9 (3) / 21 (1) / 22 (1) / 13 (3) / 22 (1). This **matches every sub-region card**.

**Conclusion.** The figure stands. Cite the claim to **[S009] Appendix 9** directly, not to [S020]. Change "ward or mayoral contests" to "elections (mayoral, ward and whole-of-council)". Raise confidence to High. Delete the c802e9d "unverified" flag. The full per-council table is in Annex A.

### 1.2 Table 3.1 and federal overlaps
**Method.**
- State: district polygons for the 2023 distribution, the boundaries used at the 8 Mar 2025 election. Source: Landgate SLIP public service, layer *State Electorates [Current] (LGATE-069)*. That layer holds the 59 districts, including "Secret Harbour", so it is the 2023 distribution. Intersected with *LGA Boundaries (LGATE-233)* and *Localities (LGATE-234)* in MGA2020 zone 50 (EPSG:7850).
- Federal: the ABS ASGS 2025 CED layer, which is a mesh-block approximation of the AEC 2025 divisions and includes Bullwinkel.
- The primary WAEC/Electoral Boundaries WA site (boundaries.wa.gov.au) returned "This website is currently offline" on 15 Nov 2026. The WAEC PDF district maps and the district-by-LGA enrolment XLSX could not be reached. Overlaps are by land area, not by electors. Slivers under about 0.2 km² are treated as generalisation artefacts.

| District | As written | Verified overlap (share of the LGA's area inside the district) | Result |
|---|---|---|---|
| Kalamunda | Kalamunda, Mundaring | Mundaring (97%, Darlington–Wooroloo), Kalamunda (84%) | Correct. Add "(part)" to both (F05). |
| Fremantle | Fremantle, East Fremantle (part), Cockburn (part) | Fremantle (67%: all suburbs except **North Fremantle, which is in Cottesloe district**), East Fremantle (36%), Cockburn (North Coogee; parts of Hamilton Hill, Coogee, Spearwood) | Qualifier missing (F06) |
| Churchlands | Cambridge, Stirling (part) | Cambridge (52%: Wembley, City Beach, Floreat, West Leederville parts), Stirling (16%: Osborne Park, Herdsman, Wembley Downs, Woodlands, Churchlands, Innaloo, Doubleview, Glendalough) | Cambridge is only part (F05) |
| South Perth | South Perth | City of South Perth (97%) | Correct |
| Nedlands | Nedlands, Subiaco, Perth (West Perth) | Subiaco (100%), Nedlands (61%), Perth (33%: **Crawley**, West Perth, Kings Park side), **Cambridge (11%: parts of Floreat, Jolimont, West Leederville, Wembley)**, Claremont sliver (0.18 km², to confirm) | **Cambridge missing (F07)** |
| Bateman | Melville | Melville (40%) | Correct. Add "(part)". |
| Kingsley | Joondalup, Stirling (part) | Joondalup (22%), Stirling (Hamersley), **Wanneroo (1.4 km² of Woodvale)** | Small omission (F08) |
| Forrestfield | Kalamunda (Forrestfield, High Wycombe) | Kalamunda (Forrestfield, Gooseberry Hill, High Wycombe, Maida Vale, Wattle Grove), **Mundaring (Helena Valley, 5.5 km²)**, **Swan (Bushmead, part of Hazelmere, 4.1 km²)** | **Two LGAs missing (F09)** |
| Riverton | Canning, Melville (Bull Creek) | Canning (29%), Melville (Bull Creek; part of Brentwood) | Correct |
| Secret Harbour | Rockingham (southern suburbs); partly outside scope (Madora Bay, Lakelands) | Rockingham (Karnup, Port Kennedy, Secret Harbour, Golden Bay, Singleton), Mandurah (Lakelands, Madora Bay; 14% of the district's area) | Correct, and the out-of-scope part is correctly flagged |
| Dawesville (dropped) | wholly in Mandurah | 100% Mandurah | Correct; drop confirmed |
| Murray-Wellington (dropped) | Murray, Waroona, Harvey | Murray, Waroona (Harvey lies outside the query extent; per the ABC guide), no in-scope LGA | Correct; drop confirmed |

- No Table 3.1 district overlaps Serpentine-Jarrahdale.
- Every 2CP %, vote gap, member and turnout in Table 3.1 matches WAEC S004: 2CP table pp.25–27, margins p.30, turnout table pp.11–12. The vote gaps were recomputed (for example Kalamunda 14,178 − 14,096 = 82).
- Riverton is confirmed as the closest district touching Sub-region 5. The other districts that touch Canning, Gosnells or Armadale are Cannington, Jandakot, Thornlie, Southern River, Armadale, Darling Range (55.07%), Oakford, Belmont and Victoria Park.

**Federal (AEC 2025, ASGS 2025 CED).** All results match the AEC final TCP/TPP CSVs (S008):
- Fremantle: ALP 51,765 v IND 50,365, 50.69%, a gap of 1,400.
- Bullwinkel: ALP 52,865 v LIB 51,799, 50.51%, a gap of 1,066.
- Moore: ALP 52.89%, gained from LIB.
- Curtin: IND 56,118 v LIB 49,230, 53.27%.
- Canning: LIB 56.55% TPP.

Overlap findings:
- **Bullwinkel** spans **Sub-regions 4 and 5**: almost all of Mundaring and Kalamunda, about 39% of Swan, plus the Armadale hills (Roleystone, Bedfordale, most of Kelmscott) and Gosnells (Martin, Orange Grove). See F13.
- **Curtin** covers all six Sub-region 2 councils, all of Subiaco, part of Stirling and Crawley (City of Perth). West Perth is about 99% in the **Division of Perth** (F14).
- **Canning**'s in-scope part is Secret Harbour, Golden Bay, Singleton and Karnup. Port Kennedy is in Brand. Canning also covers about 92% of Serpentine-Jarrahdale by area (F15).
- Moore (Joondalup, Stirling coastal suburbs) and federal Fremantle (Fremantle, East Fremantle, Cockburn, Kardinya/Leeming parts of Melville) are correct.

### 1.3 Sub-region sums (re-added from `data/`)
- All 29 LGAs are in the working table, and each sits in exactly one approved sub-region, matching the kick-off brief and `08-visuals/data/lga_subregion_lookup.csv`. No Peel or Serpentine-Jarrahdale LGA is present.
- The ERP 2024, ERP 2025 and area values in the CSV match `abs-lga-erp-2025-wa.json` exactly. The Census values match `abs-lga-census2021-wa.json`, joined by LGA code; the Cottesloe name carries a trailing space in the ABS file.
- Re-added results: 190,181 / 92,997 / 677,563 / 438,691 / 366,506 / 518,768, total **2,284,706**. That is +52,074 on 2,232,632, or **2.33%**. Shares: 8.3 / 4.1 / 29.7 / 19.2 / 16.0 / 22.7 (sum 100.0). Growth: 1.7 / 1.8 / 2.1 / 2.6 / 2.1 / 2.8 (Sub-region 6 is 2.85%, which rounds to 2.8 to one decimal place).
- 93.1% of Greater Perth GCCSA (2,452,765, +2.4%, highest capital growth rate), verified against S002, ABS Regional population 2024–25, released 31 Mar 2026.
- Area 4,478.9 km² (shown as 4,479). Density 2,777/km² (Inner) and 209/km² (Eastern). Eastern holds 46.8% of the land. The card areas 68.5 / 55.8 / 886.9 / 2,095.3 / 751.7 / 620.7 are all correct.
- Census 2021, population-weighted, with the population back-derived from ABS counts: born overseas 36.6%, Christian 41.8%, secular 41.9%. Sub-region values (born overseas / Christian / secular / ADF ever-served) are all as printed:
  - 1: 38.3 / 36.7 / 45.8 / 2.2
  - 2: 30.7 / 46.0 / 43.9 / 2.9
  - 3: 38.5 / 44.2 / 41.2 / 2.5
  - 4: 33.0 / 41.2 / 41.6 / 2.7
  - 5: 43.6 / 38.5 / 35.5 / 2.1
  - 6: 32.6 / 42.3 / 45.8 / 4.0
- Area ADF ever-served is 2.8%. Rockingham is 2.1 + 4.4 = 6.5. The fastest-growing LGAs are as listed. Stirling is the largest council (254,821).
- **No arithmetic errors found.**

---

## 2. Findings table

| ID | Location (latest text) | Claim as written | Finding | Evidence (source URL) | Severity | Required fix |
|---|---|---|---|---|---|---|
| F01 | §3.1 "Local government", l.55; summary table l.290 | "11 of 102 ward or mayoral contests were uncontested … (unverified …)"; source [S020][S009]; confidence Medium | The count is **correct** against the WAEC primary source. The unit is WAEC's "election", and 9 of the 102 are whole-of-council, not ward. The claim rests on a finding aid (S020). | WAEC 2025 LG report p.10 and App. 9, https://www.elections.wa.gov.au/sites/default/files/LGE2025/Report/2025-Local-Government-Election-Report.pdf | Major | Replace with R01 and remove the "unverified" flag. Cite [S009]; confidence High. |
| F02 | §3.1 l.55 | "Statewide participation … was 29.7% [S009]" | WAEC's overall combined participation is **29.6%** (p.7 snapshot; App. 1; App. 2 total 519,478 of 1,756,518). 29.72% is the *postal-only* average. | S009 pp.7, 23, 28 | Minor | R01 |
| F02a | §3.1 l.55 | "Turnout ran from 24.2% (Cambridge) to 39.8% (Fremantle)" | Correct (S009 App. 2). | S009 App. 2 | — | Re-cite to [S009] (R01) |
| F03 | §3.1 l.55; §3.10.2, §3.10.3 cards | "median vote for the last-placed winner ran from 415 (Cambridge) to 3,093 (Stirling)" | Reproducible from S009 App. 9 only as the median, per council, of the lowest-polling winner's **first-preference** votes across all contested elections, *mayoral included*. Counting ward elections only, East Fremantle (233) and Cottesloe (369) fall below Cambridge. The lowest single winning vote in scope was 233 (East Fremantle). The "about 2,400–3,100" Northern range is correct (Joondalup 2,444; Wanneroo 2,443; Stirling 3,093). | S009 App. 9 | Minor | R01 (define the measure) |
| F04 | §3.1 "What this means", l.58 | "Cambridge, Subiaco, Mosman Park, Canning and Armadale had uncontested or low-vote races" | Incomplete. Peppermint Grove (entire council unopposed), Wanneroo (North), Mundaring (South) and Fremantle (Central) were also uncontested. | S009 App. 9 | Minor | R04 |
| F05 | Table 3.1 (Kalamunda, Churchlands, Bateman rows) | "Kalamunda, Mundaring"; "Cambridge, Stirling (part)"; "Melville" | The LGAs are right, but each covers only part of the council area: Cambridge 52%, Melville 40%, Kalamunda 84%. The Dawesville and Murray-Wellington drops are verified. | Landgate SLIP LGATE-069 x LGATE-233 (new row TBA-1) | Minor | R05 (table) |
| F06 | Table 3.1 Fremantle row | "Fremantle, East Fremantle (part), Cockburn (part)" | North Fremantle (City of Fremantle) is in **Cottesloe** district. Cockburn's part is North Coogee and parts of Hamilton Hill, Coogee and Spearwood. | TBA-1; ABC Fremantle guide (S019) | Minor | R05 |
| F07 | Table 3.1 Nedlands row; card 3.10.1 Voting | "Nedlands, Subiaco, Perth (West Perth)" | **Missing Town of Cambridge** (about 2.4 km²: parts of Floreat, Jolimont, West Leederville, Wembley). The Perth part also includes Crawley (UWA, Kings Park side). Nedlands LGA is only about 61% inside (the rest is in Cottesloe). A 0.18 km² Claremont sliver needs confirming. | TBA-1; ABC Nedlands guide "parts of Floreat, Wembley and West Leederville" (S019) | Major | R05 |
| F08 | Table 3.1 Kingsley row | "Joondalup, Stirling (part)" | Also a small part of City of Wanneroo (1.4 km² of Woodvale). Stirling's part is Hamersley. | TBA-1 | Minor | R05 |
| F09 | Table 3.1 Forrestfield row; card 3.10.4 | "Kalamunda (Forrestfield, High Wycombe)" | **Missing Shire of Mundaring (Helena Valley) and City of Swan (Bushmead, part of Hazelmere)**. The Kalamunda part also includes Gooseberry Hill, Maida Vale and Wattle Grove. All are Sub-region 4, so the sub-region code is unchanged. | TBA-1; ABC Kalamunda guide "Loses Gooseberry Hill to Forrestfield" (S019) | Major | R05 |
| F10 | Table 3.1 bold sentence (c802e9d) and notes (a), (b) | Bold: "next-closest metropolitan seats by 2CP margin"; note (b): "next-closest metropolitan Labor-held districts"; note (a): "PERTH-07 should check them" | The two are factually compatible: after Kingsley (53.46), the next metro districts by 2CP are Forrestfield 54.10 and Riverton 54.23, and no Liberal-held metro seat falls between them. They repeat each other, though, and note (a) is now out of date. | S004 pp.25–27 | Minor | R10 |
| F11 | §3.1 State para | "15,851 votes (57.19%) to … 11,864 (42.81%) … 78.98% turnout; declared 9 Sep 2026 [S005]" | The percentages, turnout, declaration date and candidate names are verified in S005. **The vote counts are not in S005**: the release points to WAEC's by-election results page, a JavaScript app the checker could not read. The counts are internally consistent (15,851 ÷ 27,715 = 57.19%). | https://www.elections.wa.gov.au/about-us/media/releases/2627 | Minor | Mark the counts "(WAEC by-election results page; not yet re-accessed)" or remove them; OQ-3 |
| F12 | §3.1 "Legislative Council (inherited)", l.49; OQ 4 | 37 members: ALP 16, LIB 10, GRN 4, NAT 2, ON 2, AC 1, LCP 1, AJP 1 [S021] | **Verified** against WAEC S004, LC elected members, p.169 (as elected, 8 Mar 2025). | S004 p.169 | Minor | R12. Close PERTH-02's OQ 4. |
| F13 | §3.1 Federal para; card 3.10.4 | "Bullwinkel mixes eastern-suburbs areas in scope with the Avon Valley outside it" | Bullwinkel also takes in **Sub-region 5** (Armadale hills; Gosnells' Martin and Orange Grove), as well as nearly all of Kalamunda and Mundaring and about 39% of Swan. | ABS ASGS 2025 CED (TBA-2); ABC Bullwinkel guide (S019) | Minor | R13 |
| F14 | Card 3.10.1 Voting, l.200 | "Curtin (IND) covers Subiaco and West Perth federally" | Subiaco is correct (100%). West Perth is about 99% in the **Division of Perth** on the ABS CED approximation. The ABC Curtin guide lists West Perth, so the two sources conflict. | TBA-2; S019 | Minor | R14; OQ-2 |
| F15 | §3.1 Federal para | "Canning … most of the division (Mandurah, Murray, Waroona, part of Serpentine-Jarrahdale) is outside scope" | Canning covers about **92% of Serpentine-Jarrahdale** by area, not "part". Its in-scope Rockingham suburbs are Secret Harbour, Golden Bay, Singleton and Karnup. Port Kennedy is in Brand. | TBA-2; ABC Canning guide (S019) | Minor | R15 |
| F16 | §3.1 l.55 | "would bring four-year all-up elections from 2031 … [S010]" | S010 lists "all up four-year election cycles" but **no start year**. "From 2031" is in WALGA's release of 15 Oct 2026. Backfilling and amalgamation are verified in S010. Bill stage 29 Oct 2026 and "in Parliament" are verified in S011. | https://www.wa.gov.au/government/announcements/local-government-reforms-introduced-parliament ; https://walga.asn.au/media-and-resources/media-releases/state-government-introduces-local-government-amendment-and-repeal-bill-to-wa-parliament | Minor | R01 (add TBA-3 for "from 2031") |
| F17 | §3.3 Housing, l.80; summary table l.294 | "listings fell below 2,000 [S013] … Ed4's '2,144 listings' … superseded"; "Rental listings … withdrawn" | **Wrong.** S012 (REIWA, 4 Nov 2026) reports **2,144 properties for rent at the end of October**, 10.5% higher than September. "Below 2,000" was end of September (S013). The Ed4 figure was right and is the latest. The other REIWA figures are verified: $970,000 (+0.5% m/m, +16.4% y/y); rents $750/$700, unchanged; 1.7% vacancy at end Sep, lowest since Nov 2024; median prices fell in the June and Sep quarters; rents at "record highs". | https://reiwa.com.au/news/new-listings-rise-but-sales-are-down-as-spring-selling-season-starts/ ; https://reiwa.com.au/news/perth-vacancy-rate-drops-to-lowest-level-in-nearly-two-years/ | Major | R17 |
| F18 | §3.5 Ownership, l.102; summary table | "The 7 Nov draft's '6 Nov, 96.95%' came from a secondary report [S016] and is superseded" | 96.95% is the **proxy-instruction** "for" share for Item 11 in the same ASX poll results. The poll result was 97.56%. AdNews quoted the proxy figure. The AGM on 5 Nov, the rename, SXL to SMG from Tue 10 Nov, the mastheads and the Jan 2026 scheme completion (S017) are verified. 6PR/Tapt is verified (S018). | S015 (ASX poll results, 5 Nov 2026); S014; S017; S018 | Minor | R18 |
| F19 | Card 3.10.2 "What this means", l.220 | "Two Liberal seats and the Opposition Leader's own seat are each decided by under 1,600 votes" | Only **two** Liberal seats are under 1,600: Churchlands (636, the Opposition Leader's seat) and Nedlands (1,531). Cottesloe's gap is 3,202 (16,019 v 12,817). | S004 pp.25–27 | Minor | R19 |
| F20 | §3.10 "Fact rows", l.193; card Character bullets citing [S020] | "council contest figures are re-tabulated from Edition 1 Table 4 … [S020][S009]" | The values are correct but should cite the primary source. | S009 App. 2, App. 9 | Minor | R20 |
| F21 | §3.2 Emergency volunteers; §3.3 Industry; §3.4 inherited denominations and volunteering; §3.5 SGH 23.2% and Table 3.2 leans; §3.6 Infrastructure; §3.7 demersal closure; card gap codes and right-side nodes | Facts cited to [S021] only | Edition 4 is a finding aid, not evidence. Under the brief, these must not carry facts on their own. They are labelled "inherited" with Medium or Low confidence, which is transparent but not sufficient. The highest-risk item is "October 2026 threats against MPs' offices": a security claim resting on S021 alone. | S021 (file) | Major | R21 |
| F22 | Source Log S020, S021 | S020 B2; S021 B3 | Internal compilations: the reliability of the underlying evidence cannot be judged from them. | — | Minor | Proposed grade changes, §4 |
| F23 | Cards 3.10.1–3.10.6 "Right-side nodes" | Lists CCIWA, Property Council, chambers of commerce and RSL sub-branches under right-side nodes | Non-partisan bodies listed as right-side nodes is a characterisation the evidence does not support. It risks breaching the descriptive standard, even though the text adds "(non-partisan)". | Brief, Running order 5–6 | Minor | R23 |
| F24 | Card header rows (6 tables) | "Born overseas / Christian / Ever ADF" | Census year missing from the column labels. | Brief: Census 2021 labelled as 2021 | Minor | Rename the columns "Born overseas (2021) / Christian (2021) / Ever ADF (2021)" |
| F25 | Table 3.2; §3.8 table; §3.1 "What this means" | No KQ tag or confidence line on Tables 3.2 and 3.8; "Secret Harbour remains the most-watched seat in WA" | Missing KQ and confidence labels, and an unlabelled assessment. | Brief: KQ tags, confidence labels | Minor | Add "KQ5, KQ8. Confidence: Medium." after Table 3.2 and "KQ7, KQ9. Confidence: Medium." after Table 3.8. Rewrite as "Secret Harbour is likely to stay closely watched (assessment) …" |
| F26 | Source Log S019 | ABC guides graded B1 | Boundary descriptions are secondary, and one conflicts with the boundary data (F14). | TBA-2 | Minor | Propose B2 (§4) |

**Verified as written, no fix needed:**
- S002 figures
- the S003-derived shares
- §3.1 state results, the 46/7/6 seat split, Kalamunda as the closest district and note (d)'s 0.84% Fremantle margin print (S004 p.30)
- the Secret Harbour percentages, turnout and declaration (S005)
- One Nation as the first WA lower-house seat (S006)
- One Nation WA "Name changed – 10 November 2026", 6 Oct to 6 Nov dates, PHON registered 28 Aug 2024, no open applications (S007)
- all federal results (S008)
- the bill's contents and stage (S010, S011)
- the REIWA prices and rents
- Seven Media Group facts (S014, S015, S017)
- Tapt/6PR (S018)
- the 3.10.5 Riverton candidates (Liberal and Australian Christians both fielded candidates, S004 p.22ff)
- civic calendar dates: 16 Oct 2027 is the third Saturday and the WAEC term-expiry date in S009 App. 9; 10 Mar 2029 is the second Saturday in March; the next ABS regional population release is 25 Mar 2027

**People rule:** passed. Only office-holders and declared candidates are named, in public roles. No private details appear. Personal material in the ABC article was not used.

**Legitimate-use test:** passed. Every "What this means" and start-here item is lawful public civic activity: electorate offices, council consultations, electors' meetings, volunteering. Nothing targets left-side groups. Seats are framed as responsiveness, not targets.

---

## 3. Exact replacement text

**R01 (F01, F02, F03, F16): §3.1 "Local government" paragraph, replace the whole paragraph:**
> **Local government (fact).** Statewide participation in the 2025 ordinary elections was 29.6% (postal elections 29.7%) [S009]. Across the 29 in-scope councils, **11 of 102 elections (mayoral, ward and whole-of-council) were uncontested** in 2025, and 15 of the 149 positions filled were elected unopposed. Peppermint Grove's whole council was elected unopposed, and Nedlands held no ordinary election [S009, App. 9; p.7]. Turnout ran from 24.2% (Cambridge) to 39.8% (Fremantle) [S009, App. 2]. Taking each contested election's lowest-polling successful candidate, the per-council median first-preference vote ran from 415 (Cambridge) to 3,093 (Stirling); the lowest single winning vote was 233 (East Fremantle) [S009, App. 9]. Statewide, 54 of 221 elections were uncontested [S009]. This replaces Ed4's 39-LGA count of 16 of 120. The Local Government Amendment and Repeal Bill 2026, introduced 14 Oct 2026, would bring all-up four-year election cycles, wider next-in-line backfilling of vacancies and a voluntary amalgamation pathway [S010]; WALGA reports the all-up cycle would start from 2031 [S-TBA-3]. A bill tracker records the latest stage as 29 Oct 2026, still in Parliament [S011]. Plan on the 16 Oct 2027 ordinary elections. Confidence: High. KQ2, KQ3, KQ7, KQ9.

**Summary table row (l.290), replace with:**
> `| Uncontested council contests 2025 | 16 of 120 (39 LGAs) | 11 of 102 elections (29 LGAs); 15 of 149 positions unopposed | [S009] |`

**R04 (F04): §3.1 "What this means", replace the sentence beginning "In councils,":**
> In councils, every vacancy in Peppermint Grove and at least one election in Subiaco (2), Canning (2), Cambridge, Mosman Park, Wanneroo, Mundaring, Armadale and Fremantle went uncontested in 2025, and Cambridge's winners needed the fewest votes [S009].

Also replace the start-here bullet with: "WAEC Local Government Candidates page, plus the election pages of Peppermint Grove, Subiaco, Canning, Cambridge, Mosman Park, Wanneroo, Mundaring, Armadale and Fremantle."

**R05 (F05–F09): Table 3.1 "In-scope LGAs it overlaps" column, replace the cells:**

| District | Replacement cell |
|---|---|
| Kalamunda | Kalamunda (part), Mundaring (most) |
| Fremantle | Fremantle (all but North Fremantle, which is in Cottesloe), East Fremantle (part), Cockburn (part: North Coogee, parts of Hamilton Hill, Coogee, Spearwood) |
| Churchlands | Cambridge (part), Stirling (part: Osborne Park, Innaloo, Doubleview, Wembley Downs, Churchlands, Woodlands, Glendalough) |
| South Perth | South Perth (most) |
| Nedlands | Subiaco, Nedlands (part), Perth (part: West Perth, Crawley), Cambridge (part: Floreat, Jolimont, West Leederville, Wembley) |
| Bateman | Melville (part) |
| Kingsley | Joondalup (part), Stirling (Hamersley), Wanneroo (small part of Woodvale) |
| Forrestfield (added) | Kalamunda (part: Forrestfield, High Wycombe, Maida Vale, Gooseberry Hill, Wattle Grove), Mundaring (Helena Valley), Swan (Bushmead, part of Hazelmere) |

The sub-region codes are unchanged. Card 3.10.1 Voting should read "Nedlands district takes in Subiaco, West Perth, Crawley and parts of Floreat and Wembley".

**R10 (F10): replace the bold sentence and notes (a) and (b):**
> **Forrestfield and Riverton replace Dawesville and Murray-Wellington, which overlap no in-scope LGA. After Kingsley, they are the next-closest metropolitan districts by 2CP (both Labor-held), and Riverton gives Sub-region 5 a seat on the list; both sit outside the 3.5-point band.**
> Notes: (a) LGA overlaps were checked by PERTH-07 against the 2023-distribution district boundaries (Landgate LGATE-069) intersected with LGA boundaries, by land area [S-TBA-1]; they are not elector-weighted.

Renumber (c) and (d) as (b) and (c). Change the closing line to "Confidence: High for results and LGA overlaps."

**R12 (F12):**
> **Legislative Council (fact, as elected 8 Mar 2025).** 37 members: Labor 16, Liberal 10, Greens 4, Nationals 2, One Nation 2, Australian Christians 1, Legalise Cannabis 1, Animal Justice 1 [S004, p.169]. Changes since the election are not checked here. Confidence: High. KQ2, KQ5.

**R13 (F13): §3.1 Federal paragraph, replace the Bullwinkel sentence:**
> Bullwinkel spans Sub-regions 4 and 5: nearly all of Kalamunda and Mundaring, part of Swan, the Armadale hills (Roleystone, Bedfordale, most of Kelmscott) and Gosnells' Martin and Orange Grove, plus the Avon Valley outside scope [S-TBA-2][S019].

Card 3.10.4 Voting: change "(partly outside scope, Avon Valley)" to "(also covers Sub-region 5's Armadale hills and Martin/Orange Grove; Avon Valley outside scope)". Card 3.10.5 Voting: change "Bullwinkel takes in Roleystone (Armadale)" to "Bullwinkel (ALP 50.51%, 1,066 votes) takes in the Armadale hills and Gosnells' Martin and Orange Grove [S008][S-TBA-2]".

**R14 (F14): card 3.10.1 Voting:**
> … Curtin (IND) covers Subiaco and all six Western-suburbs councils; West Perth sits in the Division of Perth [S008][S-TBA-2].

**R15 (F15): §3.1 Federal paragraph, Canning sentence:**
> Canning (Andrew Hastie, LIB, 56.55% TPP) overlaps the study area only through the southern City of Rockingham suburbs of Secret Harbour, Golden Bay, Singleton and Karnup; most of the division (Mandurah, Murray, Waroona and most of Serpentine-Jarrahdale) is outside scope [S008][S-TBA-2].

**R17 (F17): §3.3, replace from "The vacancy rate was …" to "… superseded.":**
> The vacancy rate was 1.7% at the end of September, the lowest since November 2024 [S013]. Listings for rent rose to 2,144 at the end of October, 10.5% higher than September [S012]. REIWA says median sale prices fell in both the June and September quarters, and rents are at "record highs" [S012]. These are Perth-metro figures, not study-area figures. Ed4's "$965,000" is superseded.

Summary table row: `| Rental listings | 2,144 (end Oct) | 2,144 at end Oct confirmed (end Sep was below 2,000) | [S012][S013] |`

**R18 (F18): §3.5, replace the sentence beginning "The 7 Nov draft's":**
> The 7 Nov draft's "6 Nov, 96.95%" quoted AdNews [S016], which reported the proxy-instruction figure; the poll result in the ASX release was 97.56% [S015].

Summary table: "AGM 5 Nov; 97.56% on the poll (96.95% was the proxy figure); SMG from 10 Nov".

**R19 (F19): card 3.10.2 "What this means", first sentence:**
> The Opposition Leader's Churchlands (636 votes) and Liberal-held Nedlands (1,531) are each decided by under 1,600 votes, Cottesloe by about 3,200, alongside an independent federal seat.

**R20 (F20): §3.10 Fact rows:**
> … council contest figures, turnout and last-winner votes are from the WAEC 2025 local government report, Appendices 2 and 9 [S009].

In cards 3.10.2, 3.10.3, 3.10.5 and 3.10.6, change [S020] to [S009].

**R21 (F21): for every item cited only to [S021], either (a) re-source it to a primary source, or (b) prefix it "Unverified (Ed4 only):", set it to Confidence: Low and keep it out of key findings and "What this means" text.** Specific edits:
- §3.2: delete "Ed4 also recorded October 2026 threats against MPs' offices, which bear on event safety [S021]" unless PERTH-02 re-sources it to a police, Parliament or major news report. Replace it with: "Organisers should follow venue and police advice for any event with an elected member (assessment)."
- §3.6: "Unverified (Ed4 only): the new Midland Station … opened Feb 2026; Karnup … about 2028; Byford extension opened Oct 2025 [S021]. Confidence: Low."
- §3.7: "Unverified (Ed4 only): West Coast demersal closure since 1 Jan 2026 … [S021]. Confidence: Low."
- §3.5: "SGH 23.2% (unverified, Ed4 only) [S021]". In Table 3.2, the "Documented lean" cells citing [S021] become "Unverified (Ed4)".
- §3.2 DFES, §3.3 industry and §3.4 denominations and volunteering are already flagged; change them to "Unverified (Ed4 only) … Confidence: Low".

**R23 (F23):** in each card, split the bullet into "**Right-side nodes (descriptive):** [party branches, MPs, Mannkal Foundation, One Nation …]" and "**Non-partisan stakeholders:** CCIWA, Property Council, chambers of commerce, RSL sub-branches, shooting associations (if not party-affiliated)".

---

## 4. Source Log changes

Per PERTH-01's steering, `sources/source-log.csv` is **not** edited in this check. New primary sources are in `07-fact-check/CR-001-source-rows.csv`, with the S-ID set to `TBA` and flagged for the master log under the 15 Nov repo rule.

**New rows (TBA, in CR-001-source-rows.csv):**
1. **TBA-1** Landgate SLIP public Boundaries MapServer: LGATE-069 (2023-distribution districts), LGATE-233 (LGAs), LGATE-234 (localities). A, 2 (official data; overlaps derived by PERTH-07).
2. **TBA-2** ABS ASGS 2025 CED (mesh-block approximation of AEC 2025 divisions). A, 2.
3. **TBA-3** WALGA media release, 15 Oct 2026 ("from 2031"). B, 2.

**Proposed corrections to existing rows (for PERTH-07 to apply to the master log once the CSV is free):**

| ID | Field | Current | Proposed | Reason |
|---|---|---|---|---|
| S009 | date_accessed / credibility / used_in | 2026-10-23 / 2 / "3.1; 3.10 (contest counts via S020 tabulation)" | 2026-11-15 / 1 / "3.1; 3.10 (contest counts, turnout, last-winner votes: Apps 1, 2, 9)" | Re-accessed and tabulated directly |
| S004 | date_accessed / used_in | 2026-11-07 / "3.1; 3.10" | 2026-11-15 / "3.1 (incl. LC composition p.169); 3.10" | Verified this check |
| S005 | title note | — | add "(vote counts not in release; see WAEC by-election results page)" | F11 |
| S015 | credibility / title | A2 | A1; add "(Item 11: 97.56% poll, 96.95% proxy)" | Primary ASX filing, confirmed |
| S016 | title | "reports 96.95%; superseded by S015" | "reports 96.95% (proxy figure); poll figure in S015" | F18 |
| S019 | credibility | 1 | 2 | Secondary geography; conflicts with boundary data (F14) |
| S020 | reliability / credibility / used_in | B / 2 / "3.1; 3.10" | F / 6 / "finding aid only; no facts carried" | After R01 and R20 it carries no facts |
| S021 | reliability / credibility | B / 3 | F / 6 | Internal compilation; items carried must be marked unverified (F21) |

All S002–S021 URLs returned HTTP 200 on 15 Nov 2026 (AWST), except S016 (AdNews), which returns 403 to scripted requests but loads normally through a page fetch. The URL is valid. Access dates are ISO and AWST. ID format is S### throughout.

---

## 5. Open Questions (Appendix I entries; listed here, not in a separate file, per PERTH-01's steering)

| OQ | Question | Owner | KQ | Blocking? |
|---|---|---|---|---|
| OQ-1 | Electoral Boundaries WA (boundaries.wa.gov.au) was offline on 15 Nov 2026. Re-check the Table 3.1 overlaps against the official 2023 district PDFs or the "Enrolment by District × LG Locality" XLSX (elector-weighted). In particular, check the 0.18 km² Claremont sliver in Nedlands and the Woodvale (Wanneroo) part of Kingsley. | PERTH-07 | KQ2 | No |
| OQ-2 | Curtin and West Perth: the ABC guide says Curtin includes West Perth; the ABS ASGS 2025 CED puts about 99% of West Perth in the Division of Perth. Confirm on the AEC 2024 WA redistribution maps. | PERTH-07 | KQ2 | No |
| OQ-3 | Secret Harbour by-election vote counts (15,851 / 11,864): confirm on the WAEC by-election results page (JavaScript app, not machine-readable here) and log it as a source. | PERTH-02 | KQ2 | No |
| OQ-4 | Re-source or remove every S021-only fact (F21). The Oct 2026 "threats against MPs' offices" item comes first. | PERTH-02 | KQ1, KQ3, KQ4, KQ8 | **Yes, for the affected sentences** |
| OQ-5 | Assign master S-numbers to TBA-1 to TBA-3 after the last row in `sources/source-log.csv`, and apply the §4 grade changes. | PERTH-07 | — | No |

PERTH-02's own Section 3 open questions: no. 3 (overlaps) is answered by F05–F09; no. 4 (LC) is closed by F12; the second half of no. 7 (re-verify the contest counts against WAEC) is closed by F01. The rest stay open.

---

## Annex A. 2025 council elections by in-scope LGA (from S009, Appendices 2 and 9)

| Sub-region | LGA | Elections held (WAEC) | Uncontested (which) | Turnout % (App. 2) | Median lowest winning vote (all contested elections) |
|---|---|---|---|---|---|
| 1 | Perth | 2 | 0 (—) | 30.2 | 951 |
| 1 | Vincent | 2 | 0 (—) | 26.7 | 1103 |
| 1 | Subiaco | 5 | 2 (Mayor, North) | 30.6 | 512 |
| 1 | South Perth | 4 | 0 (—) | 32.5 | 972 |
| 1 | Victoria Park | 2 | 0 (—) | 28.9 | 891.5 |
| 2 | Cambridge | 2 | 1 (Coast) | 24.2 | 415 |
| 2 | Nedlands | 0 | 0 (—) | no election | — |
| 2 | Claremont | 2 | 0 (—) | 33.3 | 1023 |
| 2 | Cottesloe | 2 | 0 (—) | 38.0 | 922 |
| 2 | Mosman Park | 2 | 1 (Mayor) | 37.5 | 627 |
| 2 | Peppermint Grove | 1 | 1 (Peppermint Grove) | all unopposed | — |
| 3 | Stirling | 7 | 0 (—) | 25.6 | 3093 |
| 3 | Joondalup | 7 | 0 (—) | 28.9 | 2444 |
| 3 | Wanneroo | 7 | 1 (North) | 25.4 | 2443 |
| 4 | Bayswater | 4 | 0 (—) | 30.2 | 1696 |
| 4 | Bassendean | 1 | 0 (—) | 28.0 | 575 |
| 4 | Belmont | 4 | 0 (—) | 28.5 | 778.5 |
| 4 | Swan | 5 | 0 (—) | 27.1 | 2006 |
| 4 | Kalamunda | 4 | 0 (—) | 28.0 | 1073 |
| 4 | Mundaring | 4 | 1 (South) | 27.4 | 938 |
| 5 | Canning | 5 | 2 (Beeliar, Nicholson) | 31.0 | 1499 |
| 5 | Gosnells | 1 | 0 (—) | 31.7 | 1497 |
| 5 | Armadale | 7 | 1 (Minnawarra) | 28.9 | 1086 |
| 6 | Fremantle | 5 | 1 (Central) | 39.8 | 968.5 |
| 6 | East Fremantle | 2 | 0 (—) | 33.6 | 686.5 |
| 6 | Melville | 6 | 0 (—) | 29.8 | 1835 |
| 6 | Cockburn | 4 | 0 (—) | 31.0 | 2542 |
| 6 | Kwinana | 1 | 0 (—) | 28.0 | 727 |
| 6 | Rockingham | 4 | 0 (—) | 28.7 | 2463 |

Totals: **102 elections, 11 uncontested**; 149 positions filled, 15 unopposed. Medians of .5 come from an even number of elections. "Median lowest winning vote" pools mayoral and councillor elections and uses first-preference votes.

## Annex B. Method notes
- The WAEC LG report was parsed with `pdftotext -layout`. Each "Candidate … Votes … Expiry of term" block counts as one election; "Total Valid Votes 0" with "Elected Unopposed" marks an uncontested one. The statewide control totals of 221 elections and 54 uncontested match WAEC p.10.
- Spatial overlaps were computed with shapely 2.2 in EPSG:7850 from the Landgate SLIP and ABS ASGS public ArcGIS services, queried 15 Nov 2026 between 10:25 and 10:30 AWST. Shares are of land area. River and estuary areas inside district polygons are excluded because LGA polygons are land only.

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-02 Area Profile Analyst (apply fixes R01–R23); PERTH-01 Editor/Assembler (status)
- **Version:** CR-001 on Version 1.2-draft-PERTH-02-2026-11-15 (checked at 7a2268c; re-read at c802e9d / 488c474)
- **Status:** PASS WITH FIXES. **Not yet cleared for the Editor.** Five Major findings (F01, F07, F09, F17, F21) must be applied, then PERTH-07 re-checks the changed lines. No Critical findings. The 11-of-102 figure is verified against WAEC and can be used once reworded (R01).
- **Delivered:** `07-fact-check/CR-001-section-3.md` (this report); `07-fact-check/CR-001-source-rows.csv` (3 new primary-source rows, S-ID TBA). `sources/source-log.csv` and PERTH-02's section file were not edited.
- **Key Questions covered:** KQ1, KQ2, KQ3, KQ5, KQ7, KQ8, KQ9 (as checked in Section 3)
- **Sources used:** S002–S021 re-opened. S009 (WAEC LG report) is now the primary source for all council figures. New, flagged for the master log: TBA-1 Landgate SLIP boundaries, TBA-2 ABS ASGS 2025 CED, TBA-3 WALGA release.
- **Confidence:** High for re-added population and Census arithmetic, election results and council counts (primary sources). Medium-High for district and division overlaps (official boundary data, area-based; the official boundaries site was offline).
- **Open questions:** OQ-1 to OQ-5 (§5). OQ-4 blocks the affected sentences.
- **Legitimate-use test:** Passed. Public sources only. Public roles only. Nothing targets left-side groups. F23 (labelling non-partisan bodies as right-side nodes) is a descriptive-standard fix, not a legitimate-use failure.
