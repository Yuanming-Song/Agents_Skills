---
name: run-phrex
description: Set up, benchmark, launch, monitor, resume and stop the <molecule> <TI | pH replica-exchange> run of this package on a new machine (Slurm cluster or workstation). Use before the first command on a new machine, before every launch or relaunch, and when a run looks stuck.
---
<!-- TEMPLATE: copied from the histamine pH-REX package (2026-12-11). Replace <...> and the molecule-specific lines
     (sites, reference numbers, protocol values); for a TI package rename run-phrex/analyse-phrex to run-ti/analyse-ti and
     replace ladder/exchange steps by window selection (-windows / -replicas -rangei -rangej) and ΔA/pKa analysis. -->

# Run the pH-REX job

All commands run from the package root. Settings: `cluster.conf` (site) and `phrex.conf` (ladder, packing, protocol).
Environment variables override both files. Read `docs/running.md` for every launcher option.

## 1. Configure the machine (cluster.conf only)
- Fill only `cluster.conf`: SCHEDULER, PARTITION, ACCOUNT, GRES (keep the word NGPU), GPUS_PER_NODE, TIME, EXCLUDE,
  CPH_ENV (conda prefix from `env/environment.yml`), LMP, MPIRUN, PYTHON_CPU, SITE_SETUP (module loads), CUPY_CACHE_DIR.
- Do not edit the scripts. If a script must change for the site, report the exact change to the package owner.
- Put CUPY_CACHE_DIR on a persistent disk, one directory per GPU type. Without it, each job compiles GPU kernels for ~10 min.
- Find GPUs per node of the partition (Slurm: `sinfo -p <partition> -o "%N %G %c %m"`) and set GPUS_PER_NODE.
- Check the setup in a GPU allocation: `python -I env/requirements_check.py --gpu-test`. Last line must be
  `ALL REQUIREMENTS FOUND`.

## 2. Benchmark replicas per GPU (before the first production run)
- `bench/submit_bench.sh -nlist "1 2 3 4"` (Slurm) or `SCHEDULER=local bench/submit_bench.sh -gpu 0 -nlist "1 2 3 4"`.
- Read `bench/results/<job>/summary.txt`: s/step per replica, aggregate throughput per GPU, peak GPU memory, recommended N.
- Choose replicas per GPU = the recommended N, if peak memory is below 80 % of the GPU memory. GPU memory grows during a run.
- Reference: A30 24 GB, 1/2/3/4 replicas per GPU: 1.95/2.61/3.29/4.15 s/step per replica, 6.6/10.5/13.8/15.7 GB peak.

## 3. Choose the ladder to fit the hardware
- One replica per pH. All replicas must run in ONE job: the exchange is a barrier for all replicas.
- Replicas ≤ GPUs × replicas per GPU. The launcher checks this and stops with an ERROR that suggests a coarser spacing,
  a narrower margin or more GPUs. Do not use `-force` to pack more replicas than the benchmark supports.
- Default ladder: PKA_LIST ± PH_MARGIN, spacing PH_SPACING (phrex.conf). Explicit: `-ph-min A -ph-max B -dph D` or `-phs 3:4:5`.
- GPUs on more than one node: set GPUS_PER_NODE (or `-nodes N`). The launcher requests one Slurm job over
  ceil(G / GPUS_PER_NODE) nodes; the job starts one worker per node and puts the exchange files in `<run>/rex_live_<job>`
  on the shared file system. Local mode (no Slurm) runs on one machine only.
- Ask the person who owns the compute before changing the ladder from the agreed one, and state the cost (step 4).

## 4. Cost before launch
- GPU-hours = GPUs × wall hours. Wall hours ≈ NSTEP × s/step (benchmark at the chosen packing) / 3600, plus ~0.5 h start-up.
- Example: 14 replicas, 3 per A30 (5 GPUs), ~3.3 s/step, 120,000 steps → ~110 h × 5 GPUs ≈ 550 GPU-hours.
- Check cost/allocation before big runs, if applicable (site balance tool); ask before you spend a large part of it.
- Slurm reserves the full time limit. Set TIME to what the run needs, or to the queue maximum and resume.

## 5. Launch
```
./<launcher> -dry-run          # ladder, capacity check, memory warning, the sbatch/nohup command; nothing starts
./<launcher>                   # start (Slurm: sbatch; local: nohup, prints the PID)
```
- Smoke test first on a new machine: `./<launcher> -run runs/smoke -phs 5:9 -gpus 1 -replicas-per-gpu 2 -nstep 6 -stride 3`.

## 6. Monitor
- `./<launcher> -status`: current pH and checkpoint step of each replica; last exchange line.
- Job log `logs/hisphrex_<bias>_<job>.out`: one `rep<k> pH .. gpu .. start` line per replica. All replicas must start.
  Multi-node: also `<run>/rex/worker_<job>_<node>.out`.
- Lockstep: `<run>/rex/rex.log` gets one `block` line per exchange event (every STRIDE steps). The time between two lines is
  STRIDE × (s/step of the slowest replica). If no new line appears for 3 × that time, the run is stalled.
- Stall causes: a replica that died (look in `rep<k>/driver.out`, `nvt.out`, `lmp.out` for Traceback/ERROR); GPU memory
  full (`<run>/rex/smi_<job>*.csv`); a hung file system (processes in state D). The job restarts a dead driver up to
  DRIVER_RESTARTS times and stops itself when rex.log is idle for 6 h.
- SCF: `converged = False` lines in driver.out must stay rare (< 1 per 1000 steps per replica).

## 7. Resume and stop
- Resume after a time limit, preemption or crash: run the same launcher command again (same ladder, same bias, same -run).
  `-nstep` larger than before extends the run.
- To stop: `scancel <job>` (Slurm) or `kill <PID>` (local). The job catches TERM, i-PI writes RESTART, then all exit.
  Slurm sends TERM 600 s before the time limit.
- Never cancel or kill jobs that you did not start.
- The run is complete when `<run>/DONE` exists (all replicas reached NSTEP). Then follow `agent_skills/analyse-phrex`.

## 8. Report
- Verdict first (runs / does not run; lockstep yes/no), then s/step per replica, GPU type and packing, peak GPU memory,
  exchange events and acceptance, GPU-hours used. Follow `agent_skills/house-rules`.
