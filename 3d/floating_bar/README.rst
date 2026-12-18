Floating bar (3D)
=================

A rectangular bar (default 0.33 x 0.33 x 0.2 m, half the density of water) floats up in a 1 m cube tank filled to 0.5 m.
The bar is a Chrono rigid body (``RigidBar`` in ``floating_bar.py``).

Running
-------

From this directory, with ``pro run`` or ``parun`` (same ``-l``, ``-O``, ``-D``, ``-C`` flags)::

   pro run floating_bar_so.py -l 3 -D result_folder
   parun floating_bar_so.py -l 3 -D result_folder

Add ``mpiexec -n <ranks>`` in front for MPI (the mesh is made by TetGen, about 10.5k tetrahedra at ``refinement_level=0``).
The default ``T=10`` is long; add ``-C "T=0.2"`` for a short check.

Status, proteus main 74640085 (2026-12-17):

* one step passes under ``pro run`` and ``parun`` with the default options (8 ranks, ceds-model, 7-8 s);
* macOS arm64, ``pro run``, default and ``-O ../../inputTemplates/petsc.options.asm``: runs to t=0.60 on 4 ranks
  (25 s and 135 s) and, default options, on 8 ranks (168 s);
* ceds-model (Linux, 8 ranks, ``pro run`` and ``parun``): the run stops at t=0.5279 with "Step failed due to solver failure"
  after the time step collapses (the ``twp_navier_stokes`` Newton iteration stalls near 1.5e-5, about 1.5 times its
  absolute tolerance ``ns_nl_atol_res``); ``-O petsc.options.asm`` and a ten times looser ``ns_nl_atol_res`` do not
  remove it. The same deck does not fail at that time on macOS, so this is a platform-sensitive stall in the proteus
  solver, not a deck input error. It is reported to the proteus owners in the C48 close-out handoff.
