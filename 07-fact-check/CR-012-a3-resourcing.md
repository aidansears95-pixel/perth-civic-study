# CHECK REPORT CR-012: Amendment A3 re-sourcing (issue #25, part)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | Amendment A3 source clean-up in `sources/source-log.csv`, Appendix E and Appendix I. Also the unsourced 3.10 Area km² column (CR-010 note f), the S157 URL check, and a provisional S-ID for the 8.10.9 Working with Children Check pages (PR #34). |
| **Date** | 22 Nov 2026, 7:48 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | No new research except a curl check of the existing [S002] landing page and a re-sum of LGA `area_km2` values already in `02-area-profile/data/`. Amendment A3 read from `01-editor/kickoff-brief.md` and `01-editor/amendment-A3-work-order.md`. `python3 tools/check_study.py` run on Appendices E and I. |
| **Files changed** | `sources/source-log.csv`; `07-fact-check/appendix-E-methods.md`; `07-fact-check/appendix-I-open-questions.md`; this report; `07-fact-check/README.md`. |

## Verdict: **PASS** on the A3 clean-up of Appendices E and I, and on the S020/S021 withdrawal

`check_study.py` on Appendix E and Appendix I: **0 errors, 0 warnings** (was 24 PAST-ED errors and 3 URL warnings). S020 and S021 remain in the log as withdrawn rows and are omitted from E.7. OQ IDs, E-D IDs, figures and the AEC spelling "Austtralian Gypsum" are unchanged.

This report does **not** close issue #25 in full. The remaining issue tasks — checking every re-sourced claim against its new source, confirming removed claims are gone from Section 1, Appendix A and the figures, and confirming `check_study.py --all` has no PAST-ED errors outside `final/` drafts awaiting reassembly — wait on the authoring bots' A3 branches.

---

## 1. Source log

- A `notes` column was added (the log had no status or notes field). Other columns are unchanged.
- **S020** and **S021** are marked withdrawn in `notes`. The rows were not deleted and no S-number was reused or renumbered. Titles, URLs and grades are unchanged.
- Withdrawal wording: "Withdrawn under Amendment A3 (22 Nov 2026): file of an earlier edition of this study; not cited in the published edition. Row retained and not renumbered."
- **S002** `used_in` now reads `3 (table 3.0); 3.1; 3.7; 3.10 (ERP, growth, Area km²)`, recording that the 3.10 Area km² column is from this same release (see section 4).
- The log now runs S001–S243, with no gaps. No new S-ID was required for 3.10 Area km². **S243** was added for the WA Working with Children Check pages (8.10.9).

## 2. Appendix E

Six PAST-ED errors were cleared (the six earlier-edition mentions):

| Location | What changed |
|---|---|
| E.1 | Dropped the "Edition 4 is a finding aid" sentence and the [S021] cite. The rule is now: items not verified against an original public source are flagged and are not treated as verified study-area facts. |
| E.2 (grades) | Dropped the [S020] and [S021] cite after the internal-compilations rule. The rule itself is kept (CR-001). |
| E.2 (confidence) | "inherited" and "Edition 4-only leftovers" rewritten as "claims not yet confirmed on an original public source". |
| E.2 (fields) | The field list now includes `notes`. |
| E.5 (G12) | Stated as a 39-LGA figure, not a 29-council re-derivation; [S021] and "inherited" removed. G6 and G14 remain confirmed on [S236]. |
| E.7 (new) | Published source list added. |

**E.7.** The published list is S001–S242 except the withdrawn S020 and S021. A full 240-row title table was not added (kept lean). The section states the exclusion, that titles used in the published edition omit edition history of this study, and that titles of other works keep their own edition numbers: [S241] ("3rd ed.") and ABS ASGS Edition 3 ([S242], [S174]). S016 is described as a media report replaced by [S015].

## 3. Appendix I

Eighteen PAST-ED errors were cleared across 15 lines. OQ IDs are unchanged. Each mention was rewritten to state the current fact, or the open task, without "Edition 4", "Ed4", "inherited", [S020] or [S021].

| ID / line | What changed |
|---|---|
| Lettering paragraph | "following Edition 4" deleted; current appendix letters kept. |
| OQ-07 | Consistency is with Section 3 only. |
| OQ-13 | G12 is a 39-LGA figure, not a 29-council re-derivation. SH-01 flagged in those terms. G6 and G14 still confirmed on [S236]. |
| OQ-14 | Remaining Census cells "have not been re-derived for the 29 councils". |
| OQ-15 | Leftovers described as not yet confirmed on an original public source; still Low and flagged. |
| OQ-16 | "The former 39-LGA counts are withdrawn". |
| OQ-22 | The comparison sentence was deleted. Petitions remain mentioned, not a primary action. |
| OQ-29 | "Standing gap". |
| OQ-44 | The 1 Jan 2026 demersal closure start "has not been confirmed on an original public source". |
| OQ-52 | Section 5 leftovers listed as unconfirmed; next step is re-source or remove (the "keep the Unverified (Ed4 only) label" option is withdrawn, per issue #25). |
| OQ-71 | "Ed4" dropped from the resolved incorporated-associations URL note. |
| OQ-73 | G6 / G14 flags "that previously lacked a primary page" (already resolved on [S236]). |
| OQ-75 and closing summary | Security sentence and leftover-item wording no longer cite S021 or "Ed4-only"; leftovers still point to OQ-15. |

## 4. CR-010 note (f): 3.10 Area km²

No new S-ID. The column is already in the ABS Regional population 2024–25 release logged as **[S002]**.

Evidence:

- `02-area-profile/data/abs-lga-erp-2025-wa.json` (the S002 extract) carries `area_km2` beside ERP and growth for each LGA.
- Those values match `02-area-profile/data/section3-lga-subregion-table.csv` exactly. Sub-region sums, rounded to one decimal place, are 68.5, 55.8, 886.9, 2,095.3, 751.7 and 620.7 km² (total 4,478.9), which are the 3.10 card figures already verified in CR-001.
- The [S002] landing page `https://www.abs.gov.au/statistics/people/population/regional-population/latest-release` returned HTTP 200 on curl, 22 Nov 2026, 7:46 am AWST (UTC+8).

**Citation text for PERTH-02** (add to the 3.10 fact-row note; this folder does not edit Section 3):

> Area km² figures are LGA areas from the ABS Regional population 2024–25 release [S002], summed to each sub-region and rounded to one decimal place.

The existing fact-row sentence can be tightened to: "ERP, growth and Area km² from [S002] (Area is the sum of LGA areas in that release, rounded to one decimal place); born overseas, Christian and ADF "ever served" are Census 2021 shares population-weighted from [S003]; …"

## 5. S157 URL (issue #3 no-URL sources)

No public URL was written into the `url` field. The title and publisher in the log ("Box compilation (/workspace/area-study/lol.txt)"), PERTH-04 PR #32, and `/workspace/area-study/v1.2/SOURCE-LOG.md` were checked. PR #32 only records the checker warning that S157 has no URL. The v1.2 source log already states that the Left of Labor report is a file source ("file: Left of Labor PDF (user attachment)"), not a public URL, and that facts drawn from it still need a public source of their own. A notes field was added to S157 recording this, dated 22 Nov 2026. Issue #3 already groups S157 with S020 and S021: cite the original public sources or remove the claim. The log title still includes "Edition 2" as the title of that compilation; if a full E.7 title table is later generated, that phrase must be omitted or rule PAST-ED will fail.

## 6. S243 — Working with Children Check (8.10.9)

PERTH-06 PR #34 (`06-engagement/8.10-protecting-the-network.md`, §8.10.9) points organisers to the "Department of Communities Working with Children Check pages" but does not itself cite a URL or a provisional ID. The official landing page was identified and checked:

- **S243** — Working with Children Check (official pages; who needs a WWC Check under the *Working with Children (Screening) Act 2004*), Department of Communities (Government of Western Australia), https://www.wa.gov.au/organisation/department-of-communities/working-children-check
- curl, 22 Nov 2026: HTTP 200. The former host https://workingwithchildren.wa.gov.au/ redirects to this page.
- Grade A1. `used_in` 8.10.9. Marked **provisional** in `notes` and `added_by` (content not fully re-read). No 3.10 S-ID was added, so S243 is the next free number after S242.

Citation text for PERTH-06: "Department of Communities, Working with Children Check [S243]."

## 7. What could not be finished in this pass

- **S157** has no public URL to log (section 5).
- Authoring drafts (Sections 1, 3, 5, 6, 7, 8, Appendices A, B, F, H and the figures) still contain earlier-edition wording and [S020]/[S021] cites. Those are for the authoring bots. This report does not re-source or remove those claims.
- `check_study.py --all` was not used as a clearance test for A3, because PAST-ED errors remain outside `07-fact-check/` and `final/` pending those branches.
- Open questions OQ-13, OQ-15, OQ-16, OQ-44 and OQ-52 stay Open; only their wording was cleaned.

## HANDOFF

- **To:** PERTH-01 Editor-in-Chief; PERTH-02 for the 3.10 Area km² citation above; PERTH-06 for [S243] in 8.10.9.
- **Do not merge this branch.**
- Issue #25 remains open for the post-merge check of re-sourced and removed claims once the authoring PRs land.
