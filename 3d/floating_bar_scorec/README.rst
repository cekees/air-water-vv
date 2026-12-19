Floating bar with mesh adaptation (PUMI)
========================================

The same case as ``3d/floating_bar`` (a bar, optionally free to move, floating in a half-filled tank), but the tank is meshed
by the SCOREC/PUMI tools and the mesh is adapted to the interface during the run (``AdaptManager``).
The geometry is ``floating_bar_3d.dmg`` and the mesh is read from ``floating_bar_3d.smb``.

Running
-------

PUMI reads one mesh part per rank: ``floating_bar_3d0.smb``, ``floating_bar_3d1.smb``, and so on. The repository ships the
serial mesh only (``floating_bar_3d0.smb``), so the case runs as it is on **one rank**::

   pro run floating_bar_so.py -l 3 -D out
   parun floating_bar_so.py -l 3 -D out

(one step with mesh adaptation, one rank: 18-37 s under both runners on proteus main at 74640085).

On N ranks the deck stops at the start with a message naming the missing part. Split the mesh first with the SCOREC ``split``
tool (in the proteus environment) and put the parts next to the deck; for 2 ranks::

   mkdir parts
   mpiexec -n 2 split floating_bar_3d.dmg floating_bar_3d.smb parts/floating_bar_3d.smb 2
   cp parts/floating_bar_3d0.smb parts/floating_bar_3d1.smb .
   mpiexec -n 2 pro run floating_bar_so.py -l 3 -D out

(one step on 2 ranks checked on proteus main at 74640085). The split parts are not committed.
