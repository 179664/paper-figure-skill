import sys, numpy as np
sys.path.insert(0, "/home/hatch/workspace/custom-skills/paper_figure/assets")
from paper_fig_style import apply_style, COLORS, CATEGORY_COLORS, PRODUCT_COLORS, step_band, panel, get_figsize, save_figure
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

apply_style()
rng = np.random.default_rng(7)
fig = plt.figure(figsize=get_figsize(2,0.72))  # ~170mm wide at final, demo rendered larger

# STEP 1
r = step_band(fig, [0.02, 0.70, 0.96, 0.28], 1, "数据准备与支持域构建（示例）")
ax = panel(fig, [r[0], r[1], 0.30, r[3]], "产品与类别体系")
ax.axis("off")
items = [("Water", "WCR  WCAI"), ("Built", "BSI  BCR"), ("Vegetation", "VCR  NDVI"), ("Human", "NTL  POP")]
for i, (k, v) in enumerate(items):
    y = 0.82 - i * 0.22
    ax.add_patch(plt.Rectangle((0.03, y - 0.07), 0.05, 0.13, transform=ax.transAxes,
                               facecolor=CATEGORY_COLORS[k], edgecolor="none"))
    ax.text(0.11, y, k, transform=ax.transAxes, fontsize=9, fontweight="bold", va="center")
    ax.text(0.48, y, v, transform=ax.transAxes, fontsize=9, va="center", color=COLORS["grey"])

ax = panel(fig, [0.345, r[1], 0.30, r[3]], "预测变量相关性")
labels = ["WCR", "BSI", "NDVI", "NTL", "POP"]
m = np.array([[1, -.62, .41, -.18, -.25], [-.62, 1, -.55, .47, .52],
              [.41, -.55, 1, -.21, -.30], [-.18, .47, -.21, 1, .68],
              [-.25, .52, -.30, .68, 1]])
cmap = LinearSegmentedColormap.from_list("bwr2", ["#2E75B6", "white", "#C5504B"])
ax.imshow(m, cmap=cmap, vmin=-1, vmax=1)
ax.set_xticks(range(5), labels, fontsize=7, rotation=30, ha="left"); ax.set_yticks(range(5), labels, fontsize=7); ax.xaxis.set_ticks_position("top"); ax.xaxis.set_label_position("top")
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{m[i,j]:.2f}", ha="center", va="center", fontsize=6.2,
                color="white" if abs(m[i, j]) > 0.6 else "#333333")

ax = panel(fig, [0.67, r[1], 0.31, r[3]], "样本流（计数可对账）")
ax.axis("off")
steps = [("候选站日", "6,427"), ("QA 筛除 −812", "5,615"), ("云掩膜 −403", "5,212"), ("入模样本", "5,212")]
for i, (t, n) in enumerate(steps):
    y = 0.86 - i * 0.24
    ax.add_patch(plt.Rectangle((0.08, y - 0.09), 0.84, 0.17, transform=ax.transAxes,
                               facecolor="#DEEBF7" if i < 3 else COLORS["sky"],
                               edgecolor=COLORS["steel_blue"], linewidth=0.8))
    ax.text(0.5, y, f"{t}   {n}", transform=ax.transAxes, ha="center", va="center", fontsize=9)

# STEP 2
r = step_band(fig, [0.02, 0.37, 0.96, 0.30], 2, "多尺度评价与不确定度（示例）")
ax = panel(fig, [r[0]+0.04, r[1]+0.01, 0.43, r[3]-0.02], "RMSE 随聚合尺度变化")
scales = [1, 3, 5, 10]
for k in range(4):
    base = 2.6 - 0.18 * k + rng.normal(0, 0.05, 4).cumsum()
    y = base - 0.12 * np.log2(scales)
    ax.plot(scales, y, marker="o", ms=4, lw=1.6, color=PRODUCT_COLORS[k], label=f"产品 {chr(65+k)}")
    ax.fill_between(scales, y - 0.12, y + 0.12, color=PRODUCT_COLORS[k], alpha=0.15)
ax.set_xscale("log"); ax.set_xticks(scales, ["1 km", "3 km", "5 km", "10 km"])
ax.set_ylabel("RMSE (K)"); ax.grid(True, axis="y"); ax.legend(frameon=False, ncol=2, loc="lower left", fontsize=7.5)

ax = panel(fig, [0.575, r[1]+0.01, 0.405, r[3]-0.02], "变量重要性（SHAP 风格）")
feats = ["水覆盖率", "建成强度", "NDVI", "夜间灯光", "人口密度"]
for i, f in enumerate(feats):
    vals = rng.normal(0, 0.55 - i * 0.08, 220)
    ax.scatter(vals, np.full_like(vals, len(feats) - 1 - i) + rng.normal(0, 0.09, len(vals)),
               s=5, c=vals, cmap=LinearSegmentedColormap.from_list("br", ["#2E75B6", "#C5504B"]),
               vmin=-1.2, vmax=1.2, alpha=0.75, linewidths=0)
ax.axvline(0, color=COLORS["grey"], lw=0.9)
ax.set_yticks(range(5), feats[::-1]); ax.set_xlabel("SHAP 值"); ax.grid(True, axis="x")

# STEP 3
r = step_band(fig, [0.02, 0.04, 0.96, 0.30], 3, "稳定性与非线性响应（示例）")
ax = panel(fig, [r[0]+0.04, r[1]+0.015, 0.43, r[3]-0.03], "跨观测贡献稳定性")
obs = np.arange(1, 6)
for k, name in enumerate(["水覆盖率", "建成强度", "NDVI"]):
    y = [0.42, 0.30, 0.18][k] + rng.normal(0, 0.015, 5)
    ax.plot(obs, y, marker="s", ms=4, lw=1.6, color=PRODUCT_COLORS[k], label=name)
ax.set_xticks(obs, [f"观测{i}" for i in obs]); ax.set_ylabel("平均 |SHAP|")
ax.grid(True, axis="y"); ax.legend(frameon=False, ncol=3, fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5,1.0))

ax = panel(fig, [0.565, r[1]+0.015, 0.415, r[3]-0.03], "非线性响应：水覆盖率")
x = np.linspace(0, 0.6, 100)
y = -2.2 / (1 + np.exp(-(x - 0.22) * 18)) + 0.4
ax.plot(x, y, lw=1.8, color=COLORS["steel_blue"])
ax.fill_between(x, y - 0.15, y + 0.15, color=COLORS["steel_blue"], alpha=0.15)
ax.axhline(0, color=COLORS["grey"], lw=0.9)
ax.set_xlabel("水覆盖率"); ax.set_ylabel("SHAP 值 (K)"); ax.grid(True, axis="y")

fig.text(0.98, 0.005, "示例数据，仅演示风格", ha="right", fontsize=8, color=COLORS["red"])
save_figure(fig,"/home/hatch/workspace/custom-skills/paper_figure/assets/style_demo")
print("saved")
