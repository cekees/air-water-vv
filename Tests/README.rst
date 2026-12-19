Smoke tests
===========

Thirteen pytest files, one per deck, that load the deck's ``*_so.py`` and run it through
``NumericalSolution`` for a few steps (the first and second ``tnList`` entries, or the deck's own short ``T``), then fail if
the proteus log contains ``Step Failed,``. They check that the decks still load and take a step on the installed proteus;
they compare no numbers, and several run only about 0.01 s of simulated time (see "Status of the cases" in ``PROTEUS_HANDOFF.md``).

Run them from a scratch directory (they write ``proteus.log``, meshes and ``.h5`` files into the current directory and the
deck directory), with proteus on ``PYTHONPATH``::

   python -m pytest <path to this repository>/Tests -q

or one file, e.g. ``python -m pytest Tests/2nd_set/test_sliding_CB.py``.

======================================  ================================================================
file                                    deck
======================================  ================================================================
1st_set/test_crump_weir.py              2d/hydraulicStructures/crump_weir
1st_set/test_dambreak_Colagrossi.py     2d/benchmarks/dambreak
1st_set/test_dambreak_Ubbink.py         2d/benchmarks/dambreak_with_obstacle
1st_set/test_floating2D_BD.py           2d/floatingStructures/floating_caisson_BodyDynamics
1st_set/test_linearWaves.py             2d/numericalTanks/regularWaves (linear)
1st_set/test_nonlinearWaves.py          2d/numericalTanks/regularWaves (Fenton)
2nd_set/test_oscillating_cylinder.py    2d/oscillating_cylinder
2nd_set/test_quiescent_water.py         2d/benchmarks/wavesloshing (quiescent water)
2nd_set/test_randomWaves.py             2d/numericalTanks/randomWaves
2nd_set/test_sliding_CB.py              2d/caissonBreakwater/sliding
2nd_set/test_sluice_gate.py             2d/hydraulicStructures/sluice_gate
2nd_set/test_standingWaves.py           2d/numericalTanks/standingWaves
2nd_set/test_wavesloshing.py            2d/benchmarks/wavesloshing
======================================  ================================================================

Status: on proteus ``main`` at 74640085 (macOS arm64, Python 3.13, one process) all 13 pass, 64 s in one pytest
invocation. They cover 2D decks only. The one-step ``pro run`` / ``parun`` check of every deck that has an ``*_so.py``,
including the 3D ones, is in the status table of ``PROTEUS_HANDOFF.md``.
