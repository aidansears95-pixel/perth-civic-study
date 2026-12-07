"""Shared count for Figures 2.2 and H.1: which numbered subsections (N.M) in Sections 3-8 carry each KQ tag at least once
(tag lines and inline [KQn] tags; ranges such as 'KQ1-KQ9' expanded).
Data: cleared text, final/perth-civic-study-v1.2-draft-01-2026-11-16.md for Sections 3-6 and 8; Section 7 from
05-left-landscape/section-7-left-landscape.md (as updated by merged PR #8). Counted at run time. No new data."""
import re, numpy as np

F = "../final/perth-civic-study-v1.2-draft-01-2026-11-16.md"; S7 = "../05-left-landscape/section-7-left-landscape.md"
SECS = "345678"
NAMES = {"3": "3 Area profile", "4": "4 Civil considerations", "5": "5 Gap analysis", "6": "6 Right-side landscape",
         "7": "7 Left landscape (descriptive)", "8": "8 Engagement plan"}
# Short forms of the Key Questions as approved 15 November 2026 (Section 2.1); wording shortened, meaning unchanged.
KQ_SHORT = {1: "Which community problems matter most, by sub-region?",
            2: "Where are decision-makers most responsive?",
            3: "Which civic roles and needs are unmet?",
            4: "What can organisers do directly, and what needs lawful pressure?",
            5: "Who makes up the right-side landscape?",
            6: "What is the public picture of the left (descriptive)?",
            7: "What lawful civic levers exist in WA?",
            8: "Which conditions and venues shape organising?",
            9: "Where to start, and how to measure progress?"}

def _subsections(lines, sec):
    out, cur = {}, None
    for l in lines:
        m = re.match(rf"^## ({sec}\.\d+)\b", l)
        if m: cur = m.group(1); out[cur] = set(); continue
        if re.match(r"^#{1,2} (Section|Appendix|HANDOFF)", l): cur = None
        if cur:
            for a, b in re.findall(r"KQ(\d)\s*[–-]\s*KQ(\d)", l): out[cur] |= set(range(int(a), int(b) + 1))
            out[cur] |= {int(a) for a in re.findall(r"KQ(\d)", l)}
    return out

def count():
    """Returns M (6 sections x 9 KQs: subsections tagged), N (numbered subsections per section), TAGGED[(sec, kq)] = [subsections]."""
    L = open(F, encoding="utf-8").read().splitlines(); L7 = open(S7, encoding="utf-8").read().splitlines()
    M = np.zeros((6, 9), int); N = []; TAGGED = {}
    for r, sec in enumerate(SECS):
        if sec == "7": lines = L7
        else:
            i = next(i for i, l in enumerate(L) if l.startswith(f"## Section {sec}:"))
            j = next(j for j, l in enumerate(L) if j > i and re.match(r"^## (Section|Appendix) ", l))
            lines = L[i:j]
        ss = _subsections(lines, sec); N.append(len(ss))
        for name, kqs in ss.items():
            for k in kqs:
                M[r, k - 1] += 1; TAGGED.setdefault((sec, k), []).append(name)
    return M, np.array(N), TAGGED
