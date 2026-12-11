#!/usr/bin/env python
"""Generic convergence / equilibration / error-bar check for any MD time series.

Needs numpy, scipy (optional) and matplotlib only.

Input : 1-column or multi-column text (.dat/.txt/.xvg, '#' and '@' lines skipped) or .npy (1D or 2D, time along axis 0).
        Each column is one run / window / replica of the same observable.
Output: one PNG per column (<out>_col<k>.png) with 6 panels:
        (a) raw trace + block means, fixed and automatic burn-in cuts
        (b) histogram, first vs second half (after the cut)
        (c) autocorrelation function + statistical inefficiency g
        (d) standard error (SE) of the mean vs block length (Flyvbjerg-Petersen)
        (e) forward (0->t, solid) / reverse (t->end, dashed) estimate, +/-1 SE bands (5 blocks of the data used)
        (f) independent fifths of the run: mean of each fifth +/- block SE
        and a short verdict per column printed to stdout. With >1 column it also prints the between-run scatter.

Usage : python convergence_check.py data.dat --dt 0.002 [--unit ps] [--t0 1.0] [--skip-first-col] [--out prefix]
"""
import argparse
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ---------------------------------------------------------------- statistics
def acf(x, nmax=None):
    """Normalised autocorrelation function via FFT."""
    x = np.asarray(x, float) - np.mean(x)
    n = len(x)
    f = np.fft.rfft(x, 2 * n)
    c = np.fft.irfft(f * np.conj(f))[:n]
    c /= c[0] if c[0] > 0 else 1.0
    return c[: nmax or n]


def stat_ineff(x):
    """g = 1 + 2 sum_k (1 - k/N) C(k), summed until C first drops to <= 0 (Chodera 2016 / pymbar style)."""
    n = len(x)
    if n < 4 or np.var(x) == 0:
        return 1.0
    c = acf(x)
    g = 1.0
    for k in range(1, n - 1):
        if c[k] <= 0:
            break
        g += 2.0 * c[k] * (1.0 - k / n)
    return max(g, 1.0)


def detect_equil(x, nskip=None):
    """t0 index that maximises N_eff = (N - t0)/g(t0); t0 searched over the first half (Chodera 2016)."""
    n = len(x)
    nskip = nskip or max(1, n // 200)
    best = (0, 1.0, 0.0)
    for t0 in range(0, n // 2, nskip):
        g = stat_ineff(x[t0:])
        neff = (n - t0) / g
        if neff > best[2]:
            best = (t0, g, neff)
    return best  # t0, g, N_eff


def block_se(x, b):
    """SE of the mean from non-overlapping blocks of b samples; also the uncertainty of that SE."""
    nb = len(x) // b
    if nb < 2:
        return np.nan, np.nan, nb
    m = x[: nb * b].reshape(nb, b).mean(1)
    se = m.std(ddof=1) / np.sqrt(nb)
    return se, se / np.sqrt(2.0 * (nb - 1)), nb


def blocking_curve(x, min_blocks=4):
    bs, se, dse, nbs = [], [], [], []
    b = 1
    while len(x) // b >= min_blocks:
        s, d, nb = block_se(x, b)
        bs.append(b); se.append(s); dse.append(d); nbs.append(nb)
        b = int(np.ceil(b * 1.5)) if b > 1 else 2
    return np.array(bs), np.array(se), np.array(dse), np.array(nbs)


def plateau(bs, se, dse, nbs, min_blocks=16):
    """Plateau SE = mean SE of the three longest block lengths that still have >= min_blocks blocks.
    'Plateau reached' if those three agree within 2 x their own uncertainty and the last is not the largest by more
    than 1 uncertainty above the first (still rising); otherwise the SE is a lower bound."""
    ok = np.where(nbs >= min_blocks)[0]
    if len(ok) < 3:
        return (se[ok[-1]] if len(ok) else np.nan), (bs[ok[-1]] if len(ok) else 1), False
    i = ok[-3:]
    reached = (se[i].max() - se[i].min()) <= 2.0 * dse[i].max() and se[i[-1]] - se[i[0]] <= dse[i].max()
    return se[i].mean(), bs[i[-1]], bool(reached)


def five_block_se(x):
    s, _, _ = block_se(x, max(1, len(x) // 5))
    return s


# ---------------------------------------------------------------- one series
def analyse(x, dt, unit, t0_fixed, label, out_png):
    n_all = len(x)
    t_all = np.arange(n_all) * dt
    i_fix = int(round(t0_fixed / dt)) if t0_fixed else 0
    i_auto, g_auto, neff_auto = detect_equil(x)
    xf = x[i_fix:]
    xa = x[i_auto:]
    n = len(xf)
    g = stat_ineff(xf)
    tau = 0.5 * g * dt                       # integrated autocorrelation time (time units)
    T = n * dt
    bs, se, dse, nbs = blocking_curve(xf)
    se_pl, b_pl, reached = plateau(bs, se, dse, nbs)
    se_g = xf.std(ddof=1) * np.sqrt(g / n)
    se_naive = xf.std(ddof=1) / np.sqrt(n)
    m_fix, m_auto = xf.mean(), xa.mean()
    se_auto = xa.std(ddof=1) * np.sqrt(stat_ineff(xa) / len(xa))

    # halves test with block SE (plateau block length, at least 2 blocks per half)
    h = n // 2
    bh = max(1, min(b_pl, h // 2))
    s1, _, _ = block_se(xf[:h], bh)
    s2, _, _ = block_se(xf[h:], bh)
    dz = (xf[h:].mean() - xf[:h].mean()) / np.sqrt(s1 ** 2 + s2 ** 2)

    # forward / reverse
    ts = np.unique(np.linspace(max(10, n // 50), n, 50).astype(int))
    fw = np.array([xf[:k].mean() for k in ts]); fw_se = np.array([five_block_se(xf[:k]) for k in ts])
    rs = ts[ts < n - max(10, n // 50)] - ts[0]
    rs = np.unique(np.r_[0, rs])
    rv = np.array([xf[k:].mean() for k in rs]); rv_se = np.array([five_block_se(xf[k:]) for k in rs])

    # independent fifths
    k5 = 5
    L5 = n // k5
    f5 = np.array([xf[j * L5:(j + 1) * L5].mean() for j in range(k5)])
    f5se = np.array([block_se(xf[j * L5:(j + 1) * L5], max(1, min(b_pl, L5 // 4)))[0] for j in range(k5)])

    # ---------------- verdict
    flags = []
    if T < 50 * tau:
        flags.append(f"run length {T:.3g} {unit} < 50 x tau_int ({50*tau:.3g} {unit}): too short for a reliable SE")
    if not reached:
        flags.append("SE vs block length has no plateau: quoted SE is a lower bound")
    if abs(dz) >= 2:
        flags.append(f"first vs second half differ by {dz:+.1f} SE: drift")
    if abs(m_fix - m_auto) > max(se_pl, se_auto):
        flags.append(f"fixed-cut and automatic-cut means differ by more than 1 SE: start not equilibrated")
    drift = abs(dz) >= 2 or abs(m_fix - m_auto) > max(se_pl, se_auto)
    verdict = ("NOT CONVERGED" if drift else
               "UNDECIDABLE (too short / no plateau)" if flags else "CONVERGED within SE")

    print(f"== {label}: {verdict}")
    print(f"   N={n_all} samples, dt={dt} {unit}; fixed cut {i_fix*dt:.3g} {unit}, automatic cut {i_auto*dt:.3g} {unit}"
          f" (N_eff={neff_auto:.0f})")
    print(f"   mean (fixed cut) = {m_fix:.5g} +/- {se_pl:.2g} (SE, plateau, block {b_pl*dt:.3g} {unit})")
    print(f"   mean (auto  cut) = {m_auto:.5g} +/- {se_auto:.2g} (SE from g)")
    print(f"   g = {g:.1f}, tau_int = {tau:.3g} {unit}, N_eff = {n/g:.0f}, run/tau_int = {T/tau:.0f}")
    print(f"   SE naive (iid) = {se_naive:.2g}, SE from g = {se_g:.2g}, SE plateau = {se_pl:.2g}")
    print(f"   halves z = {dz:+.2f}; fifths: " + ", ".join(f"{v:.4g}" for v in f5))
    for f in flags:
        print("   ! " + f)

    # ---------------- figure
    fig, ax = plt.subplots(2, 3, figsize=(15, 8.5))
    a = ax[0, 0]
    a.plot(t_all, x, lw=0.4, color="0.6", label="raw")
    bl = max(1, min(b_pl, n // 10)) if reached else max(1, n // 20)
    nbk = n_all // bl
    bm = x[: nbk * bl].reshape(nbk, bl).mean(1)
    a.step(t_all[: nbk * bl : bl] + 0.5 * bl * dt, bm, where="mid", color="C0", lw=1.5,
           label=f"block means ({bl*dt:.3g} {unit})")
    a.axvline(i_fix * dt, color="k", ls=":", label=f"fixed cut {i_fix*dt:.3g}")
    a.axvline(i_auto * dt, color="C3", ls="--", label=f"automatic cut {i_auto*dt:.3g}")
    a.set(xlabel=f"t ({unit})", ylabel="x", title="(a) raw trace and block means"); a.legend(fontsize=7)

    a = ax[0, 1]
    bins = np.histogram_bin_edges(xf, 50)
    a.hist(xf[:h], bins, histtype="step", color="C0", density=True, label="first half")
    a.hist(xf[h:], bins, histtype="step", color="C1", density=True, label="second half")
    a.set(xlabel="x", ylabel="density", title=f"(b) halves, z = {dz:+.1f}"); a.legend(fontsize=7)

    a = ax[0, 2]
    nl = min(n - 1, max(20, int(10 * g)))
    c = acf(xf, nl)
    a.plot(np.arange(nl) * dt, c, color="C0")
    a.axhline(0, color="k", lw=0.5)
    a.axvline(tau, color="C3", ls="--", label=f"tau_int = g dt/2 = {tau:.3g} {unit}")
    a.set(xlabel=f"lag ({unit})", ylabel="ACF", title=f"(c) autocorrelation, g = {g:.1f}, N_eff = {n/g:.0f}")
    a.legend(fontsize=7)

    a = ax[1, 0]
    a.errorbar(bs * dt, se, dse, fmt="o-", ms=3, color="C0", label="block SE (bar = its own SD)")
    a.axhline(se_naive, color="0.5", ls=":", label="iid SE (wrong if correlated)")
    a.axhline(se_pl, color="C3", ls="--", label=f"{'plateau' if reached else 'lower bound'} {se_pl:.2g}")
    a.set(xscale="log", xlabel=f"block length ({unit})", ylabel="SE of mean",
          title="(d) SE vs block length" + ("" if reached else " - no plateau"))
    a.legend(fontsize=7)

    a = ax[1, 1]
    tf = ts * dt; tr = rs * dt
    a.plot(tf, fw, color="C0", label="forward: data 0 -> t")
    a.fill_between(tf, fw - fw_se, fw + fw_se, color="C0", alpha=0.2)
    a.plot(tr, rv, color="C1", ls="--", label="reverse: data t -> end")
    a.fill_between(tr, rv - rv_se, rv + rv_se, color="C1", alpha=0.2)
    a.set(xlabel=f"t after cut ({unit})", ylabel="estimate (mean)",
          title="(e) forward / reverse, bands = ±1 SE (5 blocks)")
    a.legend(fontsize=7)

    a = ax[1, 2]
    a.errorbar(np.arange(1, k5 + 1), f5, f5se, fmt="o", color="C0", capsize=3)
    a.axhline(m_fix, color="k", lw=0.8, label="full mean")
    a.axhspan(m_fix - se_pl, m_fix + se_pl, color="0.8", alpha=0.6, label="±1 SE (plateau)")
    a.set(xlabel="fifth of run", ylabel="mean of fifth", xticks=range(1, k5 + 1),
          title="(f) independent fifths, bars = ±1 block SE")
    a.legend(fontsize=7)

    fig.suptitle(f"{label}: {verdict}", fontsize=12)
    fig.tight_layout()
    fig.savefig(out_png, dpi=110)
    plt.close(fig)
    return m_fix, se_pl, verdict


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data")
    p.add_argument("--dt", type=float, required=True, help="time between samples")
    p.add_argument("--unit", default="ps")
    p.add_argument("--t0", type=float, default=0.0, help="fixed burn-in to discard (time units)")
    p.add_argument("--skip-first-col", action="store_true", help="first column is time")
    p.add_argument("--out", default="conv")
    a = p.parse_args()
    if a.data.endswith(".npy"):
        d = np.load(a.data)
    else:
        d = np.loadtxt(a.data, comments=("#", "@"))
    d = d.reshape(len(d), -1)
    if a.skip_first_col:
        d = d[:, 1:]
    res = []
    for k in range(d.shape[1]):
        x = d[:, k][np.isfinite(d[:, k])]
        res.append(analyse(x, a.dt, a.unit, a.t0, f"column {k}", f"{a.out}_col{k}.png"))
    if len(res) > 1:
        m = np.array([r[0] for r in res]); s = np.array([r[1] for r in res])
        sem = m.std(ddof=1) / np.sqrt(len(m))
        print(f"== {len(m)} runs: mean of means = {m.mean():.5g}, between-run SEM = {sem:.2g}, "
              f"typical within-run SE = {np.median(s):.2g}")
        if sem > 2 * np.median(s) / np.sqrt(len(m)):
            print("   ! runs scatter more than their own SEs allow: within-run SEs are too small or runs sample "
                  "different states")


if __name__ == "__main__":
    sys.exit(main())
