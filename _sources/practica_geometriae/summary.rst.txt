:layout: book
:type: summary
:title: Practice of Geometry — Analytical Summary
:canonical_id: Practice of Geometry (Summary)
:breadcrumb_title: Summary
:tracks: English: index | Latin: title-la | Summary: summary
:excerpt: Book-level analytical overview of Leonardo Pisano's Practica Geometriae (1220) across all eight distinctions, from Pisan agrarian metrology and Heron's formula to Euclid's lost On Divisions and the five Platonic solids.

.. _practica-geometriae-summary:

Practice of Geometry (1220) — Analytical Summary
================================================

.. rubric:: *Architectural Overview of Leonardo Pisano's Eight Distinctions*

Completed in Pisa in 1220 and dedicated to :person:`Master Dominicus <dominicus>`, :person:`Leonardo Pisano <fibonacci>`'s *Practica Geometriae* bridges Euclidean deductive demonstration and medieval Pisan land surveying across eight structured *distinctiones* (Boncompagni Vol. II, pp. 1–224), accompanied in this edition by the imperial court problems of *Flos* (1225, pp. 227–234):

1. :doc:`Distinctio I <dist_01/index>` (*Prologus, Introductoria & Rectangular Fields*, pp. 1–18): Translates the Euclidean foundations of Book I and Book II into the 6 × 6 Pisan :term:`pertica` lattice (36 *denarii* per superficial *pertica*, 66 *perticae* per :term:`stariorum`) and proves rectangular area identities and intersecting-chord products (:ref:`Euclid III.35 <euclid:iii.35>`).
2. :doc:`Distinctio II <dist_02/index>` (*Extraction of Square Roots*, pp. 18–30): Develops positional, fractional, sexagesimal, and Pisan *uncia* square-root extraction grounded in the gnomon completion of :ref:`Euclid II.4 <euclid:ii.4>`.
3. :doc:`Distinctio III <dist_03/index>` (*Mensuration of Planar Fields*, pp. 30–110): Determines scalene altitudes (*catheti*) and base projections (*casus*) on benchmark triangles such as :math:`(13, 14, 15)`, reproduces the complete Euclidean incenter proof of :person:`Heron <heron>`'s area theorem, classifies quadrilaterals and polygons, and sharpens :person:`Archimedes <archimedes>`' 96-gon circle bounds to :math:`\pi_{\text{Fib}} = \frac{864}{275}`.
4. :doc:`Distinctio IV <dist_04/index>` (*Division of Planar Figures among Consorts*, pp. 110–148): Preserves the substance of :person:`Euclid <euclid>`'s lost treatise *On Divisions of Figures* (*De Divisionibus*), partitioning triangles, trapezoids, quadrilaterals, polygons, and circular figures in arbitrary rational ratios :math:`p : q` by exact straightedge-and-compass constructions including the centroid concurrency at :math:`X(2)` and the trapezoid RMS chord :math:`c = \sqrt{(qa^2 + pb^2)/(p+q)}`.
5. :doc:`Distinctio V <dist_05/index>` (*Extraction of Cube Roots*, pp. 148–158): Extends positional root extraction to integer and surd cube roots via the binomial cube decomposition :math:`(a + b)^3` and geometric mean-proportional constructions.
6. :doc:`Distinctio VI <dist_06/index>` (*Solid Mensuration & Regular Polyhedra*, pp. 158–202): Computes volumes and surface areas of prisms, pyramids, cones, spheres, and spherical caps, culminating in the exact inscription of all five regular polyhedra inside a sphere of diameter :math:`d = 6` via the extreme-and-mean ratio :math:`\phi` (:ref:`Euclid XIII <euclid:xiii.18>`) and :person:`Hypsicles <hypsicles>`' Book XIV dodecahedron/icosahedron ratios.
7. :doc:`Distinctio VII <dist_07/index>` (*Optical Surveying & the Quadrans*, pp. 202–206): Applies similar right triangles (:ref:`Euclid VI.4 <euclid:vi.4>`) with sighting rods and the 12-part :term:`quadrans` shadow square to measure inaccessible heights, valley depths, and horizontal plains.
8. :doc:`Distinctio VIII & Flos <dist_08/index>` (*Subtilitates Geometricae*, pp. 207–234): Resolves inscribed pentagon and decagon problems in diameter :math:`10` through *census census* biquadratics (:math:`x^4 + 3125 = 125 x^2`) and :ref:`Euclid Book X <euclid:x.36>` irrational classifications, followed by the *Flos* (1225) proof that :math:`x^3 + 2x^2 + 10x = 20` admits no Euclidean Book X irrational root.

Every distinction is compiled deterministically from the 294-scan Boncompagni (1862) folio layer alongside 370 calibrated ``.euclid-graphic`` vector diagrams and verified in exact symbolic arithmetic by :mod:`geometor.fibonacci`.
