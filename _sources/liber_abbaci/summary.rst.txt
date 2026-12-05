:layout: book
:type: summary
:title: The Book of Calculation — Analytical Summary
:canonical_id: The Book of Calculation (Summary)
:breadcrumb_title: Summary
:tracks: English: index | Latin: title-la | Summary: summary
:excerpt: Book-level analytical overview of Leonardo Pisano's Liber Abbaci (1202/1228), focusing on the introduction of the nine Indian figures with zephirum (Chapter I) and the Fibonacci rabbit recurrence converging to the golden ratio (Chapter XII.7).

.. _liber-abbaci-summary:

The Book of Calculation (1202 / 1228) — Analytical Summary
==========================================================

.. rubric:: *From the Nine Indian Figures to the Golden Recurrence*

First composed in Pisa in 1202 and revised in 1228 for :person:`Master Michael Scot <michael-scot>`, :person:`Leonardo Pisano <fibonacci>`'s *Liber Abbaci* (Boncompagni Vol. I, Rome, 1857) introduced positional Hindu-Arabic calculation to Latin Europe across fifteen chapters. This GEOMETOR Digital Scriptorium edition compiles two foundational chapters directly from the Boncompagni (1857) archival folios:

1. :doc:`Capitulum I <cap_01/index>` (*Prologue & The Nine Indian Figures*, pp. 1–7, folios ``0008``–``0014``): Presents Leonardo's autobiographical prologue recounting his mathematical education in Bugia and around the Mediterranean, lists the fifteen chapters of the treatise, introduces the nine figures ``9 8 7 6 5 4 3 2 1`` together with the zero ``0`` (*zephirum*), establishes right-to-left place-value reading rules for arbitrarily large numbers, and pairs classical finger reckoning with elementary addition and multiplication tables.
2. :doc:`Capitulum XII.7 <cap_12/index>` (*Quot Paria Coniculorum*, pp. 283–284, folios ``0289``–``0290``): Formulates the famous annual rabbit-population recurrence :math:`F_{n+1} = F_n + F_{n-1}` from ``1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233`` to ``377`` pairs, whose consecutive ratios converge to the golden ratio :math:`\phi = \frac{1 + \sqrt{5}}{2}` uniting arithmetic recursion with the extreme-and-mean-ratio polyhedra of *Practica Geometriae* (:doc:`/practica_geometriae/dist_06/index`, :doc:`/practica_geometriae/dist_08/index`).

Exact rational verification of the rabbit convergents and Cassini's identity :math:`F_{n-1} F_{n+1} - F_n^2 = (-1)^n` is implemented in :mod:`geometor.fibonacci.polyhedra_golden`.
