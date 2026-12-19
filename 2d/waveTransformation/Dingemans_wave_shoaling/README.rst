Dingemans wave shoaling benchmark case
========================================

Sea waves transform when propagating from the offshore to the near shore environment as they interact with coastal structures. In a 2D flume, the main factors contributing to wave transformation are shoaling, reflection, transmission and breaking. The present case is the numerical reproduction of the Dingemans' experiment (Dingemans, 1994), which is a classic benchmark test for numerical models  and refers to non linear shoaling over a submerged shoal.  
The experimental setup is shown the figure below. The geometry represents a submerged bar with seaward and shoreward slopes of 1/20 and 1/10, respectively. 

The numerical domain of the simulation has a length, L, of 58.0 m. Upstream and downstream the shoal the domain has a height, H, of 1.26 m, where the mean water depth, h, is equal to 0.86 m. Over the shoal's crest the water depth, b, is equal to 0.2 m. At the left boundary regular non linear waves are generated with height of 0.082 m and period of 1.43 s using Fenton's method (Fenton, 1988). The bottom boundaries act as a no-slip walls.

.. figure:: ./NonLinearWaveShoaling.bmp

where, L1=9.22 m, L2=5.79 m, L3=12.03, L4=4.0 m, L5=6.03 m, L6=8.74 and L7=12.19 m. 

This test case demonstrates the ability of PROTEUS to simulate the shoaling process of regular non linear waves over a submerged shoal as well as their absorption.

Running
-------

Run it from this directory, with ``pro run`` or ``parun`` (same ``-l``, ``-O``, ``-D``, ``-C`` flags)::

   mpiexec -n 8 pro run DingemansWaveShoaling_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D out
   mpiexec -n 8 parun DingemansWaveShoaling_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D out

The option file matters: with the default PETSc options the first step fails in the redistancing model (``Step Failed ... redist_p``,
dt cut to 2e-6, then "system step failed"). With ``petsc.options.asm`` the first step passes under both runners (8 ranks, 80-87 s,
most of it gmsh meshing and set-up; checked on proteus main at 74640085, one step only, not the full ``T``).

The default mesh (``use_gmsh=True``) is refined around the free surface with gmsh through ``py2gmsh`` (about 155,000 nodes, 300,000 triangles
at the default ``he=0.04``) and needs ``gmsh``, ``py2gmsh`` and ``ymf-import-gmsh`` in the environment. ``-C "use_gmsh=False"`` meshes
with Triangle instead (about 384,000 triangles at the default ``he``; ``-C "use_gmsh=False he=0.2"`` gives about 15,000).

References
--------------------------------

- Dingemans M.W. (1994). Comparison of computations with Boussinesq-like models and laboratory measurements, Report H-1684.12, Delft Hydraulics, 32

- Fenton J.D. (1988). 'The numerical solution of steady water wave problems', Comp and Geosc, 14(3), 357-368.

