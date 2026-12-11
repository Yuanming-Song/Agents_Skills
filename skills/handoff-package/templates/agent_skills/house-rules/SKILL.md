---
name: house-rules
description: Working rules of the group that made this package - compute use, job safety, conventions, error bars, plots and the style of reports. Use before any compute action and before every report or message about the runs.
---
<!-- TEMPLATE: copied from the histamine pH-REX package (2026-12-11). Replace <...> and the molecule-specific lines
     (sites, reference numbers, protocol values); for a TI package rename run-phrex/analyse-phrex to run-ti/analyse-ti and
     replace ladder/exchange steps by window selection (-windows / -replicas -rangei -rangej) and ΔA/pKa analysis. -->

# House rules

## Compute
- Never cancel, kill or modify jobs or processes that you did not start. If one of your own jobs looks wrong, report it and
  ask before you cancel it (a cancelled pending job loses its queue position).
- Check cost/allocation before big runs, if applicable: state the expected cost (GPU-hours or billing units) against the
  balance, and ask the person who owns the allocation.
- Benchmark the exact system on the GPU type first (`bench/`); choose the packing with the lowest cost per simulated ps
  that fits in GPU memory. Run all replicas in parallel in one job.
- Keep test jobs small: one short check job, no new software environments per test, no package installs in jobs.
- Do analysis on CPU nodes, not on GPU nodes or shared login nodes.
- Do not edit the package scripts for a site; use `cluster.conf`. Report any script change you need, with the diff.

## Conventions (do not change)
- λ_k = 1: site k protonated; λ_k = 0: deprotonated (ghost proton). Sites: <0 = ..., 1 = ...>.
- Energies in kcal/mol; time in ps (not MD steps). kT(298.15 K) = 0.593 kcal/mol; 1 pKa unit = 1.364 kcal/mol.
- Free energy along λ: A(λ) = +∫⟨∂U/∂λ⟩ dλ (barriers are hills). Say which sign you use when you report a landscape.
- The replica pH is the physical pH. Do not add proton-symmetry factors in the analysis (they are in the bias).
- Use the protocol values in `phrex.conf` (marked "fixed"). Do not change exchange interval, masses, walls or the bias
  for production unless the package owner agrees.

## Error bars and plots
- Every error bar has a stated meaning (e.g. "±1 SE, bootstrap over 5-ps blocks"). No floors, no placeholder bars;
  open marker without a bar where the error is undefined.
- No smoothing, running averages or block-averaged curves of plotted data unless asked.
- Plots, not tables, for results. Linear axes unless asked. Axes with units. Legends do not cover data.
- Convergence: forward and reverse estimates as separate points with ±1 SE bars on the same axes; never
  "estimate − final value".
- Judge pKa against a reference of the same Hamiltonian and protocol only; agreement with experiment alone is not a
  convergence test.

## Reports
- First line = the verdict or answer. Then rough numbers, each with a unit and a named quantity. Then stop.
- Short: 2–5 lines for a status. No narrative, no persuasion, no repeated caveats; a caveat only if it changes the verdict.
- Define every term that is not standard in the field. Do not use private labels or internal script names as terms.
- State facts that you checked; say how you checked them (file, command). Do not guess numbers.
