# Plotting / figure / deck rules from user corrections

Source: /pub/yuanmis1/plot_feedback/hits.jsonl (825 user messages matching plot terms, 2026-08-05 to 2026-12-05; extractor extract.py).
Format: rule — "verbatim quote" (date). (repeated) = user corrected the same point more than once.

## 1. Axes and scales

1. Time axis in real simulation time units (ps/ns), never hours, never bare steps or no ticks. (repeated) — "X axis should always be covert to simulation time in real time unit not just step or even without tick mark" (2026-08-11); "plot in MD time instead of step" (2026-09-08)
2. Switch time unit to ns once runs are long. — "since runs are long enough now, time axis should be ns" (2026-10-22)
3. Linear axes by default; log only when asked or clearly needed. (repeated) — "why would you log scale time??" (2026-08-13); "don't default to log scale, numerical first and log if I ask for it" (2026-10-28)
4. When log is used, tick labels are plain numbers, not powers; linear 1–10 then log above is acceptable. (repeated) — "tick mark should not be in log scale. actually try do nomral scale from 1 to 10 then log scale from 10 and on wards" (2026-10-22); "tick label themselves should be numbers" (2026-10-23)
5. Symlog must be explained/sensible; uneven 0–1 vs decade spacing confuses. — "why 0 to 1 so short but -1 to -10 and -10 to -100 same size?" (2026-11-04)
6. Choose y range to show the range of interest; no oversized y axes. (repeated) — "Y axis for result is too big different to see" (2026-08-12); "y axis is unnecessarily large" (2026-08-17); "fix y axis range" (2026-09-03); "dudl axis range not appoporiate" (2026-09-23); "range choice also bad" (2026-11-17)
7. Do not let outliers set the y range. — "try not using the -300 points ... for y axis determination" (2026-09-23)
8. Same y range across panels that are compared. (repeated) — "have same y axis range for all 3 plots" (2026-09-11); "put y axis across 3 plots to same range" (2026-11-03); "plot 2 lwefter over profile at same y scale" (2026-11-06)
9. Time axes of stacked/compared panels aligned and covering the full trajectory. (repeated) — "are x axis of time series in 2 alligned?" (2026-08-13); "Fix all you x axis (time) range" (2026-08-16); "either time axis is all mismatched or you didn't plot the whole thing" (2026-08-20)
10. Every axis labelled, with units; no missing axis labels. (repeated) — "X axis has no label on final plot" (2026-08-15); "there is no x axis label to indicate landscape height still" (2026-08-19)
11. Enough tick marks to read values; add ticks rather than legend text. (repeated) — "where is the tick marks for landscape range I requested?" (2026-08-19); "also add more tick mark on y axis" (2026-09-23); "just use more tick mark so it's easy to read" (2026-10-20)
12. Sensible tick values (no crazy ticks). — "A0 li2024 dudl ticks are crazy" (2026-09-23)
13. Secondary right axis for a derived unit (pKa on right of kcal/mol; kcal on right of pKa; distance on right of energy). (repeated) — "add a nother axis on the right in kcal" (2026-09-03); "pmf plot can add a pka scale on the rhs" (2026-10-20); "distance axis on the right , energy on the left" (2026-09-11)
14. Report shifts as ΔpKa rather than ΔA where pKa is the quantity of interest. — "Plot dpKa instead of da since we care about pka shifts" (2026-08-15)
15. Consistent units across a deck (kcal/mol, not mixed kT). — "residual is weirdly in kT instead of kcal. have some consistency" (2026-09-02); "kcal unit" (2026-08-19)
16. Put the right quantity on y (pKa on y for pKa plots; temperature on y; swap x/y when asked). — "4. should have pKa on y axis" (2026-08-31); "3 switch x y axis" (2026-08-23); "Temp should be y axis" (2026-08-17)
17. Small-magnitude differences must be visible: rethink y treatment for mean-force plots. (repeated) — "Mean force over lambda plot doesn't resolve well think about y axis treatment" (2026-08-12); "deviation in mean force plots are very difficult to spot, any solution?" (2026-08-26)
18. Autocorrelation/lag plots: no log y; check whether log x is appropriate; plot range of interest. (repeated) — "autocorrelation v.s. lag for example, log on y absolute no meaning, think about range of interest" (2026-10-27); "not sure if lag should be in log scale" (2026-10-28)
19. In parameter scans x = the tested parameter, not an outcome such as true pKa. — "x should be the parameters we are testing (e.g. true pKa on x is not good look" (2026-11-06)
20. Frame count axis when relevant ("plot all time in frame instead of ps"). — (2026-09-23)

## 2. Layout and panels

21. Plots over words and tables; avoid tables, replace with plots. (repeated) — "Plots always better than words" (2026-08-11); "table should be a plot" (2026-08-23); "avoid tables. plots are more useful" (2026-10-13); "please avoid tables, use plots when updating" (2026-10-23); "plot, we've done this so many times" (2026-12-05)
22. No empty plots/tables in a deck; verify images render. (repeated) — "all figs are empty" (2026-08-11); "Plots are empty" (2026-08-12); "The plot you sent was empty" (2026-08-17); "lots of empty plots in the deck" (2026-09-11)
23. Do not put curves differing by >~10 kcal/mol on one panel; split per site. (repeated) — "have seperate plots for site 1 & 2" (2026-11-17); "i don't want to see curves differ by 10kcal + on the same plot" (2026-11-17)
24. Combine related curves on one plot instead of one curve per plot. (repeated) — "for landscape put them on one plot not one curve one plot" (2026-08-11); "combine multiple runs into one plot and color differently" (2026-10-22); "put N16 and N9 on one plot" (2026-10-28)
25. Separate panels when overlays make directions unreadable (e.g. 0→1 vs 1→0). — "plot 0->1 and 1->0 on seperate plots, otherwise impossible to see" (2026-10-30)
26. Merge redundant plots; remove uninformative ones; don't overwhelm with plots. (repeated) — "some plots in 4 and 5 are redundent, merge them" (2026-08-19); "there are lots of plots that show no info" (2026-11-03); "don;t overwhel me with plots" (2026-11-28)
27. λ-vs-time traces get a λ histogram on the shared y axis, bars pointing left. (repeated) — "Lambda vs T plot on the left add a histogram ... build histogram on the same axis" (2026-08-12); "histogram that shares thr same y axix for ambda, but bar poingtin to the left" (2026-08-13); "Last lambda vs t plots missing histogram" (2026-08-14)
28. Each histogram normalised to its own max within a simulation. — "I just need easy comparisons within each sim. So each his cap to max fraction" (2026-08-14)
29. Overlay the effective (biased, summed) landscape on every λ histogram, same scale across stacked panels, with labelled axis. (repeated) — "for any instance where you have a histogram of lambda, make sure you overlay the effective landscape" (2026-08-14); "make sure these land scape are on same scale, and on axis label landscape" (2026-08-19)
30. Two-site runs: 2D plots (λ1 vs λ2 scatter / heat map), not two 1D plots. (repeated) — "make a lambda1 vs lambda2 scatter plot" (2026-08-19); "3 should really be a 2D plots tho" (2026-09-08); "I expect to see 2D plots in deck" (2026-09-09); "shouldn't 9 be 2D rather 2 1D plots?" (2026-09-09)
31. Show evolution per cycle (one panel per cycle) when iterating a bias. (repeated) — "would be nice to see how this plot evolve from cycle to cycle" (2026-09-08); "Can you plot the heat map for lambda at each cycle" (2026-11-11)
32. Plot raw data as scatter points so sampling density is visible; draw lines for time traces where asked. (repeated) — "use scatter point instead of line soothing so I can tell how many lambda points are stored" (2026-09-08); "for χ against time try draw lines" (2026-09-23)
33. Add an inset/zoom where curves bunch (e.g. PMF near λ=0/1). (repeated) — "have zoom in region near lambda 0 and 1" (2026-11-16); "stuff a zoom in region there for lower lambda" (2026-11-17)
34. Provide a linear-y companion when steepness matters. — "also have a regular y scale plot, I'd like to see how steep the peak is" (2026-11-17)
35. Same statistics plotted for runs that are compared. — "since 2 and 3 differe only in bias, they should have the same stat plotted" (2026-10-28); "any plots that 3 has 4 should also have" (2026-10-27)
36. One panel per window when showing per-window relations. — "one panel each window" (2026-09-16)
37. Bigger figures/fonts: axis titles as large as deck body text. — "especially the axis name should be as big as your regular text in deck" (2026-10-14)
38. Bar order sorted high-to-low; annotate bars with counts (e.g. number of terms). — "order it so it's obvious which is best" (2026-11-13); "above each bar also indicate how many terms" (2026-11-13)
39. No text/legend overlapping data or figures. (repeated) — "lots of text overlapping fig" (2026-10-13); "legend overlaps with points" (2026-10-28); "you legend is overlaping with points on plot" (2026-11-03)
40. When sending a single trial plot, use a test HTML/deck first; send plot alone before deck integration. (repeated) — "Whenever I request a single ... plot. Use a test HTML file" (2026-08-18); "send me plot alone first" (2026-11-17); "send me plots first" (2026-11-10)

## 3. Legends, keys and on-plot text

41. Legend/labels must name what each curve is (source publication or run), never internal labels ("ref", "parent", "asp wall scan"). (repeated) — "either list publication ... or be specific with on plot legend what it is" (2026-08-11); "avoid those internal labels" (2026-10-20)
42. Every coloured series needs a legend. (repeated) — "bad color scale also no legend" (2026-09-10); "for plots in 5 there is no legend for which color is for what" (2026-09-16)
43. Do not repeat in captions what the legend already shows; no "line colour: see legend". (repeated) — "remove legend alreday shows this on plot" (2026-09-02); "should be self explainatory on plot" (2026-10-23); "people know how to read plots" (2026-11-06)
44. Legend text short: "PMF", "PMF − Bias"; no state/bias annotations. — "just call it pmf in legend ... for residue landscape, you can do PMF- Bias" (2026-11-10)
45. Every band, bar, dashed line or marker on a plot must be defined on the plot or in the key. (repeated) — "what is this green band" (2026-09-03); "what are these vertical dash lines" (2026-10-19); "make sure they either labeld on plot or defined" (2026-11-03)
46. Edge/site identity must be clear on the plot. (repeated) — "very difficult to tell what edge are we looking at" (2026-11-10); "which edge, not clear from plot" (2026-11-10)
47. No file paths or directory names on plots or in captions. — "in those plots there are full dir for xyz files, remove them" (2026-09-23)
48. Captions go below plots. — "captions should be below plots" (2026-10-19)
49. Function/code names in a distinct text style. — "for function names change text style so it's obvious" (2026-09-11)
50. Equations typeset properly, terms defined before; no raw code blocks. — "can you type this properly on slide?" (2026-11-11)

## 4. Colours and markers

51. Distinguishable colours; avoid poor schemes (blue/orange for sites, unreadable heat maps). (repeated) — "this is awful color choice do better" (2026-08-26); "color scheme is very diffcult to read" (2026-09-10); "color choice is poor" (2026-10-21); "coloring scale is very difficult to read" (2026-10-30); "this coloring scheme is impossible to read" (2026-11-17)
52. Replicas coloured with the pH colour scale used in constant-pH papers. (repeated) — "why not use color scale pH papers use for each replicas" (2026-10-13); "Per replica coloring not following ph scale" (2026-10-14)
53. Replica pH plot: one point per exchange window; line connects a replica (shows exchange); no explicit number labels. (repeated) — "each window is just a point, line should be informative ... that an exchange happen" (2026-10-13); "no need to explictly label numbers, just point connected by line, colored by replicas" (2026-10-23)
54. Neighbouring windows in contrasting colours. — "neighbouring windows should have different color" (2026-09-11)
55. Highlight key runs in a standout colour (not grey). — "the 2 1/1 runs use red color or another that can stand out more than grey" (2026-10-22)
56. Avoid mixed marker shapes + colours; use lines with one colour per line. — "this trianglew then circle and different color is very difficult to read, draw lines" (2026-11-06)
57. Colour must not duplicate the x variable. — "there is no plot to color well half width if the plot is showing round trip v.s. width" (2026-11-06)
58. Colour = method, not site, in PMF comparisons. — "Blue = site 0, orange = site 1. this coloring scheme is impossible to read" (2026-11-17)
59. Four corners of a 2D λ map clearly distinguishable. — "pick a scale so I can clearly distinguish 4 cornors" (2026-09-10)
60. Heat maps of end-state fraction: readable colour scale, exact end states. (repeated) — "the heat map should also be exact end state" (2026-10-28); "heat map for fraction at end state is impossible to read" (2026-10-28)

## 5. Reference lines, bands and error bars

61. TI is the reference/ground truth; show TI curve on landscape/pKa plots, with a grey ±SE band. (repeated) — "Put a grey bar for TI" (2026-08-17); "TI should be ground truth in any other plots" (2026-11-17); "error vs t plot ... with error bar of ti shaded" (2026-11-03)
62. Compare to the best same-Hamiltonian TI, not experiment and not the short TI. (repeated) — "i don't care about experiemnt, I am asking about if phrex can aggree with good TI" (2026-11-03); "did you plot phrex result agaist 5 window TI or the better full TI" (2026-11-03); "no need for experimental pKa, I want to see TI perdicted dash vertial pKa line" (2026-10-23)
63. No error bar without a stated meaning; prefer simple error estimates. (repeated) — "not sure how error bar for each run is computed" (2026-08-19); "what is error bar for each point?" (2026-11-03); "i don't trust the g here, why not resort to a simpler error bar" (2026-11-03); "you can't just randomly add error bar without a meaning" (2026-11-09)
64. Error bars at the end point of each run; propagate errors into final pKa. — "put error bar at end point of each run" (2026-08-17); "I don't see these error bars factored into our final pka calculation" (2026-11-17)
65. Do not draw unnecessary reference lines/bands (dashed Rmin, shaded bottleneck). (repeated) — "no needed for the shaded band" (2026-08-11); "no need for dash line in fraction v.s. nearest water O" (2026-09-16)
66. Mark expected/reference values (expected pKa) on titration plots. — "indicate expected pH of asetic acid and ASP" (2026-08-06)
67. Do not anchor/zero curves artificially; show the effective landscape as is. — "assuming TI is ground truth, don't artificially set it to 0" (2026-10-28)
68. Plot only bins/times with data; leave gaps rather than plotting incomplete values; be honest about coverage. (repeated) — "The mean force plot is not honest some runs didn't get to all bins" (2026-08-13); "if any bin has missing data, don't compute dpKa at that time step just leave it as empty" (2026-08-17)
69. No smoothing/averaging of plotted data unless asked. (repeated) — "always plot raw data no smoothing or averaging" (2026-09-23); "raw data is fine, no averaging needed" (2026-09-23)
70. Zero line meaning must be consistent with the data shown. — "all points are below the dash line ... yet dash line is at 0? what is even going one" (2026-11-03)

## 6. Specific plot types

### PMF / landscape
71. PMF: methylammonium reference with A(0)=0, protonated ends (λ=1) aligned, symlog y, ΔpKa on right axis, many ticks; λ=0 at 0, λ=1 negative, never switch convention. (repeated) — "for pmf do a log plot but but make protonated state anchor to same value" (2026-10-20); "do it log style, lambda 1 match" (2026-11-04); "all previous plot is lambd 0 0, lambda 1 negative some value, why are you switchingit now!" (2026-11-04); "this pmf plot is not what I asked. I've asked for this plot multiple times" (2026-11-17)
72. Plot ΔA vs λ (PMF), not dU/dλ, when asked for the landscape; plot mean force when showing what λ feels; never A/U where force is meant. (repeated) — "dUdl is what lambda feels right? If so then when doing landscape I don't ever what to see A or U" (2026-08-23); "2. should have dA vs lambda not dUdl vs lambda" (2026-11-04)
73. Residual landscape belongs on the PMF figure. — "for fig1 I plot potential mean force, and residue plot shoulb be on that" (2026-10-20)
74. One figure with all landscapes (TI ASP blue dash, TI LYS red dash, scanned curves) for comparison. — "I want a single plot containing ... blue dash for TI of ASP, red dash for TI of LYS" (2026-08-18)
75. PMF comparisons include ABF and pH-REX curves alongside TI. — "for pmf plot, you can add abf result as well as pH rex" (2026-11-17)
76. Leftover landscape: show 3D/2D leftover after shape-only removal at expected pKa; for 1D show only active edges. — "these plots look much better ... after shape-only removal, what's the landscape look like at expected pKa" (2026-11-11); "The 1D plot should show for the edges we care, what barrier we have left" (2026-11-11)
77. Show the initial bias landscape replicas start with. (repeated) — "first section that shows the exact biasing landscape each ripper class starts with" (2026-10-07); "maybe show the bias landscape first" (2026-10-23)

### Convergence
78. Convergence = pH-REX (or estimate) minus long TI vs time, TI ±SE shaded around 0. (repeated) — "really error vs t plot are better but with error bar of ti shaded" (2026-11-03); "I want rex exchange + long ti converged v.s. t plots" (2026-11-03)
79. Show TI's own error vs time first, then pH-REX vs TI. — "I want to see TI result error vs time" (2026-11-03); "first how our longest TI performs" (2026-11-03)
80. Forward and reverse (from final t backwards) curves on the same convergence plot. (repeated) — "starting from last t and go to 0. So same plots add curve from final t" (2026-11-13); "forward and backward as convergence check" (2026-11-27)
81. Separate figures per Hamiltonian (r2SCAN-3c, GFN1-xTB, p2). — "r23scan 3c GFN1xtb and GFN1xtb p2 should be on seperate fig" (2026-11-03)
82. Block-average/standard-error plots shown against block length/lag before summary bars. (repeated) — "these bloack average results are important to plot" (2026-10-23); "I still want to to see these plot against lag before the bar plot" (2026-10-28)
83. pKa vs time always plotted for sampling runs. (repeated) — "sim time is obvious a variable so pKa v.s. t always interesting" (2026-11-06); "I want pka v.s. t plot for rex" (2026-11-09)

### Benchmark / speed
84. Benchmark as plot in settled style: left MD steps/s per GPU vs replicas with dashed linear-scaling line; right ps/day per replica with dashed saturation curves; one line per GPU type; cost/balance one line. (repeated) — "for 1 you got draw some reference right? e.g. assuming satration" (2026-10-13); "this is not the plotting styles we have settled on previously" (2026-12-05); "where is the scaling limit dash curve etc." (2026-12-05)
85. Wall-time/speed plots must identify GPU type. — "idk which is A100 which is A30" (2026-10-28)
86. Time breakdown as stacked bars with percentages. — "do it properly, plot them show percentage" (2026-11-02)
87. Show xTB performance as reference on r2SCAN benchmark slide; ns or ps/day per replica. — "on same slide, also put xTB performance as ref" (2026-11-18)
88. Compute-resource usage as a bar chart of allocation remaining. — "I just want to see how much of chen has left as a bar chart" (2026-08-28)

### Titration
89. Full titration curve (both pKa on one pH axis, microscopic pKa1/pKa2 distinguished by colour); not just protonated/deprotonated fractions. (repeated) — "do like a full curve so both pka1 and 2" (2026-10-23); "I want to see the full titration curve with one pH scale" (2026-11-03); "also want to see like an actual titration curve" (2026-11-03)
90. Separate per-site curves (N9, N16) when sites are resolvable; exact end states with piecewise. — "why anre you sending me the full titration curve rather than seperate N9 and N16 curves?" (2026-10-28)
91. Rough titration curve is fine while running; keep updating. (repeated) — "always plot the titration curve without convergence as simulation runs" (2026-08-06); "rugged is fine ... keep updating" (2026-10-13)
92. State which system a titration curve is from. — "for the titration curve which system is it from" (2026-08-06)

### Time series / λ traces
93. Time series rather than bar charts for evolving quantities. — "should be time series not bar chart" (2026-08-13)
94. λ-vs-time only for runs with meaningful transitions. (repeated) — "for eachruns with non zero transition per ns, do a lambda vs t plot" (2026-10-19); "again only runs with meaningful transiition expect time series" (2026-10-19)
95. Plot λ directly, not derived "progress" coordinates; force vs λ coloured by success/failure. (repeated) — "the progress col is very confusing, just plot lambda" (2026-10-30); "4 is still doing progress, I guess you should plot force v.s. lambda directly" (2026-10-30)
96. Plot energy vs geometric coordinate instead of energy time series when the question is geometric. — "instead of time series, plot energy v.s. angle or distance" (2026-09-16)
97. pH-REX deck: exchange time series showing accepted swaps only; per-pH and per-replica views. — "I really just care about you know, what got exchanged" (2026-10-07); "instead of each rep do each pH and lambda" (2026-10-13)
98. Mixing metric: protonated carried up / deprotonated carried down, vs pH near pKa. — "how often does a protonated version get sent to higher for deprotonation" (2026-11-02)
99. Swap-included counts on a right-hand axis drawn as a line. — "put that axsis on the right hand ... for swap included, draw aline instead more bar" (2026-10-28)
100. Temperature-of-λ plots only if informative; one plot with each parameter pair a different colour. — "Temp plot still awful, nothing is learned" (2026-08-17); "one plot temp vs T each pair setting different colors" (2026-10-20)

### RDF
101. RDF comparisons (QM water vs MM water) kept minimal and readable. — "send me RDF so I can see diff between with 1 QM and mm water only" / "this is impossible to read" (2026-11-28)

### pKa error / generalizability
102. Score each formula over all cases (bar/box plot of error per formula) before per-case grids; never best-formula-per-case. (repeated) — "showing me which function works best on each grid. Nobody cares" (2026-11-14); "first start with a slide that shows for all those pairs ... bar chart, box plot" (2026-11-14)
103. One theory level per slide, showing both end and barrier errors. — "One theory level per slide, show both end and barriers" (2026-11-14)
104. Method comparison x order: TI, pH-REX, ABF, with trajectory length under each label. — "On x axis put TI first then pH reps then ABF. Under x label, indicate traj length" (2026-11-17)
105. pHrex pKa − ABF pKa on y, zeroed at ABF ref, both edge and corner refs shown. — (2026-11-13)
106. pKa error vs molecule point plot, one colour per approach. — "point plot of pKa error v.s. mol ... one color for with qm water one for solute only" (2026-11-27)
107. 2D parameter maps filled with the monitored rate. — "2D plot each axis a parameter , fill with transition rate" (2026-10-21)
108. Visualise which reference/target pairs were tested as a graph. — "do a graph plot etc. to demonstrate e.g. use A as bias for B" (2026-11-13)

### Molecular / geometry figures
109. Proper molecule drawings with labelled atoms (SAMPL6 labels), whole molecule shown, 3D renderings for geometry issues. (repeated) — "your molecule drawing in deck looks awful" (2026-09-03); "include the whole molecule in the deck" (2026-09-07); "use proper labeling as sample 6 did" (2026-10-22); "gotta show plots or rendering, words alone means nothing" (2026-11-04)

## 7. Deck structure

110. Every result goes into a deck with plots; show updated plots each update; no chat-only numbers. (repeated) — "Always show me updated plots when updating" (2026-08-05); "I just need to see the plot" (2026-08-13); "I want updated deck with plots, not your yapping" (2026-11-03)
111. Decks are slide shows, not scrolling HTML. (repeated) — "try make it a slide show" (2026-11-11); "need to be a slide deck ... not a plain html that i have to scroll forever" (2026-11-18)
112. Follow the settled style of earlier decks (Aug 19 deck; earlier constant-pH decks). (repeated) — "Obey Aug 19 deck style" (2026-08-20); "match style in presentation, including how plots are done, axis range hcoices" (2026-08-20); "did you even look at earlier results and see how we analyzed them??" (2026-12-04)
113. One purpose per deck; every plot serves it; split oversized decks. (repeated) — "You whole deck currently has no purpose" (2026-10-28); "too big and confusing. I guess it should be broken down into smaller decks" (2026-11-13)
114. Scan decks: first slide lists tested parameters and monitored quantities with concise definitions. — "first should list out what parameters to test ... as well as what to monitor" (2026-11-06)
115. Order: setup/bias landscape before results; implementation before result; plots first, tables later. (repeated) — "Implementation should proceed result" (2026-08-11); "I need to see plots first, tables later" (2026-10-20); "maybe show the bias landscape first" (2026-10-23)
116. Formulation slide: bias equations, how pH enters, exchange rule; include implementation/source. (repeated) — "in deck I expect formulation of hthe bias ... how pH enters, and how exchange is decided" (2026-10-13); "Also have a implementation slide, source" (2026-11-11)
117. Use flowcharts/mock plots to explain protocols. (repeated) — "use plots flowcharts or equations not random table" (2026-08-12); "draw a flowchart in the deck" (2026-09-09); "draw a flow chart of what ALF common practice is" (2026-11-11)
118. No failed/discarded runs, smoke tests or unapproved jobs in decks. (repeated) — "don't include paths that failed or discarded" (2026-08-05); "no need to mentioned failed runs" (2026-08-18); "Don't really need to include smoke test" (2026-11-11)
119. Conclusion stated somewhere in deck. — "have the conclusion in deck somewhere" (2026-11-13)
120. Full references (lastname_year, DOI) in decks. (repeated) — "should ref the paper like this lastnameyear" (2026-08-19); "Putt full ref and link to doi" (2026-08-24)
121. Give full absolute deck paths when asked. (repeated) — "when i say full path I mean /dfs...." (2026-09-23)
122. Fix flaws before delivering; do not report mistakes. (repeated) — "if anything is wrong, fix don;t give me something then tell me it's wrong" (2026-10-28); "'A small flaw' then fix why are you keeping tellling me?" (2026-11-15)

## 8. Wording

123. Minimal deck text: keys, legends and brief method notes only; no result interpretation, no quoted numbers. (repeated) — "I don't need you to explain the results ... especially don't try to quote numbers" (2026-11-04); "Deck too wordy" (2026-08-19); "Too yappy" (many dates)
124. No explanation of what is plotted against what when axes show it. (repeated) — "really no point of using bullet point to explain what each plot is" (2026-08-19); "I don't need to explain what's plotted against what" (2026-11-04)
125. Bullet points, short sentences; define symbols before equations; consistent symbols (U vs V). (repeated) — "avoid long conveluted sentences, reduce to bullet points" (2026-08-19); "sometimes use U, sometimes use V" (2026-10-14)
126. No plotting-detail notes in deck ("no smoothing", "raw data only", "dashes = ..."). (repeated) — "absolutely no need to mention these plotting details" (2026-08-11); "No need to mention no smoothing" (2026-11-03)
127. Slide/section titles: plain noun phrases, informative, not questions. (repeated) — "don't phrase things like question" (2026-11-16); "don't like ? As slide title" (2026-11-12); "subsection title should be informative" (2026-11-06)
128. Explicit run names (no "stride", "3 & 4", internal labels); no "progress". (repeated) — "don't call it stride, be explicit with exchange para" (2026-10-28); "don't call them 3 & 4 be more informative in name" (2026-10-27)
129. Define site labels (N9/N16 = ring/amine) once with a clear term. (repeated) — "site N16 N9 means something that's not exactly easy to understand" (2026-11-06); "define which is amine which is right site one bullet point" (2026-11-06)
130. Name the subject in each sentence; no "this/that" references; no promotional/blog tone. (repeated) — "Dongle use words like 'this or that'" (2026-08-12); "you kkeep writing it like some eye catching blog piece" (2026-09-08)

## Settled templates / accepted styles (paths)

- PMF: /share/crsp/lab/chenl72/yuanmis1/constant_pH/report/gen/xtb_pmf.py panel (b); manuscript Fig 1 (keyfigs.py); per-method layout work/imidazole_p2/pmf/pmf_imid_methods.py; grouped-panel layout work/imidazole_p2/pmf/pmf_ti_ref.py.
- GPU benchmark: report/gen/bench_deck.py (output r2scan_main.png); reference script work/dabco_lhs_phrex/bench/plot_bench3.py.
- Replica pH plot (accepted 2026-10-13): report/gen/sm14_phrex.py lines 78–105; REX deck style implemented in report/gen/xtb_phrex2.py (numeric log ticks, section order).
- Aug 19 deck: style reference for histogram + landscape overlay, axis ranges ("Obey Aug 19 deck style", 2026-08-20).
- p2 production deck: report/gen/p2prod_check.py; resource ledger report/gen/resources.py; SM14 TI analysis report/gen/sm14_ti.py.
- 2D model for REX mixing: week1028/rexdesign/rexsim.py; prescreen scan deck generator /pub/yuanmis1/deck_prescreen/gen_prescreen.py.
- Accepted by user: leftover-landscape 3D plots after shape-only removal ("these plots look much better", 2026-11-11); ALF flow-chart slide ("Like the slide", 2026-11-12).
(Relative paths are under /share/crsp/lab/chenl72/yuanmis1/constant_pH/.)
