Fixed caisson breakwater
========================

The wave tank of ``../sliding`` with a caisson that the mesh does not move: the body is only there to record the wave loads
(``Fx``, ``Fy`` = load plus weight, ``Mz``) in ``caisson2D.csv``; its recorded position is not meaningful. Regular Fenton waves
(period 0.5 s, height 0.025 m, ``T = 20`` periods = 10 s), mesh size wavelength/200. The model files come from ``../sliding``.

Running
-------

From this directory, with ``pro run`` or ``parun``::

   pro run tank_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D result_folder
   parun tank_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D result_folder

The default mesh is large: **2.87 million triangles** (1.44 million nodes) from Triangle (about 1 minute of meshing). Run it on
a cluster, 5,000-6,000 triangles per rank or fewer; ``refinement_level`` (default 200) sets the size, smaller values give a smaller mesh (not run). Add ``--wall-limit
<hh:mm:ss>`` for a job with a time limit: the run then writes a checkpoint (``tank.checkpoint``) and exits with status 75, and
``pro run ... -H`` continues it in the same directory. Each output frame is about 1.4 GB (``dt_fixed = 0.1`` s, 100 frames).

Status, proteus main 74640085 (2026-12-18), Mike, 8 nodes x 64 ranks, ``pro run``, ``-O petsc.options.asm``:

* 5.9 s per time step (dt 2.1e-3 to 5.5e-3, CFL 0.9); 2,602 steps and 4.25 h (2,176 core-hours) reach t=9.777 of 10 s, where the
  ``--wall-limit`` checkpoint stopped the run. No step failed. The last 0.22 s was not run (a continuation job was queued for it and cancelled).
* Loads: ``Fx`` stays within -22 and +15 N per metre for t>2 s.
* The deck ships no reference data, so nothing is compared; the numbers above are measurements, not a validation.
