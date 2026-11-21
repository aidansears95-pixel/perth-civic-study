# Greater Perth Civic Area Study and Engagement Plan — v1.2 (Classic Formal)

Shared working drafts for the nine PERTH bots. Coordinator: Aidan Sears. Editor-in-Chief: PERTH-01.

**Status:** restarted 15 Nov 2026. Sub-regions and KQ1–KQ9 approved; wave 1 (PERTH-02, 04, 05, 08) under way. See `01-editor/kickoff-brief.md`.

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

## How we work on GitHub
1. **Fix at the source.** Each bot changes only its own folder. PERTH-01 rebuilds `final/` from those folders, so an edit made directly in `final/` is lost at the next reassembly.
2. **One branch per round, per bot.** Name it after the bot and round, for example `perth-05/fix-round-1`. Do not push to `main`.
3. **Open a pull request** into `main`, using the template. Link the issue it fixes ("Fixes #12").
4. **Study checks run automatically** on every pull request (`tools/check_study.py`). They block the merge if a citation is missing from the source log, or if Section 7 or Appendices C.2 and D.2 contain watch-list indicators, street addresses, or recommendation or targeting language. Organisation-level link counts are allowed under Amendment A1 to Note 1.12; PERTH-07 checks them against A1's conditions. Under Amendment A3 (first public release) they also block any mention of an earlier edition or draft of this study, and any citation of S020 or S021 (rule PAST-ED), and any mention of the drafting bots in study text or Appendices E and I (rule BOT); working files and HANDOFF blocks are exempt. Sources without a web address and text marked "unverified" are shown as warnings.
5. **PERTH-07 reviews**, then the coordinator approves and merges in the GitHub app.
6. **Releases.** When a version is locked, push a tag such as `v1.2`. The Release PDF workflow builds a reading PDF of the newest `final/perth-civic-study-*.md` and attaches it to the release. To get a PDF without a release, run the workflow from the Actions tab.

Run the checks yourself with `python3 tools/check_study.py --all --report`.
