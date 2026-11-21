# CHECK REPORT CR-010: Infographics round 2 (PR #9)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | PERTH-08 PR #9, `perth-08/infographics-round-2`, commit `b7c08b5`. Changes in `08-visuals/` only. Captions from the PR description and `08-visuals/README.md`. |
| **Date** | 21 Nov 2026, 11:12 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | No new research. Data re-derived from `05-left-landscape/section-7-left-landscape.md` (origin/main after PR #8) and `final/perth-civic-study-v1.2-draft-01-2026-11-16.md`. Amendment A1 to Note 1.12 and Note 1.18 checked in `01-editor/kickoff-brief.md`. S-IDs checked in `sources/source-log.csv`. PNGs inspected. `tools/check_study.py --all` run on the branch and on `origin/main`. |
| **CR-009** | Reserved for the fix-round-1 report starting 22 Nov 2026. This report is CR-010. |

## Verdict: **CLEARED** (no Critical, Major or Minor figure fixes)

All six new figures (2.2, 3.2, 6.1, 6.3, 7.1, 7.2) and the three revised figures (2.1, 8.1, B.0) pass. Figure 7.1 meets Amendment A1 and leaves Note 1.18 unchanged. Figures 6.1 and 7.1 are drawn with the same method, styling and sidebar scale; neither side is framed differently. Every cited S-ID exists in the source log and is the ID the source section uses for that row. The people rule and E-D2 hold: organisations and public roles only; no private individuals; no named individual donors. `check_study.py --all` reports 20 errors and 148 warnings, identical to `origin/main`; all 20 errors are pre-existing S7-ADDR and S7-WATCH hits in the pre-PR #8 final draft; none come from `08-visuals/`.

Severity count: **Critical 0 · Major 0 · Minor 0**.

Text issues raised by PERTH-08 are confirmed and are notes for PERTH-01. They are not figure defects and were not edited in this pass.

---

## 1. Figure 7.1 — left-side connection network (checked first, against A1 and Note 1.18)

Amendment A1 (organisation level only; public sources; link counts allowed; no targeting; Note 1.18 unchanged) holds on the graphic, the caption and the shared drawing module.

Re-derivation from Tables 7.10a and 7.10b and the 7.10 structural-ties list: **35 organisations and 78 links** (66 co-hosted events, 11 structural ties, 1 money link: ETU WA to The Greens (WA), $2,500). Every Table 7.10b partner list is mutual, every node count equals the table's "Total distinct links", and the co-host graph rebuilt from Table 7.10a (with the section's own name consolidations) matches Table 7.10b exactly. Promotion-only links, venue-only links and the MUA WA / Stop AUKUS WA divergence are not drawn. The script's run-time asserts against Table 7.10b hold, and `data/fig-7-1-edges.csv` has 78 edges of the same types.

Cited S-IDs all exist and are the ones 7.10 uses: events S035, S081, S049, S109, S042, S075, S034, S116, S033, S099, S032, S043, S113; ties S089, S149, S044, S088, S030, S156, S123, S127, S087, S073.

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 7.1-A1 | Organisation level; no person nodes; no centrality measures | Holds. Nodes are organisations only. The only ranking is the organisation-level link count (degree) and a matching node-area scale, which A1 allows. No betweenness, eigenvector or person-level centrality. | — | None |
| 7.1-A2 | Neutral node fills, the same as Fig 6.1 | Holds. Shared `network_common.py`: cream `#E8DDD0` for registered parties, white for every other organisation. WA Labor is a dashed reference node on both figures. | — | None |
| 7.1-A3 | No ▲ ● ◐ marks; no burgundy | Holds on the PNG and in the drawing code. Fig 7.1 has no rivalry edges, so the burgundy rivalry stroke is unused. | — | None |
| 7.1-A4 | Descriptive caption and headline; required wording | Holds. Headline is descriptive. Sidebar: counts "are not a measure of size, influence or importance." Footnote: "Inclusion is not a label (Section 7 scope note)." Caption: "Descriptive only, from public sources; drawn with the same method, styling and sidebar scale as Figure 6.1." | — | None |
| 7.1-A5 | No watch, monitoring or recommendation element | Holds. Note 1.18 is unchanged. No targeting framing. | — | None |
| 7.1-A6 | Only the links Section 7.10 counts; 35 / 78 / 66 / 11 / 1 | Holds, re-derived as above. Sidebar scale shared with 6.1 (maximum 14). | — | None |
| 7.1-A7 | S-IDs exist and match the section | Holds. | — | None |
| 7.1-A8 | Treated the same way as Fig 6.1 | Holds. Same module, layout rule, fills, edge styles, legend and sidebar scale. | — | None |

---

## 2. Figure 6.1 — right-side connection network

Built from the Section 6.6 link table (amounts from 6.10). Huston is a footnote, not a node ("member for Nedlands (Independent since 25 June 2026) [S190][S191]"), which is a public role.

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 6.1-01 | 16 organisations and 14 links (5 formal, 8 money, 1 rivalry) | Holds, counted from the 6.6 rows, excluding the person-level rupture row. | — | None |
| 6.1-02 | Amounts match 6.10 | Holds: CME WA $27,500 subscription; AREEA $60,000; Australian Capital Equity $200,000 (also $200,000 to WA Labor); WA Shooting Association $32,200 / $28,500; SSAA (WA) $55,000; Federation of Hunting Clubs $30,000. | — | None |
| 6.1-03 | Huston is a footnote, not a node | Holds. | — | None |
| 6.1-04 | S073, S188, S196, S026, S185, S190, S191 exist and fit | Holds. The first five are in the source line; S190 and S191 are in the on-figure footnote, as in 6.6. | — | None |

The further WA Shooting Association gifts in 6.10 ($12,500 to Shooters, Fishers and Farmers; $3,800 to Australian Christians) are absent from 6.6, so they are correctly omitted here. See the notes for PERTH-01.

---

## 3. Figure 6.3 — right-side funding, FY2024–25

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 6.3-01 | Panel (a) totals match the 6.10 party and associated-entity table | Holds, including the national / no-WA-split labels. | — | None |
| 6.3-02 | Panel (b) itemised lines match 6.10 | Holds. Individuals $591,985 (18 lines; not named), E-D1. | — | None |
| 6.3-03 | Derived values recomputed and labelled | Holds. Other itemised organisations $854,000 = $7,483,847 − $6,629,847 listed lines, labelled "(derived balance)". Unitemised $10,321,373 = $17,805,220 − $7,483,847, labelled "(derived: total less itemised)". Both use a distinct hatch and a legend entry. | — | None |
| 6.3-04 | Source S073; ALP comparison $15,476,384; people rule / E-D2 | Holds. Corporate names are entities only. | — | None |

---

## 4. Figure 7.2 — left-side funding, disclosed only

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 7.2-01 | Panel (a) matches 7.12 (WAEC 2024–25) | Holds, including the Greens split ($1,699,577 = $224,203.90 + $645,252.82 + $830,120.28) and WA Socialists $0. | — | None |
| 7.2-02 | Panel (b) matches 7.12 (ACNC AIS FY24) | Holds for ALSWA, Circle Green, Conservation Council of WA, SCALES, CARAD, Street Law, Community Legal WA and Nuclear Free WA, including the stated government or donation shares. | — | None |
| 7.2-03 | Leftover segments not printed as figures | Holds. Remainders are used for bar length only (dotted hatch; legend: "bar length only") and are not printed. | — | None |
| 7.2-04 | Sources S087, S073, S027 | Holds. National totals (EDO, HRLC, CFMEU) are omitted, as 7.12 flags them as not WA figures. Individual donors are never named. | — | None |

---

## 5. Figure 2.2 — KQ coverage by section

Independent recount of KQ tags in numbered subsections (N.M), using the same text the script uses (final draft for Sections 3–6 and 8; Section 7 from the PR #8 file). Subsection counts: 3=10, 4=3, 5=8, 6=14, 7=14, 8=10. The printed matrix matches exactly, including Section 7 KQ6 at **13/14** (7.8 has no KQ tag). Every Key Question is tagged in five of the six evidence sections; only Section 8 tags all nine. No S-ID is required or used.

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 2.2-01 | Recount matches the figure | Holds. | — | None |

---

## 6. Figure 3.2 — sub-region at a glance

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| 3.2-01 | Values match cards 3.10.1–3.10.6 | Holds for ERP, growth (including the highlighted LGA rates), born overseas, Christian, ever ADF, contests (uncontested) and turnout ranges. Area km² is omitted, correctly, because the 3.10 fact-row note does not name a source for it. | — | None |
| 3.2-02 | Populations sum to Table 2.1's 2,284,706 | Holds: 190,181 + 92,997 + 677,563 + 438,691 + 366,506 + 518,768 = 2,284,706. | — | None |
| 3.2-03 | S002, S003, S009 exist and fit | Holds (ERP and growth [S002]; Census 2021 shares [S003]; 2025 council contests and turnout [S009]). | — | None |

---

## 7. Revised figures 2.1, 8.1 and B.0

| ID | Item | Finding | Sev. | Fix |
|---|---|---|---|---|
| B.0-01 | Rounding note | Holds, word for word: "Margins computed from rounded 2CP %, so may differ by 0.01 from WAEC (e.g. Fremantle 0.85 v 0.84)." Fremantle (S) is still plotted at 0.85 (50.85% − 50). Secret Harbour vote counts remain labelled unverified. | — | None |
| 2.1-01 | Issue #6 overlap (detail-panel scale bar vs Fremantle) | Holds. The detail-panel scale bar now sits below the map frame and is clear of the Fremantle label. | — | None |
| 8.1-01 | Issue #6 overlap (SH-03 labels vs review lines) | Holds. SH-03 labels alternate above and below the bar, with a cream backing, and no longer touch the review lines. Top five unchanged. | — | None |

---

## 8. `check_study.py --all`

On `b7c08b5` and on `origin/main` (`bd5860f`): **20 errors, 148 warnings**, same files and lines. All 20 errors are in `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (8× S7-ADDR, 12× S7-WATCH), because that draft predates PR #8. No error or warning is raised from `08-visuals/`.

---

## 9. Notes for PERTH-01 (text issues; not fixed in this pass)

These are defects or gaps in the source text, not in the figures. The figures correctly follow the text as it stands.

1. **The final draft needs reassembling after PR #8.** The 20 `check_study.py` errors are all in the pre-PR #8 assembled draft (street addresses and left-side watch-list indicators already removed from the Section 7 working file).
2. **WA Shooting Association gifts in 6.10 but not 6.6.** Section 6.10 also records $12,500 to the Shooters, Fishers and Farmers Party and $3,800 to Australian Christians. Those two gifts are not in the 6.6 link table, so Figure 6.1 correctly omits them. If 6.6 is expanded, 6.1 should be redrawn.
3. **7.10 names are inconsistent.** Table 7.10a uses "CPA-WA" and "Voices for Climate Collective"; Table 7.10b (and therefore Figure 7.1) uses "CPA – Perth Branch" and "Grandparents for Climate Action / Voices for Climate". The same organisations appear under still other short forms in 7.1–7.8 and 7.13. Align the names in the text; the figure already follows 7.10b.
4. **The Socialist Alternative–Red Flag tie has no stated type.** The structural-ties list says only "Socialist Alternative and Red Flag [S088]." Figure 7.1 therefore draws it as a formal/structural line with no edge label. Give the tie a type in 7.10 if one is documented.
5. **7.8 has no KQ tag.** Figure 2.2 correctly shows Section 7 KQ6 as 13/14 for that reason. Add a tag in 7.8 if the subsection answers a Key Question.
6. **3.10 Area km² has no source.** The fact-row note cites [S002], [S003] and [S009] for the other columns and is silent on area. Figure 3.2 correctly leaves the column out. Name a source in the 3.10 note if the column is to be used.
