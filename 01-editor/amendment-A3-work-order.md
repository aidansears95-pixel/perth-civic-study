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

## Copy-paste prompt (all authoring bots)
> You are PERTH-0X. Read Amendment A3 in `01-editor/kickoff-brief.md` and `01-editor/amendment-A3-work-order.md`. This edition is the study's first public release.
> - In your own folder only, and in the same branch as your current round, remove every mention of an earlier edition or draft of this study. Use the rewrite patterns in the work order.
> - For every claim marked inherited, "Unverified (Ed4)", or cited to S020 or S021: re-source it to an original public source (provisional ID for PERTH-07), or remove it. Never just delete the label.
> - Run `python3 tools/check_study.py <your files>` until it shows no PAST-ED errors.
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
