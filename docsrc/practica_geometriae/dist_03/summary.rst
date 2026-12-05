:type: summary
:title: SUMMARY — DISTINCTIO III: MENSURATION OF FIELDS, HERON'S PROOF & CIRCLE BOUNDS
:layout: book
:canonical_id: Distinctio III (Summary)
:breadcrumb_title: Summary
:order: 3
:folio: boncompagni_1862_vol2_practica_geometriae:0037
:folios: pg:0037, pg:0038, pg:0039, pg:0040, pg:0041, pg:0042, pg:0043, pg:0044, pg:0045, pg:0046, pg:0047, pg:0048, pg:0049, pg:0050, pg:0051, pg:0052, pg:0053, pg:0054, pg:0055, pg:0056, pg:0057, pg:0058, pg:0059, pg:0060, pg:0061, pg:0062, pg:0063, pg:0064, pg:0065, pg:0066, pg:0067, pg:0068, pg:0069, pg:0070, pg:0071, pg:0072, pg:0073, pg:0074, pg:0075, pg:0076, pg:0077, pg:0078, pg:0079, pg:0080, pg:0081, pg:0082, pg:0083, pg:0084, pg:0085, pg:0086, pg:0087, pg:0088, pg:0089, pg:0090, pg:0091, pg:0092, pg:0093, pg:0094, pg:0095, pg:0096, pg:0097, pg:0098, pg:0099, pg:0100, pg:0101, pg:0102, pg:0103, pg:0104, pg:0105, pg:0106, pg:0107, pg:0108, pg:0109, pg:0110, pg:0111, pg:0112, pg:0113, pg:0114, pg:0115, pg:0116, pg:0117
:tracks: English: index | Latin: la | Summary: summary | Notes: notes
:excerpt: Mathematical decomposition of Heron's incenter proof, triangle cathetus calculations, quadrilateral formulas, and the 96-gon circle bounds.

.. _dist-03-summary:
.. _unit-2-summary:

SUMMARY — DISTINCTIO III: MENSURATION OF FIELDS, HERON'S PROOF & CIRCLE BOUNDS
==============================================================================

.. rubric:: *Geometric Decompositions, Incenter Trigonometry, and Archimedean Circle Bounds*

:ref:`English Edition <dist-03-en>` · :ref:`Latin (1220 / Boncompagni 1862) <dist-03-la>` · :ref:`GEOMETOR Notes <dist-03-notes>`

----

Structured Proof Decomposition: Heron's Formula
-----------------------------------------------

* **Given**: Triangle :math:`ABG` with integer sides :math:`a = 14`, :math:`b = 15`, :math:`c = 13`, semiperimeter :math:`s = 21`.
* **Construct**:

  1. Angle bisectors :math:`BT`, :math:`GT` meeting at incenter :math:`T(6, 4)`.
  2. Perpendiculars :math:`TH = TE = TZ = r = 4` touching sides :math:`BG`, :math:`AB`, :math:`AG`.
  3. Produce base :math:`BG` to :math:`L` such that :math:`GL = AZ = 6`, giving :math:`BL = s = 21`.
  4. Auxiliary perpendiculars creating cyclic similarity :math:`BL : BH = HG : \text{aux}`.

* **Demonstrate**:

  .. math::

     \Delta^2 = (r \cdot s)^2 = s(s - a)(s - b)(s - c) = 21 \times 7 \times 6 \times 8 = 7{,}056 \implies \Delta = 84.

----

Archimedean 96-gon Bounds Decomposition
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Estimate Type
     - Exact Fraction
     - Decimal Approximation
   * - **Archimedes Lower**
     - :math:`\frac{223}{71}`
     - :math:`3.140845\dots`
   * - **Fibonacci Inscribed 96-gon**
     - :math:`\frac{6480}{2063}`
     - :math:`3.141057\dots`
   * - **True Pi** (:math:`\pi`)
     - :math:`\dots`
     - :math:`3.14159265\dots`
   * - **Fibonacci Harmonic Mean**
     - :math:`\frac{864}{275}`
     - :math:`3.141818\dots`
   * - **Fibonacci Circumscribed 96-gon**
     - :math:`\frac{7200}{2291}`
     - :math:`3.142732\dots`
   * - **Archimedes Upper**
     - :math:`\frac{22}{7}`
     - :math:`3.142857\dots`

----

Classification of Planar Figures
--------------------------------

1. **Orthogonal Triangles**: :math:`\Delta = \frac{1}{2} a b`.
2. **Acute Scalene Triangles**: Cathetus :math:`h = \sqrt{c^2 - \text{casus}^2}` via [II. 13].
3. **Obtuse Triangles**: Cathetus via [II. 12].
4. **Rhombi**: :math:`\Delta = \frac{1}{2} e_1 e_2`.
5. **Trapezoids**: :math:`\Delta = \frac{a + b}{2} h`.
6. **Circles**: :math:`\Delta = \frac{1}{2} r C = \frac{11}{14} d^2`.
