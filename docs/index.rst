FastDisjointSet
===============

FastDisjointSet is a Python C extension for union–find. Give it pairs
of connected items and it keeps track of which items belong to the same
group, even when two items are linked only through other items.

Install it from PyPI:

.. code-block:: console

   python -m pip install fastdisjointset

A source build requires a C compiler and Python development headers.
The package declares Python 3.8 or later; the regular CI suite runs on
Python 3.11 through 3.15.

Track connections
-----------------

Use a static set when your items are numbered from zero. Here five graph
vertices start in separate groups, including vertex 4, which has no edges.

>>> from fastdisjointset import DisjointSet
>>> vertices = DisjointSet(5)
>>> for left, right in [(0, 1), (1, 2)]:
...     vertices.union(left, right)
>>> vertices.match(0, 2)
True
>>> vertices.match(0, 3)
False
>>> sorted(sorted(group) for group in vertices.sets())
[[0, 1, 2], [3], [4]]

Use a dynamic set when your items are hashable labels or new items can
arrive over time. Call ``find`` to register an item without joining it to
another group.

>>> stations = DisjointSet()
>>> stations.union("Santa Clara", "San Jose")
>>> stations.find("Oakland")
'Oakland'
>>> stations.match("Santa Clara", "Oakland")
False
>>> sorted(sorted(group) for group in stations.sets())
[['Oakland'], ['San Jose', 'Santa Clara']]

.. toctree::
   :maxdepth: 2

   reference

- `Source and benchmarks <https://github.com/grantjenks/python-disjointset>`_
- `PyPI project <https://pypi.org/project/fastdisjointset/>`_
