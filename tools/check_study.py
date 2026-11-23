#!/usr/bin/env python3
"""Automatic checks for the Greater Perth Civic Area Study.

Run by GitHub Actions on every pull request, and on demand:

    python3 tools/check_study.py --all            # whole study, fail on errors
    python3 tools/check_study.py --all --report   # whole study, report only
    python3 tools/check_study.py FILE [FILE ...]  # only the files given

Errors (block a pull request):
  CIT        A citation like [S123] has no row in sources/source-log.csv.
  S7-WATCH   Section 7 or Appendix C.2 carries a watch list on left-side groups (Note 1.18).
  S7-ADDR    Section 7 or Appendix D.2 gives a street address.
  S7-ADVICE  Section 7 uses recommendation or targeting language, or frames a group
             as a node to disrupt, isolate or counter (Note 1.12 Amendment A1).
  PRIVACY    An email address or personal phone number appears in study text.
  PAST-ED    Study text mentions an earlier edition or draft of this study, or cites one
             ([S020], [S021]). This is the first public release (Amendment A3, 22 Nov 2026).
  BOT        Study text mentions the drafting bots: a bot code (PERTH-01 to PERTH-09), a bot
             role ("the Editor", "Fact-Checker", "Area Profile Analyst" ...) or "bots". The
             published edition does not mention them (Amendment A3, 22 Nov 2026).

Warnings (shown, never block):
  URL        A cited source has no web address in the source log.
  UNVERIFIED Text still marked "unverified".

Organisation-level link counts and a "most connected" ranking are allowed in
Section 7 under Amendment A1 to Note 1.12 (17 Nov 2026); PERTH-07 checks them
against A1's conditions by hand.

Uses the Python standard library only.
"""
import argparse
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_LOG = os.path.join(ROOT, "sources", "source-log.csv")

# Folders that hold study text. 07-fact-check quotes problems on purpose, so the
# guardrail and privacy rules skip it; its citations are still checked.
STUDY_DIRS = (
    "01-editor", "02-area-profile", "03-gap-analysis", "04-right-network",
    "05-left-landscape", "06-engagement", "08-visuals", "09-economic-cultural", "final",
)
CITATION_DIRS = STUDY_DIRS + ("07-fact-check",)
LEFT_DIR = "05-left-landscape"

BRACKET = re.compile(r"\[([^\]\n]{1,200})\]")
SID = re.compile(r"(?<![A-Za-z0-9])S(\d{3})(?!\d)")

S7_WATCH = re.compile(r"^\|\s*C-L\d+\b")
STREET = re.compile(
    r"\b\d+[A-Za-z]?(?:/\d+[A-Za-z]?)?,?\s+(?:[A-Z][a-z']+\s){1,3}"
    r"(?:St|Street|Rd|Road|Ave|Avenue|Tce|Terrace|Hwy|Highway|Pde|Parade|Dr|Drive|"
    r"Pl|Place|Way|Lane|Ln|Cres|Crescent|Blvd|Boulevard|Ct|Court)\b"
)
S7_ADVICE = re.compile(
    r"\b(?:organisers|we|you|the organiser|right-side groups)\s+(?:should|could|must|can)\s+"
    r"(?:target|counter|disrupt|exploit|pressure|undermine|split|infiltrate|isolate)\b|"
    r"\bnodes? to (?:disrupt|isolate|counter|remove|target)\b|"
    r"\bhow to (?:counter|beat|disrupt|undermine)\b|\bpressure points?\b|\bweak points?\b|"
    r"\bexploit(?:ing|able)?\b(?! of)|\bwedge (?:issue|between)\b|\bdrive a wedge\b",
    re.IGNORECASE,
)
# Disclaimers that name what Section 7 leaves out are allowed.
S7_DISCLAIMER = re.compile(
    r"\b(?:no|not|nothing|without|never|contains no|does not)\b[^.|]{0,120}"
    r"(?:target|exploit|weak point|pressure point|counter|disrupt|isolate|vulnerab)",
    re.IGNORECASE,
)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)(?:\(0[2-8]\)\s?\d{4}\s?\d{4}|0[2-8]\s?\d{4}\s?\d{4}|04\d{2}\s?\d{3}\s?\d{3}|\+61\s?4\d{2}\s?\d{3}\s?\d{3})(?!\d)")
UNVERIFIED = re.compile(r"\bunverified\b", re.IGNORECASE)
# Amendment A3: the first public release carries no mention of earlier editions or drafts.
# ASGS Edition 3 is an ABS standard, not an edition of this study.
PAST_ED = re.compile(
    r"(?<!ASGS )\bEdition [1-4]\b|\bEd ?4\b|\b(?:previous|earlier|past|prior|older) (?:editions?|drafts?)\b|"
    r"\b\d{1,2} Nov(?:ember)?(?: 2026)? draft\b|\binherited\b|\bnot a reprint\b",
    re.IGNORECASE,
)
# Extra A3 wording checked only on the assembled published text (draft-02 under
# final/). Section source files may still say "this draft"; assemble_draft02.py
# strips HANDOFF blocks and open-question tails before they reach that file.
PAST_ED_ASSEMBLED = re.compile(
    r"\bthis draft\b|\bfix round\b|\bVersion 1\.\d\b|CLEARED FOR EDITOR|\bthe coordinator\b",
    re.IGNORECASE,
)
ASSEMBLED_PUBLISHED = re.compile(r"^final/perth-civic-study-.*-draft-02-.*\.md$")
# Bot codes, bot role titles and "bots". Version strings (1.2-draft-PERTH-0N) are working metadata, dropped at release.
# "Grok" is not flagged: Section 7 cites Grok, Curtin's student magazine.
BOT = re.compile(
    r"(?<!draft-)\bPERTH-0[1-9]\b|\bEditor\b|[Ff]act-[Cc]hecker|\bSource Librarian\b|\bEngagement Planner\b|\bVisual Producer\b|"
    r"\b(?:Area Profile|Gap|Right-Side Network|Left-Side Landscape|Economic and Cultural) Analyst\b|\bbots?\b"
)
# Published appendices kept by the fact-check (Appendices E and I) get the A3 checks too.
PUBLISHED_07 = re.compile(r"^07-fact-check/appendix-[^/]*\.md$")
PAST_ED_SOURCES = {"020", "021"}  # files of earlier editions of this study
# Working files that may record history: they are not part of the published edition.
# HANDOFF blocks at the end of a draft are skipped too (they are removed at assembly).
PAST_ED_EXEMPT = re.compile(r"(?:^|/)(?:README|HANDOFF[^/]*|kickoff-brief|amendment-[^/]*|assembly-notes[^/]*|CR-[^/]*|[^/]*for-PERTH-[^/]*)\.md$", re.IGNORECASE)
HANDOFF_START = re.compile(r"^(?:#{1,3}\s+|\*\*)HANDOFF\b")


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def top_dir(relpath):
    return relpath.split("/", 1)[0]


def load_sources():
    rows = {}
    with open(SOURCE_LOG, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            sid = (row.get("id") or "").strip()
            if sid:
                rows[sid] = row
    return rows


def left_ranges(relpath, lines):
    """Line ranges (1-based, inclusive) that hold left-side content.

    A file in 05-left-landscape/ is left-side throughout. In the assembled
    study, it is Section 7 plus Appendices C.2 and D.2.
    """
    if top_dir(relpath) == LEFT_DIR:
        return [(1, len(lines))]
    if top_dir(relpath) != "final":
        return []
    ranges = []
    # Section 7 runs from its heading to the next Section or Appendix heading.
    start = None
    for i, line in enumerate(lines, 1):
        if start is None and re.match(r"^## Section 7\b", line):
            start = i
        elif start is not None and re.match(r"^## (?:Section \d|Appendix )", line):
            ranges.append((start, i - 1))
            start = None
    if start is not None:
        ranges.append((start, len(lines)))
    # Appendices C.2 and D.2 run to the next level-2 or level-3 heading.
    for i, line in enumerate(lines, 1):
        if re.match(r"^### [CD]\.2\b", line):
            end = len(lines)
            for j in range(i, len(lines)):
                if re.match(r"^#{2,3} ", lines[j]):
                    end = j
                    break
            ranges.append((i, end))
    return ranges


def in_ranges(n, ranges):
    return any(a <= n <= b for a, b in ranges)


class Findings:
    def __init__(self):
        self.items = []  # (level, code, file, line, message)

    def add(self, level, code, path, line, message):
        self.items.append((level, code, path, line, message))

    @property
    def errors(self):
        return [f for f in self.items if f[0] == "error"]

    @property
    def warnings(self):
        return [f for f in self.items if f[0] == "warning"]


def check_file(path, sources, out):
    relpath = rel(path)
    folder = top_dir(relpath)
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().splitlines()

    if folder in CITATION_DIRS:
        url_warned = set()
        for n, line in enumerate(lines, 1):
            for group in BRACKET.findall(line):
                for num in SID.findall(group):
                    sid = "S" + num
                    row = sources.get(sid)
                    if row is None:
                        out.add("error", "CIT", relpath, n, f"[{sid}] is not in sources/source-log.csv. Ask PERTH-07 to log it.")
                    elif not (row.get("url") or "").strip().lower().startswith("http") and sid not in url_warned:
                        url_warned.add(sid)
                        out.add("warning", "URL", relpath, n, f"{sid} has no web address in the source log ({(row.get('url') or 'blank').strip()}).")

    if folder in STUDY_DIRS or PUBLISHED_07.match(relpath):
        check_release(relpath, lines, out)

    if folder not in STUDY_DIRS:
        return

    left = left_ranges(relpath, lines)
    for n, line in enumerate(lines, 1):
        if EMAIL.search(line):
            out.add("error", "PRIVACY", relpath, n, "Email address in study text. Use the organisation's website instead.")
        if PHONE.search(line):
            out.add("error", "PRIVACY", relpath, n, "Phone number in study text. Use the organisation's website instead.")
        if UNVERIFIED.search(line):
            out.add("warning", "UNVERIFIED", relpath, n, "Still marked unverified. Verify before publication or remove.")
        if not in_ranges(n, left):
            continue
        if S7_WATCH.search(line):
            out.add("error", "S7-WATCH", relpath, n, "Watch-list indicator on left-side groups (Note 1.18). Move issue indicators to C.1; delete group-watching ones.")
        if STREET.search(line):
            out.add("error", "S7-ADDR", relpath, n, "Street address in left-side content. Give the suburb or website only.")
        m = S7_ADVICE.search(line)
        if m and not S7_DISCLAIMER.search(line):
            out.add("error", "S7-ADVICE", relpath, n, f"Recommendation or targeting language in Section 7 (\"{m.group(0)}\"). Section 7 is descriptive only.")


def check_release(relpath, lines, out):
    """Amendment A3 (first public release): no earlier editions or drafts, no S020/S021, no mention of the bots.
    Working files are exempt, and so is everything from a HANDOFF block to the end of a file."""
    if PAST_ED_EXEMPT.search(relpath):
        return
    for n, line in enumerate(lines, 1):
        if HANDOFF_START.match(line):
            return
        b = BOT.search(line)
        if b:
            out.add("error", "BOT", relpath, n, f"Mentions the drafting bots (\"{b.group(0)}\"). Use the passive voice or \"the study\"; keep bot codes and roles in HANDOFF blocks and working files (Amendment A3).")
        m = PAST_ED.search(line)
        if not m and ASSEMBLED_PUBLISHED.match(relpath):
            m = PAST_ED_ASSEMBLED.search(line)
        if m:
            out.add("error", "PAST-ED", relpath, n, f"Mentions an earlier edition or draft (\"{m.group(0)}\"). State the current fact only; verify or remove inherited claims (Amendment A3).")
        for group in BRACKET.findall(line):
            if PAST_ED_SOURCES & set(SID.findall(group)):
                out.add("error", "PAST-ED", relpath, n, "Cites an earlier edition of this study ([S020]/[S021]). Cite the original public source, or remove the claim (Amendment A3).")
                break


def collect(paths, all_files):
    if all_files:
        found = []
        for d in CITATION_DIRS:
            base = os.path.join(ROOT, d)
            for dirpath, _, files in os.walk(base):
                found += [os.path.join(dirpath, f) for f in files if f.endswith(".md")]
        return sorted(found)
    result = []
    for p in paths:
        full = p if os.path.isabs(p) else os.path.join(ROOT, p)
        if full.endswith(".md") and os.path.isfile(full):
            result.append(full)
    return sorted(set(result))


def write_summary(findings, files):
    target = os.environ.get("GITHUB_STEP_SUMMARY")
    lines = [
        "## Study checks",
        "",
        f"Files checked: {len(files)} · Errors: **{len(findings.errors)}** · Warnings: {len(findings.warnings)}",
        "",
    ]
    if findings.items:
        lines += ["| Level | Check | File | Line | What to fix |", "|---|---|---|---:|---|"]
        for level, code, path, line, msg in findings.errors + findings.warnings[:200]:
            lines.append(f"| {level} | {code} | `{path}` | {line} | {msg.replace('|', '/')} |")
        if len(findings.warnings) > 200:
            lines.append(f"| warning | … | | | {len(findings.warnings) - 200} more warnings not shown |")
    else:
        lines.append("No problems found.")
    text = "\n".join(lines) + "\n"
    if target:
        with open(target, "a", encoding="utf-8") as fh:
            fh.write(text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="files to check (default: none unless --all)")
    ap.add_argument("--all", action="store_true", help="check every study file")
    ap.add_argument("--report", action="store_true", help="report only; always exit 0")
    args = ap.parse_args()

    sources = load_sources()
    files = collect(args.files, args.all)
    findings = Findings()
    for f in files:
        check_file(f, sources, findings)

    on_actions = bool(os.environ.get("GITHUB_ACTIONS"))
    for level, code, path, line, msg in findings.errors + findings.warnings:
        if on_actions:
            print(f"::{level} file={path},line={line},title={code}::{msg}")
        else:
            print(f"{level.upper():7} {code:10} {path}:{line}  {msg}")

    summary = write_summary(findings, files)
    if not on_actions:
        print()
        print(summary.splitlines()[2])

    if findings.errors and not args.report:
        sys.exit(1)


if __name__ == "__main__":
    main()
