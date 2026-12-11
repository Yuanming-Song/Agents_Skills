---
name: project-plotting
description: Settled plotting and deck-figure style for the constant-pH project (PMF, convergence, benchmark/speed, titration, λ traces, pH-REX replica plots, pKa-error, leftover landscape, RDF). Use before making ANY plot, figure, or deck slide for this project, and before briefing a deck/plot subagent.
---

# Project plotting (constant-pH)

Read this before every plot. The user has corrected each rule at least once; 72 of the 130 rules in
`user_corrections.md` (same folder, with verbatim quotes and dates) were corrected repeatedly. When a plot type
below names a template script, COPY that script's layout; do not invent a new style.
Root R = /share/crsp/lab/chenl72/yuanmis1/constant_pH. Make plots via sbatch (standard, chenl72_lab), never on the session node.

## Always (all plot types)
- Look at earlier decks/plots of the same kind first and match them ("did you even look at earlier results and see how we analyzed them??").
- Plots, not tables; never paste tables of numbers in chat. Send the plot itself (SendUserFile) or the deck link.
- Linear axes by default; log only when asked; on log axes plain-number ticks (1, 10, 100). Never log y on ACF/bounded quantities.
- y range = range of interest; outliers do not set it; compared panels share the same y range and aligned x range.
- Every axis labelled with units (kcal/mol, ps/ns; never steps or hours); enough ticks to read values; pKa axes ticks every 0.5.
- Raw data, no smoothing/running averages unless asked; plot only points with data (leave gaps). Never write
  "no smoothing" in captions/titles; if noise is large, say so and offer smoothing (user 2026-10-29/30).
- Every line/band/marker/error bar defined on the plot or in a ≤3-line key; error bars state their meaning; no bar without one.
  No SE floors/placeholders (user 2026-11-08): where uncertainty is undefined (no state change, single run) draw no bar,
  use an open marker and say so in the key.
- No placeholders ("not computed"); show only existing values. No unnecessary reference lines/bands.
- Legends never cover data (fig.legend above + tight_layout(rect)). Plain names; no internal labels, no file paths.
- Colour: Okabe–Ito, fixed per entity across a deck; colour never duplicates x; colour = method in method comparisons.
  Avoid mixing marker shapes + colours for one variable; draw lines.
- Few panels: ≤2 per figure in the main flow; don't overwhelm with plots; merge redundant ones; split curves >~10 kcal/mol apart.
- Deck text: no interpretation, no quoted numbers, no "x vs y" descriptions; plain noun-phrase titles (no questions).
- Fix every flaw before sending; never report cosmetic mistakes. Fresh reviewer agent checks every PNG for new/restructured decks.
- Decks are slide shows; full deck rules in ~/.claude/agents/deck-builder.md.

## Sub-styles

### Benchmark / GPU speed (also required before every paid run — see hpc-job-management skill)
- Template: R/report/gen/bench_deck.py (r2scan_main.png); instance R/work/dabco_lhs_phrex/bench/plot_bench3.py.
- Left: MD steps/s per GPU vs replicas (windows) per GPU, with a dashed linear-scaling line from 1 replica per GPU type.
- Right: ps/day per replica vs replicas per GPU, with short dashed "if already saturated: r0·N0/N" segments from each point.
- One colour/marker per GPU type (A100 #d55e00 s, A30 #0072b2 o, RTX PRO 6000 #009e73 ^); x ticks 1,2,4,6,8,12; legend on top.
- One line under the plot: cheapest setup, SU for the planned run, SU available (from `sbank balance statement`).
- Always name the GPU type; for r2SCAN slides show xTB as reference when relevant.

### PMF / free-energy landscape A(λ)
- Template: R/report/gen/xtb_pmf.py panel (b), manuscript Fig 1 (keyfigs.py); per-method R/work/imidazole_p2/pmf/pmf_imid_methods.py;
  grouped panels R/work/imidazole_p2/pmf/pmf_ti_ref.py.
- Methylammonium reference with A(0)=0; protonated ends (λ=1) aligned to the reference; symlog y (linthresh ~3, linscale ~2.5,
  ylim −250..2.5); ΔpKa on the right axis (A/1.364); many ticks; no legend text spelling out ΔA or ΔpKa. Never anchor the
  protonated end at 0. User 2026-11-17: "I've asked for this plot multiple times, every time I had to correct you".
- One panel per edge/site; colour = method (TI black solid + band, ABF blue dashed, pH-REX green dotted, methylammonium pink dash-dot).
- Zoom insets where curves bunch (λ near 0/1); add a linear-y companion when steepness matters.

### Convergence
- Forward and reverse on the SAME axes, x = t (ps after the discard): forward (solid) = data 0→t, reverse (dashed) = data t→end
  of each window (so at x = 0 reverse = all-data value and at each x the two split the same data). y = ΔA itself (kcal/mol),
  each estimate drawn as a separate POINT with ±1 SE error bar (5 blocks of the data used: block = t/5 forward,
  (end−t)/5 reverse; state this in the key), NOT connected lines/shaded bands — lines only for dU/dλ vs time
  (user 2026-12-08). Forward filled circles, reverse open squares. Not 'estimate − full value'.
  If per-point error bars clutter the plot (user 2026-12-09: 'impossible to read'), drop them and show the
  uncertainty once: horizontal grey band = all-data value ± 1 SE (state block length).
  Default spacing (user 2026-12-09): forward/reverse points every 10 ps (0→10, 0→20, …; 30→40, 20→40, …), each with its ±1 SE bar.
  x positions: forward at x = t (data 0→t), reverse at x = t (data t→end); no jitter/offsets (user 2026-12-09). Windows of unequal length: mark the
  shortest window's end (dotted) and stop reverse 2 ps before it. Template: /pub/yuanmis1/deck_hbfires/gen/iter/conv_ts.py
  (user-approved 2026-12-07; 'for reverse line, plot from back to front, each point uses t to t_f').
- Reference = longest same-Hamiltonian TI; show the TI's own error vs t first, then pH-REX vs TI. One figure per Hamiltonian.

### pKa error vs molecule / method comparison
- Point plot, x = quantity/molecule, y = computed − experiment, one colour per approach, zero line, error bars ±1 SE (stated).
- Method axes order: TI, pH-REX, ABF; analysed trajectory length under each tick. Data in a JSON the generator reads (append to add).

### Bias quality / Latin-square leftover
- ALL leftover profile figures in a deck share one y range and tick spacing; all leftover bar figures share one y range
  (user 2026-12-07: 'make sure those leftover plots etc all share y scale so it's easy to compare'); extreme curves: clip + mark.
- Order: group by Hamiltonian, never alternate profile/bars: all p2 xTB profiles (imidazole reference first) → one combined xTB
  bars figure → all r2SCAN-3c profiles → one combined r2SCAN-3c bars figure (user 2026-12-07). One Hamiltonian per figure.
  2D fits shown as leftover profiles along the 1D edges.
- Judge a bias by the leftover landscape: A(λ) − bias, end-to-end line removed; bars = highest hill, deepest valley, largest climb vs a
  dotted 2 kT line; profiles per edge (grey = methylammonium bias, orange = methylammonium + Latin-square cubic). Never judge by ΔA/pKa error
  (corners are preserved by construction). Template: /pub/yuanmis1/deck_lhs/gen/make_deck.py; /pub/yuanmis1/deck_hbfires/gen/lhs_leftover.py.

### Titration
- Full curve on one pH axis with both pKa; per-site curves when resolvable; points per pH with defined error bars + fit line;
  expected (long-TI) curve or predicted pKa as dashed lines; no experiment lines when the method is known to be far off.

### λ traces, histograms, 2D
- Plot λ itself (never "progress"); raw points; λ histogram on the shared y axis, bars pointing left, normalised per run, with the
  effective landscape overlaid on the same scale. Two-site runs: 2D λ1–λ2 maps with distinguishable corners.

### pH-REX replica views
- Replica pH vs time: one panel, points per exchange connected by lines, one colour per replica on the pH colour scale, no number labels,
  legend only if ≤8 replicas. Mixing: protonated carried up / deprotonated carried down vs pH − pKa. λ series per pH included.

### Time series per window (dU/dλ)
- Small multiples, one panel per window; raw trace + 1-ps block points; grey band over the discarded part; own y range per panel stated.

### RDF / structure
- One simple panel per site: g(r) of water O around the site, two lines (e.g. QM water vs MM only), x = 2–6 Å, averaged over windows.
  Avoid multi-column grids of Δg(r).

### Molecules / geometry
- Proper molecule renderings with labelled atoms (SAMPL6 labels); show the whole molecule.
