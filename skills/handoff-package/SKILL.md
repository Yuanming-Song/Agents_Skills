---
name: handoff-package
description: Build a portable handoff package (tarball + README + cluster.conf + launcher + benchmark + start frames) so another person can run our QM/MM constant-pH workflows - fixed-λ TI windows or pH replica exchange - on another cluster or a workstation without Slurm. Use whenever the user asks for "handoff", "run files for someone", "package for Chenghan / a collaborator", "put it in the share dir", or a run that cannot be done on HPC3.
---

# Handoff package for QM/MM constant-pH runs

R = /share/crsp/lab/chenl72/yuanmis1/constant_pH. Never write /dfs9. Package dirs: R/handoff/<name>/.
Tarballs: /share/crsp/lab/chenl72/share/constant_pH/ (group chenl72_lab_share, mode 640).

## Templates (copy, do not write from scratch)
- R/handoff/qmmm_ti_skeleton/ - molecule-agnostic TI scripts; an instance = skeleton + molecule.json + molecule files.
- R/handoff/methylamine_r2scan_ti/ (N-H, 11 atoms QM), acetate_r2scan_ti/ (O-H), dabco_r2scan_ti/ (24 QM atoms; best README).
  Copy: qmmmrun, run_window.sb, check_windows.py, build_windows.py, molecule.py, cluster.conf, env/, vendor/, bench/,
  analysis/ti_analysis.py, mm_prequil/. Change only molecule data and the README.
- pH-REX: R/work/imidazole_p2/phrex24_lhs/ (run_w5_12.sb, template/, rex_nswap_log.py, read_rexlog.py, corner_zero.json)
  and R/work/imidazole_p2/ti_lhs/prep_starts_lhs.py; protocol values in the lhs-phrex-protocol skill. These run scripts
  are HPC3-specific (module loads, /pub paths, account): make them portable before shipping (rules below).
- templates/README_template.md (section order) and templates/check_portable.sh (path and layout check) in this skill.

## Rules (user corrections)
1. README line 1 = title; then ONE sentence that says what this is (e.g. "methylamine + 1 QM water r2SCAN-3c TI, 11 λ windows").
2. README sections in this order: Requirements, Setup, Running (launcher, benchmark, restart, analysis), Layout, Purpose, Method.
   No changelog section and no "what changed since version X" history in the README.
   Exception: if an earlier package was already sent, one short "From an installed <name> package" section after the
   opening sentence: QM-size table + the exact copy commands to reuse their installed env/cluster.conf/vendor.
3. Write for a general expert reader. Do not address a person, do not name the recipient, no "you will" stories.
4. State only what the package does. No "not tested", "what this is not", "limitations we did not check" statements.
   Hardware line: "version used: <GPU>, driver <x>", not "tested on".
5. Requirements = table of every package with the exact version used (GPU/driver, CUDA, python env file, gpu4pyscf,
   CuPy, PySCF, dftd4/gCP, numpy/scipy, i-PI + patch, LAMMPS + packages, MPI, scheduler or none, CUDA MPS).
   Ship env/environment.yml and env/requirements_check.py (imports, versions, 1-water r2SCAN energy+gradient on GPU,
   last line "ALL REQUIREMENTS FOUND").
6. No hard-coded directories, users, accounts, partitions, module names or GPU types in any script. All site settings in
   ONE cluster.conf (bash, each line `KEY=${KEY-default}  # comment`, env vars override). Paths inside the package relative
   to its root. Keys: SCHEDULER (slurm|local, default slurm iff sbatch on PATH), GPU_IDS, PARTITION, GRES, ACCOUNT, TIME,
   EXCLUDE, SBATCH_EXTRA, CPU_PARTITION, CPU_ACCOUNT, CPU_BASE, CPU_PER_WIN, MEM_BASE_GB, MEM_PER_WIN_GB, SYNC_S,
   NODE_TMP, CPH_ENV, IPI_DIR, LMP, MPIRUN, MPIRUN_N, PYTHON_CPU, SITE_SETUP, CPU_SETUP. Empty = scheduler default.
7. Must run without Slurm: SCHEDULER=local runs the same job script with `bash` under nohup, round-robin over GPU_IDS,
   logs in logs/, prints the PID. Job scripts read SLURM_* only with fallbacks (job id = PID, submit dir = package dir).
8. One-command launcher (`<mol>qmmmrun` -> qmmmrun): `-replicas N -rangei I -rangej J`, `-windows a,b`, `-all -replicas N`,
   `-list` (index, λ, status), `-nstep`, `-force`, `-dry-run`, Slurm overrides, `-gpu`. Stop with a clear ERROR and submit
   nothing when: index outside the grid, I > J, J-I+1 != N, list length != N, duplicate index, window fails check_windows.py.
   Warn (and skip) DONE windows; warn on FAILED. `-all` says how the last job is packed.
9. Benchmark script (bench/submit_bench.sh -> bench.sb -> summarize.py): N copies of one window for N in 1 2 4 6 8 12,
   production settings, CUDA MPS; prints s/step per replica, aggregate ps/day per GPU, peak memory, saturation point
   (< 5 % gain or failure) and the recommended N (smallest N with >= 95 % of best). Works in local mode. Give our
   reference numbers for one GPU type in the README.
10. Ship MM-pre-equilibrated start frames (mm_prequil/: classical alchemical CGenFF windows, ~5-10 ps each, frames/ +
    results.txt), and windows/ already built and passing check_windows.py. Include the scripts that remake them.
11. Define hbFIRES in one or two sentences (reader knows FIRES): FIRES applied to the one water H-bonded to the titrating
    site; that water is QM and a FIRES wall keeps it the nearest water so it does not exchange with MM solvent.
    Say which walls are on (hold / no-transfer) and the one switch that turns the hold wall off.
12. Compare the QM region with methylammonium: table of QM atoms (solute + water), electrons, basis functions, s/step at
    the same packing on the same GPU.
13. Restart = rerun the same command; document RESTART / simulation.chk / DONE / FAILED and TERM handling.
14. Purpose/Method: system (atoms, waters, ions, box, net charge vs λ), QM region, dynamics, λ convention (λ = 1
    protonated), window grid, restraints with formulas and constants, analysis formula (ΔA, SE, pKa vs methylammonium).
    No sentence that pre-states the result (e.g. drop "the result is the pKa reference").
15. Share dir: ONE tarball per package (no loose files, no unpacked trees), name `<mol>_hbfires_<method>_<kind>.tar.gz`
    with the same top directory name; package dir name = tarball stem. Exclude logs/*, __pycache__, bench/results,
    mm_prequil/runs scratch, cupy/jax caches, trajectories not needed to start. Rebuild the tarball after ANY package
    edit (check: tarball mtime > newest file in the package). Keep ~ < 100 MB; check `df -i` quota (CRSP file count).
16. Draft message (in the reply to the user, not a file): 3-5 lines - what it is, full tarball path, how start frames
    were made (MM pre-equilibration, x ps per window), first command to run. No method detail; the README has it.

## pH-REX handoff (extra content)
- Launcher `<mol>phrex`: one job runs all replicas (one per pH) packed on G GPUs under MPS; options `-phs a:b:...`
  (colons; or `-ladder start,stop,step`), `-gpus`, `-nstep`, `-stride`, `-dry-run`; check that the number of pH values
  equals the replica dirs, the ladder is increasing and unique, every rep<k> has start files, bias files exist; else ERROR.
- Config: ladder (default from lhs-phrex-protocol: spacing 1, covers every pKa estimate by >= 5 units), STRIDE 1000 steps
  (1 ps), NSWAP = nrep^3, θ mass 1.62741325e3 a.u., θ tau 1 ps, wall_k 1e5, pwise W 0.25 / K 100, atom tau 10 ps,
  ABF off - in a phrex.conf or molecule.json, not in the job script. State in the README which values are protocol-fixed.
- Ship: patched i-PI (vendor/, with the lambda-dynamics engine, CPH_REX_* exchange hooks, static_pair, patch file),
  exchange controller rex_nswap_log.py, template/ (driver, nvt_phrex.xml with placeholders, lmp.in, data, group files,
  bias site0_lhs.dat site1_lhs.dat lhs_cross.json static_flattener_*.dat, corner_zero.json), prep_starts_lhs.py +
  the Latin-square windows' end frames and fit json it needs (or ship rep<k>/ start files already made).
- Restart/resume: rerunning the same command resumes replicas from RESTART/simulation.chk and the exchange state from
  rex/labels.json + rep<k>/rex_block.txt; document resume_steps.txt (λ step counter restarts at 0) and the TERM handler.
- Watchdog: restart a dead driver (cold SCF, max 5 per replica); document it.
- Analysis to include: read_rexlog.py (verifies every swap), alf_prod.py, conv_plot.py / micro_conv_plot.py, mbar_phrex.py,
  state_fit_analysis.py - with molecule constants moved to config (they hard-code imidazole values; see
  lhs-phrex-protocol "Analysis scripts"). Expected outputs listed in README: rep<k>/lambda.dat, rex/rex.log,
  rex/attempts_<job>.{bin,txt}, per-pH state fractions, pKa1/pKa2.
- Benchmark: replicas per GPU (1..nrep) for the pH-REX job, same summary as TI.

## Build and verify (before shipping)
1. Assemble in R/handoff/<name>/ from the templates; fill molecule.json; build windows / rep starts; check_windows.py clean.
2. `bash templates/check_portable.sh R/handoff/<name>` (this skill): no /share/crsp, /pub, /dfs, /data/homezvol, /tmp/<user>,
   yuanmis1, chenl72, hpc3, partition/account names (cluster.conf comments may show examples), `module load` in scripts;
   required files, launcher, SCHEDULER key; no __pycache__/caches/logs/bench results; README title, no "not tested"/changelog.
3. Smoke test, both modes, 2 steps: `SCHEDULER=local ./qmmmrun -windows 0 -replicas 1 -nstep 2 -gpu 0` inside a GPU
   allocation (sbatch per hpc-job-management), then the Slurm path with `-nstep 2`; pH-REX: 2 replicas, `-nstep 2 -stride 1`.
   Run in a COPY of the package (scratch), so no outputs enter the shipped tree. Check dhdl lines, exit status, RESTART.
   Also `-dry-run` cases for each launcher error (out of range, count mismatch). Run requirements_check.py --gpu-test.
4. Bench once on one GPU type and put the numbers in the README.
5. `tar czf <share>/<stem>.tar.gz -C R/handoff --transform 's,^<dir>,<stem>,' --exclude-from=...` ; `tar tzf | wc -l`;
   chmod 640, chgrp chenl72_lab_share. Unpack into scratch and rerun check_portable.sh on the unpacked tree.
6. Give the user: tarball path, README draft, the short draft message. Record the package in the KB (path, date, contents).
