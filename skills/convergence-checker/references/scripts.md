# Scripts to reuse (copy, change only paths/constants; run via sbatch -p standard -A chenl72_lab)

R = /share/crsp/lab/chenl72/yuanmis1/constant_pH.

| Script | What it does |
|---|---|
| /pub/yuanmis1/deck_hbfires/gen/iter/conv_ts.py | User-approved forward (0→t) / reverse (t→end) edge ΔA plot, ±1 SE (5 blocks), spline weights, dotted shortest-window line. Template for every TI convergence figure. |
| R/work/lhs_conv/lhs_conv.py (+run.sb) | Latin-square per-window convergence (SM14 r2SCAN-3c walled redo for 0.0_0.0/0.8_0.0, DABCO): 1 ps discard, 500 kcal/mol median filter, forward/reverse means ±1 SE per window and site, halves drift z (2.5 ps blocks); writes SM14_site{0,1}.png, DABCO_site{0,1}.png, lhs_conv.json (not yet produced on 2026-12-07). |
| R/work/sm14_hbfires_fit1d/dpka_now.py | Shared reader: `series(driver.out, col)` with RESUME dedupe, HA, λ grid G; the fixed protocol (1 ps cut, median filter, not-a-knot spline, 5-block SE). |
| R/work/sm14_hbfires_fit1d/fit1d.py | `ginef(x)` statistical inefficiency (FFT ACF, first-zero cut); `window(x,'auto')` max-N_eff equilibration cut (250-step grid, first half), SE = sd√(g/N); `polyfit` with χ²/dof and inflated SE; `spline` ΔA. |
| R/work/sm14_hbfires_fit1d/now40/pka_now40.py | SM14 pKa1/pKa2/ΔpKa from best data per window (redo vs extended), fixed and auto protocols side by side, forward/backward edge ΔA vs t (pka_now40.json, conv_now40.png). Note: its backward = last t ps (older style; use conv_ts.py style for new plots). |
| /pub/yuanmis1/returned_1129/conv/conv.py | Edge ΔA forward/backward vs t (2 ps steps) with 5-block SE for MA hold on/off, ACE, SM14 A/B; conv.json. |
| /pub/yuanmis1/returned_1129/conv/auto.py | Same sets with fit1d.window('auto') per window: ΔA, propagated SE, cut times (auto.json). |
| /pub/yuanmis1/returned_1129/conv_cause/ (blocks.py, analyse.py, diag.py, dudl_vs_dist.py) | Low-λ partner-water switching diagnosis: halves, switch counts, jump size, block r with donation flag / distance. |
| R/work/sm14_hbfires_ti/conv_cause_B/ (extract.py, analyse.py, segtest.py, blockse.py, fig.py) | Cause search for edge drift: state-conditioned means, segment shift tests, SE vs block length per term. |
| R/work/sm14_hbfires_ti/decomp_ion/ (compute.py, analyse.py) | Exact split dU/dλ = −φ(Cl⁻) + rest per frame (Ewald), lag check, shifts per term, block SE per term. |
| R/report/gen/blocking.py | Flyvbjerg–Petersen SE vs block length (0.25–8 ps) per window. |
| R/work/imidazole_p2/ti_edges/conv.py, ti_prop.py | Edge TI: Chodera t_eq per window, g-based SE, halves, natural-spline propagation, independent vs same-sign bound. |
| R/work/dabco_smoke/analysis/ti_analysis.py | Clean general TI analysis CLI: `--t0-ps` fixed or auto cut, `--se g|block`, spline ΔA, pKa vs reference. |
| R/work/imidazole_p2/alf_run/conv_plot.py, micro_conv_plot.py | pH-REX pKa − reference vs data per replica, forward (CUMUL=1 BLOCK_PS=10) and backward (REVERSE=1), reference ±1 SE band. |
| R/work/imidazole_p2/alf_run/alf_prod.py, state_fit_analysis.py, mbar_phrex.py, mbar_pool.py | pH-REX exact-end pKa, tolerance scan + 5 ps block bootstrap, MBAR shape-removed, pooled MBAR. |
| R/work/imidazole_p2/ion_lag/ (extract.py, analyze.py) | Shell lag after λ crossings: τ_shell, transit time, time between crossings, lag force. |
| R/work/xtb_sm14/week1028/rex_cycles/, R/work/xtb_sm14/week1028/rexdesign/rexsim.py | REX mixing (P carried up / D carried down) and the 2D model for comparison. |
