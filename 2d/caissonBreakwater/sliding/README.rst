Sliding caisson breakwater
==========================
This test problem comprises the modelling of a vertically composite caisson breakwater and the assessment of 
its dynamic response when subject to breaking wave loads. These may cause permanent displacements of the 
superstructure from its resting position. Sliding and overturning of the caisson superstructure were modelled 
and its dynamic response compared with experimental data from Wang et al. (2006).

A numerical tank was set-up, housing a vertically composite caisson breakwater (see Figure),
having the following dimensions and properties:

* Caisson length equal to 0.300 m, height equal to 0.385 m, width equal to 0.400 m and mass equal to 64.8 kg.
* Rubble mound length equal to 0.785 m, height equal to 0.175 m, seaward and shoreward slopes equal to
1/3 and 1/2, respectively, porosity=0.4 , d50=0.050m and d15=d50/1.2;

In order to run 2D simulations, all the physical parameters and variables were normalised per unit length.

.. figure:: ./sliding_breakwater.png

Running
-------

From this directory, with ``pro run`` or ``parun`` (same ``-l``, ``-O``, ``-D``, ``-C`` flags)::

   pro run tank_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D result_folder
   parun tank_so.py -l 3 -O ../../../inputTemplates/petsc.options.asm -D result_folder

Add ``mpiexec -n <ranks>`` in front for MPI. The default mesh is coarse (``he=0.05``, about 12.5k triangles) and is for smoke
runs; the validation resolution is ``-C "refinement_level=200 he=0.0"`` (wavelength/200, about 180k triangles, ``duration=20``).
The Triangle option string is ``VApq28Dena``: Triangle 1.3 hangs on ``q30``, so the deck sets ``q28``.
``-C "redist_newton=False"`` switches the redistancing from Newton to pseudo-transient continuation (see Status).

Status, proteus main 74640085 (2026-12-17/18):

* one step passes under ``pro run`` and ``parun`` (8 ranks, 3 s);
* validation run, ``refinement_level=200 he=0.0 redist_newton=False``, 64 ranks on Mike, ``pro run``, ``-O petsc.options.asm``:
  completes ``T=20`` (8,051 steps, 3.4 h, 221 core-hours). With the default Newton redistancing the same run stops at
  t=6.164: the redistancing Newton iteration diverges (residual 1e12) at time steps of 3e-6 and the run exits 1 (48 core-hours);
* **the validation against Cozzuto et al. (2019) / Wang et al. (2006) is not reproduced**: the caisson does not slide. The
  plastic displacement ``uxPlastic`` in ``caisson2D.csv`` is exactly 0 for the whole run; the caisson moves elastically by
  at most +-0.5 mm (``uxElastic``) and the peak horizontal load is 336 N per metre, below the friction threshold. The reference
  (the commented-out ``test_validate`` in ``Tests/2nd_set/test_sliding_CB.py``) is 1.5 mm of plastic displacement per five
  waves, within 10 percent. The cause is not established (candidates: the incident wave and breaking at the toe, the friction
  coefficient and foundation properties, the sliding module in proteus 2.0).

References
----------
Cozzuto, G., Dimakopoulos, A., de Lataillade, T., Otinar Morillas, P. and Kees, C.E. (2019).
Simulating oscillatory and sliding displacements of caisson breakwaters using a coupled approach.
Journal of Waterway, Port, Coastal, and Ocean Engineering 145(3), 04019005.
https://doi.org/10.1061/(ASCE)WW.1943-5460.0000504
(the Proteus validation of this case; the same geometry, wave conditions, friction coefficients and
foundation stiffness and damping as the defaults here)

Wang Yuan-Zhan, Chen Nan-Nan and Chi Li-Hua (2006). Numerical simulation on joint motion processes of
various modes of caisson breakwater under wave excitation. Communications in Numerical Methods in
Engineering 22, 535-545.
