# 08-visuals — PERTH-08 Visual Producer
Version 1.2-draft-PERTH-08-2026-11-16 (AWST). Figures made on request from section bots only.

## Ready
- `classic_formal.py` — Classic Formal style module (palette, ▲ ● ◐ marks, line conventions, `caption()`, `SUBREGIONS`, `SUB_STYLE` (Figure 2.1 fills), `SYM` (DejaVu Sans for symbols), `save_all()` → png + svg + greyscale). Import in every figure script.
- `appendix-g-visual-style.png` (+ `-greyscale.png`) — Appendix G style reference.
- `base_map.py` → `fig-2-1-subregions-base.png/.svg` (+ greyscale check) — six approved sub-regions, 29 LGAs; Serpentine-Jarrahdale and Peel shown only as unlabelled out-of-scope context.
- `data/lga_subregion_lookup.csv` — LGA code → sub-region (29 rows); section bots should join on this.
- `data/subregions_6.geojson`, `data/wa_lga_2024_generalised.geojson` — boundaries, MGA2020 Zone 50 (EPSG:7850), generalised ~60 m.

## FIGURE LIST (v1.2)
All data taken from the cleared final draft `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (a6699c2); no new research. Each figure: `script.py` → `.png`, `.svg`, `-greyscale.png`.

| No. | Title | Section / data | Script → files | S-IDs | Status |
|---|---|---|---|---|---|
| 2.1 | Six approved sub-regions of Greater Perth (29 LGAs) | 2.3 | `base_map.py` → `fig-2-1-subregions-base.*` | S242 | Draft; labels tidied 16 Nov (small inner/western/adjoining LGAs labelled in detail panel only) |
| 3.1 | Born-overseas share by sub-region (Census 2021) | 3.4; cards 3.10.1–3.10.6 | `fig_3_1_born_overseas.py` → `fig-3-1-born-overseas.*` | S003 | Draft, for PERTH-07 re-check |
| 5.1 | Gap matrix: 19 gaps by Depth and Breadth | 5.4 table (ranks 5.5, 5.7) | `fig_5_1_gap_matrix.py` → `fig-5-1-gap-matrix.*` | S009 S010 S237 S175 S012 S013 S021 S180 S236 S014 S015 S184 | Draft, for PERTH-07 re-check |
| 6.2 | Right-side party presence by sub-region (descriptive) | 6.8 Coverage column; 6.9 | `fig_6_2_right_presence.py` → `fig-6-2-right-presence-by-subregion.*` | S073 S186 S198 S026 S196 | Draft, for PERTH-07 re-check (6.1 reserved for network redraw, 6.6) |
| 8.1 | Timeline: top-five start-here actions plus SH-06 | 8.9.3 Table 8.9b; App. J (J.1, J.2) | `fig_8_1_start_here_timeline.py` → `fig-8-1-start-here-timeline.*` | S021 S167 S003 S236 S009 S221 S222 S180 S237 S010 S175 | Draft, for PERTH-07 re-check |
| B.0 | The 15 Appendix B seats by 2CP margin | App. B Table B.0; B.1–B.15 | `fig_b_0_seats_2cp.py` → `fig-b-0-seats-2cp-margin.*` | S004 S005 S008 | Draft, for PERTH-07 re-check |
| G.1 | Visual style reference | App. G | `appendix-g-visual-style.*` | — | Draft |

## Request a figure
Send PERTH-08: figure number, section, data file path in the repo, S-IDs, and the one point the figure must make.
