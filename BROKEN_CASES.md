# Cases that do not run yet with proteus 2.0

These are cases, or code paths within a case, that the
`proteus-2.0.x-update` port could not get running within a few minutes of
effort. Each entry says what fails and what it would take. Suggested proteus
changes are in `PROTEUS_HANDOFF.md`; this list is about the input decks.

Tested against proteus `main` at `b9d98f5`; the entries marked *re-checked 2026-12-17* were re-run on `74640085` (train #1386).

## Cases that do not run

None. `2d/caissonBreakwater/fixed`, `3d/floating_caisson`, `3d/floating_bar` and
`3d/floating_bar_scorec`, listed here in an earlier version of this note, now
run; see the status table in `PROTEUS_HANDOFF.md`.

## Code paths that do not run (the case runs with another option)

### gmsh-refined meshes via `py2gmsh` (fixed, re-checked 2026-12-17)

`2d/rubbleMoundBreakWater/Submerged_breakwater`, `2d/waveTransformation/Dingemans_wave_shoaling` and
`2d/floatingStructures/floating_caisson_chrono` now use the py2gmsh 4.2 names (`Curve`, `Field`, `getCurvesFromIndex`,
`geometry2mesh`), `floating_caisson_chrono` sets `domain.geofile`, and the in-function `import *` is gone. The gmsh path needs
`py2gmsh`, `gmsh` and `ymf-import-gmsh` next to proteus. One step passes under `pro run` and `parun` for all three
(Dingemans with `-O inputTemplates/petsc.options.asm`: the default PETSc options fail its first step in redistancing).
`use_gmsh=False` still works (Triangle).

### `2d/sediment/sediment_erosion` with its default `useRANS=1` (re-checked 2026-12-17)

- **What fails:** since proteus #440 `Kappa` and `Dissipation` refuse a `SED_model` without a `VOS_model`
  (`ValueError: Kappa: SED_model=5 is set but VOS_model is not`). Adding `VOS_model` to the deck's `kappa_p.py` and
  `dissipation_p.py` lets the model allocate, but the first step then fails with a NaN k residual. That patch is held until the
  sediment-closure physics is decided (see the README of the case).
- **Runs with:** `-C "useRANS=0"` (one step under `pro run` and `parun`).

### `3d/floating_bar_scorec` on more than one rank (re-checked 2026-12-17: clear error, README)

- **What happens:** the case reads a PUMI mesh with one `.smb` part per rank,
  and the repository has only the one-part mesh (`floating_bar_3d0.smb`), so
  `mpiexec -n 2` aborts with `PUMI error: Could not find or open file
  "floating_bar_3d1.smb"`.
- **Workaround:** split the mesh first with SCOREC's `split` tool (in the
  proteus environment), e.g. for 2 ranks:
  ```bash
  mpiexec -n 2 split floating_bar_3d.dmg floating_bar_3d.smb parts/floating_bar_3d.smb 2
  ```
  then use `parts/floating_bar_3d0.smb` and `parts/floating_bar_3d1.smb` in
  place of the one-part file. Run this way, 2 ranks reproduce the serial bar
  motion (z = 0.2699 at t = 0.1). The split files are not committed.

## Large 3D cases: smoke runs on ceds-model (192 cores, 502 GB)

Run with the decks as committed (no `-C` options), proteus `cekees/main` b9d98f5d plus the fixes of cekees/proteus#321.
Memory over all ranks is about 65-70 KB per tetrahedron with the default PETSc options (about 120 KB with
`petsc.options.superlu_dist`), independent of the rank count.

| Case | Result |
|---|---|
| `3d/Penny_Price_Diffraction/Penny_Price_Diffraction_01` | completes on 32 ranks (935k tets, 64 GB, 1.5 h) |
| `3d/marin` | 32 ranks, 136 GB, t=4.3 of 6.0 in 4 h, no failed step; about 5.3 h in all |
| `3d/dambreak_Ubbink/dambreak_Ubbink_medium` | runs, but unstable: dt collapses at t=0.326 and the run exits 1 (default PETSc options) |
| `3d/dambreak_Ubbink/dambreak_Ubbink_fine` | runs on 32 ranks (1.59M tets, 114 GB), t≈0.07 of 0.8 at ~35 s/step; 7-16 h to finish |
| `2d/hydraulicStructures/sharp_crested_weir/deprecated/sharp_crested_weir_VM_V1`, `_VM_V2` | Refinement 185: no step with the default PETSc options (MCorr KSP stagnates); one step passes with `-O inputTemplates/petsc.options.asm` (re-checked 2026-12-17, 8 ranks, 24-28 s, `pro run` and `parun`); with `petsc.options.superlu_dist` 15 s/step on 8 ranks, so about 40 h to T=10 |
| `3d/Directional_Wave_Current_interaction/45DEG_R1` | needs HPC: 49M tets, 8.2M nodes, TetGen 33 min, ~3.4 TB RAM. `he=wavelength/25` runs (772k tets) |
| `3d/bathyduck` | needs HPC: 6.9M tets, >342 GB at the first allocation on 48 ranks. At 32+ ranks the geometry block at import races on the Triangle output files (`no 1.ele`) |

None of them has a context option for the mesh size.
