# paper-figure-skill

论文图表 skill：一套可复用的版式与配色标准，让 AI 助手（Muse）按固定风格出论文图。

## 包含什么

- `SKILL.md` — 十种图型的配方与版式标准：
  - STEP 三段式技术路线图（深蓝横幅 + 白底小面板）
  - 期刊统计图：回归拟合、SHAP 重要性总览、单特征依赖小多图、交互强度气泡矩阵、双特征交互依赖
  - 空间分布小多图、双色填充时序图、桑基/冲积图、环带雷达图、分组环形柱状图
- `skill.yaml` — 技能描述（Muse custom skill 格式）
- `assets/paper_fig_style.py` — matplotlib 样式模块：固定配色、8 套可换配色方案、STEP 横幅与面板函数、期刊风（衬线加粗）开关
- `assets/make_demo.py` / `assets/make_journal_demo.py` — 演示图生成脚本

## 风格来源

- STEP 技术路线图：武汉地表温度研究（MDPI Land 2026, 16(1):66）的三段式配图
- 期刊统计图：公众号「python+遥感学习日志」的期刊图片复现系列

地图图件（底图、图例不压图、指北针、比例尺）不在本 skill 范围内，另有 map_figure skill。

## 使用

把本仓库放进 Muse 的 `~/workspace/custom-skills/paper_figure/` 即可；或直接在 Python 里：

```python
import sys
sys.path.insert(0, "assets")
from paper_fig_style import apply_style, apply_journal_style, SCHEMES, step_band, panel
apply_style()          # STEP / 中文报告风
# apply_journal_style()  # 英文期刊统计图风
```

## 演示图

STEP 三段式技术路线图（示例数据）：

![STEP 三段式演示](assets/style_demo.png)

期刊统计图版式（示例数据）：

![期刊统计图演示](assets/journal_style_demo.png)

LST 验证图组（逐站散点 + 分组箱线，示例数据）：

![LST 验证图演示](assets/lst_style_demo.png)

深度学习降尺度图组（聚合散点 + 分层柱状 + SHAP，示例数据）：

![DL 降尺度图演示](assets/dl_style_demo.png)

全球站点分布图（示例数据）：

![全球站点分布演示](assets/global_sites_demo.png)
