# Constant-pH project: convergence procedure (project-specific part of this skill)

Use this file together with the generic SKILL.md steps whenever the data come from the constant-pH project
(fixed-λ TI windows, edge ΔA/pKa, Latin-square windows, pH-REX / λ-dynamics, ABF, MBAR).

R = /share/crsp/lab/chenl72/yuanmis1/constant_pH. Never write to /dfs9. Analysis jobs: `sbatch -p standard -A chenl72_lab`
(hpc-job-management skill); plots: project-plotting skill; replies: user-communication skill.
Evidence with numbers and sources: `evidence.md`. Scripts to reuse: `scripts.md`. KB first:
`cd R/kb && ./kb.py find "hysteresis"` / `./kb.py finding list` (conv_cause_B #278, decomp_ion #279, ion-lag #280).

Core rule (KB sigma-is-not-the-gate, 2026-08-05): every failure in this project was a small, statistically invisible error
that gave a confident wrong number. A small SE is never a convergence statement on its own.

## Project mapping of the generic steps
1. **Equilibration cut.** Compute both: fixed cut (1 ps discard, 500 kcal/mol median filter, `dpka_now.py` protocol) and
   automatic cut (t0 that maximises N_eff = (N − t0)/g; `fit1d.window(x,'auto')`). Report both values and the per-window
   cut times. If they differ by more than the SE, the start is not equilibrated.
2. **Forward/reverse plot** (project-plotting "Convergence"): x = t (ps after the discard); forward (solid) = data 0→t,
   reverse (dashed) = data t→end, same axes. y = the estimate itself (ΔA in kcal/mol or pKa), each with ±1 SE band
   (5 blocks of the data used). Never plot "estimate − full value". Unequal window lengths: dotted line at the shortest
   window's end; stop reverse 2 ps before it. Template: `/pub/yuanmis1/deck_hbfires/gen/iter/conv_ts.py` (user-approved
   2026-12-07).
3. **SE vs block length.** SE of each window mean (and of ΔA) against block length 0.5–8 ps (`R/report/gen/blocking.py`).
   Use the plateau. If SE still rises at the longest block, quote it as a lower bound. A 2 ps block SE is not enough by default.
4. **Per-window drift and contributions.** Per window: second-half − first-half mean vs combined SE (2.5 ps blocks; flag
   |z| ≥ 2); contribution of each window to ΔA = spline weight × change in mean. Independent-block ΔA: the k-th fraction
   of every window gives k values of ΔA; look at the scatter and the trend.
5. **Cause decomposition** for any flagged window: split dU/dλ exactly into terms (e.g. λ-scaled Cl⁻ term = −φ(Cl⁻) and
   rest), state-conditioned means (H-bond donating vs not, amine inverted vs not), geometry/restraint series. The
   decomposition must add up to the total.
6. **Compare with the reference**: the longest TI of the same Hamiltonian, same walls/restraints, site by site (leg ΔA and
   ⟨dU/dλ⟩ per λ). Never the 5-window bias TI, never another Hamiltonian, never walled vs unwalled, never experiment.
7. **Report**: verdict first (converged / not converged / undecidable), rough numbers, realistic SE (plateau or
   independent-set scatter, whichever is larger), the length after which forward and reverse stay inside ±0.5 pKa.

## TI windows and edges
- Window data: one dhdl per step; dedupe RESUME lines; drop SCF-blow-up tails (KB antipattern-dudl-blowup-scf-converged).
- ΔA = −∫⟨dU/dλ⟩dλ with spline quadrature weights w_i; SE(ΔA) = √Σ w_i² SE_i² assumes independent windows. Two
  independent window sets (imidazole A/B) confirmed this (χ² ≈ 4.5/4); the same-sign bound Σ|w_i|SE_i is too pessimistic.
- Low-λ windows (λ ≤ 0.05–0.1) at the neutral N: partner-water H-bond switching gives dU/dλ jumps of 25–90 kcal/mol with
  1–4 switches per 15–22 ps. Check per-window halves and donating/not-donating means; the window's small spline weight
  (≈0.05) × jump gives its ΔA effect. Restarting from the other state is the direct test.
- Ion term: on edges where the counterion charge scales with λ (q = −λ), dU/dλ contains −φ at the Cl⁻. Its slow shell
  (5–10 ps) needs ≥ 6 ps blocks; 2 ps block SE is ×1.5–2 too small. Separate it (decomp_ion) before blaming the solute.
- Start-frame bias: windows all seeded from one end-state frame drift with a fixed sign toward the other end state
  (KB sm14-n9-slow-solvation). Check the drift sign across windows.
- Hidden non-stationarity: hold-wall / restraint activity, N16 amine inversion (pyramid height h16 < 0), ghost-proton
  geometry. Plot these series next to dU/dλ for every flagged window.
- Equilibration: first 10–15 ps can be off (methylammonium/acetic 44 ps: forward 1.5–2 kcal/mol off early; MA forward
  needed ~24 ps to stay inside 0.5 pKa).
- Tail check: if the last 5 ps differ from the full value (methylammonium −1.7 kcal/mol), decompose per window; at ~2σ
  noise and trend cannot be separated; quote a realistic ±1 kcal/mol, not ±0.5.

## Latin-square windows (before fitting a bias)
- Per window and per site component: forward/reverse means, halves drift z, SE vs block length (`R/work/lhs_conv/lhs_conv.py`).
- Do not fit a cubic bias to windows that fail the drift test without saying so; the fit χ²/dof is inflated when window
  SEs are underestimated (2 ps blocks): read a high χ²/dof as SE first, model error second.
- Redo windows (e.g. walled 0.0_0.0, 0.8_0.0) contribute the same data to both forward and reverse curves past the
  shortest window's end; convergence past that point is an artefact.
- Validation (lhs-phrex-protocol step 6): forward (CUMUL=1 BLOCK_PS=10) and backward (REVERSE=1) pH-REX − reference
  per replica with reference ±1 SE band; "works" = edge leftovers < 2 kT AND pKa within ~0.5 AND curves meeting.

## pH-REX and λ-dynamics
- Convergence plot = pKa_REX(t) − pKa_longTI per site vs time, long-TI ±SE shaded around 0 (memory rex-error-vs-time).
  Show the long TI's own forward/reverse first, then pH-REX vs TI.
- Settle time = first t after which the running pKa stays within ±0.5 of the long TI until the end (Latin-square imidazole:
  28 ps pKa2, 59 ps pKa1). Report per run, mean ± SEM over runs.
- Count transitions: λ crossings per site per replica per ns, dwell times, end-state shares per pH slot; round trips are
  the binding constraint, not bin coverage (KB ap-coverage-gate-ignores-staleness). With O(1) round trips the quoted σ
  cannot see the slow mode.
- Mixing (memory rex-mixing-metric): protonated replicas carried up that deprotonate, deprotonated carried down that
  protonate, vs pH − pKa; never raw per-pair acceptance tables.
- Solvent lag: compare shell relaxation time with time between crossings (imidazole p2: τ_shell ≈ 3 ps vs median 22–28 ps
  between crossings, lag force < kT ⇒ rate set by the λ barrier, not the shell).
- Barrier: leftover λ barrier sets the rate, roughly ×5 crossings per kcal/mol removed; target ≤ 2 kT leftover so that
  r2SCAN-3c affordable lengths give enough crossings.
- Hysteresis: bin-matched ⟨dU/dλ⟩ on λ-increasing vs λ-decreasing passes (the global split hides it); gate < ~0.3 pKa and
  ≥ 3 round trips (KB hysteresis-must-be-bin-matched).
- Coverage gates must use a trailing window (last 20k steps), not the whole trajectory.

## MBAR and ABF
- MBAR over pH-REX slots: remove only the bias shape; per-slot bootstrap (0.03–0.05) is far too small because slots are
  correlated through replicas; use 5-ps block bootstrap within runs and the scatter between independent runs
  (KB imidazole-pka-errors-quoted, mbar-pooled-imidazole). Block SD underestimates the error when runs drift.
- ABF: per-bin block SE (25 ps blocks), bin covariance raises σ 1.3–2×; corner values at the exact edge, not bin centres;
  quoted error = max(propagated, empirical walker scatter).
- ALF (Hayes schedule): pool the last 5 cycles; check that the bias update does not bridge unsampled λ gaps.

## Project antipatterns (dated user corrections; generic versions are in SKILL.md)
- "Estimate − full value" vs t: forced to 0 at the end, reads as converged. Plot the estimate (2026-12-07).
- Reverse defined as "last t ps" mixed with forward "first t ps" at unequal x meaning; reverse must be t→end, same split.
- 2 ps block SE quoted without SE-vs-block plot ("these block average results are important to plot", 2026-10-23;
  "see these plot against lag before the bar plot", 2026-10-28).
- Comparing pH-REX with the 5-window bias TI ("did you plot phrex result against 5 window TI or the better full TI",
  2026-11-03); mixing in the reference compound; zeroing TI ("don't artificially set it to 0", 2026-10-28).
- Error bars without a defined meaning or with floors ("you can't just randomly add error bar without a meaning",
  2026-11-08); smoothing/running means in plots (2026-10-29).
- σ from AR(1)/per-sample spread quoted as convergence (Asp 2.94 pKa per-sample spread mislabelled as SE, 2026-08-17).
- Naive global hysteresis split; whole-trajectory bin-coverage gate (2026-08-09: false convergence for 8 h).
- Walled vs unwalled TI edge comparison (2026-11-25).
- Cost metric "replica-ns to SE 0.1" (2026-11-06): report SE at fixed length, equilibration time, transition rate.

## Project reporting
- Verdict sentence first, then 2–4 rounded numbers (kcal/mol and pKa units, 1.364 kcal/mol per pKa at 298 K); state an
  uncertainty only when it changes the verdict (memory qualitative-first). Plain words: "standard error from 5 ps blocks",
  not "SE_b(5)".
- Plots, not tables; send plots into the topic deck (project-plotting). Every band/bar defined in the key; no bar where
  undefined (open marker instead). Raw data, no smoothing.
- Name runs explicitly; same statistics for compared runs.
- Record new results in the KB (`./kb.py finding add` from subagents); record any false-convergence trap as antipattern.
