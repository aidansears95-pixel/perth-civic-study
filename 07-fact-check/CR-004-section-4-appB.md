# CHECK REPORT CR-004: Section 4 (Civil overlay) and Appendix B (Seat profiles)

| | |
|---|---|
| **Study** | Greater Perth Civic Area Study and Engagement Plan, Version 1.2 |
| **Section** | `02-area-profile/section-4-civil-overlay.md` (a6dba2f, IDs renamed in 6badbbd; ACNC deferral note in efb494e) and `02-area-profile/appendix-B-seat-profiles.md` (f86c385). Re-read at HEAD. |
| **Date** | 15 Nov 2026, 3:50 pm AWST (UTC+8) |
| **Checker** | PERTH-07 Fact-Checker and Source Librarian |
| **Version under check** | Version 1.2-draft-PERTH-02-2026-11-15 |

## Verdict: **PASS WITH FIXES** (not yet cleared for the Editor)

There are no Critical findings. The headline 2CP figures for Forrestfield and Riverton, the 18.73-point Secret Harbour derivation, the OSM table arithmetic, and the 11-of-102 consistency check all hold. One Major finding must be fixed before Appendix B goes to the Editor:

- F01: B.8 Forrestfield’s geography still omits Mundaring (Helena Valley) and Swan (Bushmead, part of Hazelmere), which CR-001 already established, and it wrongly treats the City of Kalamunda as the only shared council.

The Minor findings can be fixed in the same pass.

Severity count: **Critical 0 · Major 1 · Minor 6**.

---

## 1. Priority checks

### 1.1 Forrestfield and Riverton 2CP: verified against WAEC 2025 (S004)

Source: WAEC, *2025 WA State Election – Results and Statistics* [S004], 2CP and turnout tables (on-disk extract checked 15 Nov 2026).

| Seat | As written (App. B) | WAEC S004 | Result |
|---|---|---|---|
| Forrestfield | Price (ALP) 14,707 (54.10%) v Tilbury (LIB) 12,479 (45.90%); gap **2,228**; turnout 86.54% | Same counts, percentages, official turnout 86.54% (electors 33,104; total votes 28,493). 14,707 − 12,479 = 2,228. | **Holds.** |
| Riverton | Krishnan (ALP) 15,064 (54.23%) v Spencer-Teo (LIB) 12,714 (45.77%); gap **2,350**; turnout 91.80% | Same. 15,064 − 12,714 = 2,350. Official turnout 91.80%. | **Holds.** |

**LGA overlaps.** Riverton’s written geography (Canning, plus Melville’s Bull Creek) matches CR-001. Add “part of Brentwood” as a Minor (F04). **Forrestfield is incomplete (F01 / Major):** CR-001, from Landgate SLIP (now S173), found the district also includes Mundaring (Helena Valley) and Swan (Bushmead, part of Hazelmere), and further Kalamunda suburbs (Maida Vale, Wattle Grove) besides Forrestfield, High Wycombe and Gooseberry Hill. B.8 still says “City of Kalamunda foothills suburbs (Forrestfield, High Wycombe, Gooseberry Hill)” and “the two seats share the same council.” That second sentence is misleading: Kalamunda is shared with B.1, but Forrestfield also overlaps two other Sub-region 4 councils.

### 1.2 Secret Harbour by-election and the 18.73-point fall

- **2025 2CP (S004):** Papalia (ALP) 17,011 (61.54%) v Jones (LIB) 10,630 (38.46%); turnout 83.84%. **Holds.**
- **By-election 2CP percentages, turnout 78.98%, declaration:** already verified in CR-001 from the WAEC media release [S005]. **Holds.**
- **Derived fall:** 61.54 − 42.81 = **18.73 points.** Arithmetic is correct and the 2025 baseline is a primary figure. Label it “derived” (already done).
- **Counts 15,851 / 11,864 and gap 3,987:** internally consistent (15,851 + 11,864 = 27,715; 15,851 ÷ 27,715 = 57.19%; gap 3,987). As in CR-001 F11, these *counts* are not in the S005 media release (it points to the WAEC results app). Section 3 already flags them “not yet re-accessed; unverified.” Appendix B should use the same flag (F03).
- **Scope:** correctly limited to the Rockingham suburbs; Madora Bay and Lakelands in Mandurah are out of scope. Consistent with Section 3 and the CR-002 Secret Harbour fix.

### 1.3 Consistency with 11 of 102 uncontested elections (S009)

Neither Section 4 nor Appendix B restates or contradicts the verified **11 of 102** figure. No inconsistency. No text change required.

### 1.4 S167 OSM counts that look too low

Table 4.1 matches `section4-osm-venues-by-lga.csv` exactly (study-area total 1,691; worship 358; fire/SES 59, of which 24 are in Sub-region 4, including Swan 12 and Mundaring 8). The “24 of 59 (41%)” finding is correct (24/59 = 40.7%). The 39-LGA 1,196 figure is correctly withdrawn.

The draft already flags Rockingham 6 worship sites, Kwinana 2, and Wanneroo 3 libraries as OSM gaps, not a real absence. A council-page check on 15 Nov 2026 confirms the Wanneroo undercount: the City of Wanneroo lists **five** public libraries (Wanneroo; Clarkson; Dordaak Kepup, Landsdale; Girrawheen; Yanchep/Two Rocks), against three mapped features. Keep and tighten the caveat (F05). Rockingham and Kwinana worship counts remain implausibly low for those cities; no contrary official count was compiled in this lean pass, and the existing flag stands.

### 1.5 Other seat-profile spot-checks, and S167–S171

Spot-checked against S004 and found to hold: Kalamunda 82 votes (14,178–14,096, 50.15%); Churchlands 636 (14,271–13,635, 51.14%, turnout 90.23%); South Perth 824 (51.59%); Nedlands 1,531 (52.72%); Bateman 1,819 (53.30%); Kingsley 1,914 (53.46%). These match Section 3 Table 3.1.

**S167–S171 resolve.** After `6badbbd` they no longer collide with PERTH-05’s S022–S166. Each ID points at the intended source.

- **S169:** the logged URL `https://www.acnc.gov.au/tools/guidance/charities-elections-and-advocacy` still returns **404**. The corrected URL `https://www.acnc.gov.au/tools/guides/charities-campaigning-and-advocacy` returns **200** (also the CR-002 / S169 correction). Section 4’s wording of the rule is fine; the log URL must be corrected (F06). Not edited in this check.
- **S170** (City of Perth marches and rallies) and **S171** (Public Order in Streets Act 1984) both returned HTTP 200 on 15 Nov 2026. The author’s “re-access before publication” note can be closed for those two.

B.5 Nedlands geography still omits the Town of Cambridge overlap (F02). B.2 Fremantle still omits that North Fremantle is in Cottesloe district (F04).

---

## 2. Findings

| ID | Location | Claim | Finding | Evidence | Severity | Fix |
|---|---|---|---|---|---|---|
| F01 | App. B, B.8 geography, leverage note, “What this means”, start-here | Forrestfield = City of Kalamunda foothills (Forrestfield, High Wycombe, Gooseberry Hill); “the two seats share the same council” | **Incomplete.** Also Mundaring (Helena Valley) and Swan (Bushmead, part of Hazelmere); Kalamunda part also includes Maida Vale and Wattle Grove. Kalamunda is shared with B.1, but it is not the only council. | CR-001 F09; S173 | **Major** | R01 |
| F02 | App. B, B.5 geography | West Perth, Subiaco, Shenton Park, Nedlands, Crawley, Dalkeith | Missing Town of Cambridge (parts of Floreat, Jolimont, West Leederville, Wembley), as in CR-001 F07. | S173; Section 3 Table 3.1 as cleared | Minor | Add Cambridge (part). |
| F03 | App. B, B.10 table | Herdegen 15,851 (57.19%) v Tree 11,864 (42.81%); gap 3,987, all cited to [S005] | Percentages, turnout and the 18.73-point derivation hold. The *counts* are not in the S005 release (CR-001 F11). | S005; S004 (2025 baseline) | Minor | Same flag as Section 3: “counts from the WAEC by-election results page, not yet re-accessed; unverified.” Keep 18.73 as derived from the verified 2025 2CP and the S005 percentages. |
| F04 | App. B, B.2 and B.9 geography | Fremantle “including parts of East Fremantle and Cockburn”; Riverton “Melville edge (Bull Creek)” | Fremantle: North Fremantle (City of Fremantle) is in Cottesloe district. Riverton: also part of Brentwood (Melville). | CR-001 F06 / Riverton row | Minor | Add those qualifiers; same wording as the cleared Table 3.1. |
| F05 | §4.1 findings | “Implausibly low counts … (Rockingham 6 worship sites, Kwinana 2, Wanneroo 3 libraries) show OSM gaps” | The flag is right. Wanneroo’s own list has **five** libraries, so the OSM figure of 3 is a confirmed undercount. | https://wanneroo.spydus.com/ (library list); City of Wanneroo libraries page | Minor | R05 |
| F06 | §4.2; Source Log S169 | Charities must not promote or oppose a party [S169] | The rule is right. The logged URL is still the 404. Corrected URL returns 200. S170 and S171 are live. | Corrected ACNC URL (CR-002) | Minor | Correct S169’s URL in the master log (PERTH-07 housekeeping; not done in this commit). No Section 4 prose change. |

---

## 3. Exact replacement text (Major)

### R01 (F01) — B.8 geography, leverage, “What this means”, start-here

> **Geography:** City of Kalamunda (Forrestfield, High Wycombe, Maida Vale, Gooseberry Hill, Wattle Grove), Shire of Mundaring (Helena Valley) and City of Swan (Bushmead, part of Hazelmere) [S173][S004]. **Open:** confirm elector shares against a WAEC district map or enrolment-by-locality file.

> **Leverage note:** brief the member and the Liberal challenger. Pair the evidence with neighbouring Kalamunda (B.1) where the issue is shared; the district also reaches Mundaring and Swan, so council-level issues may involve more than one local government.

> Shares foothills and eastern-corridor issues with Kalamunda (B.1), and also overlaps Mundaring and Swan. A council-level issue here may reach more than one state member and more than one council. KQ1, KQ2.

> **Start-here candidates:** Forrestfield electorate office; City of Kalamunda Your Say; Shire of Mundaring and City of Swan consultation pages; High Wycombe and Forrestfield library and community-centre bookings (via council).

### R05 (F05) — tighten the OSM caveat

> Implausibly low OSM counts in some councils show mapping gaps, not a real absence: Rockingham 6 worship sites, Kwinana 2 worship sites, and Wanneroo 3 libraries [S167]. The City of Wanneroo’s own list names five public libraries (Wanneroo, Clarkson, Dordaak Kepup in Landsdale, Girrawheen, and Yanchep/Two Rocks). Treat OSM totals as a lower bound, especially in the growth councils, and use each council’s facilities page as the working list. KQ8.

---

## HANDOFF
- **From:** PERTH-07 Fact-Checker and Source Librarian
- **To:** PERTH-02 Area Profile Analyst (fixes)
- **Copy:** PERTH-01 Editor-in-Chief
- **Version:** Section 4 and Appendix B at HEAD, checked 15 Nov 2026
- **Status:** PASS WITH FIXES. Returned for Major F01 (Forrestfield geography) and the Minors, then a short re-check of the changed B.8 lines.
- **Delivered:** `07-fact-check/CR-004-section-4-appB.md`
- **Key Questions covered:** KQ2, KQ3, KQ8, KQ7
- **Confidence:** High for the verified 2CP figures, the 18.73-point derivation, and Table 4.1 arithmetic. Medium for OSM completeness (undercount confirmed at Wanneroo). The Secret Harbour *counts* stay unverified, as in Section 3.
- **Actions for PERTH-02:** Apply R01 and F02–F05. Stage only `02-area-profile/` files. Do not edit `sources/source-log.csv`.
- **Legitimate-use test:** passed
