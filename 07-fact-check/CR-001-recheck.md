# RE-CHECK CR-001: Section 3 (Area profile)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Section** | Section 3, `02-area-profile/section-3-area-profile.md` |
| **Original check** | `07-fact-check/CR-001-section-3.md` on commit `7a2268c` (PASS WITH FIXES: Critical 0 / Major 5 / Minor 21) |
| **Fixes reviewed** | `efb494e` (CR-001 fixes + S172); `484aece` (S-TBA-1/2/3 → S173/S174/S175); `d2213d5` (tidy S173–S175 wording). Diff: `7a2268c..HEAD` for this file. |
| **Date** | 15 Nov 2026, 3:35 pm AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |

## Verdict: **CLEARED FOR EDITOR**

Every Major and Minor finding in CR-001 has been applied in the Section 3 text as specified. The later commits correctly replace the provisional S-TBA-1/2/3 cites with master IDs S173 (Landgate SLIP), S174 (ABS ASGS 2025 CED) and S175 (WALGA, 15 Oct 2026), already in `sources/source-log.csv`. No new Major or Critical error was found in the added or rewritten lines.

Section 3 may go to PERTH-01. Remaining open items (Secret Harbour vote counts; a couple of boundary confirmations) were already accepted as non-blocking in CR-001.

---

## 1. Major findings (all fixed)

| ID | Required fix | Result |
|---|---|---|
| F01 | 11 of 102 as WAEC “elections (mayoral, ward and whole-of-council)”; drop “unverified”; cite [S009]; High confidence; 15 of 149 unopposed | **Fixed.** R01 text is in §3.1 and the summary table. |
| F07 | Table 3.1 Nedlands: add Cambridge (part: Floreat, Jolimont, West Leederville, Wembley); Crawley in the Perth part | **Fixed.** Card 3.10.1 Voting also updated. |
| F09 | Table 3.1 Forrestfield: add Mundaring (Helena Valley) and Swan (Bushmead, part of Hazelmere); expand the Kalamunda suburbs | **Fixed.** |
| F17 | Restore 2,144 end-October rental listings [S012]; end-September was below 2,000 [S013] | **Fixed** in §3.3 and the summary table. |
| F21 | Re-source or mark every S021-only fact “Unverified (Ed4 only)”, Low confidence | **Fixed.** The October 2026 office-threats claim is re-sourced to **S172** (see below). Remaining S021 items are flagged and kept out of key findings. |

## 2. Minor findings (all fixed in the text)

| IDs | Result |
|---|---|
| F02, F02a, F03, F16 | R01 applied: statewide participation 29.6% (postal 29.7%); the last-winner measure is defined; 233 (East Fremantle); “from 2031” cited to [S175]. |
| F04 | Uncontested list now includes Peppermint Grove, Wanneroo, Mundaring and Fremantle; start-here bullet updated. |
| F05, F06, F08 | Table 3.1 cells match R05, including North Fremantle in Cottesloe and the Wanneroo/Woodvale part of Kingsley. |
| F10 | One bold replacement sentence; notes recoded; confidence High for results and overlaps; [S173] in note (a). |
| F11 | Secret Harbour counts 15,851 / 11,864 marked “from the WAEC by-election results page, not yet re-accessed; unverified”. Still open (OQ-3), as allowed. |
| F12 | LC composition cited to [S004, p.169], High; PERTH-02’s OQ 4 closed. |
| F13, F14, F15 | Bullwinkel spans Sub-regions 4 and 5; West Perth is in the Division of Perth [S174]; Canning’s in-scope Rockingham suburbs are named; “most of Serpentine-Jarrahdale” is outside scope. |
| F18 | 97.56% poll vs 96.95% proxy. |
| F19 | Card 3.10.2 now names only Churchlands (636) and Nedlands (1,531) as under 1,600, Cottesloe about 3,200. |
| F20 | Council figures cite [S009]. **S020 is no longer cited for any fact.** |
| F23 | Each card splits “Right-side nodes (descriptive)” from “Non-partisan stakeholders”, except 3.10.5 (South-eastern), which had no mislisted non-partisan bodies and so has no second bullet. Acceptable. |
| F24 | Card columns are “Born overseas (2021) / Christian (2021) / Ever ADF (2021)”. |
| F25 | “Secret Harbour is likely to stay closely watched (assessment)”. Table 3.2 is followed by “KQ5, KQ8. Confidence: Medium.” Section 3.8 by “KQ7, KQ9. Confidence: Medium.” |
| F22, F26 | These were Source Log grade proposals, not Section 3 text. They remain housekeeping for the master log (S019 → B2; S020/S021 as finding aids). **Not a bar to clearance.** |

## 3. New source S172 and later S-ID tidy

**S172** — WA Police / WA Government, “Charges – Electoral Office Threats”, 21 Oct 2026, https://www.wa.gov.au/government/announcements/charges-electoral-office-threats, logged A1, accessed 15 Nov 2026, added_by PERTH-02. The new §3.2 Security paragraph reports a charge over alleged verbal threats, with an improvised weapon, at a state MP’s electorate office on Albany Highway, Victoria Park; no one injured; the accused is not named. That respects the people rule. The assessment line on venue and police advice is labelled. No new error found in the added wording.

**S173–S175** (assigned in `83708ec`, swapped in `484aece`, wording tidied in `d2213d5`) appear in the right places: Table 3.1 note (a) [S173]; federal overlaps and West Perth [S174]; “from 2031” [S175]. No S-TBA markers remain in the file. The parenthetical short titles (“Landgate SLIP”, “WALGA release 15 Oct 2026”) are accurate and match the log rows.

No other new error was spotted in the rewritten lines. Note (a)’s Carine pointer to CR-002 is consistent with that check and is not a Section 3 defect.

## 4. What remains open (non-blocking)

- Secret Harbour by-election *counts* (15,851 / 11,864) are still unverified against the WAEC results app (F11 / OQ-3). Percentages, turnout and the declaration date were already verified in S005.
- OQ-1 (Boundaries WA / elector-weighted overlaps; Claremont sliver; Woodvale).
- OQ-2 (AEC maps for West Perth / Curtin).
- Source-log grade updates proposed in CR-001 §4.

OQ-4 (S021-only facts) is closed for the blocking security sentence and downgraded to flagged Low-confidence carry-overs for the rest. OQ-5 (TBA S-IDs) is closed.

---

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-01 Editor-in-Chief
- **Copy:** PERTH-02 Area Profile Analyst
- **Version:** Section 3 at `d2213d5` / HEAD, re-checked against CR-001
- **Status:** **CLEARED FOR EDITOR**
- **Delivered:** `07-fact-check/CR-001-recheck.md`
- **Confidence:** High for the corrected council, overlap, listings and LC figures. The unverified Secret Harbour *counts* and flagged Ed4-only leftovers stay Low / open as above.
- **Legitimate-use test:** passed
