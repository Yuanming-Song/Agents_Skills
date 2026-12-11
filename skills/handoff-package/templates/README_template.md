# <Acid> ⇌ <base> <method> QM/MM <TI | pH replica exchange>

This package runs <one sentence: system, QM region (solute + 1 hbFIRES QM water per site), method, N λ windows | N replicas over pH a..b>.

## If you are an AI agent
Read the skills in `agent_skills/` before doing anything:
- `agent_skills/run-<kind>/SKILL.md` - before the first command on a new machine, before every launch, when a run looks stuck.
- `agent_skills/analyse-<kind>/SKILL.md` - after a run ends, before reporting any number, before sending results back.
- `agent_skills/house-rules/SKILL.md` - before any compute action and before every report.

## What this run is
- Molecule: <name>. Titratable sites, in this order: 0 = <...>, 1 = <...>. λ_k = 1 = site k protonated.
- QM: <Hamiltonian>, electrostatic embedding in the periodic MM charges. QM region = <solute (n atoms) + one hbFIRES QM water per site>, <atoms>, <electrons>.
- Run settings: <timestep, thermostat (atom τ), λ dynamics (θ mass, θ τ, λ map, λ wall k), exchange interval and attempts, length per replica (configurable), discard (none: equilibrated part chosen from the data), checkpoint, restart>.
- hbFIRES centre per site: <what the partner water is ordered nearest to, per site type: virtual point (frame atoms, distance) / N / titrating H / anchor; checked in hbfires.py + fires.json>.
- Walls: hold wall: <off>; FIRES ordering: <on>; no-transfer wall: <on>.
- Ghost-proton restraints: <anchor type per site, tether>. Pyramid wall: <on with constants | none>.
- MM: <force field; solute LJ/bonded/charges and how they follow λ>; water <model, count>; ions <λ-scaled ions, neutralising ion>; box <size>, <atoms>.
- Bias: <methylammonium table of the same Hamiltonian + correction, design, window length>; fallback <...>.
- <pH ladder | window grid>: <range, step, how it adapts to the hardware>.
- Reference pKa values: experiment <...>; same-Hamiltonian TI <...> (<length>, preliminary if so); bias-implied <...>.
- Start of each <replica | window>: <which frame; MM pre-equilibration>.

<!-- Optional, only if an earlier package was sent: "## From an installed <name> package": QM-size table + copy commands. -->

## Requirements
| item | version used |
|---|---|
| GPU | NVIDIA, CUDA <x> driver (≥ <y>), FP64-capable. Version used: <GPU>, driver <z> |
| CUDA toolkit | |
| Python env | `env/environment.yml` (python <x>) |
| gpu4pyscf / CuPy / PySCF / dftd4 / gCP / numpy / scipy | |
| i-PI | <version> + patch in `vendor/` |
| LAMMPS | <version>, packages MOLECULE, KSPACE, MISC (`fix ipi`) |
| MPI | |
| Scheduler, CUDA MPS | Slurm (`sbatch`, `srun` for multi-node) or none (local mode); `nvidia-cuda-mps-control` |
| CPU python | python 3 with numpy and scipy |

## Quick start
```
conda env create -f env/environment.yml -p <prefix>      # 1. software
$EDITOR cluster.conf                                     # 2. site settings (scheduler, partition, account, GPUs per node, env)
python -I env/requirements_check.py --gpu-test           # 3. in a GPU allocation: last line ALL REQUIREMENTS FOUND
bench/submit_bench.sh -nlist "1 2 3 4"                   # 4. replicas (windows) per GPU on this GPU type
./<launcher> -dry-run && ./<launcher>                    # 5. check, then start; rerun the same command to resume
```

## Configuration
<cluster.conf: the keys a site must set; phrex.conf / molecule.json: the keys a user may change (ladder, packing) and the
protocol keys that stay fixed. One line each.>

## Outputs
- λ record: <file per replica/window>, <stride: every N steps = x ps>. Columns: <step; per site λ, dU/dλ (units); pH or window id>. λ = 1 = protonated. Exchange log: <path, one line per exchange>.
<other files per window/replica and per run; analysis (equilibration cut chosen from the data, results with and without it); what to send back>

## Troubleshooting
<symptom -> cause -> fix, one line each: no start, stall, GPU memory, SCF failures, multi-node, resume>

## Layout
```
<tree with one-line description per file/dir; docs/ and agent_skills/ included>
```
Details: `docs/running.md` (every option, benchmark, restart, start frames, analysis), `docs/method.md` (purpose, system,
QM region vs methylammonium, restraints, hbFIRES, exchange, bias).
