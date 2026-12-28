# Paper Figure

Reference style the user picked on 2026-12-28: the Wuhan LST paper's
three-stage workflow figure (MDPI Land 2026, 16(1):66, hero image in the
2026-12-27 feed unit). Dense but readable: horizontal STEP bands, each band
holding 2–3 titled mini-panels (small maps, correlation heatmap, SHAP
beeswarm, nonlinear response curves), one palette throughout.

## Decide the figure type first

- **Workflow / technical-route diagram**: 2–4 horizontal STEP bands. Each
  band has a solid dark-blue header bar (`STEP n  Title` in white bold) and
  2–3 white panels under it, each panel with its own small bold title.
  Arrows between panels only where flow actually moves; no decorative arrows.
- **Statistical results figure**: a grid of panels sharing axes limits,
  palette and legend, panel letters (a)(b)(c) top-left inside each panel.
- **Map figure**: hand off to the `map_figure` skill (basemap, legend band,
  north arrow, scale bar). A small locator map inside a workflow band still
  follows those rules at mini size.

## Style constants (do not reinvent per figure)

Start from `assets/paper_fig_style.py` in this skill folder; import it and
call `apply_style()` before plotting.

- Palette: deep blue `#1F4E79` (headers, primary series), steel blue
  `#2E75B6`, sky `#9DC3E6`, warm accent orange `#ED7D31`, muted red
  `#C5504B`, grey `#595959` for secondary text. Diverging heatmaps use
  blue–white–red centred on zero; sequential maps use a single-hue ramp.
- One colour means one thing across the whole figure and across figures in
  the same paper. Categories (e.g. Water / Built / Vegetation / Human) get
  fixed colours with a small colour chip in lists, as in the reference.
- Type: Noto Sans CJK SC for Chinese, DejaVu Sans / Arial for Latin and
  numbers. Panel titles bold ~10 pt at final size, axis labels 9 pt, ticks
  8 pt, annotations never below 7.5 pt at final size. If text would go
  smaller, split the figure instead of shrinking.
- White panel background, thin light-grey panel border (`#BFBFBF`, 0.8 pt),
  light dotted gridlines only where they help reading values. No chartjunk:
  no 3D, no drop shadows, no gradient fills.
- Final size first: single column ≈ 85 mm, double column ≈ 170 mm wide;
  render PNG at 300 dpi (or PDF/SVG vector when the venue allows) at that
  exact width so fonts land at the sizes above.

## Journal statistical style (learned 2026-12-28)

Second reference the user pointed to: WeChat account 「python+遥感学习日志」
article 《期刊图片复现|Python回归分析全流程深度解析》 (2026-06-27,
https://mp.weixin.qq.com/s/1pABqiQxT2WQpRLlWemi0g), reproducing XGBoost +
TreeSHAP journal figures in matplotlib. Use this variant for English-language
statistical panels; keep the STEP-band style above for workflow diagrams and
Chinese reports. Do not copy its watermark, decorative templates, or missing
captions — those are for social-media posts, not papers.

- Type: serif (Times New Roman look; on this VM use Noto Serif CJK for Latin
  too, or DejaVu Serif), axis titles bold, tick labels bold, panel letters
  (a)(b) bold inside the top-left of each panel.
- Axes: white background, closed black frame ~1.2 pt, ticks pointing in,
  short and thick; no grid except faint dotted grid in bubble matrices.
  SHAP overview drops the top/right spines.
- Colour schemes are swappable as a set: one figure type, several complete
  palettes (blue–red, purple, teal–red, orange, green, pink–teal,
  olive–purple, black–grey). Offer 2–3 scheme variants side by side when
  the user has not fixed colours, then lock one for the whole paper.
  `SCHEMES` in `assets/paper_fig_style.py` holds the sets.
- Bivariate encoding always pairs a diverging colour ramp with a slim
  vertical colourbar labelled Low → High (or the variable name).

### Recipes for the five chart types

- **Regression fit**: actual vs predicted scatter, train = circles,
  validation = triangles in a contrasting colour, black dashed 1:1 line,
  equal axis limits; metrics box (rounded, pale fill) in the empty corner
  listing Validation then Train R²/RMSE/MAE; legend Train/Validation/1:1.
- **SHAP importance overview**: features ranked top-down by mean |SHAP|;
  background horizontal bars (pale blue) on a top axis "Mean (|SHAP|)
  value", foreground beeswarm on the bottom axis "SHAP value (impact on
  model output)", points coloured by feature value blue (low) → red
  (high) with a right colourbar "Feature value". Two targets = two panels
  sharing the feature order.
- **Single-feature dependence (small multiples)**: 3×3 grid (a)–(i), one
  feature per panel, feature name as x-label. Dual y-axes: left
  "Distribution" pale histogram bars behind, right "SHAP value" scatter +
  LOWESS line + 95% CI band + horizontal dashed zero line. Threshold =
  vertical dashed line with the value in white bold on a small black box
  at the top. Legend in every panel: Sample / LOWESS Fit / 95% CI /
  Distribution. Only mark a threshold the analysis actually estimated.
- **Interaction-strength bubble matrix**: upper triangle only, bubble size
  AND colour both encode mean |SHAP interaction|, black bubble edge,
  dotted grid, x labels rotated ~45°, inset legend bottom-left combining
  the colourbar and bubble-size scale with numeric anchors.
- **Two-feature interaction dependence**: 3×3 grid of the top interaction
  pairs; grey distribution bars behind, scatter coloured by the second
  feature (diverging ramp + its own slim colourbar per panel), two LOWESS
  lines split at the second feature's median (high vs low group).

- **Two-feature interaction dependence**: 3×3 grid of the top interaction
  pairs; grey distribution bars behind, scatter coloured by the second
  feature (diverging ramp + its own slim colourbar per panel), two LOWESS
  lines split at the second feature's median (high vs low group).

### More chart types from the same account (learned 2026-12-28)

Surveyed the account's other reproduction articles via Sogou WeChat search
(the account page itself is not reachable from web). Five more types, same
journal style, pastel-leaning palettes:

- **Spatial distribution small multiples** （遥感影像空间分布图， 2026-03-08):
  2×2 raster maps of one study area under different groups/scenarios.
  Discrete 5-class diverging ramp teal `#00A08A` → pale `#9BD8C9` →
  off-white `#FDFDF5` → pink `#FFB3B9` → `#FF6B7A`, BoundaryNorm bins,
  `imshow(interpolation="nearest")` to keep pixel blocks, grey admin
  boundaries overlaid, dashed rounded title pill above each panel
  "(a) Children", north arrow + 0–10 km scale bar, class legend instead of
  a colourbar. Their legend sits inside the map frame over empty space;
  keep the user's rule — place it only where it covers no data, else move
  it to its own band (see map_figure).
- **Dual-colour filled time series** （分区域指数双色填充时序图， 2026-01-28):
  2×4 small multiples sharing the Year axis, one legend under the whole
  figure. Two groups: solid 10-year centred moving-average lines
  (urban red / rural dark blue) + same-colour dashed raw annual values at
  alpha 0.3; `fill_between` the two smoothed lines, coloured by period
  (baseline pale blue `#ADD8E6`, recent pale orange `#FFE4B5`, alpha 0.5)
  split at a grey dashed year line; orange "Delta: x" tag top-left of each
  panel = change in the group gap between periods. The filled area IS the
  effect size — use when comparing two regions/groups over time.
- **Sankey / alluvial** （高颜值桑基图， 2026-09-22): stage columns left to
  right, node bars + Bézier flow bands, band width = share, same category
  same colour at partial alpha so crossings read; pastel set
  `#9C98C8/#F09A99/#F8C89A` or colourblind-safe
  `#009E73/#56B4E9/#E69F00`; stage names above columns, categories in a
  legend below, no numbers on the bands.
- **Ring radar** （环带雷达图， 2026-10-23): polar layout, outer sector ring
  groups the indicators, inner radar polygon/ring bars, centre left white
  for title/legend, indicator names tangential (bottom half rotated 180°
  so text is never upside down), pale sector fills with darker edges,
  light concentric grid, few radial ticks.
- **Grouped circular bar** （多区域分组环形柱状图， 2026-08-21): one big
  circle per scenario, sectors = regions/groups with pale pastel sector
  backgrounds, 3 radial bars per sector in fixed group colours
  `#57C4AD/#FCA5B2/#978AC2`, white centre disc with the scenario name,
  dashed concentric arcs as grid, legend in 3 columns below; compare by
  arc length, do not label every bar.
- Also in the catalogue, not yet studied: raincloud plots （云雨图， several
  variants), hexbin scatter fit, grouped linear fit with marginal
  distributions, spatiotemporal matrix bubble. Ask before spending time
  learning one; the recipes above cover the common paper cases.

## Build the panels

- Correlation / multicollinearity: heatmap with the numeric value printed in
  each cell, diverging scale fixed to −1…1, colourbar labelled.
- Importance / SHAP: horizontal beeswarm or bar sorted by mean |SHAP|,
  colour = feature value (blue low → red high), zero line drawn.
- Nonlinear response: one mini-panel per key predictor, partial-dependence
  or SHAP dependence curve with a rug/histogram of data density; mark
  thresholds only when the analysis actually estimated them.
- Scale curves: metric vs scale on shared y-limits across products, one line
  per product in its fixed colour, uncertainty as a translucent band, never
  as error bars that hide the line.
- Sample flow: boxes with counts at each exclusion step, counts reconciled so
  inflow − exclusions = outflow; show the arithmetic, do not just list Ns.
- Every number printed on the figure comes from the analysis output or the
  frozen main table, never from memory. Unverified numbers are marked
  待核实 on the draft or left as a visible placeholder, never silently
  invented. Synthetic demo data must be labelled 示例数据 on the figure.

## Assemble and check

- Lay out bands and panels with reserved space for titles and legends before
  plotting, so nothing has to cover data later. Legends sit in their own
  strip or empty corner; a legend covering data is a defect, same rule as
  map figures.
- Keep panel titles short noun phrases; the caption carries the explanation.
- Open the rendered image with `muse.read` and look at it before sending,
  every time: no clipped labels, no missing-glyph boxes, no overlapping
  text, colours distinguishable at final size, headline numbers matching
  the source.
- Fix what the check finds and re-render; do not send a draft for the user
  to spot problems in.

## Deliver

- Attach the image in the reply, state final size and dpi, and keep the
  plotting script plus input data beside the figure so a correction is a
  rerun, not a redraw.
- When the user criticises in a short phrase ("不好看", "图例遮挡了"), treat
  it as the change instruction, apply it across the whole figure, and send
  the new version for confirmation. Show one preview and get a nod before
  producing a whole set in a new variant of the style.
- Reuse the same palette, fonts and panel grammar for every figure in the
  same paper so the set reads as one series.

## Available connectors

- Use `muse.connector_search` to find other connectors and
  `muse.skill_search` to find related skills (map_figure for maps).

## Alternatives for better results

- For a graphical abstract, reuse the workflow bands but drop axis detail:
  bigger titles, fewer ticks, one takeaway number per band.
- Export a vector PDF alongside the PNG when the figure goes into a journal
  submission; keep the PNG for Word drafts and chat preview.
