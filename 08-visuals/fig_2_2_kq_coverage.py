"""Figure 2.2 - KQ1-KQ9 coverage by evidence section: number of numbered subsections (N.M) in Sections 3-8 that carry
each KQ tag at least once (tag lines and inline [KQn] tags; ranges such as 'KQ1-KQ9' expanded).
Data: final draft final/perth-civic-study-v1.2-draft-01-2026-11-16.md for Sections 3-6 and 8; Section 7 from
05-left-landscape/section-7-left-landscape.md (as updated by merged PR #8). Counted at run time. No new data."""
import re, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from classic_formal import *

F = "../final/perth-civic-study-v1.2-draft-01-2026-11-16.md"; S7 = "../05-left-landscape/section-7-left-landscape.md"
L = open(F, encoding="utf-8").read().splitlines(); L7 = open(S7, encoding="utf-8").read().splitlines()
NAMES = {"3": "3 Area profile", "4": "4 Civil considerations", "5": "5 Gap analysis", "6": "6 Right-side landscape",
         "7": "7 Left landscape (descriptive)", "8": "8 Engagement plan"}
def subsections(lines, sec):
    out, cur = {}, None
    for l in lines:
        m = re.match(rf"^## ({sec}\.\d+)\b", l)
        if m: cur = m.group(1); out[cur] = set(); continue
        if re.match(r"^#{1,2} (Section|Appendix|HANDOFF)", l): cur = None
        if cur:
            for a, b in re.findall(r"KQ(\d)\s*[–-]\s*KQ(\d)", l): out[cur] |= set(range(int(a), int(b) + 1))
            out[cur] |= {int(a) for a in re.findall(r"KQ(\d)", l)}
    return out
M = np.zeros((6, 9), int); N = []
for r, sec in enumerate("345678"):
    if sec == "7": lines = L7
    else:
        i = next(i for i, l in enumerate(L) if l.startswith(f"## Section {sec}:"))
        j = next(j for j, l in enumerate(L) if j > i and re.match(r"^## (Section|Appendix) ", l))
        lines = L[i:j]
    ss = subsections(lines, sec); N.append(len(ss))
    for kqs in ss.values():
        for k in kqs: M[r, k - 1] += 1
print(dict(zip("345678", N))); print(M)
share = M / np.array(N)[:, None]
fig, ax = plt.subplots(figsize=(11.5, 5.6))
for r in range(6):
    for c in range(9):
        s = share[r, c]
        ax.add_patch(plt.Rectangle((c, 5 - r), 1, 1, fc=TEXT, alpha=0.08 + 0.72 * s, ec=BG, lw=2))
        ax.text(c + 0.5, 5 - r + 0.5, f"{M[r, c]}/{N[r]}" if M[r, c] else "–", ha="center", va="center", fontsize=9.5,
                color=BG if s >= 0.5 else TEXT, fontweight="bold" if s >= 0.5 else "normal")
tot = (M > 0).sum(0)
for c in range(9):
    ax.text(c + 0.5, -0.35, f"{tot[c]} of 6", ha="center", va="center", fontsize=8.6, color=CAPTION)
ax.text(-0.1, -0.35, "Sections tagging the KQ", ha="right", va="center", fontsize=8.6, color=CAPTION)
ax.set_xlim(0, 9); ax.set_ylim(-0.7, 6); ax.set_xticks(np.arange(9) + 0.5, [f"KQ{k}" for k in range(1, 10)])
ax.xaxis.tick_top(); ax.set_yticks(np.arange(6) + 0.5, [f"{NAMES[s]} ({n})" for s, n in zip("345678", N)][::-1])
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
ax.set_title("Each Key Question is tagged in five of the six evidence sections; only Section 8 tags all nine", loc="left", pad=26)
fig.text(0.04, 0.15, "Cell: subsections tagged with the KQ / numbered subsections in the section (in brackets). Darker = larger share. "
         "A tag means the subsection is marked as answering the question; it is not a measure of depth.", fontsize=8.3, color=CAPTION)
plt.tight_layout(rect=(0, 0.17, 1, 1))
caption(fig, "Figure 2.2.", "Key Question coverage by evidence section, Sections 3–8 (as at 16 November 2026; Section 7 as updated 16 November 2026, fix round 1). "
        "Counted by PERTH-08 from the KQ tags in the text.\nKey Questions as approved 15 November 2026 (Section 2.1). KQ1–KQ9.",
        "This study: KQ tags in Sections 3–8 of the cleared draft (final/…-2026-11-16.md) and Section 7 (05-left-landscape, PR #8). No external source.", y=0.012)
save_all(fig, "fig-2-2-kq-coverage")
