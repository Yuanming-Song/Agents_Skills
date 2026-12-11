---
name: convergence-checker
description: General procedure to judge equilibration, convergence and honest error bars for ANY MD observable or time series (one run, or many runs / windows / replicas), and for estimates derived from averages (free energies, TI/FEP/MBAR, populations, pKa, rates, replica exchange / λ-dynamics). Use for any "is it converged", burn-in, drift, autocorrelation, block-averaging, standard-error or forward/reverse question, before reporting any simulation average with an error bar, and before fitting a model to window means. Constant-pH project specifics are in references/project_constant_pH.md.
---

# Convergence checker (any MD observable)

Goal: given x(t), decide (1) which part of the data is equilibrated, (2) whether the average has stopped moving, and
(3) how large an honest error bar is. A small error bar is never a convergence statement on its own: the worst
failures are small, statistically invisible drifts that give a confident wrong number.

Files: generic script `scripts/convergence_check.py` (numpy/scipy/matplotlib; example output
`references/example_ar1_burnin.png`, `references/example_ar1_stationary.png`); literature with full references
`references/literature.md`; **constant-pH project** (TI/λ windows, Latin square, pH-REX, Cl⁻ term, partner-water
switching, KB, scripts with paths, dated user rules): `references/project_constant_pH.md`, `references/evidence.md`,
`references/scripts.md` — read these first when the data come from that project.

Quick start: `python scripts/convergence_check.py data.dat --dt 0.002 --unit ps --t0 1.0 [--skip-first-col] --out name`
(one column = one run/window/replica; `.npy` also accepted). It makes the six panels below and prints a verdict.
Tested (`scripts/test_ar1.sb`, AR(1) φ = 0.98, exact g = 99, SE 0.045): stationary copy gives g 112, plateau SE 0.043,
"converged"; the copy with a 40 ps start transient is flagged "not converged" (cuts disagree, no plateau, run < 50 τ).

> Plot rule (user 2026-12-08): every running/forward/reverse estimate is a separate point with its ±1 SE error bar and the
> block length stated (e.g. t/5); never connected lines or shaded bands — lines only for raw observable vs time.

## 0. Scope
- Input: x(t) for one run, or a set of runs (independent replicas), windows (TI/FEP/umbrella), or replicas of a
  replica-exchange / enhanced-sampling run.
- Target: an average ⟨x⟩, or a quantity derived from averages: free energies (TI integral, FEP/BAR/MBAR), populations
  and pKa (fractions of time in a state), rates (counts of transitions), fitted parameters.
- Convergence of the derived quantity is judged on the derived quantity (e.g. ΔA vs t), but causes are found per input
  series (step 6–7).

## 1. Look at the raw series first
- Compute: block means (block ≈ 5–10 τ, step 3); histogram of the first half and the second half.
- Plot: raw trace (thin, grey) with block means on top; overlaid half histograms.
- Read: a trend in block means = drift; jumps between levels or a multimodal histogram = slow transitions between
  states; half histograms that differ in peak weight = state populations not converged.
- Detect states: if the trace jumps, assign states (threshold, clustering, or a known coordinate) and count transitions
  and dwell times. Few transitions per run (< ~10) means the average is set by how many visits happened, not by noise.
- Pitfall: summary statistics alone hide jumps and spikes (e.g. numerical blow-ups); always look first.

## 2. Equilibration (burn-in)
- Compute two cuts: a fixed cut chosen in advance, and the automatic cut t0 = argmax N_eff(t0) = (N − t0)/g(t0)
  (Chodera 2016; `pymbar.timeseries.detect_equilibration`, or `detect_equil` in the script).
- Plot: both cuts as vertical lines on the raw trace.
- Read: report both means. If they differ by more than one SE, the start is not equilibrated, or there is a slow drift
  that no cut removes (then the automatic cut moves late, toward half the run).
- Pitfall: a cut chosen by eye after seeing the answer biases it; a cut at half the run is a warning sign, not a fix.

## 3. Correlation time and effective samples
- Compute: normalised autocorrelation function C(k); statistical inefficiency g = 1 + 2 Σ_k (1 − k/N) C(k) (sum until
  C first drops to ≤ 0); integrated autocorrelation time τ_int = g·Δt/2; N_eff = N/g; SE = s·√(g/N).
- Plot: C vs lag with τ_int marked.
- Read: run length T < ~50 τ_int ⇒ g itself is unreliable and the SE is too small. A long, slowly decaying tail or a
  second slow decay = a slow process; g from a short run cannot see a process slower than the run.
- Pitfall: SE = s/√N from correlated samples (MD frames) is too small by √g, often 5–30×.

## 4. Error bars
- Block averaging (Flyvbjerg–Petersen 1989): split the data into blocks of length b, SE(b) = SD(block means)/√n_b;
  plot SE vs block length (log x, ≥ 8 blocks per point, bar = SE/√(2(n_b−1))).
- Read: SE rises then flattens; the plateau value is the honest SE; state it as "standard error from b-ps blocks".
  No plateau (still rising at the longest usable block) ⇒ the run is too short; the SE is a lower bound; say so.
- Independent replicas (different starting structures/velocities) are the gold standard: SEM over replicas =
  SD/√n_rep. If the replica scatter is larger than the within-run SEs allow, the within-run SEs are too small or the
  replicas sample different states.
- Bootstrap only over decorrelated units (blocks longer than the plateau block, or whole replicas); bootstrapping
  frames gives the iid error.
- Derived quantities: propagate per-window SEs (e.g. TI: SE(ΔA) = √Σ w_i² SE_i², independent windows), and check the
  propagation once against independent repeats. MBAR's analytic error assumes decorrelated samples (subsample by g).

## 5. Forward / reverse convergence plot
- Compute at each time t: forward estimate from data 0→t; reverse estimate from data t→end (Yang et al. 2004; Klimovich
  et al. 2015). At each x the two curves split the same data into two parts.
- Plot: x = t (after the cut); y = the estimate itself (not estimate − final value); forward solid, reverse dashed, same
  axes, each with a ±1 SE band (define it, e.g. "5 blocks of the data used"). For a derived quantity (ΔA, pKa) compute
  it from all windows/runs over the same time slice.
- Read: both flat and overlapping early ⇒ converged, and the time where they first stay inside the target tolerance is
  the required length. A curve still sloping at the end ⇒ not converged. Forward and reverse disagree at early t but
  agree late ⇒ the start is not equilibrated (step 2).
- Never plot "estimate − final value": it is forced to 0 at the end and always looks converged.
- Unequal lengths across windows/replicas: mark the shortest end (dotted line); past it the longer series alone
  contribute to both curves and the agreement is an artefact.

## 6. Drift tests
- Halves: z = (mean₂ − mean₁)/√(SE₁² + SE₂²) with honest block SEs (step 4 block length). |z| ≥ 2 ⇒ drift.
- Independent fractions: split into k parts (e.g. fifths); plot each part's estimate ± block SE against the full mean ±
  SE. Look for a trend, not only the scatter.
- Many windows: per-window contribution to the final quantity = weight × change in window mean (e.g. TI spline weight ×
  (mean₂ − mean₁)). A large drift in a low-weight window can matter less than a small drift in a high-weight one.
- Check the drift sign across windows: one sign everywhere ⇒ a shared cause (common starting structure, slow solvent).

## 7. Finding the cause
- First, an exact decomposition: split the observable into additive parts that sum to the total (energy components,
  per-residue/per-group terms, ion vs rest, bonded vs non-bonded). Repeat steps 4–6 per part; the part that carries the
  drift and the long block SE is the cause. This is causation by construction, not correlation.
- Then candidate slow coordinates: conformations/torsions, ring or amine inversion, H-bond states, solvent shell counts,
  ion positions/distances, restraint or wall activity, numerical events (SCF failures, constraint warnings). Plot each
  next to x(t) on the same time axis.
- State-conditioned means: ⟨x | state A⟩ vs ⟨x | state B⟩ and the state fractions per half. If the difference × change in
  fraction explains the drift, that state is the cause.
- Count transitions of the slow coordinate: you need many (≳ 10–20) per run; with 1–4 the average depends on the
  visit history. Direct test: restart from the other state and compare.
- Pitfall: a correlation between x and a coordinate does not mean the coordinate causes the drift; it must add up.

## 8. Multiple replicas, replica exchange, enhanced sampling
- Per-replica traces of the observable and of the exchanged/biased coordinate (temperature index, λ, pH slot, CV).
- Count round trips (one end to the other and back) and crossings per replica, and dwell times; mixing is set by round
  trips, not by acceptance ratios or histogram coverage. With O(1) round trips the quoted SE cannot see the slow mode.
- Coverage/flatness checks must use a trailing window, not the whole run (old visits hide current stalling).
- Hysteresis: compare the observable on increasing vs decreasing passes at matched coordinate values.
- Running estimate vs a long independent reference (same Hamiltonian, same restraints) with the reference ±SE shaded;
  settle time = first t after which the running estimate stays inside a stated tolerance until the end.
- Bias-updating methods (metadynamics, ABF, ALF/WL): judge convergence only after the bias stops changing; pool the
  late stage; check that the bias does not bridge regions that were never sampled.

## 9. Reporting
- Verdict first: converged / not converged / undecidable (too short), then the estimate with a realistic SE and its
  definition (block length or number of replicas), the data used (cut, length per run, number of runs).
- State what is not converged and why (which window/term/coordinate), and what length or test would settle it.
- Use the larger of plateau SE and replica scatter. Same statistics for all compared runs.
- Plots, not tables; raw data, no smoothing or running averages; every band and error bar defined in the key; no bar
  where it is undefined (open marker instead).

## Antipatterns (do not do)
- SE from too-short blocks (e.g. a fixed 2 ps) without the SE-vs-block-length plot; a rising curve read as a plateau.
- SE from correlated samples (s/√N over frames), or the per-sample spread (SD) reported as an SE.
- "Estimate − final value" convergence plots (end forced to zero); reverse defined as "last t" mixed with forward "first
  t" at different meanings of x.
- Calling a run converged because its final value matches a reference or experiment; agreement can be a cancellation.
  Compare only with a reference of the same model and setup, and still run steps 1–6.
- Correlation taken as cause; a candidate cause must add up in an exact decomposition or pass a restart test.
- Ignoring rare events: a few jumps or state switches per run, or numerical blow-ups, hidden by the average.
- Comparing estimates from different data lengths (or a longer series dominating both forward and reverse curves).
- Smoothing, running means or floors on error bars; error bars without a stated meaning.
- Whole-trajectory coverage or global split tests that hide late stalling or bin-wise hysteresis.

## Literature (full references in references/literature.md)
Chodera 2016 JCTC (automatic equilibration; project code); Flyvbjerg & Petersen 1989 JCP (blocking; project code);
Shirts & Chodera 2008 JCP (MBAR; project code); Chodera & Shirts 2011 JCP (replica exchange as Gibbs sampling; project
code); Grossfield et al. 2018 LiveCoMS (best practices for uncertainty); Yang, Bitetti-Putzer & Karplus 2004 JCP
(forward/reverse cumulative averaging); Klimovich, Shirts & Mobley 2015 JCAMD (free-energy analysis guidelines).
