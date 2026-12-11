---
name: hpc-job-management
description: How to run compute for the constant-pH project on UCI HPC3 - CPU analysis via Slurm, GPU queue/partition choice, benchmarking and SU checks before paid runs, packing/parallelism, preemption-safe watchdogs. Use before submitting any CPU-heavy analysis, GPU job, benchmark, or when a job is stuck in the queue.
---

# HPC3 job management (constant-pH project)

Project root `/share/crsp/lab/chenl72/yuanmis1/constant_pH` (R). `/dfs9/...` is a frozen copy: never write there.
The Claude session runs in a tiny Slurm job (4 CPU / 16 GB). Everything heavier than `ls`/`grep` goes through Slurm.

## 1. CPU work
- Any analysis, parsing of trajectories/driver outputs, plotting of many figures, MM runs: `sbatch -p standard -A chenl72_lab`.
  CPU jobs need no approval; keep them lean (no fresh envs, no pip installs; env `/pub/yuanmis1/conda/envs/cph-gpu13`,
  or `module load anaconda/2024.06`).
- Parallelise: multiprocessing Pool on 16–40 CPUs, or a job array plus a dependent assemble job. Never a serial 2-CPU loop over
  dozens of windows/figures. Cache parsed series (.npy/.npz) and reuse them; CRSP I/O is slow.
- LAMMPS/MPI on standard nodes: `mpirun --bind-to none` (default binding put 2 ranks per core → 20× slower).
- Wrap file reads on CRSP in `timeout`; if the file system hangs, wait instead of starting duplicates.

## 2. GPU choice and queues
- Best GPU first for the QM/MM driver (FP64): A100 > A30; RTX PRO 6000 Blackwell (free-gpu32/gpu32) is good with the speed-up
  driver (trial 8 kernels on RTX only). L40S/V100 are poor for FP64. A30 has 24 GB: ≤ 4 two-water windows per GPU.
- Free partitions (free-gpu, free-gpu32) cost 0 SU but are preemptible and can queue for many hours. Check
  `squeue -p <part> -t PD | wc -l` and `squeue --start -j <id>` at submit time.
- If the preferred GPU has not started within ~1 h, move pending jobs to the more abundant GPU type
  (e.g. A100 → A30, free-gpu32 → paid gpu) instead of waiting; cancel only the pending job being replaced.
  `scontrol update JobId=<id> Partition=gpu Account=chenl72_lab_gpu QOS=normal` works for pending jobs.
- Paid accounts: `chenl72_lab_gpu` (partition gpu: A100, A30; 32 SU per GPU-hour + 1 per CPU-hour);
  `chenl72_lab_gpu32` (gpu32: RTX PRO 6000, L40S; ~64–72 SU per job-hour; small balance (~2k SU in Dec 2026) — check first). Ask before large paid runs;
  small checks/smoke tests may go to paid directly when free queues are long.
- Known bad GPU nodes: hpc3-gpu-n54-01, hpc3-gpu-n54-02 (driver init failures) → `--exclude`.
- Slurm reserves SU for the full time limit before a job starts; size `-t` realistically.
- Maintenance windows: check `scontrol show reservation`; a job whose time limit overlaps never starts.

## 3. Before any paid GPU run (mandatory)
1. `sbank balance statement -a chenl72_lab_gpu` (and gpu32) → state expected cost against the balance.
2. Benchmark this exact system: candidate GPU types × windows/replicas per GPU (1, 2, 4, 6, 8, 11/12), ~50 steps each,
   CUDA MPS, thread limits 1 (OMP/OPENBLAS/MKL/NUMEXPR/GOTO = 1), same driver and flags as production
   (package `bench/` script).
3. Plot it in the settled style (see the `project-plotting` skill, benchmark section; reference script
   `R/work/dabco_lhs_phrex/bench/plot_bench3.py`). Never a table.
4. Choose the setup with the lowest SU per simulated ps (usually the saturation knee, not max packing), run all
   windows/replicas in parallel, then launch.

## 4. Running GPU production safely
- Pack windows/replicas per GPU under CUDA MPS; thread limits 1 per process.
- Checkpoint (i-PI RESTART/chk every ~100 steps), sync node-local run files every 60 s and on TERM.
- A watchdog sbatch job (standard partition) resubmits after preemption/time limit, logs SU per finished job, and
  applies the queue-fallback rule above. scrontab is disabled on HPC3, so watchdogs self-resubmit.
- Never cancel running or queued jobs on my own judgement; report the problem, propose options, and ask
  (user 2026-11-25 "don't cancel anything" after I cancelled SM14 hbFIRES edge-B jobs: they lost queue position).
  This includes never-started duplicates. Log every change in the run's README.txt.

## 5. Approval, scope and lean jobs
- CPU jobs (standard, chenl72_lab): submit without asking (user 2026-11-05 "it's okay, CPU jobs you can run");
  report grid size and core-hours in the status, not as a question.
- New GPU compute: ask first, with partition, account, GPU type and expected SU (KB dec-gpu-queue-policy).
  Small protocol/check jobs that wait in a long free queue may go to gpu32 (-A chenl72_lab_gpu32) at once.
- chenl72_lab_gpu is the main paid GPU account (allocation 233,700 SU; balance ~110k on 2026-12-10, used for all
  Dec 2026 TI/Latin-square runs with the user's OK). Always check `sbank balance statement -a chenl72_lab_gpu`
  before a paid run and state cost vs balance (preflight, §3); ask the user before large paid runs.
- Every Blackwell (RTX PRO 6000) job script sets `CUDA_LAUNCH_BLOCKING=1` in the LAMMPS subshell only
  (KOKKOS under MPS crashes otherwise; KB blackwell-m54-02-cuda-illegal-address).
- Session job: check `scontrol show job $SLURM_JOB_ID` before anything heavier than grep/ls; tell every
  subagent to use sbatch; keep only a few agents running at once (KB sess-babysitter-job).
- Lean checks (user 2026-11-05 "there is no need for this test"): ask whether a check is needed at all;
  never build a fresh venv + pip install per test (reuse e.g. /pub/yuanmis1/ltm_review_venv or cph-gpu13,
  `pip install --no-deps -e` only if needed); fold checks into ONE job; when the user asks for "just a script",
  do not run a test. Never rebuild envs from scratch.
- "Speed optimization" = faster software/hardware per step at identical protocol (QM engine, orchestration,
  packing, threads, precision with error control). Never propose shorter runs, ladder redesign, reweighting,
  MTS or xTB pre-equilibration as speed work (user 2026-11-17 "no, not that"; KB dec-speed-means-software).

## 6. Reporting
- State partition, account, GPU type, jobs/IDs, s/step, ps/day per replica, SU/h, expected finish and SU.
- Compute accounting (publication metric, KB compute-ledger): throughput = simulated ps per GPU-hour per stage
  and molecule, with GPU type, CPU cores, wall time. Count only jobs that produced trajectory; FAILED,
  CANCELLED, NODE_FAIL excluded and reported as a count; PREEMPTED/time-limit jobs (checkpointed) count.
  Ledger: report/gen/resources.py -> resources.json; name jobs so its classifier bins them.
