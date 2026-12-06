0.2.1 (2026-12-06)
------------------

- **Publication-Grade Authorial Title Parity**: Restored Leonardo Pisano's authentic Boncompagni (1857 / 1862) Latin rubrics in dignified Title Case across all 8 distinctions of *Practica Geometriae* and both chapters of *Liber Abbaci* (removing ALL-CAPS hybrid headings and ``(TEXTUS LATINUS)`` suffixes), paired with faithful direct English translations on ``index.rst`` and language-pure ``:breadcrumb_title:`` metadata (moving modern commentary glosses into ``:excerpt:``, ``summary.rst``, and ``notes.rst``).
- Added permanent title-parity regression test in ``tests/test_assemble.py``; verified with ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0/0``), title-parity audit (``0`` issues), ``pytest`` (27 passed), ``ruff`` (0 issues), and clean Sphinx build (0 warnings).

0.2.0 (2026-12-05)
------------------

- Standardized both archival witnesses (``resources/boncompagni_1862_vol2_practica_geometriae/`` — 294 scans, 235 content folios, 370 FFT-matched paired diagram crops/SVGs; ``resources/boncompagni_1857_vol1_liber_abbaci/`` — 468 scans, 11 content folios) into the canonical flat ``folios/`` Digital Scriptorium architecture with exact ``[x, y, w, h]`` bounding boxes, complete ``structure_map.json`` and ``folio_map.json``, and full ``publish folio`` side-by-side reviewability.
- Implemented deterministic multi-book assembler (``geometor.fibonacci.assemble``) compiling both ``docsrc/practica_geometriae/`` (8 distinctions, 429 files) and ``docsrc/liber_abbaci/`` (2 chapters, 11 files) strictly from ``resources/``, with footer-only ``:folios:`` badges (1,036/1,036 resolved), book-root summaries, cross-folio word-split healing across all 6 Latin boundaries, verified Euclid InterSphinx links, and 7 cold-rebuild parity tests (``tests/test_assemble.py``).
- Retired legacy ``resources/boncompagni/`` preview duplicates, ``extracted_text/``, and ``extracted_graphics/`` directories, and pruned 370 superseded raster diagram PNGs from ``docsrc/`` while preserving them in ``resources/`` for side-by-side folio review.
- Verified with ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` issues, ``0`` advisories), ``pytest`` (26 passed), ``ruff`` (0 issues), and clean Sphinx build (0 warnings).

0.1.5 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4
-----
*2026-11-15*

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3
-----
*2026-11-14*

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2
-----
*2026-11-14*

- Standardized Book Title Page, top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author/Translator profiles in ``People``, and English structural terminology.

0.1.1 (2026-11-13)
------------------

- Curated and mapped primary-source folio links across *Practica Geometriae* and *Liber Abaci* (42/42 directives resolved across 21 grayscale PNG scans).

0.1.0 (2026-11-12)
------------------

Initial scholarly Digital Scriptorium 4-track Book Codex and exact symbolic
``SymPy`` / ``geometor.model`` construction suite for **Leonardo Pisano
(Fibonacci): Practica Geometriae (1220)**, with foundational bridges from
*Flos* (1225) and *Liber Abaci* (1202/1228).

* **4-Track Synchronized Book Codex** (``docsrc/practica_geometriae/``):

  * Diplomatic public-domain Latin edition grounded in Baldassarre Boncompagni,
    *Scritti di Leonardo Pisano*, Vol. II (*Leonardi Pisani Practica Geometriae
    ed Opuscoli*, Rome, 1862) and Vol. I (*Il Liber Abbaci*, Rome, 1857).
  * Original GEOMETOR English translations, structural summaries, and symbolic
    commentary across 5 synchronized units (20 ``:layout: book`` RST files)
    covering the Prologue to Master Dominicus, Pisan agrarian metrology, all
    eight *Distinctiones*, *Flos* (1225), and *Liber Abaci* Cap. XII.
  * Runtime ``geometor.fibonacci.sphinx_ext`` registering the
    ``Latin (1220 / Boncompagni 1862)`` companion track and offline-safe local
    intersphinx bindings across sister GEOMETOR repositories.

* **Exact Symbolic Geometry Engine** (``src/geometor/fibonacci/``):

  * ``mensuration.py``: Pisan *pertica* / *stariorum* ($66$ *perticae*) algebra,
    Heron polynomial identity over $\mathbb{Z}[x, y, z]$, Euclidean incenter
    proof on $(13, 14, 15)$ ($T = (6, 4)$, $r = 4$, $\Delta = 84$), and
    Fibonacci's 96-gon circle bounds ($\frac{6480}{2063} < \pi < \frac{7200}{2291}$,
    mean $\frac{864}{275}$).
  * ``divisions.py``: Exact compass-and-straightedge reconstructions of Euclid's
    lost *On Divisions of Figures* (*Distinctio IV*)—boundary-point cuts
    ($GZ = \frac{35}{3}$), semicircle mean-proportional parallel cuts on
    $(10, 14, 12)$ ($AE^2 = 50, AZ^2 = 72, EZ^2 = 98$), median concurrency at
    centroid $X(2)$, and Babylonian/Euclidean trapezoid root-mean-square chords.
  * ``polyhedra_golden.py``: Exact radical metrics and Euclid XIII.18 section
    for all five Platonic solids in sphere diameter $d = 6$, Hypsicles Book XIV
    volume ratio $\sqrt{\frac{5 + \sqrt{5}}{6}}$, golden chord division
    ($\sqrt{15} - \sqrt{3}$), *Distinctio VIII* pentagon/decagon in $d = 10$ via
    *census census* quartic $x^4 + 3125 = 125x^2$, *Quadrans* optical surveying,
    *Flos* sexagesimal cubic ($1; 22, 7, 42, 33, 4, 40$) and *congruum* of $5$,
    and *Liber Abaci* rabbit convergents to $\phi$.
  * ``render.py`` & ``scripts/build_figures.py``: 10 theme-adaptive interactive
    ``.euclid-graphic`` SVGs with 3-vertex midpoint paths and bidirectional
    ``:g:`` / ``:eq:`` highlighting.

* **Scholarly Apparatus & Demos** (``resources/``, ``demos/``, ``tests/``):

  * Complete JSON registries (``sources_manifest.json``, ``concordance.json``,
    ``persons.json``, ``citations.json``, ``glossary.json``) powering hover
    cards and cross-canon concordance tables.
  * Runnable Rich CLI demonstrations and full ``pytest`` verification suite.
