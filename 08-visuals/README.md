# 08-visuals — PERTH-08 Visual Producer
Version 1.2-draft-PERTH-08-2026-11-21 round 3 (AWST). Figures made on request from section bots only.

## Ready
- `classic_formal.py` — Classic Formal style module (palette, ▲ ● ◐ marks, line conventions, `caption()`, `SUBREGIONS`, `SUB_STYLE` (Figure 2.1 fills), `SYM` (DejaVu Sans for symbols), `wrap_to()`, `save_all()` → png + svg + greyscale). Import in every figure script.
- **Print check (round 3).** `save_all()` now runs `print_check()`: it reports any text that would print under 6 pt once the figure is scaled to the A4 text width in `tools/print.css` (7.0 in). New figures should be drawn at `figsize=(PRINT_WIDTH_IN, …)` so every font size is its printed size. SVGs are written without a timestamp, so re-running an unchanged script gives no git diff.
- `appendix-g-visual-style.png` (+ `-greyscale.png`) — Appendix G style reference.
- `base_map.py` → `fig-2-1-subregions-base.png/.svg` (+ greyscale check) — six approved sub-regions, 29 LGAs; Serpentine-Jarrahdale and Peel shown only as unlabelled out-of-scope context.
- `data/lga_subregion_lookup.csv` — LGA code → sub-region (29 rows); section bots should join on this.
- `network_common.py` — shared method for Figures 6.1 and 7.1 (page size, layout and seed rule, node/edge styling, label placement, link-count sidebar on one scale, split by tie type). Both network figures must be drawn with it.
- `funding_common.py` — shared bar style for Figures 6.3 and 7.2.
- `data/fig-7-1-edges.csv` — organisation-to-organisation links for Figure 7.1 (78; the Table 7.10b counts), generated at run time.
- `data/fig-7-1-event-hosts.csv` — event-to-host lines drawn in Figure 7.1 (Table 7.10a), generated at run time.
- `kq_common.py` — shared KQ-tag count for Figures 2.2 and H.1.
- `data/subregions_6.geojson`, `data/wa_lga_2024_generalised.geojson` — boundaries, MGA2020 Zone 50 (EPSG:7850), generalised ~60 m.

## FIGURE LIST (v1.2)
All data taken from the cleared final draft `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (a6699c2); no new research. Round 2 (21 Nov 2026, branch `perth-08/infographics-round-2`): Section 7 data from `05-left-landscape/section-7-left-landscape.md` as updated by merged PR #8. Round 3 (21 Nov 2026, branch `perth-08/infographics-round-3`): fixes from the coordinator's review of PR #9 (issue #10). Each figure: `script.py` → `.png`, `.svg`, `-greyscale.png`.

| No. | Title | Section / data | Script → files | S-IDs | Status |
|---|---|---|---|---|---|
| 2.1 | Six approved sub-regions of Greater Perth (29 LGAs) | 2.3 | `base_map.py` → `fig-2-1-subregions-base.*` | S242 | Issue #29 (22 Nov 2026): re-rendered with `base_map.py` at the A4 text width (7.0 in); print check 0 items under 6 pt (smallest 6.2 pt); tiny coastal LGAs labelled with leader lines; caption wrapped inside the frame; SVG now matches the PNG (no bot name). KQ1, KQ2. For PERTH-07 |
| 2.2 | Where to find the answer to each Key Question (reader's guide) | 2.1; KQ tags in Sections 3–8 | `fig_2_2_kq_guide.py` (+ `kq_common.py`) → `fig-2-2-kq-guide.*` | — (counted from the study's own tags) | Round 3: rows are the nine questions (short forms of 2.1); ring marks the evidence section(s) with the highest share; Section 8 shown apart. The round-2 audit view moved to H.1. For PERTH-07 |
| 3.1 | Born-overseas share by sub-region (Census 2021) | 3.4; cards 3.10.1–3.10.6 | `fig_3_1_born_overseas.py` → `fig-3-1-born-overseas.*` | S003 | Cleared (OQ-19) |
| 3.2 | Sub-region at a glance | 3.10.1–3.10.6 card fact rows; Table 2.1 total; Table 4.1; 6.8 | `fig_3_2_subregion_glance.py` → `fig-3-2-subregion-glance.*` | S002 S003 S009 S167 S073 S186 S198 S026 S196 | Round 3: measures as rows; adds non-pitch venues per 10,000 (Table 4.1, parsed) and Liberal Party (WA) presence band (6.8, as in Figure 6.2). For PERTH-07 |
| 5.1 | Gap matrix: 19 gaps by Depth and Breadth | 5.4 table (ranks 5.5, 5.7) | `fig_5_1_gap_matrix.py` → `fig-5-1-gap-matrix.*` | S009 S010 S237 S175 S012 S013 S180 S236 S014 S015 S184 | Cleared (OQ-19); round 3: rank labels enlarged for print, content unchanged; CR-013 (22 Nov 2026): withdrawn source S-021 removed from the source line (withdrawn under A3), no replacement ID; re-rendered. For PERTH-07 re-check |
| 6.1 | Right-side connection network (organisation level) | 6.6 link table; amounts 6.10 | `fig_6_1_right_network.py` (+ `network_common.py`) → `fig-6-1-right-network.*` | S073 S188 S196 S026 S185 (S190 S191 footnote) | Round 3: page-width redraw; sidebar split by tie type; caption notes counts are not comparable with 7.1. For PERTH-07 |
| 6.2 | Right-side party presence by sub-region (descriptive) | 6.8 Coverage column; 6.9 | `fig_6_2_right_presence.py` → `fig-6-2-right-presence-by-subregion.*` | S073 S186 S198 S026 S196 | Cleared (OQ-19); round 3: page-width redraw for print, content unchanged |
| 6.3 | Right-side funding, FY2024–25 | 6.10 tables | `fig_6_3_right_funding.py` (+ `funding_common.py`) → `fig-6-3-right-funding.*` | S073 | Round 3: stacked page-width panels with their own keys; caption notes AEC and WAEC returns are not directly comparable. For PERTH-07 |
| 7.1 | Left-side connection network (organisation level; Amendment A1, Note 1.18) | 7.10, Tables 7.10a and 7.10b, structural ties (PR #8 text) | `fig_7_1_left_network.py` (+ `network_common.py`) → `fig-7-1-left-network.*` | S035 S081 S049 S109 S042 S075 S034 S116 S033 S099 S032 S043 S113 S089 S149 S044 S088 S030 S156 S123 S127 S087 S073 | Round 3: co-hosting drawn as organisation-to-event lines (12 event squares; 57 lines instead of 78), Table 7.10b counts unchanged and asserted, and Table 7.10a checked against them; sidebar split by tie type; caption notes counts are not comparable with 6.1. PERTH-07 A1 check required before the Editor |
| 7.2 | Left-side funding, disclosed only | 7.12; 7.11 categories (PR #8 text) | `fig_7_2_left_funding.py` (+ `funding_common.py`) → `fig-7-2-left-funding.*` | S087 S073 S027 | Round 3: panel (b) split into 7.11 'Legal' (b) and 'Climate' (c), own scales and keys; headline reworded (five of six legal charities mainly government-funded; CARAD is not); caption notes WAEC and AEC returns are not directly comparable. For PERTH-07 |
| 8.1 | Timeline: top-five start-here actions plus SH-06 | 8.9.3 Table 8.9b; App. J (J.1, J.2) | `fig_8_1_start_here_timeline.py` → `fig-8-1-start-here-timeline.*` | S167 S003 S236 S009 S221 S222 S180 S237 S010 S175 | Cleared (OQ-19); round 3: page-width redraw; Canning, Armadale label starts after the review-1 line; labels wider than their bar sit after it. Top five unchanged; CR-013 (22 Nov 2026): withdrawn source S-021 removed from the source line (withdrawn under A3), no replacement ID; re-rendered. For PERTH-07 re-check |
| B.0 | The 15 Appendix B seats by 2CP margin | App. B Table B.0; B.1–B.15 | `fig_b_0_seats_2cp.py` → `fig-b-0-seats-2cp-margin.*` | S004 S005 S008 | Cleared (OQ-19); round 3: neutral greys (darker inside the 3.5-point band) replace the burgundy ▲ / ◐ marks; band label on a cream backing; page-width redraw |
| H.1 | KQ coverage audit by evidence section (was Figure 2.2 in round 2) | Appendix H; KQ tags in Sections 3–8 | `fig_h_1_kq_coverage_audit.py` (+ `kq_common.py`) → `fig-h-1-kq-coverage-audit.*` | — | Round 3: moved from 2.2 to Appendix H (compiler methodology); page-width redraw. For PERTH-01 to place |
| G.1 | Visual style reference | App. G | `appendix-g-visual-style.*` | — | Draft |

## Request a figure
Send PERTH-08: figure number, section, data file path in the repo, S-IDs, and the one point the figure must make.
