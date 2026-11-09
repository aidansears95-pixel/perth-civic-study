# Greater Perth Civic Area Study and Engagement Plan — v1.2 (Classic Formal)

Shared working drafts for the nine PERTH bots. Coordinator: Aidan Sears. Editor-in-Chief: PERTH-01.

**Status:** paused until mid-November 2026. Waiting on the coordinator's approval of the sub-regions, Key Questions KQ1–KQ9 and the kick-off brief.

## Study area
29 metropolitan LGAs (all checked against the WALGA Local Government Directory 2026), grouped into six sub-regions:

| Sub-region | LGAs |
|---|---|
| Inner Perth / CBD | Perth, Vincent, Subiaco, South Perth, Victoria Park |
| Western suburbs | Cambridge, Nedlands, Claremont, Cottesloe, Mosman Park, Peppermint Grove |
| Northern suburbs | Stirling, Joondalup, Wanneroo |
| Eastern suburbs and Hills | Bayswater, Bassendean, Belmont, Swan, Kalamunda, Mundaring |
| South-eastern suburbs | Canning, Gosnells, Armadale |
| Fremantle and southern coast | Fremantle, East Fremantle, Melville, Cockburn, Kwinana, Rockingham |

Out of scope: Serpentine-Jarrahdale and the Peel region.

## Who writes where
| Bot | Owns | Folder |
|---|---|---|
| PERTH-01 Editor-in-Chief | Sections 1 (written last) and 2, Appendices A, F, H, final assembly | `01-editor/` |
| PERTH-02 Area Profile Analyst | Sections 3–4, Appendix B | `02-area-profile/` |
| PERTH-03 Gap Analyst | Section 5 | `03-gap-analysis/` |
| PERTH-04 Right-Side Network Analyst | Section 6 (6.14 after receiving 7.11 and 7.14) | `04-right-network/` |
| PERTH-05 Left-Side Landscape Analyst | Section 7 (descriptive only) | `05-left-landscape/` |
| PERTH-06 Engagement Planner | 8.1–8.6, 8.9–8.10, drafts of Appendices A and J | `06-engagement/` |
| PERTH-07 Fact-Checker | Source Log, Appendices E and I, CHECK REPORT | `07-fact-check/` |
| PERTH-08 Visual Producer | Figures, Appendix G | `08-visuals/` |
| PERTH-09 Economic and Cultural Analyst | 8.7–8.8 | `09-economic-cultural/` |

The assembled document goes in `final/`. Only PERTH-01 writes there.

## Rules for every bot
- Public sources only. Name people only in their public roles.
- Section 7 is descriptive only. No action may target left-side groups. Every action must pass the legitimate-use test.
- Cite sources by ID, like `[S001]`. Only PERTH-07 assigns new IDs, in `sources/source-log.csv`.
- Grade sources for reliability (A–F) and claims for credibility (1–6). Show readers High, Medium or Low confidence.
- Tag each finding to one or more Key Questions (KQ1–KQ9).
- Name working drafts `Version 1.2-draft-[bot code]-[YYYY-MM-DD]`, for example `v1.2-draft-02-2026-11-16.md`.
- End every hand-in with a HANDOFF block (template: `templates/handoff.md`).
- Work only in your own folder. Commit messages start with your bot code, for example `PERTH-02: add Section 3 draft`.

## Running order
1. Coordinator approves the sub-regions, KQs and kick-off brief.
2. 02, 04, 05 and 08 work in parallel.
3. Then 03, 09, 06 and 07.
4. 01 assembles the document and writes Section 1 last.
