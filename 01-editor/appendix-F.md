# Greater Perth Civic Area Study and Engagement Plan
## Appendix F: Data notes
**Version 1.2-draft-PERTH-01-2026-11-22** · as at Sunday 22 November 2026 (AWST, UTC+8) · Classic Formal

This appendix records how the data in this edition were handled: the geography, the derived figures, the limits of each dataset, and the method notes that govern Sections 6, 7, 8.7 and 8.8. Definitions adopted during fact-check (including E-D1 and E-D2) are in Appendix E. Open evidence items are in Appendix I.

---

**Study-area geography.** The study covers the 29 local governments in WALGA's metropolitan zones [S001], grouped into the six sub-regions approved on 15 November 2026 (AWST). Each LGA is whole in one sub-region. Serpentine-Jarrahdale, the Peel councils (Mandurah, Murray, Waroona, Boddington) and the outer shires (Chittering, Gingin, Northam, Toodyay, York) are out of scope. Sub-region totals in Table 2.1 and Section 3 are sums of ABS LGA estimated resident population at 30 June 2025 [S002]. Growth is (ERP 2025 − ERP 2024) ÷ ERP 2024. The 29-council total is 2,284,706 (2.3% annual growth). It must not be swapped with the ABS Greater Perth statistical-area figure (2,452,765), which is drawn wider [S002].

**WALGA zones versus sub-regions.** Zone memberships are taken from the Metropolitan Zones table in the WALGA Local Government Directory 2026 [S001]. Three zones map one-for-one onto sub-regions (North, East, South). Two groupings differ: South Perth and Victoria Park are in WALGA's South-East Metropolitan Zone but in Inner Perth / CBD here; WALGA's Central Metropolitan Zone is split between Inner Perth / CBD (Perth, Vincent, Subiaco) and the Western suburbs (the other six). See Section 2.3.

**Close-seat selection.** Vote gap = winner's two-candidate-preferred (or two-party-preferred, where that is the published figure) votes minus the runner-up's. State results are from the WAEC 2025 statistics report, the Secret Harbour by-election release and the WAEC by-election results page [S004][S005][S260]; federal results from the AEC 2025 Tally Room CSVs [S008]; ABC guides are secondary [S019]. District-to-LGA overlaps were checked against Landgate LGATE-069 (2023-distribution boundaries) intersected with LGA boundaries, by land area, not elector-weighted [S173]. **Dawesville and Murray-Wellington** have no in-scope LGA and are dropped from Table 3.1 and Appendix B. **Forrestfield** (ALP 54.10% 2CP) and **Riverton** (ALP 54.23% 2CP) replace them as the next-closest metropolitan districts; both sit outside the 3.5-point closest-seat band [S004]. Secret Harbour, the federal Division of Canning, and Bullwinkel are retained only for in-scope parts. Secret Harbour vote counts are confirmed on the WAEC results page [S260]. Open: ABC guides for Forrestfield and Riverton were not cached, so some Appendix B cells show "—".

**Council elections.** Across the 29 councils, 11 of 102 elections (mayoral, ward and whole-of-council) were uncontested in 2025, and 15 of 149 positions filled were elected unopposed, re-tabulated from the WAEC 2025 Local Government Ordinary Elections Statewide Report [S009]. Statewide participation was 29.6% (postal 29.7%). In-scope turnout ran from 24.2% (Cambridge) to 39.8% (Fremantle) [S009].

**Census 2021.** Demographic figures are from the 2021 Census and are not updated until the first Census 2026 release (June 2027) [S003]. Sub-region shares for born-overseas, religion and ADF service in Section 3.4 and 3.2 were population-weighted from LGA data [S003] (High for the ABS cells; Medium for the weighting). Re-derivation of 65+, volunteering, mortgaged dwellings and industry mix by sub-region remains an open item in Section 3.

**OpenStreetMap venues.** Table 4.1 is a single Overpass query run on 15 November 2026 over the 29 LGA boundaries (OSM admin_level 6 within WA; each matched exactly once) [S167]. Counts are mapped features (nodes plus ways), so a site drawn twice can be counted twice. "Ovals" counts pitch features, not grounds. The 29-council total is 1,691 mapped features, or 7.4 per 10,000 residents (4.3 excluding pitches); the Northern suburbs are the thinnest on non-pitch venues, at 2.8 per 10,000 [S167][S002]. OSM is volunteer-mapped and incomplete, especially in new estates (for example Rockingham and Kwinana worship sites, and Wanneroo's three mapped libraries against five on the City's own list [S230]). Treat totals as a lower bound and a sample for comparing sub-regions, not an inventory. Capacity and accessibility were not assessed; no such figure should be read into Table 4.1.

**Charity counts.** No ACNC register extract with a 29-council or six-sub-region split is on disk. The register is published on data.gov.au [S168] but has no LGA field; a postcode-to-LGA correspondence would be required. No charity, P&C, shed or thin-board count is therefore given for the study area; the extract was deferred on 15 November 2026 (Appendix I, OQ-16). Section 5 retained the thin-charity-board *function* (G11) but lowered coverage and confidence because the scale in the 29 councils is unmeasured.

**AEC funding figures (Section 6.10).** FY2024–25 figures were re-derived from the AEC annual-return CSVs downloaded on 7 November 2026 and held in the study's right-evidence folder [S073]. Only figures re-derived from those returns are quoted. Only amounts above the statutory disclosure threshold are itemised; party total receipts are larger than the sum of itemised lines. National returns (including Pauline Hanson's One Nation and Advance Australia) have no WA split and must not be read as Greater Perth or WA totals.

**Donor classification.** Adopted definitions are in Appendix E, not restated as a new rule here. **E-D1** ("individuals, aggregated"): itemised lines on the Liberal Party (W.A. Division) FY2024–25 detailed-receipts return where the counterparty is a natural person or a trust; trading names that are not clearly persons are excluded and listed. Result: $591,985 (18 lines, including one $20,000 family-trust line). Individual donors are never named. Reproducible with `07-fact-check/CR-002-funding-check.py`, which prints totals only. **E-D2:** private investment companies disclosed on a public AEC return (Yandal Investments, Fry Holdings, Khaki Investments) may be named by entity, amount and source only; no person behind them is named or inferred.

**Gap scores.** Section 5 scores 19 gaps on five criteria, each 1–5, summed to /25 (Depth, Breadth, Feasibility, Values fit, inverted Coverage). Scores are compiler assessments, not facts. Ties are ordered by Depth, then confidence, then Values fit. Values fit means: self-reliance, local control, family, safety. G11 (thin charity boards) is scored Coverage 3, because no 29-council count of charity boards is available (see Charity counts).

**Connection mapping, both sides (Sections 6 and 7; Figures 6.1 and 7.1).** The right-side (Section 6.6) and left-side (Section 7.10) landscapes are mapped the same way: organisation-to-organisation links drawn only from public sources (co-hosted public events, published structural ties such as affiliation or membership of a coalition, and disclosed money), with a simple link count per organisation and a "most connected" ranking. The conditions are:
- Counts and rankings are at the organisation level only, from public sources only.
- Individuals appear only in their public roles; no person-level centrality is calculated for private individuals.
- Section 7 stays descriptive, and no action in Section 8 or elsewhere targets left-side groups.
- No ongoing monitoring or group-watching indicators are kept on lawful groups; Appendix C carries issue indicators only.
- No group is framed as a node to disrupt, isolate or counter.

A link count measures documented public ties, not size, influence or intent. The Section 6 and Section 7 counts are drawn from different kinds of record (Section 6 leans on disclosed money and party structure; Section 7 on co-hosted events and coalition membership), so the counts in Figures 6.1 and 7.1 are not comparable with each other.

**Sector and venture scans (8.7 and 8.8).** Sections 8.7 and 8.8 include a sector opportunity scan (Table 8.7b, Figure 8.7), a grants and funding map (Tables 8.7c to 8.7e), and a cultural ventures scan and sequence (Table 8.8b, Figure 8.8), covering business sectors in the 29 councils and ventures such as a newsletter, music series, podcast, arts prize, trades guild or yearly anchor event. Each sector or venture type is scored on a published rubric with sourced evidence, by sub-region, with all six sub-regions weighted equally. Sectors and venture types only are assessed: no member, member skill set, named private business or private individual is profiled, recommended or assessed, and no score depends on a fit with members. Every score is backed by a public source or marked Low confidence and "assessment". No business or venture may target left-side groups, and none is framed as countering a named group. The scans describe market conditions, not investment, legal or tax advice; legal points are flagged for professional advice with the official source cited (Appendix K defines ICN, MIS, AFSL and APRA AMCOS).

**Maps.** Figure 2.1 is drawn from ABS ASGS Edition 3 Local Government Areas 2024 boundaries in MGA2020 Zone 50, generalised to about 60 m, with scale bars, a north arrow, and hatching so regions can be read without colour [S242]. Serpentine-Jarrahdale and Peel appear only as unlabelled context. The base map and the Classic Formal style module are in `08-visuals/`.

**Source numbering.** One master sequence (S001, S002, …) is used for the whole study and is kept in `sources/source-log.csv`, with each source's reliability grade (A–F) and claim credibility (1–6). Every figure is cited to an original public source. Where a figure could not be traced to an original public source for the 29 councils, it is removed or stated as not available; it is not carried forward on an unpublished compilation.

**Climate 200 itemisation (open).** Whether Climate 200 gifts are itemised in the public 2025 federal candidate return of Nathan Barton (Independent candidate, Moore, in scope) was not checked. This remains an open item (Appendix I, OQ-29); no amount is quoted here.

**Working files.** Section 3 LGA table: `02-area-profile/data/section3-lga-subregion-table.csv`. Section 4 query and counts: `02-area-profile/data/section4-osm-venues-by-lga.csv`, `overpass-query.ql`, `overpass-counts-raw.txt`. Sub-region lookup and boundaries: `08-visuals/data/`. AEC CSVs: AEC Transparency Register annual-return downloads of 7 November 2026, held with the study's working files. Every figure is derived on the 29-council geography.

---

## HANDOFF
- **From:** PERTH-01 Editor-in-Chief
- **To:** PERTH-07 Fact-Checker
- **Version:** Version 1.2-draft-PERTH-01-2026-11-22
- **Status:** fix round 1 and A3 (issues #7 and #26); A1 wording applied
- **Delivered:** `01-editor/appendix-F.md`. Full list of re-sourced and removed claims: `01-editor/HANDOFF-PERTH-01-fix-round-1.md`
- **Key Questions covered:** supporting notes for KQ1, KQ2, KQ3, KQ5, KQ6, KQ8 (no new findings)
- **Sources used:** S001, S002, S003, S004, S005, S008, S009, S019, S073, S167, S168, S173, S230, S242. No S020 or S021. No new sources.
- **Confidence:** unchanged from the cleared text; no new facts.
- **Open questions:** see the HANDOFF file.
- **Legitimate-use test:** passed. Public sources only; public roles only; Section 7 descriptive only; no action targets left-side groups.
