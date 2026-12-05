:type: notes
:title: NOTES — DISTINCTIO III: MENSURATION OF FIELDS, HERON'S PROOF & CIRCLE BOUNDS
:layout: book
:canonical_id: Distinctio III (Notes)
:breadcrumb_title: Notes
:order: 3
:folio: boncompagni_1862_vol2_practica_geometriae:0037
:folios: pg:0037, pg:0038, pg:0039, pg:0040, pg:0041, pg:0042, pg:0043, pg:0044, pg:0045, pg:0046, pg:0047, pg:0048, pg:0049, pg:0050, pg:0051, pg:0052, pg:0053, pg:0054, pg:0055, pg:0056, pg:0057, pg:0058, pg:0059, pg:0060, pg:0061, pg:0062, pg:0063, pg:0064, pg:0065, pg:0066, pg:0067, pg:0068, pg:0069, pg:0070, pg:0071, pg:0072, pg:0073, pg:0074, pg:0075, pg:0076, pg:0077, pg:0078, pg:0079, pg:0080, pg:0081, pg:0082, pg:0083, pg:0084, pg:0085, pg:0086, pg:0087, pg:0088, pg:0089, pg:0090, pg:0091, pg:0092, pg:0093, pg:0094, pg:0095, pg:0096, pg:0097, pg:0098, pg:0099, pg:0100, pg:0101, pg:0102, pg:0103, pg:0104, pg:0105, pg:0106, pg:0107, pg:0108, pg:0109, pg:0110, pg:0111, pg:0112, pg:0113, pg:0114, pg:0115, pg:0116, pg:0117
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Scholarly commentary on Heron's formula, the Banu Musa Arabic transmission, Archimedes' circle quadrature, and SymPy verification.

.. _dist-03-notes:
.. _unit-2-notes:

NOTES — DISTINCTIO III: MENSURATION OF FIELDS, HERON'S PROOF & CIRCLE BOUNDS
============================================================================

.. rubric:: *Philological Commentary, Classical Lineage, and Exact Symbolic Verification*

:ref:`English Edition <dist-03-en>` · :ref:`Latin (1220 / Boncompagni 1862) <dist-03-la>` · :ref:`Summary <dist-03-summary>`

----

.. _dist-03-s1-notes:
.. _unit-2-s1-notes:

Section 1: The (13, 14, 15) Scalene Benchmark & Rational Trigonometry
---------------------------------------------------------------------

Triangle :math:`(13, 14, 15)` is the canonical medieval Heronian triangle. Its perpendicular altitude splits base :math:`14` into rational segments :math:`5` and :math:`9`, creating two adjacent integer right triangles :math:`(5, 12, 13)` and :math:`(9, 12, 15)`. Leonardo uses this rational decomposition to demonstrate both the Euclidean *casus* method [II. 13] and the semiperimeter product rule.

----

.. _dist-03-s2-notes:
.. _unit-2-s2-notes:

Section 2: The Transmission of Heron's Proof via the Banū Mūsā
--------------------------------------------------------------

While the formula :math:`\Delta = \sqrt{s(s-a)(s-b)(s-c)}` originated with :person:`Hero of Alexandria <heron>` (*Metrica* I. 8), Hero's Greek text was lost to medieval Europe until Schöne's 1896 discovery in Constantinople. Leonardo received the proof through :person:`Gerard of Cremona <gerard-of-cremona>`'s 12th-century Latin translation of the *Verba Filiorum* of the :person:`Banū Mūsā <banu-musa>` (:cite:`banu-musa:verba`). Leonardo's exposition is clearer than the Arabic-Latin translation, emphasizing the incenter :math:`T` and the semiperimeter line :math:`BL`.

Symbolic verification in `geometor.fibonacci`:

.. code-block:: python

   from geometor.fibonacci import heron_area_exact, construct_heron_incenter_proof

   s, exc, sq, area = heron_area_exact(13, 14, 15)
   assert s == 21
   assert exc == (8, 7, 6)
   assert area == 84

   proof = construct_heron_incenter_proof()
   assert proof.incenter_t.x == 6
   assert proof.incenter_t.y == 4
   assert proof.inradius == 4

----

.. _dist-03-s3-notes:
.. _unit-2-s3-notes:

Section 3: Quadrilateral Fallacies & Agromensorial Caution
----------------------------------------------------------

Leonardo issues a sharp warning against Roman *agrimensores* who computed quadrilateral areas by :math:`\frac{a+c}{2} \cdot \frac{b+d}{2}`. He proves by [I. 28] and [I. 41] that this formula is strictly an upper bound, yielding exact results if and only if the quadrilateral is rectangular.

----

.. _dist-03-s4-notes:
.. _unit-2-s4-notes:

Section 4: The 96-gon Bounds & Fibonacci's Ratio 864 : 275
----------------------------------------------------------

In demonstrating :person:`Archimedes <archimedes>`' circle bounds (:cite:`archimedes:circle`), Leonardo avoids large 5-digit square roots by scaling diameter :math:`d = 1440` (:math:`r = 720`). His harmonic mean:

.. math::

   \frac{1440}{458\frac{1}{3}} = \frac{864}{275} \approx 3.141818\dots

yields an approximation whose error is under :math:`0.007\%`, closer to :math:`\pi` than Archimedes' upper bound :math:`\frac{22}{7} \approx 3.142857`.

----

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0037``–``0117`` (pp. 30–110) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/fibonacci/tree/main/resources/boncompagni_1862_vol2_practica_geometriae/folios>`_ · `Edit this unit <https://github.com/geometor/fibonacci/tree/main/docsrc/practica_geometriae/dist_03>`_.
