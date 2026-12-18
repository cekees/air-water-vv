"""gmsh geometry for the deck's refinement fields.

`geometry_to_gmsh(domain)` builds a `py2gmsh.Mesh.Mesh` from the proteus domain.
It used to be a local copy of py2gmsh's own converter written against an older
py2gmsh API (`Line`, `LineLoop`, `py2gmsh.Fields`, `getLinesFromIndex`) with
`from py2gmsh.Mesh import *` inside the function, which is a SyntaxError on
Python 3. py2gmsh now ships the converter; this is a name for it.
"""
from py2gmsh import geometry2mesh as geometry_to_gmsh
