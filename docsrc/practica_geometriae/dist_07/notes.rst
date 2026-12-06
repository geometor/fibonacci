:type: notes
:title: Notes — Distinction VII: On Measuring Lengths and Heights
:layout: book
:canonical_id: Distinctio VII (Notes)
:breadcrumb_title: Notes
:order: 7
:folio: boncompagni_1862_vol2_practica_geometriae:0209
:folios: pg:0209, pg:0210, pg:0211, pg:0212, pg:0213
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Philological and mathematical commentary on the medieval quadrans, shadow scales, and optical triangle similarity.

.. _dist-07-notes:
.. _unit-5-s1-notes:

Notes — Distinction VII: On Measuring Lengths and Heights
=========================================================

.. rubric:: *Philological Commentary, Classical Lineage, and Exact Symbolic Verification*

:ref:`English Edition <dist-07-en>` · :ref:`Latin (1220 / Boncompagni 1862) <dist-07-la>` · :ref:`Summary <dist-07-summary>`

----

.. _dist-07-s1-notes:

Section 1: The Quadrans Shadow Scale & Arabic Astrolabes
--------------------------------------------------------

The :math:`12 \times 12` (or :math:`60 \times 60`) *puncta* shadow scale (*scala altimetrica* or *quadratum umbrae*) on the back of the medieval astrolabe and quadrant derives from Islamic astronomy (al-Khwārizmī, al-Battānī). Leonardo calls the instrument both :term:`quadrans` and *oroscopus*, dividing each side :math:`dh` and :math:`di` into 12 or 60 equal parts (using 60 parts in his worked numerical examples on p. 206). By defining:

* *Umbra recta* (horizontal shadow, cotangent scale): for angles between :math:`45^\circ` and :math:`90^\circ`;
* *Umbra versa* (vertical shadow, tangent scale): for angles between :math:`0^\circ` and :math:`45^\circ`;

the surveyor computes elevations purely through rational proportions without trigonometric tables.

Exact symbolic verification in ``geometor.fibonacci``:

.. code-block:: python

   from geometor.fibonacci import construct_quadrans_surveying

   quad = construct_quadrans_surveying()
   # Validates zero floating-point operations in model construction

----

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0209``–``0213`` (pp. 202–206) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/fibonacci/tree/main/resources/boncompagni_1862_vol2_practica_geometriae/folios>`_ · `Edit this unit <https://github.com/geometor/fibonacci/tree/main/docsrc/practica_geometriae/dist_07>`_.
