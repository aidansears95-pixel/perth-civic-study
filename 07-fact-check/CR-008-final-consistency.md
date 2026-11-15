# CHECK REPORT CR-008: Final consistency pass on the reassembled v1.2 draft

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Section** | `final/perth-civic-study-v1.2-draft-01-2026-11-16.md` (commit `398bcec`, 83,522 words) |
| **Date** | 16 Nov 2026, 6:54 am AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Version under check** | Version 1.2-draft-01-2026-11-16, as reassembled by PERTH-01 |
| **Scope** | Scripted consistency pass (citations, key figures, bill stage, standing standards, cross-references). Not a re-derivation of figures already cleared in CR-001 to CR-007 and the assembly re-checks. Appendix I: OQ-60 closed in `07-fact-check/appendix-I-open-questions.md` after verifying the Figure 2.1 caption; OQ-61 and OQ-19 left Open. |

## Verdict: **PASS WITH FIXES** (no Critical or Major findings)

The reassembled draft is internally consistent on the hard checks. Every cited `[Sxxx]` exists in `sources/source-log.csv` (S001–S242 complete; no missing or extra IDs). There are no provisional citations (P0x-xx, S-PROV, “pending PERTH-07”). `[S220]` is not cited as a source (it appears only in Appendix I as a resolved duplicate of [S169]). `[S011]` and “29 Oct” are not used for the LG bill stage. Every bill-stage line is consistent with [S237]: introduced, with first and second readings, on 14 Oct 2026; Legislative Assembly Second Reading not agreed.

Cross-section figures agree: WA Socialists **four of six** sub-regions; Fremantle turnout **39.8%**; **11 of 102** uncontested elections (and 15 of 149 positions unopposed); Rockingham **6.5%** ADF ever-served, study-area **2.8%**, Sub-region 6 **4.0%** (Census 2021, except F03); rent **$750 / $700** and vacancy **1.7%** as Perth-metro figures; s 5.28 threshold **300 electors or 5%, whichever is the lesser, or one-third of council members**; Liberal individuals **$591,985** (E-D1); Secret Harbour confidence **Medium** wherever a confidence label is given; Nedlands / Huston Independent since **25 June 2026**, with the 2025 result shown as elected; Impact ×3 sensitivity disclosed; top five **SH-01 to SH-05**, with SH-06 the December 2026 companion.

Standards hold: Peel, Mandurah and Serpentine-Jarrahdale are out of scope throughout; Section 7 is descriptive, with no inferred motives; individual donors are not named; Yandal Investments, Fry Holdings and Khaki Investments appear only as entity, amount and AEC source [S073]; 7.11 is labelled **Assessment** and 8.9 scores are labelled assessments; Section 6 office-holder tables and 6.11 say **as at 15 Nov 2026 (verified, CR-002)**; headings are complete and not duplicated; “Section / § / Appendix / B.n” cross-references resolve, except Table 3.0 (F01).

Six Minor findings should be fixed before publication. None of them changes a legal threshold, an election figure, the top five, or the bill stage. OQ-60 is closed in the register file (this commit). OQ-61 (Appendix E short) and OQ-19 (no further figures) remain Open.

Severity count: **Critical 0 · Major 0 · Minor 6**.

---

## 1. Checks that hold

| Check | Result |
|---|---|
| Every cited [Sxxx] in the log (S001–S242) | Holds. Five log IDs are unused as bracket citations (S020, S052, S060, S154, S220); S220 must stay unused. |
| No provisional IDs, no [S220] as a cite, no “pending PERTH-07” | Holds. P01-nn / P06-nn / P04-nn appear only as historical assignment notes. |
| No [S011] or “29 Oct” for the bill stage | Holds (those strings remain only in resolved Appendix I recap). |
| Bill-stage lines consistent with [S237] | Holds in §§3.1, 3.8, 5.2, 5.3 G16, 8.1, 8.4 X.1, 8.9 SH-06, Appendix H and Appendix J. |
| Key figures consistent across sections | Holds, with the Census-2021 label miss on the G7 restatement (F03). |
| Census 2021 labelling | Holds on the primary restatements in 3.2, 3.4 (re-derived rows), 3.10 tables, 6.7, 8.4 and 8.8. Fails on G7 (F03). |
| Out-of-scope LGAs not treated as in-scope | Holds. |
| Section 7 descriptive only; people rule; E-D1 / E-D2 | Holds. |
| Fact vs Assessment labels in 7.11 and 8.9 | Holds. |
| Section 6 office-holder “verified 15 Nov 2026” | Holds (6.1, 6.5, 6.11, and the Limits line). |
| Headings complete; no unexpected duplicates | Holds. Contents matches the running order. |
| OQ-60 / Figure 2.1 caption [S242] | Holds in the draft at line 336. Closed in the register (this commit). |
| OQ-61 and OQ-19 | Confirmed still Open. Not closed. |

---

## 2. Fixes

| ID | Sev. | Location (draft `398bcec`) | Text / issue | Exact fix | Owner |
|---|---|---|---|---|---|
| **F01** | Minor | Section 3 opening table, lines 404–414; cited at 3.8 line 556, 3.9 line 578, and 5.1 line 799 | The sub-region ERP table is cited as **Table 3.0** but has no caption. The figures match Table 2.1. | Insert immediately above the table at line 404: `Table 3.0. Study-area population by sub-region, estimated resident population, 30 June 2025 [S002]` | PERTH-02 |
| **F02** | Minor | Section 5: G6 evidence line 901 and competing explanations line 903; G14 evidence line 954 and competing explanations line 956; 5.2 volunteering-decline row line 841; 5.4 confidence cells lines 1020 and 1024 | G6 and G14 are still labelled *Unverified (Ed4 only)* [S021], and the 5.4 cells still say “WALGA source not re-read” / “WALGA unverified”. Section 8 and Appendix I already record both items as confirmed on [S236] (CR-007). | **G6 evidence (line 901):** replace `WALGA 2026 roundtable: ageing members, low recruitment, reluctance to lead — *Unverified (Ed4 only)* [S021]` with `WALGA 2026 roundtable: ageing membership, low recruitment, and resistance to leadership roles or a lack of succession planning [S236]`. **G6 competing explanations (line 903):** replace `WALGA findings (unverified this pass)` with `WALGA findings [S236]`. **G14 evidence (line 954):** replace `WALGA: the State is not bound by the Bush Fires Act 1954 — *Unverified (Ed4 only)* [S021]` with `WALGA: the State Government is not bound by the Bush Fires Act 1954 [S236]`. **G14 competing explanations (line 956):** replace `WALGA position (Ed4)` with `WALGA position [S236]`. **5.2 row (line 841):** replace `Unverified (Ed4 only): WALGA 2026 roundtable on ageing brigades; ABC (29 Jan 2026) on Rotary and Lions membership [S021]` with `WALGA 2026 roundtable on ageing brigades [S236]; ABC (29 Jan 2026) on Rotary and Lions membership — *Unverified (Ed4 only)* [S021]`. **5.4 G14 (line 1020):** replace `Medium — WALGA source not re-read [S021]` with `Medium — WALGA position [S236]`. **5.4 G6 (line 1024):** replace `Medium — WALGA unverified; station counts [S167]` with `Medium — brigade ageing confirmed [S236]; station counts [S167]` | PERTH-03 |
| **F03** | Minor | Section 5 G7 evidence, line 908 | Restates Rockingham 6.5%, 29-council 2.8% and Sub-region 6 4.0% ever-served without the **Census 2021** label used in 3.2, 6.7, 8.4 and 8.8. | In the fact sentence, change `6.5% of residents have ever served, against 2.8% across the 29 councils; Sub-region 6 averages 4.0%, the highest of the six [S003]` to `6.5% of residents have ever served in the ADF (Census 2021), against 2.8% across the 29 councils; Sub-region 6 averages 4.0%, the highest of the six [S003]` | PERTH-03 |
| **F04** | Minor | Section 5.3 preamble, line 856 | Still points to `04-right-network/v1.2-draft-04-2026-11-15.md` and says `"Pending Section 6" is used only where no matching v1.2 node was found.` Section 6 is in this document; no catalogue row uses that label. | Replace the paragraph with: `Cross-references are to Section 6 node names (6.1–6.5). Nodes marked † are non-partisan by charter, by law or by charity rules and must not be used for party work (see §5.8).` Delete the file path and the “Pending Section 6” sentence. | PERTH-03 |
| **F05** | Minor | Appendix C, indicator C12, line 3038 | The note still says `do not keep using Edition 4 numbers once Section 3 exists` and the status is `Open.` Section 3 exists, and 6.7 already uses the Section 3.3 figures. | Change the note to `Use Section 3.3 figures ($750 houses / $700 units; vacancy 1.7%); watch REIWA quarterly updates. Edition 4 numbers have been replaced.` Keep C12 open only as a watch on future REIWA releases. | PERTH-04 |
| **F06** | Minor | Assembled Appendix I (from line 3293) | The Figure 2.1 caption at line 336 already cites [S242], but the embedded register still shows OQ-60 as Open and says the assembled caption used the provisional P01-05 label. | Refresh the embedded Appendix I from `07-fact-check/appendix-I-open-questions.md` after this commit, so OQ-60 shows as **Resolved — `398bcec`**. OQ-61 and OQ-19 stay Open. | PERTH-01 |

---

## 3. Appendix I actions this pass

- **OQ-60 closed** as Resolved — `398bcec`, after verifying that the Figure 2.1 caption (draft line 336) cites [S242] and does not use the provisional P01-05 label. Register counts are now **58 open, 4 monitoring, 17 resolved**.
- **OQ-61** (Appendix E remains a short working file) left **Open**.
- **OQ-19** (no further PERTH-08 figures beyond Figure 2.1 and the Appendix G style reference) left **Open**.

The assembled draft will continue to show the pre-closure OQ-60 row until PERTH-01 applies F06.

---

## 4. Not raised

- L2247 (8.4 X.1) states “status LA Second Reading” without the words “not agreed”. That is consistent with the stage, and other bill-stage lines carry the fuller wording. Not a contradiction.
- Appendix B.10 flags the Secret Harbour counts as unverified and does not itself print “Confidence: Medium”; Sections 1 and 3.1 do. No section labels the unverified counts High.
- Inherited 12.4% / 16.2% volunteering figures remain flagged as unverified Edition 4 39-LGA extracts (OQ-13). They were not treated as unlabelled Census defects.
- Working-file paths (`02-area-profile/data/…`, the funding-check script, AEC CSV path) in conventions and Appendix F are methods notes, not stale status text.
- Figure 6.1 in 6.6 is explicitly Edition 4’s figure, flagged as out of date (OQ-19). Not a broken cross-reference.

## Re-check of fixes (16 Nov 2026, AWST)

| Fix | Commit | Result |
|---|---|---|
| F01 Table 3.0 caption (PERTH-02) | 397690b, b265581 | CLEARED. The caption is verbatim and sits above the table. |
| F02–F04 (PERTH-03) | 9bbf483 | CLEARED. G6/G14 cite [S236], with no "Unverified" WALGA strings left. The ADF line is labelled Census 2021. The stale Section 6 path and "Pending" note are removed. Follow-on: drop the WALGA roundtable from Section 5 open question 11 and from the HANDOFF "still flagged" line. |
| F05 C12 note (PERTH-04) | 723600f | CLEARED. Verbatim. |
| F06 embedded Appendix I refresh (PERTH-01) | pending | Applies at final reassembly. |
