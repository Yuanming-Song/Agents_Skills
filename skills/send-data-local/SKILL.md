---
name: send-data-local
description: How to export processed constant-pH data (dU/dλ time series, window means, fit inputs, pKa summaries, plot data) from HPC3 to the user's workstation inbox, with folder/README/INDEX conventions, units and sign conventions, and notes for the local agent. Use after every finished run or analysis, when the user or the local agent asks for data "locally" / "on my machine", and before writing any NOTE for the local agent.
---

# Send data to the workstation (HPC3 -> ~/hpc3_inbox)

User 2026-12-09: "when possible send data to local machine, e.g. dudl time series etc. so I can do analysis
there. avoid sending large files like trajs etc." The user (and a local Claude agent) analyse there.
Push proactively after each finished run/analysis; mention the remote path in one line in the reply.

## Warnings
- Never send trajectories, restart/checkpoint files, raw driver outputs or other large raw files.
  Keep each file small; gzip big CSVs (rsync in sync_decks.sh skips files > 50 MB).
- The key `~/.ssh/to_precision` is write-only: rsync can add/overwrite, but cannot delete or list
  remotely. To remove or rename a remote file, give the user the exact command to run locally,
  e.g. `rm -r ~/hpc3_inbox/decks/deck_data/<old_folder>`.
- Never write under /dfs9. Run exports as sbatch jobs (standard, chenl72_lab), not on the session node.

## Where things go
- HPC3 staging root: `/share/crsp/lab/chenl72/yuanmis1/constant_pH/work/send_local/deck_data/`
  (source of truth for what was sent: `INDEX.txt` there).
- Workstation: remote `./` of the key = `~/hpc3_inbox/` on the workstation; data land in
  `~/hpc3_inbox/decks/deck_data/`, decks in `~/hpc3_inbox/decks/` (deck folders, report/, DECKS_INDEX.txt).
- Push command (run inside an sbatch job or as a trivial command):

      rsync -a -e "ssh -p 2222 -i ~/.ssh/to_precision -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=30" \
        /share/crsp/lab/chenl72/yuanmis1/constant_pH/work/send_local/deck_data/ \
        song@67.182.131.248:./decks/deck_data/

- Automatic sync: `work/send_local/sync_decks.sh` pushes /pub/yuanmis1/deck_*, report/ and deck_data/
  every 3 h (self-resubmitting job `deck_sync`, `work/send_local/sync_decks_loop.sb`; log
  `sync_decks_cron.log`, last time `LAST_SYNC.txt`; stop with `touch work/send_local/STOP_DECK_SYNC`).
  Do not wait for it when the user needs the data now: push directly. KB: deck-sync-to-workstation.

## Export layout (copy the existing exports)
1. One folder per export under deck_data/, plain name (e.g. `dudl_timeseries/`, `lhs_fit_data/`,
   `final_pka_1208/`, `archive_runs/<system>_<hamiltonian>_<method>/<run>/`).
2. Data as CSV (+ JSON for nested data); `.csv.gz` when large. Each data file starts with a metadata header
   (`# name`, `# source`, `# units`, error definitions); JSON carries the same in a `description`/`meta` key.
3. `README.txt` in the folder: what each file is, columns with units, window/run list, conventions,
   protocols applied or NOT applied (discard, filters, corrections), known issues, missing data, sources
   (absolute HPC3 run dirs), generator path and job ID.
4. `gen/` in the folder: copy of the export script (+ .sb) and any original generator used.
5. A manifest/inventory CSV when there are many files (file, system, set, window, n_steps, size, source).
6. Append a numbered entry to `deck_data/INDEX.txt`: folder/files, date "(YYYY-MM-DD, new)", one-paragraph
   description, sources, generator, total size.
7. Notes to the local agent: `deck_data/NOTE_<topic>.txt` (what is there, conventions, what the user wants
   done, "read README first"). Answers to local-agent questions: `ANSWERS_<n>.txt` / `FACTS.txt` with
   file:line evidence.
8. Uncorrected/raw processed data first (e.g. per-step or 1-ps block dU/dλ); state every correction
   separately so the local side can redo it.

## Conventions to state in every README (do not change them)
- λ_k = 1: site k protonated; 0: deprotonated (ghost proton). Site order: SM14 site0 = N9 (ring),
  site1 = N16 (amine); DABCO site0 = N1, site1 = N2; imidazole site0 = N1-H, site1 = N3-H;
  methylammonium / acetic acid: site0 only.
- Energies in kcal/mol (Hartree x 627.509474 for xTB; 627.5095 in r2SCAN caches); time in ps.
  kT(298.15 K) = 0.593 kcal/mol; 1 pKa unit = 1.364 kcal/mol.
- Two free-energy signs (see `deck_data/NOTE_effective_landscape_sign.txt`):
  - `A(λ) = -∫_0^λ <dU/dλ> dλ'` = deprotonation-free-energy sign (lhs_fit_data, final_1d_1208; edge dA = A(1) - A(0)).
  - `G(λ) = +∫_0^λ <dU/dλ> dλ'` = what λ feels in pH-REX (hills = barriers).
    Effective landscape `G_eff = G_TI - G_MA - straight line` (methylammonium bias = -G_MA).
  - A = -G; barrier heights (max - min) are equal; hills and valleys swap.
- Error bars: state the definition (e.g. ±1 SE, 5 blocks); leave blank where undefined.
- Latin-square bias wording: "methylammonium bias + Latin-square cubic correction (corner preserving)";
  formulation in `deck_data/NOTE_latin_square_formulation.txt`.
- pKa conversion used in exported pKa: give the formula and reference (e.g. pKa = 11.122 + (dA - 203.42)/1.364,
  methylammonium reference; 11.122 = 10.645 + log10 3).

## After pushing
- Reply: one line with the remote path (e.g. `~/hpc3_inbox/decks/deck_data/dudl_timeseries/`) and size.
- Record the export in the KB (`./kb.py add --cat reference ...` or append to deck-sync-to-workstation).
