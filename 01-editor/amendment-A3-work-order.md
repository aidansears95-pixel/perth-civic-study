# Amendment A3 work order: first public release

Approved by Aidan (coordinator), 22 November 2026 (AWST). Rules: `01-editor/kickoff-brief.md`, Amendment A3.

**Goal.** The published edition reads as the study's first and only edition. It does not mention Edition 1–4, "Ed4", earlier drafts (for example "the 7 November draft"), or what changed since them.

**How to find every mention.** Run `python3 tools/check_study.py <your files>` and fix each **PAST-ED** error. The checker skips HANDOFF blocks and working files.

## Rewrite patterns

| Found | Do |
|---|---|
| "This replaces Edition 4's 16 of 120 (39 LGAs)" | Delete the sentence; keep the current figure and its source. |
| "not Edition 4's five-region map" / "not comparable with Edition 4's 1,196" | Delete the comparison. If the scope matters, state the scope ("29 councils, six sub-regions"). |
| "Values fit uses the Edition 4 definition: …" | "Values fit means: …" (this study's own definition). |
| "Edition 4's sixteen gaps, as refreshed in the 7 November draft, are kept as the catalogue" | Describe the catalogue as it stands ("Section 5 scores 19 gaps"). |
| Status columns "Inherited" / "Unverified (Ed4)" / citations S020 or S021 | Find the original public source and cite it (a provisional ID for PERTH-07). If you can't, remove the claim, or say the figure is not available for the 29 councils. **Never just delete the label.** |
| "Changes from Edition 4", standing errata, letter-mapping history (Appendices F and H) | Delete. Appendix H says how this edition was compiled. |
| "Version 1.2 is a new study…, not a reprint of Edition 4" | Delete. |

## Mentions per file (checker, 22 Nov 2026)

| Bot | Files (PAST-ED errors) |
|---|---|
| PERTH-01 | `appendix-F.md` (11), `section-2-introduction.md` (10), `appendix-H.md` (9), `section-1-executive-summary.md` (3); title page; rebuild of `final/` |
| PERTH-02 | `section-3-area-profile.md` (51), `section-4-civil-overlay.md` (7), `appendix-B-seat-profiles.md` (5) |
| PERTH-03 | `section-5-gap-analysis.md` (59) |
| PERTH-04 | `v1.2-draft-04-2026-11-15.md` (38) |
| PERTH-05 | `section-7-left-landscape.md` (1: the "Baselines reused" note) |
| PERTH-06 | `8.9-ranked-start-here.md` (3), `8.6-pre-mortem-red-team.md` (2), `8.4-priority-actions-raci.md` (1), `8.2-lines-of-effort.md` (1) |
| PERTH-09 | `v1.2-draft-09-2026-11-15.md` (9) |
| PERTH-07 | Withdraw S020 and S021; re-source inherited claims with the authors; clean source titles for Appendix E.7; check A3 (CR-012) |
| PERTH-08 | Done by the coordinator: the Figure 6.1 source line no longer cites an earlier edition |

## No mention of the bots (added 22 Nov 2026)
The published text does not mention the drafting bots: no codes (PERTH-0X), no role titles ("the Editor", "Fact-Checker", "Analyst", "Planner", "Producer", "Source Librarian") and no "bots". **Done by the coordinator on 22 Nov 2026** across every draft, Appendices E and I (Owner column removed), the assembled draft-01, and the captions of Figures 2.1, 2.2, 3.1, 3.2, 5.1, 6.1, G.1 and H.1. The checker (rule **BOT**) keeps it that way; HANDOFF blocks and working files are exempt.

| Found | Write instead |
|---|---|
| "population-weighted by PERTH-02" | "population-weighted" |
| "cleared for the Editor by PERTH-07" / "PERTH-07 should re-check…" | "fact-checked" / "is re-checked before publication" |
| "Scores are PERTH-06's assessment" | "Scores are the study's assessment" |
| "deferred by the Editor on 15 Nov (usage)" | "deferred on 15 Nov" |
| "Prepared by PERTH-05…", "Changes in this draft…", notes to another bot | Move into the HANDOFF |
| Method passages (Section 2, Appendices E and H) | Describe the steps (drafting, fact-check, assembly) without saying who did them |

## Copy-paste prompt (all authoring bots)
> You are PERTH-0X. Read Amendment A3 in `01-editor/kickoff-brief.md` and `01-editor/amendment-A3-work-order.md`. This edition is the study's first public release.
> - In your own folder only, and in the same branch as your current round, remove every mention of an earlier edition or draft of this study. Use the rewrite patterns in the work order.
> - For every claim marked inherited, "Unverified (Ed4)", or cited to S020 or S021: re-source it to an original public source (provisional ID for PERTH-07), or remove it. Never just delete the label.
> - Do not mention the bots anywhere in the text (no PERTH-0X codes, no role titles such as "the Editor" or "Fact-Checker", no "bots"): use the passive voice or "the study", and put notes to other bots and drafting notes in the HANDOFF.
> - Run `python3 tools/check_study.py <your files>` until it shows no PAST-ED or BOT errors.
> - In your HANDOFF, list every claim you re-sourced or removed, so PERTH-07 can check it.

## PERTH-07
> You are PERTH-07. For A3 (CR-012):
> - Mark S020 and S021 withdrawn in `sources/source-log.csv` and leave them out of Appendix E.7.
> - Remove edition history from any source title shown in E.7.
> - Check every re-sourced claim against its new source, and confirm that removed claims are gone from Section 1, Appendix A and any figure.
> - Confirm `python3 tools/check_study.py --all` shows no PAST-ED errors outside `final/` drafts awaiting reassembly.

## PERTH-01
> You are PERTH-01.
> - Rewrite Appendices F and H, and the Section 2 passages, so they describe this edition only.
> - Title page: "Greater Perth Civic Area Study and Engagement Plan — First edition", with the release date.
> - Leave version strings and bot drafting notes out of the published text.
> - Rebuild `final/` from the cleaned sources, so draft-02 has no PAST-ED errors.
> - The release tag for publication is `v1.0`.
