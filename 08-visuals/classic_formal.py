"""PERTH-08 Classic Formal style for the Greater Perth Civic Area Study v1.2.
Import in every figure script: `from classic_formal import *`.
Rules: colour is never the only signal; caption and source under every visual; must read in greyscale."""
import matplotlib as mpl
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
    "savefig.dpi": 200,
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

def save_all(fig, stem):
    """Save png + svg + greyscale png check."""
    from PIL import Image, ImageOps
    fig.savefig(f"{stem}.png"); fig.savefig(f"{stem}.svg")
    ImageOps.grayscale(Image.open(f"{stem}.png")).save(f"{stem}-greyscale.png")
