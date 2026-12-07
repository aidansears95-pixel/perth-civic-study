#!/usr/bin/env python3
"""Assemble the Greater Perth Civic Area Study, First edition (working file draft-02).
Working tool, not published. Re-run for each rebuild:  python3 final/assemble_draft02.py [RELEASE_DATE]
Builds from the section files in this checkout and the figures in 08-visuals/."""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATE = sys.argv[1] if len(sys.argv) > 1 else "22 November 2026"
OUT = ROOT / "final" / "perth-civic-study-v1.2-draft-02-2026-11-22.md"
FIG_SRC, FIG_DST = ROOT / "08-visuals", ROOT / "final" / "figures"
LOG = []

def read(rel): return (ROOT / rel).read_text(encoding="utf-8")

def strip_handoffs(t):
    return re.split(r"\n#{1,3} HANDOFF\b[^\n]*\n", "\n" + t, maxsplit=1)[0].lstrip("\n").rstrip() + "\n"

def cut_tails(t, headings):
    cuts = [m.start() for h in headings for m in [re.search(r"^" + h + r"[^\n]*$", t, re.M)] if m]
    return t[:min(cuts)].rstrip() + "\n" if cuts else t

TAILS = [r"### Figures changed for the new scope", r"### Open questions \(", r"### Changes from the 7 Nov draft",
         r"# Sources cited \(master S-IDs\)"]

# Working metadata dropped at assembly (A3: no version strings or drafting notes in the published text)
META = [r"^# Greater Perth Civic Area Study and Engagement Plan\s*$",
        r"^\*\*Greater Perth Civic Area Study and Engagement Plan[^\n]*\*\*\s*$",
        r"^\*\*Version 1\.2[^\n]*$", r"^Version 1\.2-draft[^\n]*$",
        r"^\*\*Draft date:\*\*[^\n]*$", r"^\*\*Status:\*\*[^\n]*$", r"^\*\*Owner:\*\*[^\n]*$",
        r"^\*\*Changes in this draft[^\n]*$",
        r"^\*Consistency edits only\.[^\n]*$"]

def strip_meta(t):
    for p in META:
        t = re.sub(p + r"\n?", "", t, flags=re.M)
    return t

def cites(t):
    return re.sub(r"\[S\d{3}(?:,\s*S\d{3})+\]", lambda m: "".join(f"[{i}]" for i in re.findall(r"S\d{3}", m.group(0))), t)

def reader_term(t):
    return t.replace("independent, centre-right community organiser", "independent, right-wing community organiser")

def tidy(t): return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"

def clean(rel, tails=True):
    t = strip_handoffs(read(rel))
    if tails: t = cut_tails(t, TAILS)
    return strip_meta(t)

def fig(num, title, source, stem):
    for suf in (".png", "-greyscale.png", ".svg"):
        src = FIG_SRC / (stem + suf)
        if src.exists(): shutil.copy2(src, FIG_DST / src.name)
    LOG.append(f"Figure {num}: `{stem}`")
    svg = f" *Vector original:* `figures/{stem}.svg`." if (FIG_SRC / (stem + ".svg")).exists() else ""
    return (f"\n![Figure {num}](figures/{stem}.png)\n\n"
            f"**Figure {num}.** {title} Source: {source}\n\n"
            f"*A greyscale check is at* `figures/{stem}-greyscale.png`.{svg}\n\n")

def put(t, heading, block, before=r"### What this means for organisers"):
    """Insert block inside the subsection that starts at `heading` (regex, full line): before its
    `before` line if present, else at the end of the subsection (before the next ## heading)."""
    m = re.search(r"^" + heading + r"[^\n]*$", t, re.M)
    if not m: raise SystemExit(f"anchor heading not found: {heading}")
    nxt = re.search(r"^## ", t[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(t)
    sub = t[m.end():end]
    b = re.search(r"^" + before + r"[^\n]*$", sub, re.M) if before else None
    pos = m.end() + b.start() if b else end
    if not b:  # step back over a trailing horizontal rule
        tail = t[m.end():pos]; k = tail.rstrip().rfind("\n---")
        if k != -1 and tail[k:].strip() == "---": pos = m.end() + k + 1
    return t[:pos] + block + t[pos:]

def after_para(t, start, block):
    i = t.find(start)
    if i == -1: raise SystemExit(f"anchor paragraph not found: {start[:40]}")
    j = t.find("\n\n", i); j = len(t) if j == -1 else j
    return t[:j] + "\n\n" + block.strip("\n") + "\n" + t[j:]

def section1():
    t = clean("01-editor/section-1-executive-summary.md")
    return tidy(cites(t))

def section2():
    t = clean("01-editor/section-2-introduction.md")
    t = put(t, r"## 2\.1 ", fig("2.2", "Where to find the answer to each Key Question, Sections 3–8, as at 16 November 2026. Questions shortened from Section 2.1 (approved 15 November 2026). Counted from the KQ tags in the text. KQ1–KQ9.",
                               "this study's KQ tags in Sections 3–8. No external source.", "fig-2-2-kq-guide"))
    old_21 = ("**Figure 2.1.** The six approved sub-regions of Greater Perth (29 LGAs, each whole in one sub-region), with an inner-and-western detail panel. Small inner, western and adjoining LGAs are labelled in the detail panel. Drawn in MGA2020 Zone 50 from ABS ASGS Edition 3 Local Government Areas 2024 boundaries, generalised to about 60 m, with scale bars, a north arrow, and hatching so the map can be read without colour. Serpentine-Jarrahdale and Peel appear only as unlabelled out-of-scope context. Source: [S242]; sub-regions as approved 15 November 2026.")
    new_21 = fig("2.1", "The six approved sub-regions of Greater Perth: 29 local government areas (LGAs), each whole in one sub-region. Numbers in circles are the sub-region numbers used throughout the study. Small inner, western and adjoining LGAs are labelled in the detail panel. Map projection MGA2020 Zone 50; boundaries generalised to about 60 m. KQ1, KQ2.",
                 "Australian Bureau of Statistics, Australian Statistical Geography Standard (ASGS), Local Government Areas 2024 [S242]; sub-region groupings as approved 15 Nov 2026.",
                 "fig-2-1-subregions-base").strip()
    if old_21 not in t:
        raise SystemExit("Figure 2.1 caption paragraph not found")
    t = t.replace(old_21, new_21)
    return tidy(cites(t))

def section3():
    t = clean("02-area-profile/section-3-area-profile.md")
    t = put(t, r"## 3\.4 ", fig("3.1", "Residents born overseas by sub-region, Census 2021, population-weighted from ABS LGA data. Dashed line: 29-council study area (36.6%). Bar fills and hatching match Figure 2.1. Census 2021 figures stand until the June 2027 release.",
                               "ABS Census 2021 by LGA [S003]; Section 3.4 and sub-region cards 3.10.1–3.10.6. KQ1, KQ6, KQ8.", "fig-3-1-born-overseas"))
    t = put(t, r"## 3\.10 ", fig("3.2", "The six sub-regions at a glance: population and growth, Census 2021 shares, venues, 2025 council contests and turnout, and documented Liberal presence, exactly as in the sub-region cards (3.10.1–3.10.6), Table 4.1 and Section 6.8. Census 2021 figures stand until the June 2027 release. Study area 2,284,706 residents (Table 2.1). Descriptive only. KQ1, KQ2, KQ5, KQ8.",
                                "Section 3.10 cards: ABS ERP 2024–25 [S002]; ABS Census 2021 by LGA, population-weighted [S003]; WAEC 2025 local government report, Appendices 2 and 9 [S009]; Table 4.1 OpenStreetMap extract 15 Nov 2026 [S167]; Section 6.8 [S073][S186][S198][S026][S196].", "fig-3-2-subregion-glance"),
            before=r"### 3\.10\.1 ")
    return tidy(cites(t))

def section4(): return tidy(cites(clean("02-area-profile/section-4-civil-overlay.md")))

def section5():
    t = clean("03-gap-analysis/section-5-gap-analysis.md")
    t = put(t, r"## 5\.4 ", fig("5.1", "Gap matrix: the 19 gaps by Depth against Breadth (each scored 1–5). Total /25 adds Feasibility, Values fit and inverted Coverage. All scores are the study's assessments; ties ordered by Depth, then confidence, then Values fit. Shaded: both 4 or more. No gap scores 1 on either axis, so 1 is not shown.",
                               "Section 5.4 scoring table; evidence for ranked gaps [S009][S010][S237][S175][S012][S013][S180][S236][S014][S015][S184]. KQ1, KQ3, KQ9.", "fig-5-1-gap-matrix"))
    return tidy(cites(t))

def section6():
    t = clean("04-right-network/v1.2-draft-04-2026-11-15.md")
    c, t = extract(t, r"# Appendix C — Indicators to watch", r"# Appendix D — ")
    d, t = extract(t, r"# Appendix D — ", r"# Analytical standard, legitimate-use test, and limits of this pass")
    t = re.sub(r"^# Analytical standard, legitimate-use test, and limits of this pass\s*$", "## Limits of this section", t, flags=re.M)
    t = re.sub(r"^# Section 6 — Right-Side Civic Landscape\s*$", "## Section 6: Right-side civic landscape", t, flags=re.M)
    t = re.sub(r"^## Purpose\s*$", "### Purpose", t, flags=re.M)
    t = put(t, r"## 6\.6 ", fig("6.1", "Right-side connection network, organisation level, as at 15 November 2026 (AWST): documented formal, disclosed-money and rivalry links from Section 6.6, with FY2024–25 amounts from Section 6.10. Section 6 did not record co-hosted events, so link counts are not comparable between Figures 6.1 and 7.1. Descriptive only; a link is drawn only where a public source records it. Same method, styling and sidebar scale as Figure 7.1. KQ5.",
                               "Section 6.6 link table; Section 6.10 (AEC FY2024–25 party, associated-entity and donor returns) [S073][S188][S196][S026][S185].", "fig-6-1-right-network"))
    t = put(t, r"## 6\.8 ", fig("6.2", "Right-side party presence by sub-region: Liberal Party (WA), Nationals WA and One Nation WA. Bands are the Section 6.8 Coverage assessment (documented seats, branches and activity), not a headcount, and are descriptive only. Business, common-interest and service bodies are not shown (statewide or not their role, 6.8–6.9). Nedlands is not counted as Liberal.",
                               "Section 6.8 node evaluation and 6.9 network functions (assessment) [S073][S186][S198][S026][S196]. KQ5, KQ3.", "fig-6-2-right-presence-by-subregion"))
    t = put(t, r"## 6\.10 ", fig("6.3", "Right-side funding, FY2024–25 (AEC returns): (a) total receipts by party or associated entity (AE); (b) Liberal (WA) receipts by itemised category. Each panel has its own scale. For comparison only, ALP (WA Branch) receipts were $15,476,384. Figure 6.3 uses AEC annual returns and Figure 7.2(a) uses WAEC state disclosure returns: different disclosure schemes with different thresholds and categories, so the two figures are not directly comparable. Individuals are aggregated and not named. Receipts include public funding and transfers, so they are not all donations. Descriptive only. KQ5.",
                                "Section 6.10 tables (AEC annual-return CSVs downloaded 7 November 2026) [S073].", "fig-6-3-right-funding"), before=r"### What this means for organisers\n\n(?!Capability)")
    return tidy(cites(t)), c, d

def extract(t, start, end):
    m = re.search(r"^" + start + r"[^\n]*$", t, re.M)
    if not m: raise SystemExit(f"not found: {start}")
    e = re.search(r"^" + end + r"[^\n]*$", t[m.end():], re.M) if end else None
    stop = m.end() + e.start() if e else len(t)
    return t[m.start():stop].rstrip() + "\n", t[:m.start()] + t[stop:]

def section7():
    t = clean("05-left-landscape/section-7-left-landscape.md")
    d, t = extract(t, r"## Appendix D \(left-side\)", None)
    t = re.sub(r"^# Section 7\. Left civic landscape \(descriptive only\)\s*$", "## Section 7: Left civic landscape (descriptive only)", t, flags=re.M)
    t = re.sub(r"^Compiled 15 November 2026[^\n]*$", "Position stated **as at 15 November 2026** (AWST).", t, flags=re.M)
    t = put(t, r"## 7\.10 ", fig("7.1", "Left-side connection network, organisation level, as at 15 November 2026 (AWST): co-hosted public events (Table 7.10a, E1–E11 and E6b, Jul–Nov 2026) and structural ties listed in Section 7.10; link counts as in Table 7.10b. Section 6 did not record co-hosted events, so link counts are not comparable between Figures 6.1 and 7.1. Descriptive only, from public sources. Same method, styling and sidebar scale as Figure 6.1. KQ6.",
                                "Section 7.10, Tables 7.10a and 7.10b [S035][S081][S049][S109][S042][S075][S034][S116][S033][S099][S032][S043][S113]; structural ties [S089][S149][S044][S088][S030][S156][S123][S127][S087][S073].", "fig-7-1-left-network"), before=None)
    t = put(t, r"## 7\.12 ", fig("7.2", "Left-side funding, disclosed only, as recorded on the October extracts: (a) WAEC 2024–25 totals; (b) and (c) ACNC AIS FY24 revenue, grouped by the Section 7.11 categories. Each panel has its own scale. Panel (a) uses WAEC state disclosure returns and Figure 6.3 uses AEC annual returns: different disclosure schemes with different thresholds and categories, so the two figures are not directly comparable. National totals (e.g. EDO, HRLC, CFMEU) are not WA figures and are omitted. Street-level coalitions, socialist groups (other than the two parties), the Boorloo Activist Centre and movement media: Unknown (no statutory returns), which does not mean no funding. Individual donors are never named. Descriptive only. KQ6.",
                                "Section 7.12 (WAEC and AEC 2024–25 returns; ACNC AIS FY24) and Section 7.11 categories [S087][S073][S027].", "fig-7-2-left-funding"), before=None)
    return tidy(cites(t)), d

def h2_8(rel):
    t = clean(rel)
    return re.sub(r"^## Section (8\.\d+):\s+", r"## \1 ", t, count=1, flags=re.M).strip()

def heading_block(t, heading):
    """A ### heading and its body, up to the next ## or ### heading."""
    m = re.search(r"^" + heading + r"[^\n]*$", t, re.M)
    if not m: raise SystemExit(f"not found: {heading}")
    nxt = re.search(r"^#{2,3} ", t[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(t)
    return t[m.start():end].rstrip() + "\n"

def after_sub(t, heading, block):
    """Insert block immediately after the subsection that starts at heading."""
    m = re.search(r"^" + heading + r"[^\n]*$", t, re.M)
    if not m: raise SystemExit(f"anchor not found: {heading}")
    nxt = re.search(r"^#{2,3} ", t[m.end():], re.M)
    pos = m.end() + nxt.start() if nxt else len(t)
    return t[:pos] + "\n" + block.strip() + "\n\n" + t[pos:]

def section8():
    parts = [h2_8(f"06-engagement/8.{i}-{n}.md") for i, n in
             [(1, "intent-and-objectives"), (2, "lines-of-effort"), (3, "options-comparison"), (4, "priority-actions-raci"), (5, "measures"), (6, "pre-mortem-red-team")]]
    # Base 8.7/8.8 (already on main). A2 parts live in a separate file and are
    # slotted in at the placements given at the top of that file, so the base
    # text is not duplicated.
    t78 = clean("09-economic-cultural/v1.2-draft-09-2026-11-15.md")
    t78 = re.sub(r"^## Sections 8\.7 and 8\.8 — [^\n]*\n", "", t78, count=1, flags=re.M)
    a2 = read("09-economic-cultural/v1.2-draft-09-2026-11-22.md")
    a2_87 = "\n".join(heading_block(a2, h) for h in (
        r"### Sector opportunity scan",
        r"### Member enterprise and investment pathways",
        r"### Grants and funding map: government, NGO and organisation programs"))
    a2_88 = "\n".join(heading_block(a2, h) for h in (
        r"### Cultural ventures scan",
        r"### Arts, heritage and events funding for the cultural ventures"))
    t78 = after_sub(t78, r"### Social enterprise", a2_87)
    t78 = after_sub(t78, r"### Patronage and philanthropy, distinct from political donations", a2_88)
    parts.append(t78.strip())
    parts += [h2_8("06-engagement/8.9-ranked-start-here.md"), h2_8("06-engagement/8.10-protecting-the-network.md")]
    t = "## Section 8: Engagement plan\n\n" + "\n\n".join(parts) + "\n"
    t = put(t, r"## 8\.9 ", fig("8.1", "Timeline of the top-five start-here actions in Table 8.9b (SH-01 to SH-04 and SH-06), as at 22 November 2026 (AWST). Windows and milestones from Appendix J; ranks and scores from Table 8.9b. SH-05 ranks 6th (score 29) and is not shown. † service-only host (Section 5.8). Every action is lawful public civic activity; none targets any group.",
                               "Section 8.9.3 Table 8.9b; Appendix J (J.1, J.2) [S167][S003][S236][S009][S221][S222][S237][S010][S175]. KQ9, KQ3, KQ4, KQ7.", "fig-8-1-start-here-timeline"))
    # Figures 8.7 and 8.8 sit with their A2 subsections (captions follow the figure scripts).
    t = put(t, r"### Sector opportunity scan", fig("8.7",
        "Sector opportunity scan, scored 23 November 2026 (AWST) against the 29-council industry and business-count tables: sector types only, scored on the published rubric. Conditions of the market, not investment, legal or tax advice. KQ8, KQ3, KQ9.",
        "Section 8.7, Table 8.7b (Jobs and Skills Australia 2026 shortage list; WA Workforce Strategy 2026–2030; Henderson Defence Precinct; Small Business Development Corporation; Census 2021 industry of employment and ABS business counts, Tables 3.3b and 3.3c; sources as cited in the table).",
        "fig-8-7-sector-matrix"),
            before=r"\*\*What this means for organisers\.\*\*")
    t = put(t, r"### Cultural ventures scan", fig("8.8",
        "Cultural ventures scan and sequence, as at 22 November 2026 (AWST). Venture types only; every venture is lawful public cultural activity and none is aimed at any group. KQ8, KQ3, KQ9.",
        "Section 8.8, Table 8.8b and the venture sequence (sources as cited in the table).",
        "fig-8-8-venture-sequence"),
            before=r"\*\*What this means for organisers\.\*\*")
    return tidy(cites(reader_term(t)))

def app_b():
    t = clean("02-area-profile/appendix-B-seat-profiles.md")
    t = put(t, r"## Appendix B", fig("B.0", "The 15 Appendix B seats (ten state districts, five federal divisions) ranked by two-candidate-preferred margin. Seat names (S) state, (F) federal. Secret Harbour, Bullwinkel and Canning are only partly in scope. Secret Harbour vote gap from the WAEC by-election results page [S260]. Listed because members have reason to respond, not as targets. Shading shows only whether a margin is inside the band. Margins computed from rounded 2CP %, so may differ by 0.01 from WAEC (e.g. Fremantle 0.85 v 0.84).",
                                    "WAEC 2025 State Election results [S004]; WAEC Secret Harbour by-election [S005][S260]; AEC 2025 federal results [S008]; Appendix B Table B.0. KQ2.", "fig-b-0-seats-2cp-margin"), before=r"## B\.1 ")
    return tidy(cites(t))

def heading(block, new): return re.sub(r"^#+\s+[^\n]*\n", new + "\n", block, count=1)

def app_c(c):
    return tidy("## Appendix C: Indicators to watch\n**As at 15 November 2026 (AWST).** Indicators are public issue and institution signals only. No individual is monitored, and no indicator watches a lawful group (Note 1.18).\n\n"
                + cites(heading(c, "### C.1 Issue, institution and right-side indicators")))

def app_d(dr, dl):
    return tidy("## Appendix D: Organisations' published contact points\nOrganisations only, via their own published websites or official office channels. No individual's personal details are listed. Contact public officials through their official office channels.\n\n"
                + cites(heading(dr, "### D.1 Right-side and shared civic contact points")) + "\n" + cites(heading(dl, "### D.2 Left-side organisations' published contact points")))

def app_simple(rel, old=None, new=None):
    t = clean(rel, tails=False)
    if old: t = t.replace(old, new)
    return tidy(cites(t))

def app_g():
    for suf in (".png", "-greyscale.png"): shutil.copy2(FIG_SRC / ("appendix-g-visual-style" + suf), FIG_DST)
    LOG.append("Figure G.1: `appendix-g-visual-style`")
    return tidy("""## Appendix G: Visual style reference

The one-page Classic Formal style reference is Figure G.1. The reading rules are those set out in Section 2.5; no new style rule is added here.

**Figure G.1.** Classic Formal visual style reference.

![Figure G.1. Classic Formal visual style reference](figures/appendix-g-visual-style.png)

*A greyscale check is at* `figures/appendix-g-visual-style-greyscale.png`.

**How to read the visuals.** Colour is never the only signal. Priority items are burgundy and carry ▲. Strengths are forest green and carry ●. Medium items are ochre and carry ◐. In diagrams, solid lines are documented links, bold lines are disclosed money, dashed lines are indirect links, and red dashed lines are rivalry.

**Callout boxes:** ◆ Key finding · ➜ So what for organisers ("What this means for organisers") · ⚠ Limitation · ✱ Red team.

**Party colours** on charts, when used: Labor red, Liberal blue, Nationals green, One Nation orange, Greens light green, independents grey. Labels always name the party, so the chart remains readable in greyscale.

The figures drawn in this style are listed in Appendix H.1.
""")

def app_h():
    t = clean("01-editor/appendix-H.md", tails=False)
    t = put(t, r"## H\.1 ", fig("H.1", "Key Question coverage by evidence section, Sections 3–8, as at 16 November 2026. Counted from the KQ tags in the text. Key Questions as approved 15 November 2026 (Section 2.1). For the reader's version see Figure 2.2. KQ1–KQ9.",
                               "this study's KQ tags in Sections 3–8. No external source.", "fig-h-1-kq-coverage-audit"), before=None)
    return tidy(cites(t))

FRONT = """# Greater Perth Civic Area Study and Engagement Plan — First edition

**Released:** {date} (AWST)  
Classic Formal · Public sources only

---

## Purpose and reader

This document is an area study and a lawful engagement plan for an independent, right-wing community organiser who works *outside* the political system and formal power: not an MP, staffer or party official. The organiser may have good relationships with any party (Liberal, Nationals, One Nation, Labor, Greens, independents) and with councils and agencies, but their strength comes from the community they build and the problems they help fix. Parties and decision-makers are stakeholders and potential allies on each issue, not the home team (Section 2.1).

Every finding is tagged to one or more of the approved Key Questions (KQ1–KQ9). Reader confidence is stated as High, Medium or Low. People are named only in their public roles. Section 7 is descriptive only. No action in Section 8 targets left-side groups. Every recommended action is lawful public civic activity.

## Study area

Greater Perth, in this study, means the 29 local governments in WALGA's metropolitan zones [S001], grouped into six sub-regions approved on 15 November 2026 (AWST). Each LGA sits whole in exactly one sub-region. Serpentine-Jarrahdale and the Peel region (Mandurah, Murray, Waroona, Boddington) are out of scope.

The 29 councils had 2,284,706 residents at 30 June 2025, up 2.3% in a year [S002]. The six sub-regions are set out in Table 2.1 and mapped in Figure 2.1.

## About this edition

This is the first edition of the study. Every section was drafted from public sources, fact-checked, and assembled without adding facts; Appendix H says how. The master source log is `sources/source-log.csv`, and open questions are listed in Appendix I. Terms and abbreviations are defined in Appendix K.

## Contents

<!--TOC-->

---
"""

def main():
    FIG_DST.mkdir(exist_ok=True)
    s6, c, dr = section6()
    s7, dl = section7()
    parts = [section1(), section2(), section3(), section4(), section5(), s6, s7, section8(),
             app_simple("01-editor/appendix-A.md"), app_b(), app_c(c), app_d(dr, dl),
             app_simple("07-fact-check/appendix-E-methods.md"), app_simple("01-editor/appendix-F.md"), app_g(), app_h(),
             app_simple("07-fact-check/appendix-I-open-questions.md"),
             app_simple("06-engagement/appendix-J-action-plan-draft.md", "## Appendix J: Action plan and RACI tracker (DRAFT)", "## Appendix J: Action plan and RACI tracker"),
             app_simple("01-editor/appendix-K-glossary.md")]
    body = "\n---\n\n".join(parts)
    toc = "\n".join(f"- {m.group(1)}" for m in re.finditer(r"^## (.+?)\s*$", body, re.M)) + "\n"
    doc = FRONT.format(date=DATE).replace("<!--TOC-->", toc) + "\n" + body
    OUT.write_text(doc if doc.endswith("\n") else doc + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}: {doc.count(chr(10)):,} lines, {len(doc.split()):,} words")
    print("\n".join(LOG))

if __name__ == "__main__":
    main()
