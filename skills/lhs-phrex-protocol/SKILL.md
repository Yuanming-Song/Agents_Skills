---
name: lhs-phrex-protocol
description: Run the Latin-square TI -> cubic corner-preserving bias -> pH-REX protocol (the one that worked for imidazole with p2 xTB) on a new two-site molecule or a new Hamiltonian (e.g. r2SCAN-3c), without deviating from the design, fit model or validation. Use whenever a constant-pH task says "Latin square", "LHS bias", "ti_lhs", "phrex24_lhs", or asks to build a pH-REX bias for a two-site titratable molecule.
---

# Latin-square -> pH-REX protocol (constant-pH project)

Full details, line references and the achieved xTB numbers:
`/share/crsp/lab/chenl72/yuanmis1/constant_pH/work/lhs_protocol/PROTOCOL_DRAFT.md` — read it first.
R = /share/crsp/lab/chenl72/yuanmis1/constant_pH. Never write to /dfs9. KB: `cd R/kb && ./kb.py get lhs-cubic-vs-abf` (also
lhs-phrex-production, lhs-hedged-start-vs-guess7, mbar-pooled-imidazole).

## Fixed (must NOT change)
- Design: 6x6 grid λ ∈ {0,.2,.4,.6,.8,1}; union of 2 Latin squares, seed 7 → 11 windows
  0.0_0.0 0.8_0.0 0.6_0.2 0.8_0.2 0.6_0.4 1.0_0.4 0.4_0.6 1.0_0.6 0.2_0.8 0.0_1.0 0.4_1.0 (λ0 = site 0, λ1 = site 1, λ = 1 protonated).
  Generator: `latin()` in R/work/imidazole_p2/ti_lhs/compare_chhli.py:54-56.
- Windows: fixed λ, 20 ps, 1 fs BAOAB NVT 298.15 K, atom Langevin tau 100 fs, dU/dλ of both sites every step.
- Fit: drop 5 ps, 2.5 ps blocks; 9-term cubic R = Σ(a λ + h λ²/2 + d λ³) + H12 λ0λ1 + K1 λ0²λ1 + K2 λ0λ1²; WLS on both
  mean-force components + methylammonium reference table derivative, w = 1/max(SE, 0.05 kcal/mol); applied bias = table − (R − ML(R))
  (corner preserving); outputs site{0,1}_lhs.dat + lhs_cross.json (pair alf kinds a+b) + static_flattener file.
  Then `loo_corners.py FIT_JSON` (cov_jk) and `check_unbias.py` (corners ≤ 1e-3 kcal/mol).
- pH-REX: 1 replica per pH, ladder spacing 1, covering every pKa estimate by ≥ 5 units (xTB: 24 replicas pH 6..29); exchange every
  1000 steps (1 ps), NSWAP = nrep³; pwise map W 0.25 K 100; θ mass 1.62741325e3 a.u. (0.25 amu Å²); θ tau 1 ps; wall_k 1e5;
  atom tau 10 ps; ABF off; start = fit-assigned (`prep_starts_lhs.py`); 120 ps. Discard: user 2026-12-11 - no fixed
  20-ps drop when replicas start from Latin-square end frames in the fit-assigned state; choose the cut from the data
  (automatic equilibration detection, max N_eff per replica, + forward/reverse at 10 ps) and report pKa with no cut and with it.
- Validation: the same metrics as the xTB result (step 6). Do not add, drop or swap model variants, smoothing or filters
  unless the user asks; if the data force a change (e.g. a dU/dλ outlier filter), stop and ask, then record it in the KB.

## May change (per molecule / Hamiltonian)
- Molecule inputs: solute, box, counterions (one λ-scaled CLA per site + neutralising ion), proton indices, ghost anchors and
  tethers in my_restraint.py, pKa_ref per site (10.645 + log10 n_H convention), the methylammonium reference table OF THE SAME
  HAMILTONIAN.
- Hamiltonian/driver: QM level, driver adapter (xtb_ld.py equivalent), LAMMPS build, GPU type and packing.
- QM water: a user choice per run (the xTB protocol had none). If hbFIRES QM partner waters are used: hold wall OFF (hold_k 0),
  FIRES ordering ON, no-transfer wall ON (user decision 2026-12-05). No other walls unless the user asks.
- pH ladder (replica count, range and spacing): ASK THE USER EVERY TIME before the pH-REX launch (user 2026-12-05). Propose the xTB default (spacing 1, covering every pKa estimate by ≥ 5 units) with its SU cost.

## Steps
1. Preflight (hpc-job-management skill): `sbank balance statement -a chenl72_lab_gpu` (and gpu32); benchmark this exact
   system on candidate GPUs × windows per GPU (1..11) and replicas per GPU, ~50 steps each; plot s/step and SU per simulated ps
   in the project-plotting benchmark style; state cost vs balance; ask before paid GPU.
2. Setup dir (copy of R/work/imidazole_p2/setup pattern): single-point and FD dU/dλ checks at the 4 corners + (0.5,0.5).
3. Windows: copy R/work/imidazole_p2/ti_lhs/run_lhs.sb; change only setup path, driver env, GPU/partition, packing. Start
   every window from the MM-equilibrated (1,1) box (as xTB) unless the Hamiltonian needs pre-equilibrated QM waters — then say so.
   Watchdog for preemption. Check 0 SCF failures and NSTEP+1 dhdl lines per window.
4. Fit (CPU, sbatch -p standard -A chenl72_lab): copy fit_cubic.py; change only TAB (reference table path) and site names.
   Run `fit_cubic.py OUT 5000 2500`, `loo_corners.py OUT/lhs_cross.json`, `check_unbias.py`. Report χ²/dof and cond.
5. pH-REX: copy R/work/imidazole_p2/phrex24_lhs/{run_w5_12.sb, template/, rex_nswap_log.py, read_rexlog.py}; put the new
   bias files in template/; starts: `prep_starts_lhs.py RUNDIR WINDOWS_DIR FIT_JSON PH_LIST` (dry run with RUNDIR `-` first).
   Pass PHS with colons (sbatch splits commas). Check the job header shows NREP = number of replicas.
6. Validate and report (same as xTB):
   - leftover on the four edges of the same-Hamiltonian reference landscape (2D ABF or long edge TI of ALL four edges, run
     without walls that the windows do not have), end-to-end line removed: hill, valley, largest climb vs 2 kT
     (compare_abf.py / compare_chhli.py stats); whole-square osc (osc_metric.py).
   - pH-REX pKa1, pKa2, W: `END_TOL=0.05 python alf_prod.py RUNDIR corner_zero.json 20000 OUT` and exact ends;
     MBAR shape-removed (mbar_phrex.py); micro pK per site.
   - convergence forward (CUMUL=1 BLOCK_PS=10) and backward (REVERSE=1): pH-REX − reference vs data per replica,
     reference ±1 SE band (conv_plot.py, micro_conv_plot.py).
   - tolerance scan + 5-ps block bootstrap (state_fit_analysis.py); crossings and end-state share.
   - "Works" = all edge leftovers < 2 kT AND pH-REX pKa within ~0.5 of the reference, forward and backward curves
     meeting. xTB reached: leftover ≤ 0.82 kcal/mol, climb 0.96; pKa1 −0.35..−0.47 (drifting), pKa2 within 0.3-0.6.
   Without a same-Hamiltonian reference for every edge, say the bias is unvalidated; do not compare against walled 1D TI or
   another Hamiltonian as if it were the reference.
7. Plots per project-plotting skill (Latin-square leftover bars, convergence, titration/state fractions, benchmark);
   add to the topic deck; record runs, numbers and any failure (as antipattern) in the KB.

## Analysis scripts (all in R/work/imidazole_p2/)
ti_lhs/: fit_cubic.py, loo_corners.py, check_unbias.py, prep_starts_lhs.py, compare_abf.py, compare_chhli.py, osc_metric.py
alf_run/: alf_prod.py, conv_plot.py, micro_conv_plot.py, state_fit_analysis.py, mbar_phrex.py, mbar_pool.py
phrex24_lhs/: run_w5_12.sb, template/nvt_phrex.xml, corner_zero.json, rex_nswap_log.py, read_rexlog.py
Several scripts hard-code imidazole paths/reference values (ABF numbers in conv_plot.py:4, alf_prod.py:69, TAB in fit_cubic.py:13);
change only those constants.
