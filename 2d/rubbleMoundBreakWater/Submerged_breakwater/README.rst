Submerged breakwater
====================

This case consists in modeling a wave interaction with a low crested and porous structure. Non linear waves
are generated at the left boundary in a one-wavelenght long zone. The porosity of the media is 0.4. The front 
toe of the porous media is 2 wavelenghts after the end of the generation zone. The front slope is 1:2, the 
lenght of the crest is b=0.25m and the back slope is 2:3. the lenght between the absorption zone and the back 
of the media is 3.5 wavelenghts long. The absorption zone is 2 wavelenghts long. The mean water level is 
0.315m. 

.. figure:: ./submerged_breakwater.png

Many tests are done with different wave heights (0.03, 0.04, ..., 0.11, 0.12) and different wave periods 
(1.0, 1.5, 2.0).

Running
-------

Run it from this directory, with ``pro run`` or ``parun``::

   mpiexec -n 8 pro run submerged_breakwater_so.py -l 3 -D out
   mpiexec -n 8 parun submerged_breakwater_so.py -l 3 -D out

The default mesh (``use_gmsh=True``) is refined with gmsh through ``py2gmsh`` and needs ``gmsh``, ``py2gmsh`` and
``ymf-import-gmsh`` in the environment; ``-C "use_gmsh=False"`` meshes with Triangle (about 21,000 triangles). One step of the
default case runs under both runners on proteus main at 74640085 (8 ranks, 6-8 s); the full run was not repeated.

References
----------
M. Calabrese et al. (2008). 2D Wave setup behind submerged breakwaters, Ocean Engineering 35 (2008), 
1015-1028.