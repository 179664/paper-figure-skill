import sys, numpy as np
sys.path.insert(0, "/home/hatch/workspace/custom-skills/paper_figure/assets")
from paper_fig_style import apply_journal_style, SCHEMES, get_figsize, save_figure
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

apply_journal_style(font_scale=0.85)
rng = np.random.default_rng(11)
s = SCHEMES["blue_red"]
cmap = LinearSegmentedColormap.from_list("s", [s["low"], "#7B2CBF", s["high"]])
fig, axes = plt.subplots(2, 2, figsize=get_figsize(2,0.85))

# (a) regression fit
ax = axes[0, 0]
for n, mk, c, lab in [(700, "o", s["train"], "Train"), (300, "^", s["valid"], "Validation")]:
    x = rng.normal(0, 180, n); y = 0.92 * x + rng.normal(0, 55, n)
    ax.scatter(x, y, s=14, marker=mk, c=c, alpha=0.75, label=lab, linewidths=0)
lim = [-520, 520]
ax.plot(lim, lim, "k--", lw=1.2, label="1:1 Line")
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("Actual Values"); ax.set_ylabel("Predicted Values")
ax.set_title("XGBoost Regression Fit")
ax.text(0.02, 0.98, "(a)", transform=ax.transAxes, fontweight="bold", fontsize=11, va="top", bbox=dict(fc="white", ec="none", pad=1.2))
ax.legend(frameon=True, loc="upper left", bbox_to_anchor=(0.10, 0.99), fontsize=7.5, framealpha=0.9)
ax.text(0.97, 0.04, "Validation:\n$R^2$=0.8164\nRMSE=73.4907\nMAE=56.2842\n\nTrain:\n$R^2$=0.9195\nRMSE=46.5629\nMAE=36.2757",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=7.5,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#FFF3D6", edgecolor="#999999"))

# (b) SHAP overview: bars + beeswarm, dual x axes
ax = axes[0, 1]
feats = ["SRAD", "PRE", "TEM", "VPD", "HFP", "DEM", "SM", "SLOPE"]
imp = np.array([0.175, 0.115, 0.085, 0.075, 0.062, 0.048, 0.036, 0.024])
ypos = np.arange(len(feats))[::-1]
ax2 = ax.twiny()
ax2.barh(ypos, imp, height=0.62, color=s["bar"], zorder=1)
ax2.set_xlim(0, 0.20); ax2.set_xlabel("Mean (|SHAP| value)", fontweight="bold")
ax2.tick_params(labelsize=9)
for i, f in enumerate(feats):
    v = rng.normal(0, imp[i] * 2.6, 260)
    fv = np.clip(0.5 + v / (imp[i] * 7), 0, 1)
    ax.scatter(v, np.full_like(v, ypos[i]) + rng.normal(0, 0.10, len(v)),
               s=6, c=fv, cmap=cmap, vmin=0, vmax=1, alpha=0.8, linewidths=0, zorder=3)
ax.set_yticks(ypos, feats, fontweight="bold"); ax.set_xlim(-1.55, 1.65)
ax.set_xlabel("SHAP value (impact on model output)")
ax.set_title("(b) Trigger thresholds", loc="left")
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False); ax2.spines[sp].set_visible(False)
sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 1))
cb = fig.colorbar(sm, ax=ax, fraction=0.045, pad=0.02, ticks=[0, 1])
cb.ax.set_yticklabels(["Low", "High"]); cb.set_label("Feature value", fontweight="bold")

# (c) single-feature dependence
ax = axes[1, 0]
x = rng.normal(0, 1.1, 420)
y = 90 / (1 + np.exp(-x * 1.6)) - 45 + rng.normal(0, 7, len(x))
ax.hist(x, bins=34, color="#C9B8E8", alpha=0.85, zorder=1, label="Distribution")
ax.set_ylabel("Distribution")
axb = ax.twinx()
axb.scatter(x, y, s=13, c="#2B2D9E", alpha=0.85, label="Sample", linewidths=0)
xs = np.linspace(-3, 3, 120)
ys = 90 / (1 + np.exp(-xs * 1.6)) - 45
axb.plot(xs, ys, color="#9D02D7", lw=1.8, label="LOWESS Fit")
axb.fill_between(xs, ys - 6, ys + 6, color="grey", alpha=0.18, label="95% CI")
axb.axhline(0, color="black", ls="--", lw=0.9)
axb.axvline(-0.11, color="black", ls="--", lw=0.9)
axb.text(-0.11, 118, "-0.11", ha="center", color="white", fontweight="bold", fontsize=10,
         bbox=dict(boxstyle="square,pad=0.3", facecolor="black", edgecolor="none"))
axb.set_ylabel("SHAP value"); axb.set_ylim(-125, 135)
ax.set_xlabel("PRE")
ax.text(0.02, 0.98, "(c)", transform=ax.transAxes, fontweight="bold", fontsize=11, va="top", bbox=dict(fc="white", ec="none", pad=1.2))
h1, l1 = axb.get_legend_handles_labels(); h2, l2 = ax.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, frameon=True, fontsize=8.5, loc="lower right")

# (d) interaction bubble matrix (upper triangle)
ax = axes[1, 1]
names = ["SLOPE", "PRE", "LST", "MAOC", "GST", "NOC", "ST", "TEM", "POC", "PH"]
n = len(names)
M = np.abs(rng.normal(0, 1, (n, n))) * np.exp(-np.add.outer(np.arange(n), np.arange(n)) * 0.55)
M[0, 1] = M[0, 2] = 7.0; M[1, 2] = 4.6
for i in range(n):
    for j in range(n):
        if j <= i:
            continue
        ax.scatter(j, i, s=10 + M[i, j] * 22, c=[M[i, j]], cmap=cmap,
                   vmin=0, vmax=7.2, edgecolors="black", linewidths=0.6)
ax.set_xticks(range(n), names, rotation=45, ha="left", fontweight="bold", fontsize=7.5)
ax.set_yticks(range(n), names, fontweight="bold", fontsize=7.5)
ax.invert_yaxis(); ax.grid(True, ls=":", lw=0.6)
ax.set_ylabel("Driving factors")
ax.text(0.02, 0.98, "(d)", transform=ax.transAxes, fontweight="bold", fontsize=11, va="top", bbox=dict(fc="white", ec="none", pad=1.2))
for k, v in enumerate([7.061, 4.707, 2.354, 0.0]):
    ax.scatter(0.2, 6.1 + k * 0.95, s=10 + v * 22, facecolors="none", edgecolors="black", linewidths=0.7)
    ax.text(0.85, 6.1 + k * 0.95, f"{v:.3f}", va="center", fontsize=8.5)
ax.text(0.1, 5.35, "Mean |SHAP interaction|", fontsize=7.5, fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.5))

fig.text(0.99, 0.005, "示例数据，仅演示风格", ha="right", fontsize=9, color="#C5504B",
         fontfamily="Noto Sans CJK JP")
fig.tight_layout(rect=[0, 0.015, 1, 1])
save_figure(fig,"/home/hatch/workspace/custom-skills/paper_figure/assets/journal_style_demo")
print("saved")
