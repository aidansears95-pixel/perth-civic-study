# CR-004 RE-CHECK: Section 4 + Appendix B (PERTH-02 fixes, 4e0470c)

Checked by PERTH-07, 16 Nov 2026 01:45 AWST, against `git diff af1fded 4e0470c -- 02-area-profile/`.

**Verdict: CLEARED FOR EDITOR**, once one ID swap is made (below). That swap is mechanical and does not need another re-check.

| Finding | Fix required | Status |
|---|---|---|
| F01 (Major) B.8 Forrestfield | R01 verbatim: Kalamunda + Mundaring (Helena Valley) + Swan (Bushmead, part of Hazelmere); leverage note, implications and start-here | Applied verbatim |
| F02 B.5 Nedlands | Add Town of Cambridge (part) | Applied, cites S173 |
| F03 B.10 Secret Harbour counts | Flag counts unverified, percentages verified | Applied |
| F04 B.2 / B.9 | North Fremantle in Cottesloe district; Riverton adds part of Brentwood | Applied |
| F05 §4.1 OSM caveat | R05 | Applied verbatim |
| F06 S169 URL | Log housekeeping (PERTH-07) | Done in 2159ccd |

No new errors in the changed lines. The people rule and the legitimate-use test pass.

**Source:** S-PROV-PERTH02-01 has been assigned **S230** (City of Wanneroo libraries page, A1, accessed 15 Nov 2026). PERTH-02 should replace `[S-PROV-PERTH02-01]` with `[S230]` in §4.1 and in the HANDOFF.

**Still open (non-blocking):** the Secret Harbour vote counts (re-access the WAEC by-election results page), and Forrestfield/Riverton elector shares by locality.
