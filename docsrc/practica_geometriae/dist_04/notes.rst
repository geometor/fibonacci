:type: notes
:title: NOTES — DISTINCTIO IV: DIVISION OF PLANAR FIGURES AMONG CONSORTS
:layout: book
:canonical_id: Distinctio IV (Notes)
:breadcrumb_title: Notes
:order: 4
:folio: boncompagni_1862_vol2_practica_geometriae:0117
:folios: pg:0117, pg:0118, pg:0119, pg:0120, pg:0121, pg:0122, pg:0123, pg:0124, pg:0125, pg:0126, pg:0127, pg:0128, pg:0129, pg:0130, pg:0131, pg:0132, pg:0133, pg:0134, pg:0135, pg:0136, pg:0137, pg:0138, pg:0139, pg:0140, pg:0141, pg:0142, pg:0143, pg:0144, pg:0145, pg:0146, pg:0147, pg:0148, pg:0149, pg:0150, pg:0151, pg:0152, pg:0153, pg:0154, pg:0155
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Scholarly commentary on Euclid's lost On Divisions, Savasorda's Hebrew treatise, Archimedes' statics, and SymPy verification.

.. _dist-04-notes:
.. _unit-3-notes:

NOTES — DISTINCTIO IV: DIVISION OF PLANAR FIGURES AMONG CONSORTS
================================================================

.. rubric:: *Philological Commentary, Classical Lineage, and Exact Symbolic Verification*

:ref:`English Edition <dist-04-en>` · :ref:`Latin (1220 / Boncompagni 1862) <dist-04-la>` · :ref:`Summary <dist-04-summary>`

----

.. _dist-04-s1-notes:
.. _unit-3-s1-notes:

Section 1: Euclid's Lost *On Divisions of Figures* (*De Divisionibus*)
----------------------------------------------------------------------

Distinctio IV is Leonardo's most historically significant transmission. :person:`Euclid <euclid>` composed a specialized treatise *On Divisions of Figures* (:math:`\Pi\epsilon\rho\grave{\iota}\ \delta\iota\alpha\iota\rho\acute{\epsilon}\sigma\epsilon\omega\nu\ \beta\iota\beta\lambda\acute{\iota}o\nu`), referenced by :person:`Proclus <proclus>` but lost in the original Greek. Leonardo's text preserved the Euclidean methods for medieval Europe alongside :person:`Abraham bar Hiyya <savasorda>` (Savasorda, *Hibbur ha-Meshihah ve-ha-Tishboret*, translated into Latin as *Liber Embadorum* in 1145 by :person:`Plato of Tivoli <plato-of-tivoli>`).

----

.. _dist-04-s2-notes:
.. _unit-3-s2-notes:

Section 2: Semicircle Mean Proportional & :ref:`Euclid VI.19 <euclid:vi.19>`
----------------------------------------------------------------------------

To divide a triangle parallel to its base in ratio :math:`p : q`, Leonardo relies on [VI. 19]: similar plane figures have areas in the duplicate ratio of corresponding sides. The semicircle chord construction :math:`AL = \sqrt{AM \cdot AB}` solves the mean proportional :math:`AB : AL = AL : AM` mechanically using compass and straightedge, producing quadratic irrationals (:math:`\sqrt{50}, \sqrt{72}, \sqrt{98}`) with zero numerical floating-point error.

Exact symbolic verification in `geometor.fibonacci`:

.. code-block:: python

   from geometor.fibonacci import construct_triangle_parallel_division
   import sympy as sp

   par = construct_triangle_parallel_division(p=1, q=1, preset="10-14-12")
   assert par.ae_quadrance == sp.Integer(50)
   assert par.az_quadrance == sp.Integer(72)
   assert par.ez_quadrance == sp.Integer(98)
   assert sp.simplify(par.area_aez - par.area_ebgz) == 0

----

.. _dist-04-s3-notes:
.. _unit-3-s3-notes:

Section 3: Centroid Partition & Archimedes' Statics
---------------------------------------------------

The concurrency of the three medians at :math:`X(2)` and the resulting three equal area shares (:math:`\Delta_1 = \Delta_2 = \Delta_3 = \frac{1}{3} \Delta`) connects Euclidean geometry directly to :person:`Archimedes <archimedes>`' *On the Equilibrium of Planes* I. 14. Leonardo proves concurrency purely through planar Euclidean transformations, without requiring the center of gravity apparatus.

----

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0117``–``0155`` (pp. 110–148) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/fibonacci/tree/main/resources/boncompagni_1862_vol2_practica_geometriae/folios>`_ · `Edit this unit <https://github.com/geometor/fibonacci/tree/main/docsrc/practica_geometriae/dist_04>`_.
