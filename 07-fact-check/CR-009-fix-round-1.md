# CHECK REPORT CR-009: Fix round 1 (issue #3), including PR #8

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | Issue #3 (source list, primary sources, verification pass) and the landed fix-round-1 work from PERTH-05 (PR #8, including the 11 removed 7.9 rows), PERTH-08 (issue #6), and the current main drafts of PERTH-04 and PERTH-06. Checked against `origin/main` at `f8d59b8`. |
| **Date** | 22 Nov 2026, 7:49 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | No new research and no source-log edits. Section drafts on main were checked against issue #3, Amendment A1 to Note 1.12, Note 1.18, Amendment A3 (S020 and S021 withdrawn), and the people rule. PR #8 was read via `gh pr diff 8` and `05-left-landscape/HANDOFF-PERTH-05-fix-round-1.md`. [S005] was re-opened only to confirm the Secret Harbour declaration figures. `tools/check_study.py --all` was run on this tree. Appendix I was read, not edited. |
| **Related** | E.7, log withdrawal of S020/S021, and earlier-edition wording in Appendices E and I are also on issue #25 (CR-012). This report records the gaps; it does not issue E.7. |

## Verdict: **PASS WITH FIXES** (not ready for draft-02 reassembly)

Landed PERTH-05 guardrails (PR #8) and PERTH-08 figure-label fixes (issue #6) are accepted, subject to the fixes below. Table 7.10b meets Amendment A1. Note 1.18 holds on the current Section 7 file: left-side watch-list indicators and street addresses are gone (the remaining `S7-WATCH` and `S7-ADDR` errors are only in the stale `final/` draft-01). Unsuccessful 2025 candidates are no longer named in the current Section 7 draft. The 11 unverified 7.9 rows were removed with justification, and no organisation-level count depended on them.

The rest of issue #3 is not done. Appendix E has no E.7 source list. Wikipedia IDs [S024], [S067] and [S146] are still cited. [S157] still underpins 7.11 and is the only `PAST-ED` error in the current Section 7 file. [S021] remains in use as a fact citation, contrary to Amendment A3 and issue #3. Forty-eight lines in current section drafts are still marked unverified. PERTH-04 (issue #5) and PERTH-06 (issue #4) have not opened fix-round-1 pull requests, so those items cannot be cleared.

Severity count: **Critical 0 · Major 5 · Minor 3**.

PERTH-01 should not start issue #7 (draft-02 reassembly) until F01–F05 are applied and the PERTH-04 and PERTH-06 PRs have been checked.

---

## 1. Issue #3 checks

| Check | Result |
|---|---|
| **E.7 source list** of every cited S-ID (ID, title, publisher, URL, dates, reliability, credibility) | **Fail.** Appendix E ends at E.6. There is no E.7. See F01. |
| **Replace Wikipedia sources** S024 (WAEC LC results), S067 (WAEC declaration), S146 (organisation site or mainstream report) | **Fail.** LC seat figures in 7.1–7.2 now cite [S022] (ABC), not Wikipedia and not a WAEC LC return. [S024] is still cited in 7.2 for the contested Animal Justice Party placement. [S067] is still cited in 7.13 for a Greens primary of 7.76%, flagged as not re-derived from [S005]. [S146] is still the only cite on the 7.7 First Nations Deaths in Custody Watch Committee row. See F02. |
| **No-URL sources** S020, S021, S157: cite an original public source or remove the claim (A3) | **Fail.** S020 is no longer used for any fact (Section 3 says so) but is still mentioned in Appendix E. [S021] is still a fact citation in Sections 1, 2, 3, 4, 5, 6, 8.9 and 8.8, Appendices F and H, and the source lines of Figures 5.1 and 8.1. [S157] still sources the 7.11 reach index. See F03 and F04. |
| **Verification pass**, people's roles first (7.9, 6.5, Section 6 limits); remove anything still unverified at publication | **Partial.** The 11 unverified 7.9 rows are gone. Eleven remaining 7.9 rows are confined to public roles and each has a source. 6.5 / Limits still flag unverified officer gaps (issue #5, not submitted). 48 "unverified" lines remain in current section drafts, most of them Edition 4 leftovers on [S021]. See F05–F07 and §3. |
| **Left-side link counts / rankings (A1); no group-watching indicators (Note 1.18); no unsuccessful candidates or private people named; no left-side street addresses** | **Hold** on the current Section 7 draft and on Figure 7.1 (already cleared in CR-010). See §2 and §4. |
| **PERTH-05, 06, 04 and 08 fix-round-1 work** | PERTH-05 PR #8 and PERTH-08 issue #6 have landed and are accepted with the residuals below. Issues #5 (PERTH-04) and #4 (PERTH-06) have no PR on main. See §5. |

`check_study.py --all` on this tree: **476 errors, 151 warnings**. Of the errors, 456 are `PAST-ED` (A3: earlier-edition wording or S020/S021). The 12 `S7-WATCH` and 8 `S7-ADDR` errors are all in `final/perth-civic-study-v1.2-draft-01-2026-11-16.md`. The current `05-left-landscape/section-7-left-landscape.md` has **0** address or watch-list errors and **1** `PAST-ED` ("Edition 2" at line 14, the [S157] inheritance).

---

## 2. PR #8: eleven removed 7.9 rows

PR #8 (`perth-05/fix-round-1-guardrails`, merged 17 Nov 2026) removed these unverified office-holder rows from 7.9, listing them in the PERTH-05 HANDOFF for this check. A row is to be restored only once the role is confirmed on a current official page. Unsuccessful candidates are not restored.

| # | Name(s) | Drafted role | Organisation | Why the removal is justified |
|---|---|---|---|---|
| 1 | Vashti Fox | Secretary | WA Socialists | Marked unverified; not on the organisation's current About page; rested on a July 2026 Red Flag report [S083]. |
| 2 | Nick Everett | Chairperson / secretary | Friends of Palestine WA | Conflicting descriptions (AAP Jun 2024; Red Flag Oct 2025); current role unverified as at 15 Nov 2026. Also an unsuccessful 2025 candidate, who must not be named. |
| 3 | Rebecca Barrigos; Omar Hassan | National convenors (not WA-based) | Australian Socialist Party | Unverified on a current official page. |
| 4 | Mick Buchan; Brad Upton | State secretary; assistant secretary | CFMEU WA | Unverified on a current official CFMEU page. |
| 5 | Sarah Schwartz | Legal Director | Human Rights Law Centre | Unverified on a current official page. |
| 6 | Anna Copeland | Supervising Solicitor | SCALES | Unverified on a current official page. A residual mention remains in 7.7 (F07). |
| 7 | Chelsea McKinney | CEO | Community Legal WA | Unverified on a current official page. |
| 8 | Wayne Nannup | CEO | ALSWA | Unverified on a current official page. |
| 9 | Kath Snell | CEO, Shelter WA | Shelter WA / Make Renting Fair | Unverified on a current official page. |
| 10 | Megan Krakouer | Co-organiser / spokesperson | Boorloo Aboriginal Alliance | Unverified on a current official page. |
| 11 | Uncle Hedley Hayward | Co-convenor / rally organiser | Noongar Justice Network / Invasion Day Boorloo | Unverified on a current official page. |

**Still cited elsewhere?** In the current section drafts, no. The 11 names do not appear in 7.9. The only leftover personal mention is Anna Copeland in 7.7 (F07). "Nick Brown / Balga is corrected" appears only in the Section 7 HANDOFF recap of CR-003 F01, not as a named unsuccessful candidate. `7.11-7.14-for-PERTH-04.md` still has "Uncle Hedley Hayward" in a source title for [S125]; that is a working file, not a restored 7.9 row. The assembled `final/` draft-01 still names unsuccessful 2025 candidates and the pre-PR #8 7.9 rows; it has not been rebuilt since PR #8 (issue #7, after this round).

**Counts and totals.** Table 7.9 is a person list, not a numeric total. It now has **11 sourced rows**, plus a pending-verification note that the 11 unverified rows were removed. No "22 key players" (or similar) figure was left behind. Tables 7.10a–b and Figure 7.1 are organisation-level and do not depend on the removed people; the 35-organisation / 78-link counts cleared in CR-010 still match 7.10. Appendix D is websites only. The Section 7 HANDOFF line on OQ-8 is stale (F08).

---

## 3. Remaining unverified items

The "about 64 unverified items" in issue #3 included the 11 rows now removed and hits in the stale final draft. In current section drafts there are **48 lines** containing "unverified":

| File | Lines | Character |
|---|---|---|
| Section 3 | 19 | Mostly "Unverified (Ed4 only)" claims on [S021] (DFES volunteers, 39-LGA industry, denominations, volunteering rates, METRONET dates, demersal reopening, media leans, some right-side nodes). Secret Harbour vote counts 15,851 / 11,864 are still flagged unverified (OQ-01), while 57.19% / 42.81% and the 9 Sep 2026 declaration hold on [S005]. |
| Section 5 | 15 | Ed4-only leftovers on [S021] (G8, G7 renewal, G12 25–34 rate, demersal dates, Community Newspaper Group, City of Perth committee example, ABC 29 Jan 2026 service-club item) plus the G17 29 Sep DBCA date. G6/G14 already cite [S236]. |
| Section 7 | 6 | Scale definition ("minimal or unverified Perth presence"), reach-4 crowd-count caveat, HANDOFF/change-note recap, and a "Dormant or unverified" org row (TUFA / Murdoch club). No unverified person remains in 7.9. |
| Section 6 | 2 | Limits / confidence: officer gaps at AREEA, SFF WA leadership, WASA, SSAA WA, Federation of Hunting Clubs, and Mannkal, plus two other unverified activity items. Unverified officers are not named (the SFF WAEC secretary name is withheld). |
| Appendix B | 2 | B.10 Secret Harbour counts flagged unverified (OQ-01). |
| Sections 2, F, 8.8 | 4 | Limits wording, the Ed4 citation rule, and inherited RSL renewal messaging. |

Issue #3 requires anything still unverified to be removed at publication. That is F05 (and F04 for the [S021] set).

[S005] (WAEC media release, 9 Sep 2026, `elections.wa.gov.au/about-us/media/releases/2627`) confirms Herdegen 57.19% 2CP, Tree 42.81%, turnout 78.98%, declared 9 September 2026. It does not print the 15,851 / 11,864 counts or a Greens primary. OQ-01 and OQ-02 therefore stay open until those figures are taken from the official results page or dropped.

---

## 4. Amendment A1 and Note 1.18 (PERTH-05 / PERTH-08)

Table 7.10b is kept, sorted by distinct-partner count, with the required caveat: "Counts describe public co-hosting only; they are not a measure of size, influence or importance." Nodes are organisations only. People appear in 7.9 only in public roles. There is no targeting, disruption, isolation or countering frame, and no group-watching indicator table in Section 7 (former C-L1–C-L4 and C-L10–C-L12 were deleted; C-L5–C-L9 were handed to PERTH-04 and have not yet been added to Appendix C.1). Left-side Appendix D is official websites only; no numbered street addresses remain in the current Section 7 file. Figure 7.1 was already cleared against A1 and Note 1.18 in CR-010.

Non-blocking leftovers already noted in CR-010, still true on main and not re-opened as new fixes: 7.10a says "CPA-WA" while 7.10b says "CPA – Perth Branch"; the Socialist Alternative–Red Flag tie [S088] still has no stated type; 7.8 still has no KQ tag.

---

## 5. Status of the other fix-round-1 issues

| Issue | Owner | Status on `f8d59b8` |
|---|---|---|
| #2 (items 1–5, 8) / PR #8 | PERTH-05 | Landed and accepted, with F02, F03, F07 and F08. Items 6–7 (7.14(d)–(e) and the 7.11 evidence column) are still open on issue #2 and overlap F03. |
| #6 | PERTH-08 | **Cleared.** The Figure 2.1 scale-bar / Fremantle overlap and the Figure 8.1 "Canning, Armadale" overlap are recorded as fixed in `08-visuals/README.md` and were accepted in CR-010. The source lines of Figures 5.1 and 8.1 still cite [S021] (F04). Later figure rounds (#9, #11) are outside this report. |
| #5 | PERTH-04 | **Not submitted.** 6.14 "What to learn", C15–C19, the Herdegen [S004] cite, and the unverified 6.5 / Limits officers are unchanged on main. F05 and F06 apply to the current text anyway. Check the PR when it arrives. |
| #4 | PERTH-06 | **Not submitted.** 8.10 still ends at 8.10.8; there is no 8.10.9 (open due diligence) or 8.10.10 (incident response), and the 8.4 / 8.5 / J.4 / SH-05 items are not on main. Check the PR when it arrives. |
| #7 | PERTH-01 | Do not start until F01–F05 are applied and issues #4 and #5 have been checked. |

---

## 6. Fixes

| ID | Sev. | Location | Text / issue | Exact fix | Owner |
|---|---|---|---|---|---|
| **F01** | Major | `07-fact-check/appendix-E-methods.md` (ends at E.6) | Issue #3 requires E.7: every S-ID cited in the study, in ID order, with title, publisher, URL, dates, reliability and credibility. It does not exist. | Issue E.7 from the master log against actual study citations. Omit withdrawn S020 and S021 (A3; issue #25). Do that in CR-012, not by editing Appendix E on this branch. | PERTH-07 |
| **F02** | Major | Section 7.2 line 67 [S024]; 7.13 Secret Harbour row [S067]; 7.7 FNDICWC row [S146] | Wikipedia IDs are still cited. LC totals already use [S022] (ABC), not a WAEC LC source. The 7.76% Greens primary is not on [S005] and was not re-derived. [S146] is the only source on that 7.7 row. | Drop or re-source the AJP "left of Labor is contested" clause to a non-Wikipedia public source; do not keep [S024] in published text. Re-derive the Greens primary from the official WAEC results (OQ-02) or drop both 7.76% and 7.64% and stop citing [S067]. Replace [S146] with the organisation site `http://www.deathsincustody.org.au/` (or a mainstream report) and send the URL to PERTH-07 for an S-ID. Withdraw or stop citing S024, S067 and S146. | PERTH-05 (new S-ID: PERTH-07) |
| **F03** | Major | Section 7.11 (and line 14) | The public reach index is "carried from *Left of Labor* Ed. 2 [S157]". S157 has no URL (box compilation). This is also the file's only `PAST-ED` hit ("Edition 2"). Issue #2 still requires a public-evidence column. | Remove [S157]. Re-source each score to public evidence already in 7.1–7.8 and 7.13, or mark scores without public support Low and describe them as this edition's assessment only, with no inherited compilation cite. Add the evidence column (issue #2, item 7). | PERTH-05 |
| **F04** | Major | Sections 1–6, 8.8, 8.9, Appendices F and H, Appendix E mentions, Figures 5.1 and 8.1 | S020 and S021 are withdrawn (A3). [S021] is still used as a fact citation. `check_study` reports 456 `PAST-ED` errors on this tree, 223 of them in the stale final draft. | Re-source each inherited claim to an original public source, or remove it. Do not relabel an [S021] item as verified. File-by-file rewrites are already ticketed on A3 issues #19–#26 and #25; this finding confirms they are still required on main. | Section owners as in #19–#26 and #25 (PERTH-01 to PERTH-09; log and Appendix E: PERTH-07 in CR-012) |
| **F05** | Major | 6.5 and Limits; Appendix B.10 / Section 3 Secret Harbour counts; other "unverified" lines listed in §3 | Issue #3: remove anything still unverified at publication. People's roles still open are the 6.5 / Limits officer gaps (issue #5). Vote counts 15,851 / 11,864 remain unverified (OQ-01). Most other hits are the [S021] set in F04. | PERTH-04: verify each 6.5 / Limits officer gap on a current official page, or drop the officer claim (keep the organisation). PERTH-02: take Secret Harbour counts from the official WAEC results page, or stop printing 15,851 / 11,864 (percentages and the declaration date may stay on [S005]). All section owners: re-source or remove remaining unverified claims before publication. | PERTH-04; PERTH-02; other section owners as in §3 |
| **F06** | Minor | Section 6.5, Luke Herdegen row | The 2026 by-election result (ON 57.19% 2CP) is cited to [S004][S005]. [S004] is the 2025 general-election statistics report. [S005] is the correct WAEC declaration release. | Cite [S005] only for the 2026 result and declaration (issue #5). | PERTH-04 |
| **F07** | Minor | Section 7.7, SCALES row | The 7.9 Copeland row was correctly removed, but the text still says "Supervising Solicitor Anna Copeland was quoted in the release [S030]". | Keep the organisation and the case. Keep the personal name only if [S030] actually quotes that public role; otherwise drop the name. Do not restore the 7.9 row without a current official page. | PERTH-05 |
| **F08** | Minor | Section 7 HANDOFF, open-questions line | Still says unconfirmed 7.9 roles "are marked unverified and still need a pre-publication official-page re-check". The unverified rows have been removed; the remaining 11 rows are sourced. | Update that line to match §2. Appendix I OQ-40 is noted in §7 and is not edited in this PR. | PERTH-05 |

---

## 7. Appendix I actions needed (not edited in this PR)

Another branch is editing `07-fact-check/appendix-I-open-questions.md`. The register should be updated as follows, but not from this branch:

- **OQ-40** — recast. The 11 unverified 7.9 rows were removed in PR #8 and must not be restored without a current official page. The remaining 11 rows are sourced. Residual: F07 (Copeland in 7.7). The pre-PR #8 wording ("unverified roles are marked as such") is stale.
- **OQ-02** — remains Open. [S067] is still cited; the Greens primary has not been re-derived from official results (F02).
- **OQ-01** — remains Open. 15,851 / 11,864 are still flagged unverified (F05). 57.19% / 42.81%, turnout 78.98% and the 9 Sep 2026 declaration hold on [S005].
- **New, or an open note on OQ-61's follow-on:** E.7 has not been issued (F01; issue #3 / #25).
- **New:** S024, S067 and S146 are still Wikipedia citations (F02); S157 still underpins 7.11 and has no URL (F03).
- **S020 / S021 withdrawal** and the remaining [S021] fact cites (F04) sit with A3 / CR-012. Do not close OQ-13 or the other Ed4-only items until those claims are re-sourced or removed.

---

## 8. Not raised as new fixes

- Unsuccessful-candidate names still in `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` are a stale-assembly problem for issue #7, not a defect in the current Section 7 draft.
- S020 is mentioned only as no longer used for facts, plus a methods mention in Appendix E (CR-012).
- Log IDs S052 and S060 are unused as bracket citations in the files scanned; that is housekeeping, not a broken cite.
- Issue #2 items 6 and 7 (7.14(d)–(e); 7.11 evidence column) remain with PERTH-05; the evidence column is folded into F03.
