# Literature for convergence, equilibration and error bars in MD

"Project code" = already implemented or cited in the constant-pH project (source: `evidence.md`). "Not yet in project" =
not found in the project files or KB; it is fine for general use, but do not describe it as current project practice.

| # | Reference | What to use it for | Constant-pH project |
|---|---|---|---|
| 1 | J. D. Chodera, "A simple method for automated equilibration detection in molecular simulations", *J. Chem. Theory Comput.* **12**, 1799–1805 (2016). doi:10.1021/acs.jctc.5b00784 | Burn-in t0 = argmax N_eff = (N − t0)/g(t0); `pymbar.timeseries.detect_equilibration`; statistical inefficiency g from the integrated ACF | Project code: `fit1d.py` `ginef`/`window(x,'auto')`, `ti_analysis.py`, `imidazole_p2/ti_edges/conv.py` |
| 2 | H. Flyvbjerg and H. G. Petersen, "Error estimates on averages of correlated data", *J. Chem. Phys.* **91**, 461–466 (1989). doi:10.1063/1.457480 | Block averaging; SE vs block length; plateau = honest SE, still rising = lower bound | Project code: `R/report/gen/blocking.py` |
| 3 | M. R. Shirts and J. D. Chodera, "Statistically optimal analysis of samples from multiple equilibrium states", *J. Chem. Phys.* **129**, 124105 (2008). doi:10.1063/1.2978177 | MBAR free energies and their asymptotic variance (valid only for decorrelated samples) | Project code: `mbar_phrex.py`, `mbar_pool.py`; manuscript refs.bib `Shirts2008mbar` |
| 4 | J. D. Chodera and M. R. Shirts, "Replica exchange and expanded ensemble simulations as Gibbs sampling: Simple improvements for enhanced mixing", *J. Chem. Phys.* **135**, 194110 (2011). doi:10.1063/1.3660669 | Replica-exchange mixing, independence-sampling exchange; replica round trips | Project code: `xtb_sm14/phrex3/rex_gibbs.py`; refs.bib `Chodera2011` |
| 5 | A. Grossfield, P. N. Patrone, D. R. Roe, A. J. Schultz, D. W. Siderius, D. M. Zuckerman, "Best practices for quantification of uncertainty and sampling quality in molecular simulations [Article v1.0]", *Living J. Comput. Mol. Sci.* **1**, 5067 (2018). doi:10.33011/livecoms.1.1.5067 | General checklist: tiered approach, block averaging, independent replicas, effective sample size, reporting | Not yet in project |
| 6 | W. Yang, R. Bitetti-Putzer, M. Karplus, "Free energy simulations: Use of reverse cumulative averaging to determine the equilibrated region and the time required for convergence", *J. Chem. Phys.* **120**, 2618–2628 (2004). doi:10.1063/1.1638996 | Reverse cumulative averaging; forward/reverse convergence plots | Not yet cited (the project's forward/reverse plot uses the same idea) |
| 7 | P. V. Klimovich, M. R. Shirts, D. L. Mobley, "Guidelines for the analysis of free energy calculations", *J. Comput.-Aided Mol. Des.* **29**, 397–411 (2015). doi:10.1007/s10822-015-9840-9 | Alchemical analysis: TI/BAR/MBAR comparison, per-window overlap, forward/reverse time convergence, dU/dλ per window | Not yet in project |

Related, optional: Mey et al., "Best practices for alchemical free energy calculations", *Living J. Comput. Mol. Sci.* **2**,
18378 (2020), doi:10.33011/livecoms.2.1.18378 (not yet in project). B. Efron and R. Tibshirani, *An Introduction to the
Bootstrap* (Chapman & Hall, 1993) for (block) bootstrap.
