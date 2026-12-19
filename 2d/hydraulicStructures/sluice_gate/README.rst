Sluice gate
===========

Description
----------

An under-shot sluice gate is a hydraulic structure mainly used as a
flow control device in open-channels, where the discharge downstream
can be related to the upstream head and therefore controlled.  It is
basically a vertical obstruction spanning the whole width of the
channel with an opening across the bottom.  The computational domain
is a 2D rectangular box with height equal to 3.75m and the length
equal to 4.5m The sluice gate has an opening of P=0.25 m
and a small width of b = 0.01 m. A uniform velocity
distribution from bottom to free water level is imposed in the left
wall boundary condition. The top of the domain is left open and the
right wall of the domain allows the flow to leave the domain.  In the
following figure a simple sketch of the structure is presented showing
the main parameters.

.. figure:: ./SluiceGate.bmp
   :width: 100%
   :align: center

where, u_0 is the approach velocity, u_1 is the
velocity downstream of the gate, d1 is the upstream water level, P is
the opening of the gate, d1 is the water depth downstream of the gate.

This case tests the ability of PROTEUS to simulate the free-surface
evolution.  For more details, see runfiles or references.

Running
-------

From this directory, with ``pro run`` or ``parun`` (the same ``-l``, ``-D`` and ``-C`` flags)::

   pro run sluice_gate_so.py -l 3 -D result_folder
   parun sluice_gate_so.py -l 3 -D result_folder

Add ``mpiexec -n <ranks>`` in front for MPI. Status, proteus main 74640085 (2026-12-17): one step passes under both runners
(8 ranks, 2 s); the full ``T=30`` run completes serially in 133 s. The redistancing Newton tolerance in ``sluice_gate.py``
(``rd_nl_atol_res``) is ``0.05*he``; with the earlier ``0.005*he`` the Newton redistancing stalls at a residual of 5-6e-3
and the run stops at t=0.46 (also with ``-O ../../../inputTemplates/petsc.options.asm``). Setting ``redist_Newton=False``
(pseudo-transient redistancing) in the deck also completes (190 s).

Tests
-----

The python test file named ``test_sluice_gate.py`` is made up of 
two tests:

* The first one is to know if the case can run.
* The second test is to validate the results comparing them to the theory. For this case we will compare the numerical and theoretical discharge under the gate.
One can run this test file typing ``py.test --boxed test_sluice_gate.py``.

References
----------

- White F.M. 1999. “Fluid Mechanics”. Fourth Edition, McGraw-Hill
  series in mechanical engineering.

