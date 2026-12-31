"""Shared style for paper figures (user's preferred style, set 2026-12-28).

Usage:
    import sys; sys.path.insert(0, "~/workspace/custom-skills/paper_figure/assets")
    from paper_fig_style import apply_style, COLORS, step_band, panel_title
    apply_style()
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

COLORS = {
    "deep_blue": "#1F4E79",   # STEP header bars, primary series
    "steel_blue": "#2E75B6",
    "sky": "#9DC3E6",
    "orange": "#ED7D31",      # warm accent
    "red": "#C5504B",
    "grey": "#595959",
    "border": "#BFBFBF",
    "panel_bg": "#FFFFFF",
}
# Fixed category colours (one colour = one meaning, across a whole paper)
CATEGORY_COLORS = {
    "Water": "#2E75B6", "Built": "#ED7D31",
    "Vegetation": "#548235", "Human": "#BF8F00",
}
PRODUCT_COLORS = ["#1F4E79", "#2E75B6", "#ED7D31", "#548235", "#BF8F00",
                  "#7030A0", "#C5504B", "#7F7F7F", "#375623", "#833C0B"]


def apply_style():
    for f in ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
              "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"):
        try:
            font_manager.fontManager.addfont(f)
        except Exception:
            pass
    plt.rcParams.update({
        "font.family": "sans-serif",
        # This VM's NotoSansCJK ttc registers as "Noto Sans CJK JP" in
        # matplotlib (glyphs cover SC); "Noto Sans CJK SC" silently falls
        # back to DejaVu and Chinese renders as boxes.
        "font.sans-serif": ["Noto Sans CJK JP", "Noto Sans CJK SC", "DejaVu Sans", "Arial"],
        "axes.unicode_minus": False,
        "font.size": 9,
        "axes.titlesize": 10, "axes.titleweight": "bold",
        "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.edgecolor": COLORS["border"], "axes.linewidth": 0.8,
        "axes.facecolor": COLORS["panel_bg"],
        "figure.facecolor": "white",
        "grid.color": "#D9D9D9", "grid.linestyle": ":", "grid.linewidth": 0.6,
        "savefig.dpi": 300,
    })


def step_band(fig, rect, step_no, title):
    """Draw a STEP header bar; rect = [x, y, w, h] of the whole band.

    Returns the axes-free content rect below the header.
    """
    x, y, w, h = rect
    header_h = 0.16 * h
    ax = fig.add_axes([x, y + h - header_h, w, header_h])
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes,
                               facecolor=COLORS["deep_blue"], edgecolor="none",
                               clip_on=False))
    ax.text(0.008, 0.5, f"STEP {step_no}   {title}", transform=ax.transAxes,
            color="white", fontsize=10.5, fontweight="bold", va="center")
    return [x, y, w, h - header_h - 0.035]


def panel(fig, rect, title):
    """White bordered panel with a small bold title; returns its axes."""
    ax = fig.add_axes(rect)
    for s in ax.spines.values():
        s.set_color(COLORS["border"]); s.set_linewidth(0.8)
    ax.set_title(title, loc="left", fontsize=9.5, pad=4)
    return ax


# Swappable colour schemes for journal statistical panels (learned 2026-12-28
# from the python+遥感学习日志 reproduction article). Each scheme is a full
# set: diverging ramp ends, bar colour, scatter pair, line colour.
SCHEMES = {
    "blue_red":  {"low": "#0000FF", "high": "#FF0000", "bar": "#7B8CDE",
                  "train": "#5B7FFF", "valid": "#FF2A2A", "line": "#7B2CBF"},
    "purple":    {"low": "#3B0F8C", "high": "#B5179E", "bar": "#B8A9D9",
                  "train": "#5A189A", "valid": "#FF8500", "line": "#9D02D7"},
    "teal_red":  {"low": "#008080", "high": "#D00000", "bar": "#8FC1C1",
                  "train": "#0096A6", "valid": "#E63946", "line": "#B5172E"},
    "orange":    {"low": "#7F4F24", "high": "#FF8500", "bar": "#E8C39E",
                  "train": "#FF9E5E", "valid": "#6A1B9A", "line": "#D96C00"},
    "green":     {"low": "#1B4332", "high": "#74C69D", "bar": "#A7C4A0",
                  "train": "#2D6A4F", "valid": "#E76F51", "line": "#40916C"},
    "pink_teal": {"low": "#00A6A6", "high": "#EF476F", "bar": "#F4ACB7",
                  "train": "#118AB2", "valid": "#EF476F", "line": "#C9184A"},
    "olive_purple": {"low": "#606C38", "high": "#7B2CBF", "bar": "#C9CFA8",
                     "train": "#808000", "valid": "#5A189A", "line": "#606C38"},
    "black_grey": {"low": "#000000", "high": "#8D99AE", "bar": "#ADB5BD",
                   "train": "#343A40", "valid": "#ADB5BD", "line": "#000000"},
}


def apply_journal_style(font_scale=1.0, bold_ticks=False):
    """Serif, closed-frame style for English statistical panels.
    bold_ticks defaults False: RSE/TGRS/Nature do not bold tick labels;
    axis titles stay bold. font_scale multiplies all font sizes."""
    apply_style()
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Noto Serif CJK SC", "DejaVu Serif", "Times New Roman"],
        "axes.labelweight": "bold", "axes.titleweight": "bold",
        "font.size": 9*font_scale, "axes.titlesize": 10*font_scale,
        "axes.labelsize": 9*font_scale, "xtick.labelsize": 8*font_scale,
        "ytick.labelsize": 8*font_scale, "legend.fontsize": 8*font_scale,
        "axes.edgecolor": "black", "axes.linewidth": 1.2,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.major.size": 4, "ytick.major.size": 4,
        "xtick.major.width": 1.0, "ytick.major.width": 1.0,
        "grid.color": "#CCCCCC",
    })
    if bold_ticks:
        plt.rcParams.update({"font.weight": "bold"})  # bolds tick labels too
    for f in ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
              "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"):
        try:
            font_manager.fontManager.addfont(f)
        except Exception:
            pass

# Pastel sets from the same account's later articles (2026-12-28)
EXPOSURE_RAMP = ["#00A08A", "#9BD8C9", "#FDFDF5", "#FFB3B9", "#FF6B7A"]  # 5-class diverging
SANKEY_PASTEL = ["#9C98C8", "#F09A99", "#F8C89A"]
SANKEY_CBSAFE = ["#009E73", "#56B4E9", "#E69F00"]  # colourblind-safe
CIRCULAR_GROUPS = ["#57C4AD", "#FCA5B2", "#978AC2"]
TIMESERIES_DUAL = {"rural": "#003F5C", "urban": "#C0392B",
                   "fill_baseline": "#ADD8E6", "fill_recent": "#FFE4B5",
                   "delta_tag": "#FF7C43"}

# LST validation figure set (Heihe FY-4 reference, learned 2026-12-31)
DAY_NIGHT = {"day": "#E31A1C", "night": "#2C4FD8"}  # scatter points + fit lines
FLOW_BOXES = {  # workflow diagram colour-coding by data role
    "insitu": ("#2E5A9C", "#EAF1FA"),     # edge, fill
    "satellite": ("#D97A16", "#FFF3E2"),
    "ancillary": ("#5A5A5A", "#F2F2F2"),
    "process": ("#4A6B2F", "#F4F8EC"),    # dashed container
}
RMSE_RAMP = ["#313695", "#74ADD1", "#FEE090", "#F46D43", "#A50026"]  # 0-6 K
DELTA_RMSE_RAMP = ["#1A9850", "#D9F0D3", "#F7F7F7", "#E7D4E8", "#762A83"]  # -3..3 K, green=improvement
LANDCOVER_BOX = ["#E8D9A8", "#5B8C4A", "#A8C686", "#C9B8A3"]  # cropland/forest/grassland/barren

# DL downscaling / reconstruction set (learned 2026-12-31)
METHOD_COLOURS = ["#4C72B0", "#8172B3", "#55A868", "#DD8452",
                  "#937860", "#DA8BC3", "#E5C02B", "#C44E52"]  # one per method, fixed order
ARCH_MODULES = {  # architecture-diagram module tints (edge, fill)
    "input": ("#2E5A9C", "#EAF1FA"), "fusion": ("#D97A16", "#FFF3E2"),
    "extract": ("#4C72B0", "#EAF0FA"), "attention": ("#55A868", "#EDF6EF"),
    "refine": ("#2A9D8F", "#E9F5F3"), "output": ("#C44E52", "#FBEAEA"),
}
SHAP_BAR = "#1F9BE0"
KOPPEN = {"Arid": "#F2A81D", "Polar": "#A8E6CF", "Boreal": "#7B2CBF",
          "Warm": "#2E9E4F", "Equatorial": "#B71C1C"}

# --- Layout helpers (added 2026-12-31) ---

def get_figsize(cols=2, aspect=0.45):
    """Standard journal widths: cols=1 -> 85 mm (3.35 in) single column,
    cols=2 -> 170 mm (6.69 in) double column. aspect = height/width.
    Never invent sizes like (12, 5): fonts must land at print size."""
    width = 3.35 if cols == 1 else 6.69
    return (width, width * aspect)


def place_legend_outside(fig_or_ax, loc="top", ncol=4, **kwargs):
    """Put the legend outside the axes (top or bottom) so it can never
    cover data. Returns the legend."""
    ax = fig_or_ax
    handles, labels = ax.get_legend_handles_labels()
    if loc == "top":
        anchor, va = (0.5, 1.02), "bottom"
    else:
        anchor, va = (0.5, -0.14), "top"
    return ax.legend(handles, labels, loc="lower center" if loc == "top" else "upper center",
                     bbox_to_anchor=anchor, ncol=ncol, frameon=False,
                     handlelength=1.4, columnspacing=1.2, **kwargs)


def save_figure(fig, path_stem, formats=("png", "pdf")):
    """Export PNG (review/Word) + PDF (vector submission) at 300 dpi,
    tight bbox, TrueType-embedded fonts (pdf.fonttype=42) so the PDF
    stays editable in Illustrator."""
    plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})
    out = []
    for fmt in formats:
        p = f"{path_stem}.{fmt}"
        fig.savefig(p, dpi=300, bbox_inches="tight")
        out.append(p)
    return out
