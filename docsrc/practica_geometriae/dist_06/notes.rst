:type: notes
:title: NOTES — DISTINCTIO VI: SOLID MENSURATION & THE FIVE REGULAR POLYHEDRA
:layout: book
:canonical_id: Distinctio VI (Notes)
:breadcrumb_title: Notes
:order: 6
:folio: boncompagni_1862_vol2_practica_geometriae:0165
:folios: pg:0165, pg:0166, pg:0167, pg:0168, pg:0169, pg:0170, pg:0171, pg:0172, pg:0173, pg:0174, pg:0175, pg:0176, pg:0177, pg:0178, pg:0179, pg:0180, pg:0181, pg:0182, pg:0183, pg:0184, pg:0185, pg:0186, pg:0187, pg:0188, pg:0189, pg:0190, pg:0191, pg:0192, pg:0193, pg:0194, pg:0195, pg:0196, pg:0197, pg:0198, pg:0199, pg:0200, pg:0201, pg:0202, pg:0203, pg:0204, pg:0205, pg:0206, pg:0207, pg:0208, pg:0209
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Philological commentary on Euclid Book XIII, Piero della Francesca, Luca Pacioli, and SymPy exact verification.

.. _dist-06-notes:
.. _unit-4-notes:

NOTES — DISTINCTIO VI: SOLID MENSURATION & THE FIVE REGULAR POLYHEDRA
=====================================================================

.. rubric:: *Philological Commentary, Classical Lineage, and Exact Symbolic Verification*

:ref:`English Edition <dist-06-en>` · :ref:`Latin (1220 / Boncompagni 1862) <dist-06-la>` · :ref:`Summary <dist-06-summary>`

----

.. _dist-06-s2-notes:
.. _unit-4-s2-notes:

Section 1: Archimedes' *On the Sphere and Cylinder*
---------------------------------------------------

The ratio of the sphere to the circumscribed cylinder (:math:`2 : 3`) was discovered by :person:`Archimedes <archimedes>` (:cite:`archimedes:sphere`), who requested it engraved upon his tombstone. Leonardo incorporates the result directly into Pisan cubic metrology (:math:`1 \text{ pertica corporalis} = 216 \text{ cubic feet}`).

----

.. _dist-06-s3-notes:
.. _unit-4-s3-notes:

Section 2: The Direct Source of Piero della Francesca & Luca Pacioli
--------------------------------------------------------------------

Distinctio VI (pp. 190–202) is the fountainhead of Renaissance polyhedral geometry. :person:`Piero della Francesca <piero-della-francesca>` transcribed Leonardo's calculations into his *Libellus de quinque corporibus regularibus* (c. 1482), using the identical sphere of diameter :math:`6`. :person:`Luca Pacioli <pacioli>` then translated Piero's text into Italian and published it in *De Divina Proportione* (Venice, 1509), accompanied by the 60 solid plates drawn by :person:`Leonardo da Vinci <leonardo>`.

Exact symbolic verification in `geometor.fibonacci`:

.. code-block:: python

   from geometor.fibonacci import polyhedra_in_sphere, verify_hypsicles_xiv_ratio
   import sympy as sp

   solids = polyhedra_in_sphere(6)
   assert solids["tetrahedron"].edge_sq == 24
   assert solids["cube"].edge_sq == 12
   assert solids["octahedron"].volume == 36
   assert sp.simplify(solids["dodecahedron"].edge - (sp.sqrt(15) - sp.sqrt(3))) == 0

   xiv = verify_hypsicles_xiv_ratio(6)
   assert sp.simplify(xiv**2 - (5 + sp.sqrt(5)) / 6) == 0

----

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0165``–``0209`` (pp. 158–202) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/fibonacci/tree/main/resources/boncompagni_1862_vol2_practica_geometriae/folios>`_ · `Edit this unit <https://github.com/geometor/fibonacci/tree/main/docsrc/practica_geometriae/dist_06>`_.
