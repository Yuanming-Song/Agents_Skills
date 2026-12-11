# <Acid> ⇌ <base> <method> QM/MM <TI | pH replica exchange>

This package runs <one sentence: system, QM region (solute + 1 hbFIRES QM water), method, N λ windows | N replicas over pH a..b>.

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
| Scheduler, CUDA MPS | Slurm (`sbatch`) or none (local mode); `nvidia-cuda-mps-control` |
| CPU python | python 3 with numpy and scipy |

## Setup
1. Copy the package to a writable directory (all paths are relative to its root).
2. `conda env create -f env/environment.yml -p <prefix>`.
3. Edit `cluster.conf` (one setting per line, with a comment; environment variables override).
4. In a GPU allocation: `python -I env/requirements_check.py --gpu-test` → last line `ALL REQUIREMENTS FOUND`.

## Running
### Launcher
<commands: -list, -replicas N -rangei I -rangej J, -windows, -all, -dry-run; local mode with -gpu; the error conditions>
### Benchmark
<bench/submit_bench.sh options; output columns; saturation rule; reference numbers on one GPU>
### Restart
<rerun same command; RESTART / simulation.chk / DONE / FAILED; TERM handling; for pH-REX: rex/labels.json>
### Start frames (CPU)
<mm_prequil/ how frames were made; how to remake them>
### Analysis
<script, inputs, equilibration cut, SE method, formula, outputs>

## Layout
```
<tree with one-line description per file/dir>
```

## Purpose
<what quantity the run gives and how it is used; system: atoms, waters, ions, box, net charge vs λ; QM region;
dynamics; λ convention (λ = 1 protonated); window grid or pH ladder>
QM region compared with methylammonium:
| | methylammonium | <molecule> |
|---|---|---|
| QM atoms (solute + water) | 8 + 3 = 11 | |
| electrons | 28 | |
| basis functions | 107 | |
| s/step, <n> per GPU, <GPU> | | |

## Method
<restraints with formulas and constants; hbFIRES in 1-2 sentences + walls on/off + the switch; for pH-REX: exchange
interval, NSWAP, acceptance rule, θ mass, bias files and what they flatten>
