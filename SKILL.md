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

## LST validation figure set (learned 2026-12-31)

Third reference, five figures the user supplied from a Heihe River Basin
FY-4A/FY-4B LST validation paper. This is the template set for the user's
own LST papers A/B: study-area map, workflow, per-station validation
scatter, before/after correction maps, grouped error boxplots. Serif type,
closed frames, panel letters below panels as "(a) SDQ" for station grids
and above panels "(a) Before Correction" for map triplets.

- **Study-area dual map**: two panels, identical extent/graticule
  (lon/lat labels on outer edges only), left = land-cover classes, right =
  DEM hillshade-style ramp. Red dots = in-situ sites on both, one shared
  symbol in each legend. North arrow top-left inside frame, segmented
  scale bar bottom-right inside frame, legends lower-left over the emptiest
  corner (still keep the user's no-cover rule: if the corner has data,
  move the legend out). DEM legend = vertical gradient strip labelled
  only High/Low with values. Caption states left/right content.
- **Workflow diagram (colour-coded boxes)**: alternative to STEP bands when
  data sources matter. Rounded boxes, colour = data role throughout:
  blue = in-situ, orange = satellite product, grey = ancillary, green
  dashed rounded container = preprocessing stage. Box title bold on a
  tinted header strip, contents as short lines separated by thin rules.
  Solid arrows = data flow, dashed arrows labelled "compare" = validation
  pairing. Split into parallel branches (direct vs cross-validation) with
  matching branch colours. `FLOW_BOXES` in the style module.
- **Per-station validation scatter grid**: one panel per station (3–4
  columns), shared axis limits across all panels (e.g. 240–340 K both
  axes), Day = red points, Night = blue points, small markers, alpha so
  density reads. Black solid 1:1 line plus per-group fit lines in group
  colours. Metrics as plain text blocks, no box: top-left "Day|Night"
  two-column RMSE / r / MAE / Bias / N, bottom-right "Overall:" same
  metrics. Station code as panel label "(a) SDQ" centred below. Axis
  labels only on outer panels ("in-situ LST (K)" bottom, product name
  left). `DAY_NIGHT` colours.
- **Before/after correction map triplet**: (a) error before, (b) error
  after, (c) Δerror (after − before). (a)(b) share one sequential ramp
  and limits (RMSE 0–6 K blue→red) with a single shared horizontal
  colourbar under the pair; "mean RMSE: x.xK" printed under each map.
  (c) diverging ramp centred on 0 (ΔRMSE −3…3 K), green = improvement,
  purple = degradation, own colourbar. No graticule/north arrow on these
  result maps — basin outline only, whitespace background. Repeat the
  triplet per stratum (day/night) as separate figures, same limits.
- **Grouped error boxplots**: x = land-cover type, paired boxes per group
  (before = pale fill, after = saturated fill; or day plain / night
  hatched "///"), red dot = mean inside each box, light horizontal
  gridlines, legend top-left inside panel naming left/right box meaning.
  Third panel = ΔRMSE boxes with dashed zero line. Panel titles below:
  "(a) Day: Before & After Correction". Whisker caps short, outliers as
  small grey dots. `LANDCOVER_BOX` fills.

## DL downscaling / reconstruction set (learned 2026-12-31)

Fourth reference, twelve figures the user supplied (LST downscaling
MGSR-Net-style, FFC-GAN reconstruction, global site-selection maps).
Same serif/closed-frame grammar; the new content is architecture
diagrams, method-comparison grids, and global site maps.

- **Network architecture diagram**: left-to-right module columns, each
  module a tinted rounded container with bold acronym title + full name
  subtitle (CRAF / MSPFE / EGSA / RRG ×5 / Output Head), colour = module
  role (`ARCH_MODULES`). Inside: small white operation boxes stacked
  (Conv 3×3 + GN + GELU), ⊕ residual-add circles, feature-map cuboids
  (isometric stack glyph) labelled F_hr / F_craf / F_deep under each
  stage. Inputs as lettered badges (A = LR LST, B = HR auxiliary
  factors with channel chips NDVI/DEM/LC one-hot). Long skip connection
  drawn as a thin line over the top from input to output ⊕. GAN variant:
  multimodal input stack as a labelled layer list with channel counts,
  Encoder → residual blocks (×N, ellipsis) → Decoder with tensor sizes
  under each stage, discriminator as shrinking slab stack, inset box
  expanding one block's internals.
- **Aggregated scatter comparison**: like the per-station grid but one
  panel per METHOD, each panel a single method colour (`METHOD_COLOURS`,
  fixed order across the paper), dense tiny points, grey dashed 1:1,
  metrics text top-left (RMSE/MAE/R²/Bias), figure title centred above
  ("Aggregated Scatter Comparison"), panel letters below. Shared limits.
- **Downscaling map comparison grid**: 2×4 same-extent result maps, one
  per method, identical colour limits, slim vertical colourbar right of
  EACH panel (label rotated, shared wording), date in figure title
  ("500 m LST Downscaling Comparison (2019-11-14)"), panel letters
  below, no graticule — outline only.
- **Stratified grouped bars**: x = strata (land-cover type with IGBP
  code), grouped bars per method in method colours, black error bars
  (state SD/SE in caption), legend in 4 columns inside top, y from 0,
  x labels rotated ~20°. Title states the stratification.
- **SHAP bar + beeswarm combo**: 2×2 — top row mean-|SHAP| horizontal
  bars (single blue `SHAP_BAR`, value axis labelled mean(|SHAP value|)),
  bottom row beeswarm summary (pink high / blue low, slim colourbar
  "Feature value" High→Low); columns = two models (RF vs XGB) sharing
  feature order per column, feature names left. Cleaner/minimal variant
  of the journal SHAP overview: no background bars, no frame top/right.
- **Quantile boxplots**: x = All pixels + Q1–Q4 strata separated by a
  dashed vertical line after "All", grouped boxes per configuration/
  method in pastel method colours, legend top with config definitions
  (C = 13/18/21). Two-panel variant (study area vs independent region)
  shares y; log-scale RMSE axis when spread demands it — say so in the
  caption. Outliers as small open circles in group colour.
- **Global site-distribution maps**: world land-cover base (IGBP classes,
  legend in 4 columns BELOW the map, never over ocean data), sites as
  dark dots/stars; graticule labels outside frame (150°W…180°, 90°N…).
  Variants: (a) inset zoom panel with red dashed extent boxes A–D on the
  world map + leader lines; (b) Köppen climate base (`KOPPEN` fills,
  legend inside empty ocean corner); (c) regional panels (N America /
  Europe / E Asia / Australia) with symbol+colour coding of a categorical
  site attribute (season combination, support scale), legend below in
  4 columns, coastlines only, no fill. Directly reusable for the user's
  ten-product support-domain site maps.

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

## Hard QA checklist: no overlap, no engineering look (added 2026-12-31)

Every figure must pass ALL of these before delivery. Render, open the
image, and check item by item; a single failure = fix and re-render.
Never send a figure hoping the user will spot the problem.

### Anti-overlap (hard failures)
- [ ] No text touches another text, a line, a marker, or the frame edge.
      Minimum clear gap ≈ half the font size on every side.
- [ ] No label is clipped by the figure boundary or panel edge
      (check the rightmost/topmost labels first — they clip most).
- [ ] Legend covers zero data points, lines, or map features; if the
      only empty corner is too small, move the legend outside the axes.
- [ ] Annotations/metrics blocks sit in genuinely empty space and do
      not sit on top of the data cloud, fit line, or colourbar.
- [ ] Tick labels do not collide with each other or with axis labels;
      rotate or thin ticks instead of shrinking below 8 pt.
- [ ] Panel titles, suptitle, and panel letters (a)(b) do not overlap
      axes content; reserve layout space (gridspec/wspace/hspace)
      before plotting, not after.
- [ ] Colourbar label and tick labels clear of neighbouring panels.
- [ ] Error bars / CI whiskers do not cross value labels; offset the
      label beyond the whisker cap.
- [ ] Map legends, north arrow, and scale bar cover no data; graticule
      labels stay outside the frame.

### Anti-engineering-look (hard failures)
- [ ] No default matplotlib look: no default blue/orange cycle left
      unexamined, no default font sizes, no "Figure 1" window titles.
- [ ] No raw variable names on axes (no `rmse_day`, `sre_abs`); every
      axis has a human label + unit, e.g. "RMSE (K)".
- [ ] No excessive decimals: metrics to 2–3 significant decimals max,
      percentages to 0.1%, consistent across the whole figure.
- [ ] No internal codes/jargon visible: no task IDs, stage codes
      (D17/D19), file names, or pipeline terms in the figure.
- [ ] One palette, one font family, one line-width hierarchy across
      all panels and across figures in the same paper.
- [ ] Gridlines only where they aid reading, faint and behind data;
      no chartjunk, no 3D, no drop shadows, no gradient fills.
- [ ] Synthetic/demo data labelled as such on the figure; real
      numbers traceable to the frozen table, unverified = 待核实.
- [ ] Final size set before plotting (single ≈85 mm / double ≈170 mm,
      300 dpi); fonts ≥7.5 pt at final size or split the figure.

### Academic-cleanliness red line (hard rule, 2026-12-31)

Every label printed on a figure must be a natural academic phrase.
**Forbidden on the figure**: code field names, internal status codes,
pipe-joined fields — e.g. `strictly_rankable = False`, `D17 = NO_GO`,
`All-Seasons | Pooled | Day`. No underscore variable names, no
`= True/False` boolean assignments, no `|` field concatenation, no
Gate/NO_GO internal codes. Rewrite as prose: "Not rankable",
"All seasons, daytime".

### Forest-plot / error-bar label rule (hard rule, 2026-12-31)

When positive and negative values share an axis with a zero reference
line, numeric labels go in **one right-aligned column in the reserved
right margin**, never floating beside each error-bar tip (a negative
value's label then crosses x = 0 and invites sign misreading, and
labels hugging the zero line become illegible). Reserve the margin in
the axis limits before plotting. Zero/empty bars are labelled
explicitly ("0%" or "n = 0"), never left blank.

### Six-item sign-off checklist (every figure, in order)

- [ ] No code-style labels: no `_` variable names, no `|` joins, no
      internal Gate/NO_GO codes, no boolean assignments.
- [ ] Legend covers zero data points/lines/bars.
- [ ] Numeric labels never press on a reference line or cross the
      zero line in a way that invites sign misreading (forest rule).
- [ ] Zero values / empty bars carry an explicit "0%" or "n = 0".
- [ ] Panel letters (a)(b) placement consistent with the whole paper.
- [ ] At true print size (single 85 mm / double 170 mm) the smallest
      font is ≥7 pt and stays sharp (use `get_figsize` + `save_figure`).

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
