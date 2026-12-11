# Evidence behind the convergence rules (numbers and sources)

R = /share/crsp/lab/chenl72/yuanmis1/constant_pH. "KB x" = `cd R/kb && ./kb.py get x`; "#n" = `./kb.py finding list`.

## Literature actually referenced by the project (cite only these as project practice)
| Method | Where referenced |
|---|---|
| Automatic equilibration, t0 = argmax N_eff = (N − t0)/g (Chodera, JCTC 12, 1799 (2016)) | R/work/dabco_smoke/analysis/ti_analysis.py:10, R/work/dabco_smoke/README.md:81, R/work/imidazole_p2/ti_edges/conv.py:2, ti_prop.py:1, R/work/send_local/imid_p2_results/README.txt:4; implemented as `ginef`/`window` in R/work/sm14_hbfires_fit1d/fit1d.py:33-52 |
| Flyvbjerg–Petersen blocking (SE vs block length; still rising = block too short) | R/report/gen/blocking.py:1-4 |
| Statistical inefficiency g from integrated ACF (initial positive sequence), SE = sd·√(g/N) | ti_analysis.py step 3; fit1d.py ginef |
| AR(1) per-window SE propagated through the integral (archive estimate_error.py) | KB gate1-asp-reference-numbers, ceiling-argument-is-wrong |
| li2024 block procedure for TI error | KB model-compound-ti-result |
| Replica exchange by Gibbs/independence sampling (Chodera & Shirts, JCP 135, 194110 (2011)) | R/work/xtb_sm14/phrex3/rex_gibbs.py:11, manuscript refs.bib Chodera2011 |
| MBAR (Shirts & Chodera 2008) | manuscript/overleaf/refs.bib Shirts2008mbar |
| Hayes ALF schedule (200 short + 10 long cycles, pool last 5) | KB alf-hayes-schedule, alf-sources-and-papers |
| λ-ABF dynamic-λ TI (Lagardère … Hénin, JCTC 2024) | KB ref-lambda-abf |

Not found in the KB or project files (do not cite as project practice unless added): Grossfield et al. 2018 LiveCoMS
uncertainty, Klimovich/Shirts/Mobley 2015, Yang 2004 forward/reverse, Mey et al. 2020 LiveCoMS.

## Settled user rules (with dates)
- Forward/reverse on same axes, y = estimate ±1 SE, reverse t→end, unequal windows: dotted line + stop 2 ps before
  (project-plotting SKILL.md "Convergence", approved 2026-12-07: "for reverse line, plot from back to front, each point
  uses t to t_f"). Template /pub/yuanmis1/deck_hbfires/gen/iter/conv_ts.py.
- user_corrections.md (project-plotting) #78-83: error vs t with TI ±SE shaded (2026-11-03); TI's own error vs t first
  (2026-11-03); forward and reverse "starting from last t and go to 0" (2026-11-13, 2026-11-27); separate figures per
  Hamiltonian; block-average SE vs block length before summary bars (2026-10-23, 2026-10-28); pKa vs t always (2026-11-06).
- #61-64: TI is ground truth with grey ±SE band; best same-Hamiltonian TI only; error bars defined; error bars at run end
  points and propagated into final pKa (2026-11-17).
- #67, #69: no artificial zeroing (2026-10-28); no smoothing (2026-09-23).
- Memory: rex-error-vs-time, rex-vs-best-ti, error-bars-defined, no-smoothing, rex-mixing-metric, no-cost-metric,
  qualitative-first (MEMORY.md folder).
- lhs-phrex-protocol SKILL.md step 6: convergence forward (CUMUL=1 BLOCK_PS=10) and backward (REVERSE=1), conv_plot.py,
  micro_conv_plot.py; "works" = leftovers < 2 kT and pKa within ~0.5 and forward/backward meeting.

## SM14 hbFIRES r2SCAN-3c 1D TI (2026-12-07)
- conv_cause_B (#278): edge B λ 0.05 and edge A λ 0: fixed QM partner water switches donating/not; B 0.05 dU/dλ
  donating vs not −37.3 vs −54.6 (orig), −26.4 vs −56.9 (redo); redo halves −28.8 → −52.2 track donation 0.9 → 0.2;
  transitions orig 3, redo 1. A 0: donation fraction orig 0.03 vs redo 0.61 explains +15 of +12.8; orig also N16
  inversion (h16 < 0 17 %, dU/dλ +26.8 vs +1.6). 40 ps gives ~2–8 transitions: not averaged. Weight 0.05 × 25 kcal/mol.
  Edge B λ ≥ 0.2: −φ(Cl⁻) term is the largest fluctuation (SD 12–14 → 8–10 after removal); Cl⁻ first shell 5–10 ps slow
  part, SE rises to 6–8 ps blocks, 2 ps SE ~1.5–2× too small. Edge B ΔA 22 ps → now −2.35 kcal/mol (1.7 pKa), Cl⁻ part −2.26.
  Rejected causes listed there (Cl⁻ distance, hydration counts, torsion |r| < 0.4). Files R/work/sm14_hbfires_ti/conv_cause_B/.
- decomp_ion (#279): q_Cl9 = −λ_B; Hellmann–Feynman ⇒ dU/dλ_ion = −φ(Cl9) exactly (Ewald exact to 2e-13). Slope dU/dλ
  vs ion term 0.95–1.2; at λ 0.8 (39 ps) block SE: rest flat 0.5–0.75 for 0.5–8 ps blocks, ion and total rise to ~1.5
  at 6 ps. Edge B ΔA change +2.12 = ion +2.24 + rest −0.12 ⇒ drift is slow Cl⁻ solvation; rest converged at 22 ps.
  R/work/sm14_hbfires_ti/decomp_ion/summary.txt.
- Methylammonium/acetic 44 ps 1-QM-water TI (conv_cause finding, 2026-12): forward and backward over the last 10 ps within
  0.17 (MA) / 0.30 (ACE) kcal/mol of the 42 ps value; MA forward needed ~24 ps to get inside 0.5 pKa; MA l0.05 halves
  −14.7 (−3.5 SE), 18 switches, jump +26. /pub/yuanmis1/returned_1129/conv_cause/summary.txt.
- Automatic cuts (auto.json): many windows cut at 8–19 ps (e.g. MA hold-off 12.25, 12.25, 19.25 ps), so early 10–15 ps
  matter. Reference methylammonium 375.49 ± 0.48 (fixed) vs 376.11 ± 0.49 (auto).
- Tail check (this week): last 5 ps of methylammonium 1.7 kcal/mol low; at ~2σ noise vs trend undecidable; realistic SE
  ±1 kcal/mol, not ±0.5.

## Earlier TI evidence
- Imidazole 11-window 40 ps (KB imidazole-ti-window-propagation, imidazole-ti-set-b): per-window t_eq + g; window SE
  0.6–1.9 kcal/mol; independent σ(ΔA) 0.29–0.43 vs same-sign bound 0.94–1.30; set B − set A χ² ≈ 4.5/4 ⇒ independent
  propagation realistic; pooled error = max(propagated, |A−B|/2).
- SM14 N9 drift (KB sm14-n9-slow-solvation): all windows seeded from one dication frame ⇒ fixed-sign drift; λ 0.2 half
  shift +8.0 kcal/mol, τ 1.1–1.4 ps at λ ≤ 0.2 (2–9× others).
- p2 REX vs 5-window TI (KB p2-rex-vs-ti-gap): gap in TI window means (+1.66 / −2.62 pKa), windows still drift 0.4–3.2
  kcal/mol over the last 5 ps; REX per-λ means flat after ~100 ps.
- Asp per-sample spread 0.006382 Ha (2.94 pKa) was mislabelled as SE; true SEM 0.18–0.3 pKa (KB gate1-asp-reference-numbers).
- DABCO N2 λ=0 edge (#276): donation switch lifetime > 15 ps causes −50 of a −70 kcal/mol step; do not change the fit
  model for a sampling problem.

## pH-REX / λ-dynamics evidence
- ion-lag (#280, imidazole p2 w5s0, 124 crossings): τ_shell 2.7 ± 0.8 ps, transit 0.2→0.8 1.7 ps, median time between
  crossings 28 ps (LHS 22), lag force < kT, λ-histogram barrier 3.2 / 2.2 kcal/mol ⇒ rate set by barrier.
- phrex_slow_export (#281): methylammonium-bias imidazole pH-REX 50 ps: 35 crossings, anion share 0 at pH 23–25;
  Latin-square run settles within 0.5 of TI at 28 ps (pKa2) / 59 ps (pKa1).
- KB ap-coverage-gate-ignores-staleness: 24/24 bins "covered" while λ had not visited > 0.8 for 72 ps; true uncertainty
  ~1 pKa, 5× quoted σ; with 2 transitions σ sees only within-basin scatter.
- KB hysteresis-must-be-bin-matched: 1.43 pKa bin-matched hysteresis vs −0.02 from the global split.
- KB imidazole-abf-edge-bias: ABF corner from bin centres overestimates by 0.3–0.5 pKa; take values at the exact edge.
- KB imidazole-pka-errors-quoted / mbar-pooled-imidazole: per-slot MBAR bootstrap 0.03–0.05 far too small; blocking g
  10–55 vs ACF g ~5× too small at the wall; pooled MBAR pKa1 0.5–0.7 below ABF ⇒ block SD underestimates when runs drift.
- Crossing rate vs barrier ≈ ×5 per kcal/mol; target ≤ 2 kT leftover for r2SCAN-3c lengths (this week's design note).

## Latin-square per-window check (2026-12-07, R/work/lhs_conv/: lhs_conv.py, lhs_conv.json, {SM14,DABCO}_site{0,1}.png)
- SM14 r2SCAN-3c + 1 QM water, 20 ps windows: N16 at λ = 0 windows drift most — (0,0) N16 mean 52 → 27 kcal/mol over the run
  (halves −23.5, −3.3 SE); (0.8,0) N16 −15 → +15 over the first 8 ps (5 ps fixed discard does not cover it). N9 drift (0.6,0.2) −9.6
  (−3.2 SE), (0.8,0.2) −5.7 (−2.5 SE). Others 1–4 kcal/mol between halves.
- DABCO: (0.2,0.8) N1 +7.6 (+2.8 SE), (0.6,0.4) N1 −4.9 (−3.7 SE); (0,0), (0,1) at 40 ps move 12–14 between halves within large SE.
- A 5–10 kcal/mol window-mean shift moves the fitted landscape ~1–2 kcal/mol ≈ the 2 kT target → run this check before every fit.

## Derived rules (not KB facts; stated by the main agent 2026-12-07)
- Crossing rate ≈ ×e^(1/0.593) ≈ ×5 per kcal/mol of λ barrier (Arrhenius at 298 K), calibrated on xTB pH-REX: ~2.2 kcal/mol barrier →
  median ~22 ps between crossings per site (ion_lag finding).
- ≤ 2 kT leftover target = lhs-phrex-protocol skill validation criterion ("all edge leftovers < 2 kT").
- "Settled" for running pKa = stays within ±0.5 pKa of the reference until the end (definition used in deck_phrex_slow export).
