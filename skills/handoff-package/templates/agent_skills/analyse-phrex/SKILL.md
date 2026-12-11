---
name: analyse-phrex
description: Analyse a finished or running <molecule> <kind> run of this package - protonation-state populations per pH, per-site and macroscopic pKa with Hill fits, exchange acceptance and replica mixing, forward/reverse convergence with defined error bars - and package the results to send back. Use after a run (or a long segment of it) ends, and before reporting any pKa or population.
---
<!-- TEMPLATE: copied from the histamine pH-REX package (2026-12-11). Replace <...> and the molecule-specific lines. -->

# Analyse the pH-REX run

## 1. Run the package analysis
```
python -I analysis/phrex_analysis.py runs/<bias> --tol 0.05 --block-ps 5 --conv-ps 10
python -I analysis/read_rexlog.py runs/<bias>/rex/attempts_<job>.bin --rexlog runs/<bias>/rex/rex.log   # per job
```
- Run analysis on a CPU node or workstation, not on a GPU node and not on a shared login node for long jobs.
- Keep the protocol values: end-state tolerance 0.05; 5-ps blocks; convergence points every 10 ps.
- Equilibration: no fixed discard (replicas start from Latin-square window end frames in the fit-assigned state). The script
  chooses the cut from the data: per replica, automatic equilibration detection on the proton-number series (the t0 with the
  largest effective sample size N_eff = N/g); the cut used is the largest per-replica t0 (`summary.json`:
  `t0_from_data_ps`, `equilibration_per_replica`). Report the pKa both with no cut and with the chosen cut. Accept the cut
  only if the forward/reverse check (point 7) is flat after it; if not, say so and give the length that would settle it.
- Conventions: λ_k = 1 = site k protonated, λ_k = 0 = deprotonated. Sites: <0 = ..., 1 = ...>.
  Free energy A(λ) = +∫⟨∂U/∂λ⟩ dλ (kcal/mol). The replica pH is the physical pH; the amine proton-symmetry factor
  is already in the bias constant, so no symmetry factor is added in the analysis.

## 2. What to check, in this order
1. Completeness: every replica has `lambda.dat` (+ `lambda.seg<i>.dat` after resumes) up to the same MD step;
   `read_rexlog.py` reports 0 events with errors.
2. Exchange: acceptance per neighbouring pH pair (`acceptance.csv`). A pair near 0 splits the ladder into two halves
   that do not mix: report it.
3. Mixing: plot replica pH vs time (`replica_ph.png`); count for each replica the visits from the lowest to the highest pH
   and back (round trips). Few round trips (< ~3 per replica) mean that the pKa error bars underestimate the error.
4. End-state share: fraction of frames with all three λ at an end state (`summary.json`). A low share (< 0.5) means that
   λ stays in the interior; the populations then use few frames.
5. Populations: 8 corner fractions per pH (`populations.csv`); per-site protonated fraction per pH (`titration.csv`).
6. pKa: per-site pKa (λ titration of one site), Hill fits (pK, n) and macroscopic pKa (3→2, 2→1, 1→0 protons).
7. Convergence (`convergence.csv`, `convergence.png`): forward estimate from data t0→t and reverse estimate from data
   t→end, at 10-ps steps, on the same axes. Each estimate is a separate point with its ±1 SE bar (block bootstrap, 5-ps
   blocks, 400 resamples). Converged = forward and reverse agree within their SE over the last part of the run and
   neither still slopes. Do not plot "estimate − final value".

## 3. Error bars
- SE = bootstrap over 5-ps time blocks, all replicas resampled together. State this in every plot key and report.
- Check once that the SE does not grow when the block length doubles (10 ps). If it grows, the blocks are too short:
  report the larger SE and the block length used.
- No error bar without a stated meaning; no floors; where an SE is undefined (e.g. no state change at that pH) draw an
  open marker without a bar.

## 4. Plots
- Titration: fraction protonated per site vs pH, points with ±1 SE bars, Hill fit as a line, pKa marked.
- Populations: 8 corner fractions vs pH, one colour per corner, the two neutral tautomers (ND1-H, NE2-H) distinguishable.
- Replica pH vs time: one panel, one colour per replica, points at each exchange joined by lines.
- Linear axes; axes labelled with units (pH, ps, kcal/mol); raw data, no smoothing or running averages.

## 5. What to send back
- `runs/<bias>/analysis/` (all files), `runs/<bias>/rex/` (rex.log, attempts_*.bin/.txt, controller.out, smi_*.csv,
  worker_*.out), `runs/<bias>/starts.json`, `runs/<bias>/phs.txt`, every `runs/<bias>/rep<k>/{lambda*.dat,theta*.dat,
  resume_steps.txt,start_window.json,ph_current.txt}`, `logs/`, and `bench/results/<job>/summary.txt`.
- Do not send trajectories (`simulation.pos_*.xyz`), RESTART or checkpoint files unless asked.
- With the files: one short text with GPU type, packing, s/step, total GPU-hours, run length per replica, and any
  failures (driver restarts, SCF failures, resumes).
