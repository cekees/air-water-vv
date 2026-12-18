Sediment erosion
================

Two-dimensional sediment-erosion case with the three-phase Navier-Stokes solver (``threep_navier_stokes_sed``) and,
optionally, the k-epsilon closure (``useRANS``).

Running
-------

From this directory, with ``pro run`` or ``parun``::

   pro run tank_so.py -l 3 -C "useRANS=0" -D result_folder
   parun tank_so.py -l 3 -C "useRANS=0" -D result_folder

Add ``mpiexec -n <ranks>`` in front for MPI.

Status, proteus main 74640085 (2026-12-17): with ``useRANS=0`` one step passes under both runners (8 ranks, ceds-model, 8 s;
macOS arm64, 7 s). The default ``useRANS=1`` does **not** run: since cekees/proteus#440 (7025d64a) ``Kappa`` and ``Dissipation``
refuse a ``SED_model`` without a ``VOS_model`` (``ValueError: Kappa: SED_model=5 is set but VOS_model is not``) because the old
code read the sediment fraction from the wrong model. Passing ``VOS_model`` in ``kappa_p.py`` and ``dissipation_p.py`` makes the
model allocate, but the first step then fails with a NaN k residual, so that patch is *not* applied here: the sediment-closure
physics (how the sediment fraction enters the turbulence models) has to be decided first. Until then ``useRANS=0`` is the
runnable setting.
