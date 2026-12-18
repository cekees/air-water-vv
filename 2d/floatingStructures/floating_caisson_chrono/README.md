# Oscillation of Floating Caisson (2D) [WIP]

## Benchmark Layout

This benchmark consists of testing the roll motion (free or under wave loads) of a floating caisson in 2 dimensions. The computational domain is a rectangular tank with default dimensions of 5m x 1.2m, with default floating caisson dimensions are 0.3m x 0.1m. Initially, water in the tank is at rest and the default water level is 0.9m. The walls of the tank have no slip boundary conditions and the top is left open. This case is using Chrono.

![Alt text](floating_caisson.png)

## Running

The benchmark is run from this directory with `pro run` (or `parun`):
```
pro run floating2D_so.py -l 2 -v -O ../../../inputTemplates/petsc.options.asm -D output_folder -C "context_options"
```
where:
* `floating2D_so.py` is the so-file (there is no `caisson2D_oscillation_so.py`)
* the `-O` file is a PETSc options file; `inputTemplates/petsc.options.asm` is the one the checks below used
* `output_folder` is the name of the folder for the output files
* `context_options` are options for running the benchmark (see section below)

The default mesh comes from gmsh through py2gmsh (`getCurvesFromIndex`, `geometry2mesh`), so it needs `py2gmsh`, `gmsh`
and `ymf-import-gmsh` next to proteus, and the rigid body needs pychrono. Without gmsh, use the Triangle mesh:
`-C "refinement=False use_gmsh=False"`.

Status: checked 2026-12-17 on proteus main 74640085 (`pro run` and `parun`, one time step, 8 ranks on ceds-model, rc=0 in 4-5 s;
`pro run` one step on macOS arm64, rc=0). The full run is not part of that check.

## Context Options


| Options        | Explanation                                                         | Default value |
|----------------|---------------------------------------------------------------------|---------------|
| water_level    | Height of free surface above bottom                                 | 0.9           |
| tank_dim       | Dimensions of the tank                                              | (1., 1.2)     |
| tank_sponge    | Length of absorption zones (left, right)                            | (2., 2.)      |
| waves          | Boolean to indicate if waves will be generated                      | False         |
| caisson_dim    | Dimensions of the floating caisson                                  | (0.3, 0.1)    |
| caisson_coords | Coordinates of caisson (default: middle of the tank at water level) | None          |
| caisson_width  | Width of the caisson                                                | 0.9           |
| free_x         | Translational degrees of freedom                                    | (0., 0., 0.)  |
| free_r         | Rotational degrees of freedom                                       | (0., 0., 1.)  |
| inertia        | Inertia of the caisson                                              | 0.236         |
| rotation_angle | Angle of initial rotation (in degrees)                              | 15.           |
