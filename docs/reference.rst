API Reference
=============

.. py:module:: fastdisjointset

.. py:class:: DisjointSet(n=None, /)

   Construct a dynamic set with no argument or with ``None``. Pass a
   positive integer ``n`` to construct a static set containing the integers
   from ``0`` through ``n - 1``.

.. py:class:: StaticDisjointSet(n, /)

   Preallocates arrays for the fixed integer range. Every index starts
   as a singleton. Operations on an index outside that range raise
   ``IndexError``.

.. py:class:: DynamicDisjointSet()

   Starts empty and tracks hashable items using dictionaries. Looking up or
   comparing a previously unseen item registers it, even if no union occurs.

Both implementations provide the following methods, illustrated here on
the factory type:

.. py:method:: DisjointSet.find(x, /)

   Return the representative of the group containing ``x``. Representatives
   can change after a union and should not be used as permanent group IDs.

.. py:method:: DisjointSet.union(x, y, /)

   Merge the groups containing ``x`` and ``y``. Returns ``None``.
   Merging items already in the same group leaves the grouping unchanged.

.. py:method:: DisjointSet.match(x, y, /)

   Return whether the two items are currently in the same group.

.. py:method:: DisjointSet.sets()

   Return a snapshot as a ``frozenset`` of ``frozenset`` groups. The result
   has no defined order. This walks the known items; use ``match`` if
   you only need to check one pair.

The structure grows by adding or merging groups. It does not support
splitting a group or removing an item.
