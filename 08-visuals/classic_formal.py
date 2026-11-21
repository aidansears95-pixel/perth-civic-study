"""PERTH-08 Classic Formal style for the Greater Perth Civic Area Study v1.2.
Import in every figure script: `from classic_formal import *`.
Rules: colour is never the only signal; caption and source under every visual; must read in greyscale."""
import matplotlib as mpl
import matplotlib.text
from matplotlib import font_manager as fm
BG, TEXT, CAPTION, RULE = "#F8F6F1", "#2C2C2C", "#5A5A5A", "#D9D4CC"
PRIORITY, STRENGTH, MEDIUM = "#6B2D3C", "#2F5D3A", "#A67C52"   # pair with ▲ ● ◐
MARKS = {"priority": "▲", "strength": "●", "medium": "◐"}
LINES = {  # diagram line conventions
    "formal": dict(color=TEXT, lw=1.2, ls="-"),
    "money": dict(color=STRENGTH, lw=3.0, ls="-"),
    "indirect": dict(color=CAPTION, lw=1.0, ls="--"),
    "rivalry": dict(color=PRIORITY, lw=1.2, ls="--"),
}
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
for f in ["/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
          "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
          "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"]:
    fm.fontManager.addfont(f)
mpl.rcParams.update({
    "font.family": ["Liberation Serif", "DejaVu Sans"],  # DejaVu supplies ▲ ● ◐ ◆ ➜ ⚠ ✱
    "font.size": 10.5, "axes.titlesize": 11, "axes.labelsize": 10,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 9,
    "text.color": TEXT, "axes.labelcolor": TEXT, "axes.edgecolor": TEXT,
    "xtick.color": TEXT, "ytick.color": TEXT,
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False, "hatch.color": TEXT, "hatch.linewidth": 0.6,
    "savefig.dpi": 200, "svg.hashsalt": "perth-08",
})
def caption(fig, label, text, source, y=0.012):
    """Caption and source under the visual (9 pt, caption grey)."""
    fig.text(0.04, y + 0.03, f"{label}  {text}", fontsize=9, style="italic", color=CAPTION, wrap=True)
    fig.text(0.04, y, f"Source: {source}", fontsize=9, color=CAPTION, wrap=True)

SUBREGIONS = {  # names exactly as in 01-editor/kickoff-brief.md (approved 15 Nov 2026)
    1: "Inner Perth / CBD", 2: "Western suburbs", 3: "Northern suburbs",
    4: "Eastern suburbs and Hills", 5: "South-eastern suburbs", 6: "Fremantle and southern coast"}
# Same fills and hatches as Figure 2.1, so sub-region charts read against the base map.
SUB_STYLE = {1: (PRIORITY, 0.55, ""), 2: ("#E8DDD0", 1, "...."), 3: (STRENGTH, 0.45, "//"),
             4: ("#EFE9DF", 1, "xx"), 5: (MEDIUM, 0.55, "||"), 6: ("#FFFFFF", 1, "--")}
SYM = dict(fontfamily="DejaVu Sans")  # use for ▲ ● ◐ ◆ text (Liberation renders them wrongly)

PRINT_WIDTH_IN = 7.0   # A4 text width in tools/print.css (210 mm - 2 x 16 mm margins = 178 mm)
MIN_PRINT_PT = 6.0     # smallest text allowed once the figure is scaled to that width

def wrap_to(text, fs, width_in):
    """Wrap text to a width in inches (Liberation Serif averages about 0.44 em per character)."""
    import textwrap
    n = int(width_in * 72 / (fs * 0.44))
    return "\n".join(textwrap.fill(par, n) for par in text.split("\n"))

def print_check(fig, stem, width_in=PRINT_WIDTH_IN, min_pt=MIN_PRINT_PT):
    """Report text that would print smaller than min_pt when the figure is scaled to the A4 text width."""
    scale = min(1.0, width_in / fig.get_figwidth())
    small = sorted({(round(t.get_fontsize() * scale, 1), t.get_text()[:40].replace("\n", " "))
                    for t in fig.findobj(mpl.text.Text) if t.get_text().strip() and t.get_visible()
                    and t.get_fontsize() * scale < min_pt - 1e-6})
    sizes = [t.get_fontsize() * scale for t in fig.findobj(mpl.text.Text) if t.get_text().strip()]
    print(f"[print] {stem}: scale {scale:.2f} at {width_in} in; smallest text {min(sizes):.1f} pt; "
          f"{len(small)} item(s) under {min_pt} pt" + ("".join(f"\n    {pt} pt  {txt}" for pt, txt in small[:8])))
    return small

def save_all(fig, stem):
    """Save png + svg + greyscale png check, and report print legibility at A4 text width."""
    from PIL import Image, ImageOps
    print_check(fig, stem)
    fig.savefig(f"{stem}.png", metadata={"Software": None})
    fig.savefig(f"{stem}.svg", metadata={"Date": None})   # no timestamp, so unchanged figures give no git diff
    ImageOps.grayscale(Image.open(f"{stem}.png")).save(f"{stem}-greyscale.png")
