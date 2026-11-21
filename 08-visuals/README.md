# 08-visuals — PERTH-08 Visual Producer
Version 1.2-draft-PERTH-08-2026-11-21 (AWST). Figures made on request from section bots only.

## Ready
- `classic_formal.py` — Classic Formal style module (palette, ▲ ● ◐ marks, line conventions, `caption()`, `SUBREGIONS`, `SUB_STYLE` (Figure 2.1 fills), `SYM` (DejaVu Sans for symbols), `save_all()` → png + svg + greyscale). Import in every figure script.
- `appendix-g-visual-style.png` (+ `-greyscale.png`) — Appendix G style reference.
- `base_map.py` → `fig-2-1-subregions-base.png/.svg` (+ greyscale check) — six approved sub-regions, 29 LGAs; Serpentine-Jarrahdale and Peel shown only as unlabelled out-of-scope context.
- `data/lga_subregion_lookup.csv` — LGA code → sub-region (29 rows); section bots should join on this.
- `network_common.py` — shared method for Figures 6.1 and 7.1 (layout, node/edge styling, link-count sidebar on one scale). Both network figures must be drawn with it.
- `funding_common.py` — shared bar style for Figures 6.3 and 7.2.
- `data/fig-7-1-edges.csv` — edge list for Figure 7.1, generated from Table 7.10b at run time.
- `data/subregions_6.geojson`, `data/wa_lga_2024_generalised.geojson` — boundaries, MGA2020 Zone 50 (EPSG:7850), generalised ~60 m.

## FIGURE LIST (v1.2)
All data taken from the cleared final draft `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (a6699c2); no new research. Round 2 (21 Nov 2026, branch `perth-08/infographics-round-2`): Section 7 data from `05-left-landscape/section-7-left-landscape.md` as updated by merged PR #8. Each figure: `script.py` → `.png`, `.svg`, `-greyscale.png`.

| No. | Title | Section / data | Script → files | S-IDs | Status |
|---|---|---|---|---|---|
| 2.1 | Six approved sub-regions of Greater Perth (29 LGAs) | 2.3 | `base_map.py` → `fig-2-1-subregions-base.*` | S242 | Draft; 21 Nov: detail-panel scale bar moved below the frame, clear of the Fremantle label (issue #6) |
| 2.2 | KQ1–KQ9 coverage by evidence section | 2.1; KQ tags in Sections 3–8 | `fig_2_2_kq_coverage.py` → `fig-2-2-kq-coverage.*` | — (counted from the study's own tags) | Round 2 draft, for PERTH-07 |
| 3.1 | Born-overseas share by sub-region (Census 2021) | 3.4; cards 3.10.1–3.10.6 | `fig_3_1_born_overseas.py` → `fig-3-1-born-overseas.*` | S003 | Cleared (OQ-19) |
| 3.2 | Sub-region at a glance | 3.10.1–3.10.6 card fact rows; Table 2.1 total | `fig_3_2_subregion_glance.py` → `fig-3-2-subregion-glance.*` | S002 S003 S009 | Round 2 draft, for PERTH-07 |
| 5.1 | Gap matrix: 19 gaps by Depth and Breadth | 5.4 table (ranks 5.5, 5.7) | `fig_5_1_gap_matrix.py` → `fig-5-1-gap-matrix.*` | S009 S010 S237 S175 S012 S013 S021 S180 S236 S014 S015 S184 | Cleared (OQ-19) |
| 6.1 | Right-side connection network (organisation level) | 6.6 link table; amounts 6.10 | `fig_6_1_right_network.py` (+ `network_common.py`) → `fig-6-1-right-network.*` | S073 S188 S196 S026 S185 (S190 S191 footnote) | Round 2 draft, for PERTH-07 |
| 6.2 | Right-side party presence by sub-region (descriptive) | 6.8 Coverage column; 6.9 | `fig_6_2_right_presence.py` → `fig-6-2-right-presence-by-subregion.*` | S073 S186 S198 S026 S196 | Cleared (OQ-19) |
| 6.3 | Right-side funding, FY2024–25 | 6.10 tables | `fig_6_3_right_funding.py` (+ `funding_common.py`) → `fig-6-3-right-funding.*` | S073 | Round 2 draft, for PERTH-07 |
| 7.1 | Left-side connection network (organisation level; Amendment A1, Note 1.18) | 7.10, Tables 7.10a and 7.10b, structural ties (PR #8 text) | `fig_7_1_left_network.py` (+ `network_common.py`) → `fig-7-1-left-network.*` | S035 S081 S049 S109 S042 S075 S034 S116 S033 S099 S032 S043 S113 S089 S149 S044 S088 S030 S156 S123 S127 S087 S073 | Round 2 draft; PERTH-07 A1 check required before the Editor |
| 7.2 | Left-side funding, disclosed only | 7.12 (PR #8 text) | `fig_7_2_left_funding.py` (+ `funding_common.py`) → `fig-7-2-left-funding.*` | S087 S073 S027 | Round 2 draft, for PERTH-07 |
| 8.1 | Timeline: top-five start-here actions plus SH-06 | 8.9.3 Table 8.9b; App. J (J.1, J.2) | `fig_8_1_start_here_timeline.py` → `fig-8-1-start-here-timeline.*` | S021 S167 S003 S236 S009 S221 S222 S180 S237 S010 S175 | Cleared (OQ-19); 21 Nov: SH-03 labels alternate above/below, bar labels on a cream backing (issue #6). Top five unchanged |
| B.0 | The 15 Appendix B seats by 2CP margin | App. B Table B.0; B.1–B.15 | `fig_b_0_seats_2cp.py` → `fig-b-0-seats-2cp-margin.*` | S004 S005 S008 | Cleared (OQ-19); 21 Nov: caption adds PERTH-07 advisory on rounded 2CP margins (Fremantle 0.85 v 0.84) |
| G.1 | Visual style reference | App. G | `appendix-g-visual-style.*` | — | Draft |

## Request a figure
Send PERTH-08: figure number, section, data file path in the repo, S-IDs, and the one point the figure must make.
