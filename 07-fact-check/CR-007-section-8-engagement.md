# CHECK REPORT CR-007: Sections 8.1–8.6, 8.9, 8.10 and draft Appendices A and J (Engagement)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Section** | `06-engagement/` (8.1–8.6, 8.9, 8.10, `appendix-A-summary-draft.md`, `appendix-J-action-plan-draft.md`; last author commit `8f778d2`) |
| **Date** | 16 Nov 2026, 2:00 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Version under check** | Version 1.2-draft-PERTH-06-2026-11-16 |
| **Scope** | PERTH-06's four requests (P06 numbering; 8.9 top-five challenge review including Impact ×3 and SH-06; inherited S021 items G6, G12 rate and G14; s 5.28 threshold), plus the standing standards (public sources; 29 LGAs; facts vs assessment; people in public roles only; KQ tags; legitimate-use; Census 2021 labelled 2021; Section 7 used only for clash avoidance and issue overlap; every cited S-ID in the log). Official pages for P06-01–P06-04, the Local Government Act 1995 (WA) consolidation 07-at0-01, the Parliament Progress of Bills page for Bill No. 79, and the WALGA 23 March 2026 bushfire roundtable report were accessed on 16 Nov 2026. Election, population, housing, venue and already-cleared legal-form figures were checked for consistency with cleared Sections 3, 4, 5, 6 and 8.7–8.8, not re-derived from primary returns this pass. |

## Verdict: **PASS WITH FIXES** (no Critical or Major findings)

The engagement draft is lawful, in scope, and consistent with the cleared evidence base. Every cited S-ID exists in the master log. Provisional sources P06-01 to P06-04 all resolve and are adopted as **S232–S235** (A1). The legitimate-use test passes: no action targets, counters or monitors any group, person or party; Section 7 is used only for clash avoidance and issue-by-issue overlap; † bodies are service-only. People appear only in public roles, or as generic RACI titles. Peel, Mandurah and Serpentine-Jarrahdale are out of scope throughout.

Eight Minor findings should be fixed before publication. None of them changes a legal threshold, an election date, or the recommended option. The top five (SH-01–SH-05) is retained, with SH-06 kept as a time-critical companion to be done in December 2026; the Impact ×3 weighting should be disclosed as sensitive (F07). Inherited S021 items G6 and G14 are now verified on the official WALGA roundtable report (**S236**). The G12 25–34 volunteering rate remains a 39-LGA inherited figure and must not be quoted as a 29-council fact. The electors' special-meeting threshold under s 5.28 is **300 electors or 5%, whichever is fewer, or one-third of the number of council members** (official consolidation 07-at0-01, currency start 26 June 2026) and should be added to the lever text (F02).

Severity count: **Critical 0 · Major 0 · Minor 8**.

---

## 1. Priority checks (PERTH-06's four requests)

### (a) P06-01 to P06-04 numbered and graded, 16 Nov 2026

None of the four URLs duplicates an existing log row. Master IDs **S232–S235** are assigned and appended to `sources/source-log.csv` (continue new IDs after **S237**; S236 and S237 were added this pass for the G6/G14 and bill-status checks). Authors must not edit the log; they should swap provisional citations for the master IDs (F01).

| Provisional | Master ID | Logged grade | HTTP / type, 16 Nov 2026 | Title (short) | Grade this pass | Key claims checked |
|---|---|---|---|---|---|---|
| P06-01 | **S232** | A1 | 200, HTML (updated 13 Oct 2026) | AEC, Authorising electoral communications | **A1 confirmed** | s 321D Commonwealth Electoral Act 1918; generally, electoral matter needs authorisation if it is a paid advertisement, a print communication (stickers, leaflets, posters, how-to-vote cards and similar), or communicated by or for a disclosure entity; the requirement is not limited to election periods; AEC general guidance is “if in doubt, authorise it”; guidance is not legal advice. **All hold.** |
| P06-02 | **S233** | A1 | 200, HTML | AEC, Transitional Rules for funding and disclosure | **A1 confirmed** | Disclosure threshold $17,300 from 1 July to 31 December 2026 and $5,000 from 1 January 2027; from 1 January 2027, donation disclosure notices for gifts for a federal purpose above the threshold, gift and expenditure caps begin, and federal-account rules apply to gifts for a federal purpose and electoral expenditure; FY2025–26 returns published by 1 February 2027. **All hold.** |
| P06-03 | **S234** | A1 | 200, HTML | WAEC, Third-Party Campaigners | **A1 confirmed** | A third-party campaigner is an entity (not a party, associated entity, candidate, Legislative Council group or MP) that receives a gift for a political purpose or incurs electoral expenditure of $500 or more in relation to an election; obligations include registration, an agent, a State Campaign Account, and disclosure of gifts for a political purpose over $2,900 (cumulative per donor per financial year); 2026–27 by-election cap $42,100; 2025 general-election cap $500,000, recalculated annually. **All hold.** |
| P06-04 | **S235** | A1 | curl HTTP **403**; page read via fetch tool, 16 Nov 2026 | OAIC, Small business | **A1 confirmed** (official OAIC guidance; bot-blocked curl is not a content failure) | Most small businesses with annual turnover of $3 million or less are not covered by the Privacy Act 1988, but some are regardless of turnover, including any that trade in personal information; a small business may opt in; as best practice the OAIC recommends that a small entity not covered still protect the personal information it holds. **Hold.** Whether a given incorporated association is covered is correctly left to professional advice. |

Two further official sources used in this check are also logged:

| ID | Grade | HTTP, 16 Nov 2026 | Why logged |
|---|---|---|---|
| **S236** | A2 | 200, PDF | WALGA, *2026 Bushfire Management Roundtable – Summary Report*, 23 March 2026. Verifies inherited S021 items G6 and G14. |
| **S237** | A1 | 200, HTML | Parliament of WA, Progress of Bills popup for the Local Government Amendment and Repeal Bill 2026 (Bill No. 79). Official status and dates for the SH-06 timing review. |

### (b) Inherited S021 items: G6, the G12 rate, and G14

S021 is the Edition 4 study file (`Perth_Peel_Civic_Area_Study_Edition4.pdf`, compiled 25 Oct 2026), logged B3, “inherited items not re-verified”. The three items were re-checked against Edition 4 and against current official pages on 16 Nov 2026.

| Item | Inherited claim (Ed4 / §5.3) | Result this pass | What Section 8 should do |
|---|---|---|---|
| **G6** brigade ageing | “WALGA 2026: ageing members, low recruitment, reluctance to take leadership roles” | **Confirmed.** The official WALGA *2026 Bushfire Management Roundtable – Summary Report* (23 March 2026) [S236] states: “Volunteer numbers are under pressure, with ageing membership, low recruitment and limited availability due to work and farming commitments and extended fire seasons”; and “Sustainability risks exist where there is a resistance of brigade members to take on leadership roles or there is a lack of succession planning in place.” | Replace the “unverified [S021]” flag on SH-02 with a citation to [S236] (F08). The in-scope station counts (24 of 59 in the Eastern suburbs and Hills) remain a separate, already-cleared [S167] fact. |
| **G12** 25–34 volunteering rate | 16.2% of people aged 15+ volunteered; lowest among 25–34 year-olds (12.4%), 39-LGA Census 2021 extract | **Not re-derived for the 29 councils.** The percentages appear in Edition 4 and are already flagged in cleared Section 3.4 and §5.3 G12 as unverified, 39-LGA only, with an open item to re-run Census GCP tables for the 29 LGAs. This pass did not re-derive them and does not confirm or correct them as a study-area fact. | Keep the inherited-rate flag. Do not quote 12.4% / 16.2% as a 29-council figure (PERTH-06 already does not). Impact 4 on SH-01 remains acceptable as a capacity-building, testable action, not as proof of the rate. |
| **G14** WALGA position | “WALGA: the State is not bound by the Bush Fires Act 1954” | **Confirmed** on the same WALGA report [S236]: feedback requesting “clearer accountability for bushfire mitigation on State Government owned land, (given that State Government is not bound by the Bush Fires Act 1954)”. | Replace the “WALGA position inherited [S021]” flag on SH-09 with [S236] (F08). |

### (c) Electors' special meeting threshold — Local Government Act 1995 (WA) s 5.28 [S184]

Official source: Western Australian Legislation, *Local Government Act 1995*, official consolidation **07-at0-01**, currency start **26 June 2026** (homepage `main_mrtitle_551_homepage.html`; official HTML/PDF `mrdoc_49599`, accessed 16 Nov 2026). Edition 4's “300 electors or 5%” is confirmed, and is not the whole test.

Exact wording of s 5.28(1), official consolidation 07-at0-01:

> **5.28. Electors’ special meetings**
>
> (1) A special meeting of the electors of a district is to be held on the request of not less than —
>
> (a) 300 electors or 5% of the number of electors — whichever is the lesser number; or
>
> (b) 1/3 of the number of council members.

Related operative rules in the same section, for organisers: the request must specify the matters to be discussed and be in the form required by the regulations (s 5.28(2)); it is sent to the mayor or president (s 5.28(3)); the meeting is to be held not more than 35 days after the request is received (s 5.28(4)); the mayor or president may decline to hold the meeting, or to discuss a matter, if the substance was discussed at a special meeting in the previous 12 months or was or will be discussed at a special meeting within 35 days, in which case the matter goes to an ordinary council meeting and local public notice of the decision is required (s 5.28(5)–(7)).

**Did later amendments change the threshold?** Yes, once, before this consolidation; the still-unpassed 2026 reform bill does not change it.

- *Local Government Amendment Act 2023* (No. 11 of 2023) s 60, commenced **19 May 2023**, raised the fixed number in s 5.28(1)(a) from **100 to 300**.
- *Local Government Amendment Act 2024* (No. 47 of 2024) s 160, commenced **7 December 2024**, inserted subsections (5)–(7) (the mayor/president discretion). It did not change the 300 / 5% / one-third request test.
- The currency date of 07-at0-01 (26 June 2026) is the commencement of the *Local Government Amendment (Rating of Certain Mining Licences) Act 2026*, which does not amend s 5.28.
- The Local Government Amendment and Repeal Bill 2026 (Bill No. 79) is still before the Legislative Assembly (see (d) and the challenge review). The bill as introduced (PDF, official Parliament file, accessed 16 Nov 2026) contains no amendment to s 5.28 and does not mention electors’ special meetings.

Add the threshold to the lever text (F02). Continue to cite [S184] for the Act.

### (d) Standing standards — spot-checks

- **Public sources only:** holds. All citations are to the master log or to P06 provisionals now logged.
- **Every cited S-ID exists:** 36 distinct S-IDs in the engagement files; none is missing from the log. P06-01–P06-04 must be swapped for S232–S235 (F01).
- **People rule:** holds. RACI roles are generic. The 500 Club appears only as a public associated entity [S073]. The 21 October 2026 Victoria Park electorate-office incident is described without naming a private individual [S172].
- **Facts vs assessment:** holds. Objectives, FAS scores, RACI allocations, the ranked list and practice rules are labelled assessment; legal-rule, election, population, housing and venue passages are labelled fact, or are carried from cleared fact passages.
- **KQ tags:** holds. Main tags are KQ4, KQ7 and KQ9; KQ1–KQ3 and KQ8 appear where used; KQ5 and KQ6 are used only as context (clash avoidance and issue overlap).
- **Census 2021 labelled 2021:** Rockingham 6.5% ever served is labelled Census 2021 in 8.4 and 8.9. The South-eastern overseas-born share of 43.6% [S003] in 8.4 is a Census 2021 figure from cleared Section 3.4 and is not labelled 2021 (F03).
- **Scope (29 LGAs, six sub-regions):** holds. Peel, Mandurah and Serpentine-Jarrahdale are out. No Peel-derived start-here item is carried (8.9.4).
- **Section 7 use:** holds. The rule in 8.2, 8.6 F8, 8.9.4 and 8.10.2 is clash avoidance and issue-by-issue overlap only; Section 7 contributes no start-here candidates.
- **Legitimate-use test:** **passed.** Every action is lawful public civic participation on a named issue. No action targets, counters or monitors any group, person or party. † bodies are consulted and never asked to carry organiser goals. Party work is kept off † premises. 8.10 is defensive only.
- **Key numbers (consistency with cleared sections, not re-derived):** 2,284,706 residents at 30 June 2025, up 2.3% [S002]; 11 of 102 elections uncontested and 15 of 149 positions unopposed; turnout 24.2% (Cambridge) to 39.8% (Fremantle); last-winner medians 415 (Cambridge) to 3,093 (Stirling) [S009]; close seats Kalamunda 82, Fremantle 424, Churchlands 636, South Perth 824 [S004]; Northern 2.8 non-pitch venues per 10,000 [S167][S002]; growth Kwinana 4.6%, Swan 4.0%, Rockingham 3.2%, Armadale 3.1% [S002]; police-district rates Perth 8,547.2, Cannington 8,045.4, Armadale 6,779.8 [S180]; Lotterywest minimum $3,000 and Stirling Quick Response up to $2,000, already cleared in CR-006; council ordinary elections 16 October 2027 [S009]; state election 10 March 2029. **Hold.** The ten-council “How to stand” list in O4, 8.4 and SH-03 matches §5.7 exactly (Peppermint Grove, Nedlands, Cambridge, Mosman Park, Subiaco, Canning, Armadale, Wanneroo, Mundaring, Fremantle). Nedlands held no ordinary election in 2025 and is correctly in that priority list.
- **S170 and S171** liveness was already confirmed HTTP 200 in CR-004 / CR-006. The 8.10 note that they “should be re-accessed before publication” can be closed for liveness; content was not re-read in depth this pass, so Medium confidence may stand.

---

## 2. Challenge review of the 8.9 top five

Scores are PERTH-06's assessments. This review tests the evidence base, feasibility, the legitimate-use test, risks, and the published scoring, including a sensitivity check on Impact ×3 and whether SH-06 belongs in the top five on timing.

### 2.1 SH-01 to SH-05

**SH-01 “Bring a mate” (30; I4 F4 T4 C5 R5).** Evidence base is §5.7 G12, which was cleared in CR-005 subject to the inherited 39-LGA 25–34 rate [S021]. That rate is still not a 29-council fact (see 1(b)). PERTH-06 does not quote 12.4% / 16.2% and correctly marks confidence Medium. Impact 4 is justified as a cheap, testable capacity-building action (it is also the prescribed test of G12 explanation 2, “nobody asks”), not as proof of the inherited rate. Host-body consent is present (“Agree a host †”) and is backed by the standing 5.8 / 8.10.5 service-only rule; that framing is sufficient if it is kept. Feasible for a small team; legal and safety risk is low; the main residual risk is treating a club, brigade or shed as a recruiting front, which the † rule already forbids. **Legitimate-use: passed. Recommendation: keep in the top five.**

**SH-02 Service at a brigade, RSL, shed or club (30; I4 F4 T4 C5 R5).** Framing is service-only and is repeated in 8.2, 8.4 (Host † always Consulted), 8.6 F4, 8.10.5 and the first step. It cannot reasonably be read as using † bodies for access if those rules are kept. The Census 2021 label on Rockingham 6.5% ever served [S003] is present. Brigade ageing, previously an unverified S021 item, is now confirmed on [S236] (F08). Feasible in the December 2026–March 2027 bushfire season. Main risks are reputational and charter conflict with RSL, brigades and sheds; those are correctly scored as high-impact if they materialise, and the guards (no lists, no endorsement claims, no party material while serving, host decision prevails) are adequate. **Legitimate-use: passed. Recommendation: keep in the top five; upgrade the G6 confidence line to [S236].**

**SH-03 “How to stand for council in 2027” sessions (29; I5 F3 T3 C4 R4).** The ten-council list matches §5.7 and [S009]. Nedlands is correctly included even though it held no ordinary election in 2025; it is in §5.7's priority list, and that fact is stated in 8.4. “Non-partisan, all residents invited” is explicit in SH-03, O4 and action 2.1. Evidence confidence High [S009] is justified (cleared in CR-001 / CR-005). Risk 4 is fair: a single-purpose pipeline can look like a slate, which Option C already notes; inviting every candidate and all residents is the guard. **Legitimate-use: passed. Recommendation: keep in the top five.**

**SH-04 Incorporate an association (29; I5 F3 T2 C4 R5).** Incorporation facts (at least six voting members, not-for-profit, eligible purposes including community and political purposes, model rules, AssociationsOnline, certificate) were cleared against [S221][S222] in CR-006. Time 2 is reasonable (first lodge by 31 March 2027, not a four-week result). The draft does not present the steps as legal advice; the 8.10 advice flag should be treated as applying, or a short “not legal advice” clause added if SH-04 is issued standalone. **Legitimate-use: passed. Recommendation: keep in the top five.**

**SH-05 Safety walk and sourced note (29; I4 F4 T4 C5 R4).** Confidence is correctly Low–Medium: [S180] rates are carried from the 7 November extract and were not re-downloaded (CR-005 already recorded this), and coverage is unmapped. The police caveat [S179] appears in SH-05 and in action 1.1, but not in the action 5.3 sentence (F04). With the caveat and the 8.10.1 rule against profiling, the action cannot reasonably be read as profiling a neighbourhood or group. **Legitimate-use: passed, subject to F04. Recommendation: keep in the formal top five; apply the caveat wherever rates or police districts are used.**

### 2.2 Impact ×3 weighting — sensitivity check

Published formula: **Score = 3×I + F + T + C + R** (maximum 35). Ties break by Impact, then evidence confidence, then the §5.4 gap rank.

Re-ranking the same component scores:

| Weighting | Formula (max) | Resulting order (ties broken only by published score, not by Impact) | Does the top five change? |
|---|---|---|---|
| Published (Impact ×3) | 3I+F+T+C+R (/35) | SH-01 and SH-02 (30); then SH-03, SH-04, SH-05, SH-06 (all 29, broken to 03–06 by Impact then confidence) | — |
| Equal weights | I+F+T+C+R (/25) | **SH-06 (23)** first; then SH-01, SH-02, SH-10, SH-11, SH-12, SH-15 (all 22); SH-05 (21); SH-03 and SH-04 drop to 19 | **Yes.** SH-06 becomes first. SH-03 and SH-04 leave a strict top five. SH-10, SH-11, SH-12 and SH-15 join SH-01 and SH-02 on 22. |
| Impact ×2 | 2I+F+T+C+R (/30) | SH-01, SH-02 and **SH-06** tie on 26; then SH-05, SH-10, SH-11, SH-12 on 25; SH-03 and SH-04 drop to 24 | **Yes.** SH-06 joins the lead group. SH-03 and SH-04 fall behind SH-05 and behind three enablers (SH-10–SH-12). |

The ×3 weight is a legitimate, transparent KQ9 design choice (capacity over speed). It is also the only reason SH-06 is sixth rather than first or tied first. That sensitivity should be disclosed in one sentence in 8.9.2 or in the “Reading the list” paragraph (F07). **Recommendation: retain Impact ×3 and the published ranking; do not silently re-order the list.**

### 2.3 Should SH-06 be in the top five on timing?

SH-06 (bill briefing) already scores 29, the same published total as SH-03, SH-04 and SH-05, and is already written as “do in December 2026 regardless of rank”.

Official status, Parliament of WA Progress of Bills, accessed 16 Nov 2026 [S237]:

- **Local Government Amendment and Repeal Bill 2026, Bill No. 79.**
- Status: **Legislative Assembly Second Reading.**
- Dated stages, all **14 October 2026**: introduced; first reading; second reading (second-reading speech, Hansard 14 Oct 2026).
- Second reading has not been agreed; Consideration in Detail, third reading, all Legislative Council stages, and assent are blank.
- Official bill as introduced and the explanatory memorandum are linked from that page.

The unofficial tracker [S011] (FOCUp, logged C3) records a “latest stage 29 Oct 2026”. **That date does not appear on the official Progress of Bills page as at 16 Nov 2026.** S010 is the 14 October 2026 government announcement, not the Parliament bill page (F05). The bill remains before the Assembly and has not passed. Introduction on 14 October 2026 [S010] and WALGA's report that all-up cycles would start from 2031 [S175] both hold.

Timing implication: SH-06 is the only top-scoring action that goes stale if the bill reaches a final stage, or is passed, before the briefing is sent. All-up cycles would not take effect until 2031 if the bill passes, so the 16 October 2027 ordinary elections are unchanged; backfill and amalgamation provisions could matter sooner, and the current Parliament is the audience. Impact 3 is therefore fair; Time 5 is justified. The December 2026 letters (by 18 Dec; O5 fallback 28 Feb 2027, or before the bill's final stage if sooner) remain the right window.

**Recommendation: do not insert SH-06 into the formal top five in place of SH-05 or any other row.** Keep the published ranking and the existing “do in December 2026 regardless of rank” instruction, and make that instruction typographically clear (a time-critical flag on the SH-06 row is enough). Draft the briefing from the official Parliament bill page [S237], not from S010 or S011.

---

## 3. Findings

| ID | Location | Claim | Finding | Evidence | Severity | Fix |
|---|---|---|---|---|---|---|
| F01 | 8.2 LOE 0; 8.4 X.2; 8.6 F9–F10; 8.10 (conventions, 8.10.1, Table 8.10a, key finding); 8.1 conventions | Provisional citations [P06-01]–[P06-04] | The four sources are now logged as master IDs. Provisional citations must be replaced before publication. Claims themselves hold (see 1(a)). | Source log S232–S235, this report | **Minor** | R01. |
| F02 | 8.2 LOE 3; 8.4.2 levers; 8.4 actions 1.3, 2.3, 3.4, 4.4, 6.4; SH-11; Appendix A levers | ss 5.27–5.28 [S184] cited without the request threshold | Official consolidation 07-at0-01 (currency start 26 June 2026) confirms s 5.28(1): not less than 300 electors or 5% of electors, whichever is fewer, or one-third of the number of council members. Edition 4's “300 or 5%” was right but incomplete. The 2026 reform bill as introduced does not amend s 5.28. | Official Act HTML/PDF `mrdoc_49599`; compilation table (No. 11 of 2023 s 60; No. 47 of 2024 s 160); Bill 79-1 PDF, 16 Nov 2026 | **Minor** | R02. |
| F03 | 8.4 Sub-region 5 problems line | “most overseas-born sub-region (43.6%) [S003]” | The figure matches cleared Section 3.4. It is a Census 2021 share and is not labelled 2021, contrary to the study rule. | Section 3.4; S003 | **Minor** | R03. |
| F04 | 8.4 action 5.3 | Safety walk and note to council and the Cannington or Armadale police district office [S179][S180] | Action 1.1 and SH-05 state the police caveat that precinct rates are not neighbourhood rates. Action 5.3 cites the same sources but omits the caveat in the action text. | §5.7 G18; S179; SH-05 | **Minor** | R04. |
| F05 | 8.4 X.1; 8.9 SH-06 first step; Appendix J.1 SH-06; citations of [S010][S011][S175] as “the Parliament bill page” | Draft the briefing from “the Parliament bill page” [S010][S011][S175]; S011 used for bill-stage tracking | S010 is the 14 Oct 2026 WA Government announcement, not a Parliament bill page. S011 is an unofficial C3 tracker. The official Progress of Bills page [S237], accessed 16 Nov 2026, records introduction, first reading and second reading on **14 October 2026**, status **Legislative Assembly Second Reading**, with no later dated stage and no 29 October date. The bill has not been agreed at second reading and has not gone to the Council or been assented. “Still in Parliament” holds. | https://www.parliament.wa.gov.au/parliament/bills.nsf/BillProgressPopup?openForm&ParentUNID=E81644397F6C8E6C48258E8F002490F8 (HTTP 200, 16 Nov 2026) | **Minor** | R05. |
| F06 | Appendix J.2, February 2027 | “AEC FY2025–26 annual returns published (by 1 Feb 2027) — context only” | The date holds on [S233] (“The AEC will publish the returns by 1 February 2027”) but is uncited. | S233 | **Minor** | R06. |
| F07 | 8.9.2 method; “Reading the list” paragraph | Impact is weighted ×3; SH-06 is sixth on 29 and “should be done in December 2026 regardless of rank” | The December instruction is right. The list does not disclose that the top five is sensitive to the ×3 weight: under equal weights SH-06 ranks first (23/25) and SH-03/SH-04 leave the top five; under ×2, SH-06 ties for first with SH-01 and SH-02. | Section 2.2 of this report | **Minor** | R07. |
| F08 | 8.9 SH-02 and SH-09 confidence cells | SH-02: “brigade ageing unverified [S021]”; SH-09: “WALGA position inherited [S021]” | Both inherited claims are now confirmed on the official WALGA 23 March 2026 roundtable report [S236]. The G12 25–34 rate flag on SH-01 is unchanged (still not a 29-council fact). | S236 (HTTP 200, 16 Nov 2026) | **Minor** | R08. |

---

## 4. Exact replacement text (Minors)

There are no Major findings.

### R01 (F01) — master IDs

Replace every `[P06-01]` with `[S232]`, every `[P06-02]` with `[S233]`, every `[P06-03]` with `[S234]`, and every `[P06-04]` with `[S235]`. In 8.1 and 8.10 conventions, replace the sentence about provisional IDs with a statement that those sources are logged as S232–S235.

### R02 (F02) — s 5.28 threshold, add to 8.4.2 (and a short form in 8.2, SH-11 and Appendix A)

> A special meeting of the electors of a district is to be held on the request of not less than 300 electors or 5% of the number of electors, whichever is the lesser number, or one-third of the number of council members (Local Government Act 1995 (WA) s 5.28(1); official consolidation 07-at0-01, currency start 26 June 2026) [S184]. The request is sent to the mayor or president and must specify the matters to be discussed; the meeting is to be held within 35 days, subject to the mayor or president's discretion in s 5.28(5)–(7) where the substance was recently, or will shortly be, discussed at a special meeting.

### R03 (F03) — 8.4 Sub-region 5 problems, overseas-born clause

> most overseas-born sub-region (43.6%, Census 2021) [S003]

### R04 (F04) — 8.4 action 5.3, after “police district office”

> … Cannington or Armadale police district office, stating the police caveat that precinct rates are not neighbourhood rates

### R05 (F05) — bill page and stage

In X.1, SH-06 and Appendix J.1, draft from the official Parliament of WA bill page [S237] (bill as introduced and explanatory memorandum are linked there). Keep [S010] for the 14 October 2026 introduction announcement and [S175] for the 2031 all-up cycle. Do not treat [S011] as the stage record; if a stage date is given, use the official page: Legislative Assembly Second Reading, dated stages 14 October 2026, as at 16 November 2026 [S237]. Re-check that page before sending the letters.

### R06 (F06) — Appendix J.2 February 2027 row

> AEC FY2025–26 annual returns published (by 1 Feb 2027) [S233] — context only

### R07 (F07) — add to 8.9.2 or to “Reading the list”

> Under equal weights SH-06 would rank first, and under an Impact ×2 weighting it would tie for first with SH-01 and SH-02; the published top five therefore depends on the Impact ×3 weight. That weight is retained because KQ9 asks where starting will most increase capacity. SH-06 is nonetheless a time-critical companion and should be done in December 2026 regardless of rank.

### R08 (F08) — confidence cells

SH-02 confidence: replace “brigade ageing unverified [S021]” with “brigade ageing and leadership-succession pressure confirmed [S236]”.

SH-09 confidence: replace “WALGA position inherited [S021]” with “WALGA: State Government not bound by the Bush Fires Act 1954 [S236]”.

Leave the SH-01 inherited-rate flag in place.

---

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-06 Engagement Planner (fixes)
- **Copy:** PERTH-01 Editor-in-Chief (status; Appendix A remains for the Editor to finalise last; Appendix J title still for the Editor to confirm). PERTH-03 may, when convenient, lift the “Unverified (Ed4 only)” flags on §5.3 G6 and G14 and cite [S236]; that is outside this engagement re-check.
- **Version:** Sections 8.1–8.6, 8.9, 8.10 and draft Appendices A and J at `8f778d2`, checked 16 Nov 2026, 2:00 am AWST (UTC+8)
- **Status:** PASS WITH FIXES. No Critical or Major findings. Apply F01–F08, then a short re-check of the changed lines is enough.
- **Delivered:** `07-fact-check/CR-007-section-8-engagement.md`; source-log append **S232–S237**
- **Key Questions covered:** KQ4, KQ7, KQ9 (main); also KQ1, KQ2, KQ3, KQ8; KQ6 only as clash avoidance and issue overlap
- **Sources used / IDs:** Adopt **S232** = P06-01, **S233** = P06-02, **S234** = P06-03, **S235** = P06-04. Also adopt **S236** (WALGA 23 March 2026 bushfire roundtable, for G6 and G14) and **S237** (Parliament of WA Progress of Bills, Bill No. 79). Continue new IDs after **S237**. Authors must not edit the log.
- **Challenge review:** Retain the published top five (SH-01–SH-05) and Impact ×3. Keep SH-06 as a time-critical December 2026 companion, not as a substitute member of the formal top five. Disclose the weighting sensitivity (F07). Official bill status is Legislative Assembly Second Reading, dated stages 14 October 2026 [S237].
- **S021:** G6 and G14 confirmed on [S236]; G12 25–34 rate still not a 29-council fact.
- **s 5.28:** 300 electors or 5%, whichever is fewer, or one-third of council members; official consolidation 07-at0-01, currency start 26 June 2026 [S184]. Add to the lever text (F02).
- **Confidence:** High for P06/S232–S235 legal-rule claims, s 5.28, the official bill status and dates, the WALGA G6/G14 confirmations, and the cleared election, population, housing and venue figures. Medium for objectives, FAS scores, RACI allocations, the ranked list and practice rules. Low–Medium unchanged for the G12 25–34 rate, G11/G18 coverage, and S180 rates not re-downloaded.
- **Actions for PERTH-06:** Apply R01–R08 within `06-engagement/` only. Do not edit `sources/source-log.csv`.
- **Legitimate-use test:** passed
