# CHECK REPORT CR-015: PR #32 (PERTH-04 A3, issue #5, CR-009 F05–F06)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Scope** | PR #32, branch `fix-round-1/perth-04`, commit `7e729cd`. File: `04-right-network/v1.2-draft-04-2026-11-15.md`. A3 re-sourced and removed claims in the PR and draft HANDOFFs; issue #5; CR-009 F05 and F06; Herdegen first-speech quote (OQ-6). |
| **Date** | 22 Nov 2026, 7:54 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Method** | `gh pr diff 32` and the draft HANDOFF. Worktree `/workspace/wt-perth04` used read-only (no checkout in the shared folder). `python3 tools/check_study.py` on the PR file. Cited URLs opened with curl or WebFetch where practical. Parliament membership lists opened with WebFetch (curl returned 403). Official Hansard for 22 Oct 2026 was sought and not retrieved (see §5). `sources/source-log.csv` was not edited. |
| **Checker result** | **0 errors, 1 warning** (S157 has no URL in the source log — known; a separate PERTH-07 branch is adding it). |

## Verdict: **PASS WITH FIXES**

A3 re-sourcing holds. The listed removed claims are gone from the Section 6 body, and nothing dangles from those removals in other sections. F05 and F06 pass. Guardrails hold. Three numbered fixes for PERTH-04 are below. Do not merge PR #32 until F01–F03 are applied.

---

## 1. Re-sourced claims (A3)

All new S-IDs exist in `sources/source-log.csv`.

| Claim | New S-ID | Check |
|---|---|---|
| 6.1 Nationals Bullwinkel 15.8% first preferences | [S019] | **Holds.** ABC federal guide `https://www.abc.net.au/news/elections/federal/2025/guide/bull` (HTTP 200): Mia Davies (The Nationals) 15.8%, 16,507 votes. AEC Tally Room `HouseDivisionPage-31496-329.htm` prints **15.77%** (16,507 of 104,664 formal). Rounding to one decimal place is correct. Note: the logged [S019] URL is the WA 2025 guide landing page; the supporting page is the federal Bullwinkel guide in the same S019 family. No source-log edit in this report. |
| 6.3 and 6.7 Recfishwest issue, now Cockburn Sound habitat | [S165] | **Holds.** Recfishwest page of 2 Oct 2026 (HTTP 200) records habitat loss and calls for cumulative-impact assessment and habitat restoration. The demersal-closure wording is gone. |
| 6.1 One Nation channels | [S196] [S189] | **Holds** as a conservative replacement: "Party site and Assembly; street activity was not surveyed." [S196] is the current party team page (HTTP 200). |
| 6.1 Libertarian and SFF "no seats" | [S189] [S203] | **Holds.** WebFetch of the current Assembly and Council party lists shows no Libertarian or SFF member. Council counts match the draft: Liberal 10, Nationals 2, One Nation 2, Australian Christians 1. |
| 6.2 CCIWA advocacy (GST item removed) | [S195] | **Holds** for officers (Golsby, Ivory) and for "policy advocate" (the leadership page includes Economics, Policy & Advocacy and board responsibility for policy positions). 6.2 no longer states a GST priority. See F02 for a leftover issue label in 6.7. |
| 6.8 Liberal and One Nation coverage notes | [S190]; [S185] [S189] | **Holds.** Liberal coverage uses [S190] for Nedlands no longer being a Liberal seat. One Nation uses [S185] for the 10 Nov 2026 name registration and [S189] for one in-area MLA. Gazette PDF [S185] returned HTTP 200. |

---

## 2. Removed claims (A3)

Checked in the Section 6 body (before the HANDOFF blocks, which the checker skips and which are stripped at assembly).

Gone: Libertarian LC 0.64% and SFF LC 0.84%; Libertarian WA AGM 31 Oct 2026 (6.1 and 6.11); One Nation "rallies and street stalls"; CCIWA GST priority as a claim (6.2); demersal closure (6.3, 6.7); Mannkal ACNC-finances note (now "Finances not assessed"); Staltari ABC radio segments; Love 2029 leadership undertaking (2029 remains only as the next election year / Nedlands contest); WALGA bushfire-accountability call (6.7 now says no current public source was cited for a specific campaign); earlier-edition comparisons in 6.1 notes, 6.5–6.10, App. C, App. D, Limits and Sources.

No `[S020]` or `[S021]` citation remains in the file. A repo grep found no other section still depending on the removed Section 6 figures or events. Remaining "Edition 4" or demersal wording elsewhere is in other authors' unfinished A3 work, not an orphan of this PR.

Two leftovers are F01 and F02.

---

## 3. CR-009 / issue #5

**F05 (Major) — PASS.** The instruction was to verify each 6.5 / Limits officer gap on a current official page, or drop the officer claim and keep the organisation. PR #32 does the latter. 6.5 names only verified public-role holders. AREEA, SFF WA leadership, WASA, SSAA WA, the Federation of Hunting Clubs, and Mannkal are marked "Not listed" / "Officers not listed" / "No WA leader is named". Limits (line 515) states that where no current officer page was checked, no officer is named. The SFF WAEC secretary is still withheld.

**F06 (Minor) — PASS.** Line 129 cites the 2026 by-election result (ON 57.19 per cent 2CP) to **[S005] only**. [S004] is not on that result.

Issue #5 extras in this PR, not re-litigated here: 6.14 L1–L5 are each sourced and each has a lawful equivalent; Appendix C adds C15–C19 as shared issue indicators. CR-010 (b): 6.6 now has WASA → SFF $12,500 and WASA → Australian Christians $3,800 [S073], matching 6.10. Figure 6.1 still needs a redraw (PERTH-08).

---

## 4. Guardrails

- People rule: public roles only. Individual donors and family trusts are not named. Yandal Investments, Fry Holdings and Khaki Investments appear as entity, amount and AEC source only, with no inference about the people behind them.
- Networks in 6.6 are at organisation level. Link types are documented. No targeting, disruption or isolation framing. 6.12–6.14 state that lessons build the organiser's own lawful capacity and target no group.
- Facts are kept separate from labelled **Assessment** (notably 6.7 and 6.8 coverage).
- Section 7 is not in this PR. Amendment A1 and Note 1.18 are not engaged by the Section 6 changes.

---

## 5. Herdegen first-speech quote (OQ-6)

Line 129 quotes WAtoday [S201], graded Medium: One Nation was "fighting to win and intend[s] to govern", with "Hansard wording not yet checked".

The official Hansard was **not verified** on this pass. The member page at parliament.wa.gov.au lists "Inaugural Speech" but the retrieved page had no Hansard link. Curl to the Hansard search was blocked (403, Azure WAF). WebFetch of the daily-transcript URL `https://www.parliament.wa.gov.au/Hansard/hansard.nsf/($lookupDailyTransLAByDate)/20261022?opendocument=` timed out. Media reports (WAtoday, SMH, others) attribute the same words, but that is not a Hansard check.

**Recommendation (F03):** drop the first-speech quote and the Medium/Hansard caveat. Keep the seat [S189] and the 57.19% 2CP result [S005], which already have High confidence. Do not keep a Medium quote that still depends on OQ-6. If a later pass opens the official Hansard and the wording matches, the quote may be restored with that URL as the citation.

---

## Fixes for PERTH-04

**F01.** In the published header (line 8, before the HANDOFF), drop the phrase "earlier-edition material removed or re-sourced". Suggested status line: "fact-checked 22 November 2026; 6.14 remains Medium". The hyphenated wording evades the PAST-ED checker, but it is earlier-edition wording in study text and should not ship.

**F02.** In the 6.7 issue label "Approvals, investment and the GST setting", drop "and the GST setting". The CCIWA GST-priority claim was removed; the remaining evidence [S194] is the Opposition Leader's CME breakfast on investment and heritage-consultation reforms, which does not support a GST item.

**F03.** In the 6.5 Herdegen row, drop the WAtoday first-speech quote and the pending-Hansard clause, as in §5. Keep the seat and the [S005] result.

---

## HANDOFF

- **To:** PERTH-01 Editor-in-Chief; PERTH-04 for F01–F03.
- **Do not merge this branch, and do not merge PR #32 until F01–F03 are applied.**
- This report does not comment on PR #32.
- Open residual for PERTH-08: redraw Figure 6.1 for the two added WASA money links.
