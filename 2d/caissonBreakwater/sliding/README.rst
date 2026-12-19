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
  between -0.4 and +0.8 mm (``uxElastic``) and the peak horizontal load is 336 N per metre, below the friction threshold. The reference
  (the commented-out ``test_validate`` in ``Tests/2nd_set/test_sliding_CB.py``) is 1.5 mm of plastic displacement per five
  waves, within 10 percent. The cause is the friction threshold, not the force transfer (diagnosis below).

Why the caisson does not slide (diagnosis and coefficient scan, Mike, 2026-12-18)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``friction_module`` (``proteus/mbd/BodyDynamics.py``) switches to sliding when the spring reaction ``Kx*uxElastic``
exceeds the friction force ``m*Ky*|uy|`` (about ``m*(M g - uplift)``, here ``m*|Fy|``, median 1090 N/m for
``M g`` = 1589 N/m). The horizontal wave load reaches the model: it drives the elastic displacement. Pilots with
``-C "refinement_level=200 he=0.0 redist_newton=False m_static=<m> m_dynamic=<m>"`` (64 ranks, ``TCUT`` 9 s to 11 s,
84 to 108 core-hours each; ``m`` = 0.2 stopped at t = 9 s; the ``m`` = 0.5 run is the T=20 run above) give, for ``uxPlastic`` in mm:

==========  ======  ======  ======  ======  ======  ======  ======  ======  ======
``m``       t=4 s   t=5 s   t=6 s   t=7 s   t=8 s   t=9 s   t=10 s  10.5 s  first slide
==========  ======  ======  ======  ======  ======  ======  ======  ======  ======
0.2         0       6.97    16.9    23.2    30.2    42.6    \-      \-      4.25 s
0.40        0       0       0       0.18    0.18    0.47    0.52    0.52    6.85 s
0.45        0       0       0       0.04    0.04    0.11    0.11    0.11    6.86 s
0.5         0       0       0       0       0       0       0       0       never
==========  ======  ======  ======  ======  ======  ======  ======  ======  ======

Peak spring reaction against the friction threshold ``m*Ky*|uy|`` (minimum over the run), N/m: ``m`` = 0.2: 197 against 175;
0.40: 355 against 347; 0.45: 395 against 391; 0.5: 432.7 against 433.4 (peak horizontal load Fx 290, 336, 337, 336). Sliding
starts when the first wave whose reaction exceeds the threshold arrives; with ``m`` >= 0.4 that is one or two waves at
t = 6.85 s and the displacement comes in a few steps, so the displacement per five waves is a threshold effect.

Rate per five waves (t = 4 to 10.5 s) against the reference 1.5 mm: 0.2: at least 43 mm, already reached by t = 9 s, 3.8 waves
(more than 30 times too fast); 0.40: 0.52 mm (3 times too slow); 0.45: 0.11 mm; 0.5: 0.

Closed out of C48 (2026-12-18, decided by cekees): the validation is not pursued further.

* The force path is verified: the wave load reaches the spring/friction model, and sliding starts when the spring reaction
  exceeds the friction force.
* The shipped reference was presumably made with ``m`` = 0.5 on an older proteus (the deck default is the published value; this
  is a presumption, not checked). With proteus 2.0 at ``m`` = 0.5 the peak spring reaction is 0.2 percent below the sliding
  threshold, so the case is too threshold-sensitive to validate against: a change in the vertical reaction ``uy`` or the wave load
  of a fraction of a percent switches the plastic displacement on or off.
* The scan table above (0.2, 0.40, 0.45, 0.5) is a measurement, not a calibration. No coefficient was tuned to the reference.
* The deck stays at ``m_static = m_dynamic = 0.5``. No further runs are planned.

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
