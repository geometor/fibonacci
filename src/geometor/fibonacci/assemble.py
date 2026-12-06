"""Deterministic source-first multi-book Book Codex assembler for GEOMETOR Fibonacci.

Compiles 100% of both Book Codices directly from the flat archival folio layers
under ``resources/`` on every ``publish assemble`` invocation:

1. **Practice of Geometry** (``docsrc/practica_geometriae/``) from
   ``resources/boncompagni_1862_vol2_practica_geometriae/``:

   - Book Root ``.. collection::`` container (``index.rst``) from
     ``structure_map.json["collections"]`` via ``sync_collection_containers``
   - Book-level analytical summary (``summary.rst``) and frontmatter/apparatus
     (``title-la.rst``, ``concordance.rst``, ``glossary.rst``, ``people/*.rst``)
   - All 8 distinctions (``dist_01``–``dist_08``) across 4 synchronized tracks
     (``index.rst``, ``la.rst``, ``summary.rst``, ``notes.rst``), with ``la.rst``
     de-paginated directly from ``folios/<NNNN>.rst`` across 232 body folios
     (``0008``–``0231``, ``0234``–``0241``), lossless mid-page ``.. unit-break::``
     splitting, cross-folio hyphenation and sentence healing (floating leading
     marginal diagrams cleanly after merged paragraphs), and synchronization of
     all 370 calibrated ``.euclid-graphic`` vector SVGs (pruning superseded
     routine diagram PNGs from ``docsrc/`` while retaining them in ``resources/``).

2. **The Book of Calculation** (``docsrc/liber_abbaci/``) from
   ``resources/boncompagni_1857_vol1_liber_abbaci/``:

   - Book Root ``.. collection::`` container (``index.rst``), ``summary.rst``,
     and ``title-la.rst``
   - Selected chapters (``cap_01``, ``cap_12``) across 4 synchronized tracks
     with ``la.rst`` compiled straight from ``folios/0008.rst``–``0014.rst`` and
     ``folios/0289.rst``–``0290.rst``.

Usage::

    python -m geometor.fibonacci.assemble --check
    python -m geometor.fibonacci.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        sync_collection_containers,
    )

GH_ORG = "geometor"
GH_REPO = "fibonacci"
GH_BRANCH = "main"

VOL2_EDITION = "boncompagni_1862_vol2_practica_geometriae"
VOL1_EDITION = "boncompagni_1857_vol1_liber_abbaci"

UNIT_TRACKS = "English: index | Latin: la | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | Latin: title-la | Summary: summary"


@dataclass(frozen=True)
class EditionConfig:
    """Declarative configuration for one Boncompagni archival edition."""

    edition_slug: str
    book_docsrc: str
    folio_prefix: str
    frontmatter_files: tuple[str, ...] = ("title-la.rst",)
    frontmatter_dirs: tuple[str, ...] = ()


EDITIONS: dict[str, EditionConfig] = {
    VOL2_EDITION: EditionConfig(
        edition_slug=VOL2_EDITION,
        book_docsrc="practica_geometriae",
        folio_prefix="pg",
        frontmatter_files=("title-la.rst", "concordance.rst", "glossary.rst"),
        frontmatter_dirs=("people",),
    ),
    VOL1_EDITION: EditionConfig(
        edition_slug=VOL1_EDITION,
        book_docsrc="liber_abbaci",
        folio_prefix="la",
        frontmatter_files=("title-la.rst",),
        frontmatter_dirs=(),
    ),
}

_FOLIO_META_LINE_RE = re.compile(
    r"^:(?:folio|page|section|language|book|title|unit|kind|status|signature):(?:\s|$)"
)
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")
_DIRECTIVE_START_RE = re.compile(r"^\.\.\s+[a-zA-Z0-9_-]+::")
_PICTURE_RE = re.compile(r"^\.\.\s+(?:picture|image|figure)::\s*(\S+)\s*$")
_G_PNG_RE = re.compile(r"^\d{4}\.g\d+\.png$")
_G_SVG_RE = re.compile(r"^\d{4}\.g\d+\.svg$")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#*`]{3,}$")
_TRANSITION_RE = re.compile(r"^-{4,}$")
_HYPHEN_END_RE = re.compile(r"([A-Za-z\u00C0-\u024F])-\s*$")
_TERMINAL_PUNCT_RE = re.compile(r"[.?!:]$")
_TRAILING_CLOSERS_RE = re.compile(r"(\*|\)|\]|»|\"|\u201d)+\s*$")
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")

__all__ = [
    "EDITIONS",
    "EditionConfig",
    "ROOT_TRACKS",
    "UNIT_TRACKS",
    "VOL1_EDITION",
    "VOL2_EDITION",
    "assemble_all",
    "assemble_book",
    "assemble_edition",
    "compile_unit_la_body",
    "default_repo_root",
    "main",
    "slice_folio_for_unit",
]


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/fibonacci`` repository."""
    return Path(__file__).resolve().parents[3]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    """Write ``content`` to ``path`` when changed and ``write`` is True; return whether changed."""
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    """Copy ``src`` to ``dst`` when bytes differ and ``write`` is True; return whether changed."""
    src_bytes = src.read_bytes()
    existing = dst.read_bytes() if dst.is_file() else None
    changed = existing != src_bytes
    if write and changed:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return changed


def _clean_folio_lines(text: str) -> list[str]:
    """Strip leading folio metadata fields from a folio ``<NNNN>.rst`` file."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if _FOLIO_META_LINE_RE.match(s):
            i += 1
            continue
        break
    return lines[i:]


def slice_folio_for_unit(
    text: str,
    *,
    unit_slug: str,
    default_unit: str,
) -> list[str]:
    """Extract the portion of a folio ``.rst`` belonging to ``unit_slug`` across ``.. unit-break::``."""
    lines = _clean_folio_lines(text)
    segments: list[tuple[str, list[str]]] = []
    cur_unit = default_unit
    cur_lines: list[str] = []
    for ln in lines:
        m = _UNIT_BREAK_RE.match(ln.strip())
        if m:
            segments.append((cur_unit, cur_lines))
            cur_unit = m.group(1).strip()
            cur_lines = []
        else:
            cur_lines.append(ln)
    segments.append((cur_unit, cur_lines))

    matched: list[str] = []
    for seg_unit, seg_lines in segments:
        if seg_unit == unit_slug:
            matched.extend(seg_lines)
    if matched:
        return matched
    return lines


def _split_rst_blocks(lines: list[str]) -> list[str]:
    """Split RST lines into indentation-aware blocks preserving multi-line directives."""
    blocks: list[str] = []
    n = len(lines)
    i = 0
    while i < n:
        while i < n and not lines[i].strip():
            i += 1
        if i >= n:
            break
        if _DIRECTIVE_START_RE.match(lines[i]):
            start = i
            i += 1
            while i < n:
                if lines[i].strip() and not lines[i].startswith((" ", "\t")):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
        else:
            start = i
            i += 1
            while i < n and lines[i].strip():
                if _DIRECTIVE_START_RE.match(lines[i]):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
    return blocks


def _is_heading_block(block: str) -> bool:
    """Return True when ``block`` is an RST section heading."""
    ls = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
    if len(ls) == 2 and _HEADING_UNDERLINE_RE.match(ls[1].strip()):
        return True
    return bool(
        len(ls) == 3
        and _HEADING_UNDERLINE_RE.match(ls[0].strip())
        and _HEADING_UNDERLINE_RE.match(ls[2].strip())
    )


def _is_structural_block(block: str) -> bool:
    """Return True when ``block`` cannot be merged as continuous running prose."""
    s = block.strip()
    if not s or _is_heading_block(s):
        return True
    if _TRANSITION_RE.match(s) or s == "* * *":
        return True
    first = s.splitlines()[0].lstrip()
    if _DIRECTIVE_START_RE.match(first) or first.startswith(
        ("| ", "+-", ".. _", ".. [", "*Versio Anglica*:", "*Latin Locus*:")
    ):
        return True
    return bool(_LIST_ITEM_RE.match(first))


def _is_local_svg_picture(block: str) -> bool:
    """Return True when ``block`` is a marginal ``.. picture:: <NNNN>.g<k>.svg`` directive."""
    first = block.strip().splitlines()[0].strip() if block.strip() else ""
    m = _PICTURE_RE.match(first)
    return bool(m and _G_SVG_RE.match(m.group(1).strip()))


def _is_superseded_png_picture(block: str) -> bool:
    """Return True when ``block`` targets a routine cropped ``<NNNN>.g<k>.png`` diagram."""
    first = block.strip().splitlines()[0].strip() if block.strip() else ""
    m = _PICTURE_RE.match(first)
    return bool(m and _G_PNG_RE.match(m.group(1).strip()))


def _should_merge_prose(prev: str, nxt: str) -> bool:
    """Return True when ``prev`` continues seamlessly into ``nxt`` across a page break."""
    if _is_structural_block(prev) or _is_structural_block(nxt):
        return False
    if _HYPHEN_END_RE.search(prev):
        return True
    tail = _TRAILING_CLOSERS_RE.sub("", prev.strip())
    return bool(tail and not _TERMINAL_PUNCT_RE.search(tail))


def _join_prose(prev: str, nxt: str) -> str:
    """Join ``prev`` and ``nxt`` across a folio break, healing hyphenated words."""
    nxt_clean = nxt.strip()
    if _HYPHEN_END_RE.search(prev):
        return _HYPHEN_END_RE.sub(r"\1", prev) + nxt_clean
    return prev.rstrip() + " " + nxt_clean


def compile_unit_la_body(
    unit: dict[str, Any],
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> str:
    """Compile de-paginated diplomatic Latin RST body for ``unit`` from ``folios/<NNNN>.rst``."""
    slug = str(unit["slug"])
    fids: list[str] = [str(f) for f in unit.get("folios") or []]

    assembled: list[str] = []
    pending_pics: list[str] = []
    for fid in fids:
        folio_path = folios_dir / f"{fid}.rst"
        raw_text = folio_path.read_text(encoding="utf-8")
        entry = smap_folios.get(fid) or {}
        default_unit = str(entry.get("unit") or slug).split(",")[0].strip()
        sliced_lines = slice_folio_for_unit(raw_text, unit_slug=slug, default_unit=default_unit)
        blocks = [b for b in _split_rst_blocks(sliced_lines) if not _is_superseded_png_picture(b)]
        if not blocks:
            continue

        # Float leading marginal diagram(s) after a cross-folio continued paragraph so
        # hyphenated words and mid-sentence breaks heal cleanly across 2+ folios.
        if assembled and not _is_structural_block(assembled[-1]):
            lead_pics: list[str] = []
            k = 0
            while k < len(blocks) and _is_local_svg_picture(blocks[k]):
                lead_pics.append(blocks[k])
                k += 1
            if k < len(blocks) and _should_merge_prose(assembled[-1], blocks[k]):
                assembled[-1] = _join_prose(assembled[-1], blocks[k])
                pending_pics.extend(lead_pics)
                rest = blocks[k + 1 :]
                if rest:
                    if pending_pics:
                        assembled.extend(pending_pics)
                        pending_pics.clear()
                    assembled.extend(rest)
                continue

        if pending_pics:
            assembled.extend(pending_pics)
            pending_pics.clear()
        assembled.extend(blocks)

    if pending_pics:
        assembled.extend(pending_pics)
        pending_pics.clear()

    while assembled and _TRANSITION_RE.match(assembled[0].strip()):
        assembled.pop(0)
    while assembled and _TRANSITION_RE.match(assembled[-1].strip()):
        assembled.pop()

    return "\n\n".join(assembled).strip()


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    """Render ordered RST field-list frontmatter lines."""
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _format_anchors(anchors: list[str]) -> str:
    """Render deduplicated Sphinx explicit target anchors."""
    seen: set[str] = set()
    lines: list[str] = []
    for anc in anchors:
        clean = str(anc).strip().lstrip("_").rstrip(":")
        if clean and clean.lower() not in seen:
            seen.add(clean.lower())
            lines.append(f".. _{clean}:")
    return "\n".join(lines)


def _render_provenance_colophon(
    fids: list[str],
    smap_folios: dict[str, Any],
    *,
    edition_slug: str,
    unit_rel_docsrc: str,
) -> str:
    """Render symlink-safe canonical ``.provenance-colophon`` linking GitHub witness files."""
    if not fids:
        return ""
    pages = [
        str((smap_folios.get(fid) or {}).get("page") or "").strip()
        for fid in fids
        if str((smap_folios.get(fid) or {}).get("page") or "").strip()
    ]
    span = f"Folio ``{fids[0]}``" if len(fids) == 1 else f"Folios ``{fids[0]}``–``{fids[-1]}``"
    if pages:
        page_span = (
            f"p. {pages[0]}"
            if len(pages) == 1 or pages[0] == pages[-1]
            else f"pp. {pages[0]}–{pages[-1]}"
        )
        span = f"{span} ({page_span})"
    tree_url = f"https://github.com/{GH_ORG}/{GH_REPO}/tree/{GH_BRANCH}/resources/{edition_slug}/folios"
    unit_url = f"https://github.com/{GH_ORG}/{GH_REPO}/tree/{GH_BRANCH}/docsrc/{unit_rel_docsrc.strip('/')}"
    parts = [
        span,
        f"`Inspect witness scans & transcriptions on GitHub <{tree_url}>`_",
        f"`Edit this unit <{unit_url}>`_",
    ]
    return f".. container:: provenance-colophon\n\n   **Archival Provenance:** {' · '.join(parts)}.\n"


def _render_unit_page(
    *,
    fm_fields: list[tuple[str, str]],
    anchors: list[str],
    title: str,
    rubric: str,
    banner_line: str = "",
    body: str,
    footer: str = "",
) -> str:
    """Render a complete unit track RST document deterministically."""
    parts: list[str] = [_format_frontmatter(fm_fields)]
    anc_block = _format_anchors(anchors)
    if anc_block:
        parts.append(anc_block)
    parts.append(f"{title}\n{'=' * max(3, len(title))}")
    if rubric:
        parts.append(f".. rubric:: {rubric}")
    if banner_line:
        parts.append(banner_line)
        parts.append("----")
    if body.strip():
        parts.append(body.strip())
    if footer.strip():
        parts.append(footer.strip())
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def _referenced_local_svgs(texts: tuple[str, ...]) -> list[str]:
    """Return sorted unique ``<NNNN>.g<k>.svg`` filenames referenced in ``texts``."""
    found: set[str] = set()
    pat = re.compile(r"^\.\.\s+(?:picture|image|figure)::\s*(\d{4}\.g\d+\.svg)\s*$", re.MULTILINE)
    for txt in texts:
        found.update(pat.findall(txt))
    return sorted(found)


def _sync_unit_svgs_and_prune_pngs(
    *,
    unit_dir: Path,
    folios_dir: Path,
    needed_svgs: list[str],
    write: bool,
) -> list[str]:
    """Sync required calibrated ``.g*.svg`` files and prune superseded ``.g*.png`` files."""
    changed: list[str] = []
    needed_set = set(needed_svgs)

    for svg_name in needed_svgs:
        src_svg = folios_dir / svg_name
        if not src_svg.is_file():
            raise FileNotFoundError(f"Missing calibrated SVG in folio layer: {src_svg}")
        if _copy_if_changed(src_svg, unit_dir / svg_name, write=write):
            changed.append(svg_name)

    if unit_dir.is_dir():
        for existing in sorted(unit_dir.iterdir()):
            if not existing.is_file():
                continue
            if _G_PNG_RE.match(existing.name):
                changed.append(f"prune:{existing.name}")
                if write:
                    existing.unlink()
            elif _G_SVG_RE.match(existing.name) and existing.name not in needed_set:
                changed.append(f"prune:{existing.name}")
                if write:
                    existing.unlink()
    return changed


def assemble_edition(
    edition_slug: str,
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble one Fibonacci Book Codex edition deterministically from ``resources/<edition>/``."""
    if edition_slug not in EDITIONS:
        raise ValueError(
            f"Unknown edition {edition_slug!r}; valid editions: {', '.join(sorted(EDITIONS))}"
        )
    cfg = EDITIONS[edition_slug]
    do_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root else default_repo_root()
    ed_dir = root / "resources" / cfg.edition_slug
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / cfg.book_docsrc

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    audit = audit_edition_structure(ed_dir)

    diffs: list[str] = []
    written_files: list[str] = []

    # 1. Book Root .. collection:: container -> docsrc/<book>/index.rst
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])
    coll_results = sync_collection_containers(book_docsrc, containers, write=do_write)
    for cr in coll_results:
        if cr.get("changed"):
            rel_c = str(cr.get("path") or "index.rst")
            diffs.append(f"{cfg.book_docsrc}/{rel_c}")
            if do_write:
                written_files.append(f"{cfg.book_docsrc}/{rel_c}")

    # 2. Book-root summary (summaries/index.rst -> docsrc/<book>/summary.rst)
    root_sum_src = ed_dir / "summaries" / "index.rst"
    if root_sum_src.is_file():
        sum_content = root_sum_src.read_text(encoding="utf-8")
        if _write_if_changed(book_docsrc / "summary.rst", sum_content, write=do_write):
            rel = f"{cfg.book_docsrc}/summary.rst"
            diffs.append(rel)
            if do_write:
                written_files.append(rel)

    # 3. Edition frontmatter & apparatus files (title-la.rst, concordance.rst, glossary.rst, people/*)
    fm_dir = ed_dir / "frontmatter"
    for fname in cfg.frontmatter_files:
        src_p = fm_dir / fname
        if src_p.is_file():
            content = src_p.read_text(encoding="utf-8")
            if _write_if_changed(book_docsrc / fname, content, write=do_write):
                rel = f"{cfg.book_docsrc}/{fname}"
                diffs.append(rel)
                if do_write:
                    written_files.append(rel)

    for dname in cfg.frontmatter_dirs:
        src_sub = fm_dir / dname
        if src_sub.is_dir():
            for src_p in sorted(src_sub.glob("*.rst")):
                content = src_p.read_text(encoding="utf-8")
                dst_p = book_docsrc / dname / src_p.name
                if _write_if_changed(dst_p, content, write=do_write):
                    rel = f"{cfg.book_docsrc}/{dname}/{src_p.name}"
                    diffs.append(rel)
                    if do_write:
                        written_files.append(rel)

    # 4. Compile all units across 4 synchronized tracks + calibrated SVG sync
    units_out: list[dict[str, Any]] = []
    for umeta in smap.get("units") or []:
        slug = str(umeta["slug"])
        unit_dir = book_docsrc / slug
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or slug)
        crumb_default = str(umeta.get("breadcrumb_title") or canon_id)
        crumb_en = str(umeta.get("breadcrumb_title_en") or crumb_default)
        crumb_la = str(umeta.get("breadcrumb_title_la") or crumb_default)
        fids: list[str] = [str(f) for f in umeta.get("folios") or []]
        lead_folio = f"{cfg.edition_slug}:{fids[0]}" if fids else ""
        folios_csv = ", ".join(f"{cfg.folio_prefix}:{fid}" for fid in fids)

        changed_files: list[str] = []

        # Track 1: English -> index.rst
        en_body = (ed_dir / "en" / f"{slug}.rst").read_text(encoding="utf-8")
        en_rendered = _render_unit_page(
            fm_fields=[
                ("title", str(umeta["title_en"])),
                ("layout", "book"),
                ("canonical_id", canon_id),
                ("breadcrumb_title", crumb_en),
                ("order", str(order_val)),
                ("folio", lead_folio),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
                ("excerpt", str(umeta.get("excerpt_en") or "")),
            ],
            anchors=list(umeta.get("anchors_en") or []),
            title=str(umeta["title_en"]),
            rubric=str(umeta.get("rubric_en") or ""),
            banner_line=str(umeta.get("source_text_en") or ""),
            body=en_body,
        )
        if _write_if_changed(unit_dir / "index.rst", en_rendered, write=do_write):
            changed_files.append("index.rst")

        # Track 2: Diplomatic Latin compiled straight from folios/<NNNN>.rst -> la.rst
        la_body = compile_unit_la_body(umeta, folios_dir, smap_folios)
        la_rendered = _render_unit_page(
            fm_fields=[
                ("type", "la"),
                ("title", str(umeta["title_la"])),
                ("layout", "book"),
                ("canonical_id", canon_id),
                ("breadcrumb_title", crumb_la),
                ("order", str(order_val)),
                ("language", "la"),
                ("folio", lead_folio),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
                ("excerpt", str(umeta.get("excerpt_la") or "")),
            ],
            anchors=list(umeta.get("anchors_la") or []),
            title=str(umeta["title_la"]),
            rubric=str(umeta.get("rubric_la") or ""),
            banner_line=str(umeta.get("fons_criticus_la") or ""),
            body=la_body,
        )
        if _write_if_changed(unit_dir / "la.rst", la_rendered, write=do_write):
            changed_files.append("la.rst")

        # Track 3: Analytical Summary -> summary.rst
        sum_body = (ed_dir / "summaries" / f"{slug}.rst").read_text(encoding="utf-8")
        sum_rendered = _render_unit_page(
            fm_fields=[
                ("type", "summary"),
                ("title", str(umeta["title_summary"])),
                ("layout", "book"),
                ("canonical_id", f"{canon_id} (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("order", str(order_val)),
                ("folio", lead_folio),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
                ("excerpt", str(umeta.get("excerpt_summary") or "")),
            ],
            anchors=list(umeta.get("anchors_summary") or []),
            title=str(umeta["title_summary"]),
            rubric=str(umeta.get("rubric_summary") or ""),
            body=sum_body,
        )
        if _write_if_changed(unit_dir / "summary.rst", sum_rendered, write=do_write):
            changed_files.append("summary.rst")

        # Track 4: Notes + Archival Folio Provenance colophon -> notes.rst
        prov_colophon = _render_provenance_colophon(
            fids,
            smap_folios,
            edition_slug=cfg.edition_slug,
            unit_rel_docsrc=f"{cfg.book_docsrc}/{slug}",
        )
        notes_body = (ed_dir / "notes" / f"{slug}.rst").read_text(encoding="utf-8")
        notes_rendered = _render_unit_page(
            fm_fields=[
                ("type", "notes"),
                ("title", str(umeta["title_notes"])),
                ("layout", "book"),
                ("canonical_id", f"{canon_id} (Notes)"),
                ("breadcrumb_title", "Notes"),
                ("order", str(order_val)),
                ("folio", lead_folio),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
                ("excerpt", str(umeta.get("excerpt_notes") or "")),
            ],
            anchors=list(umeta.get("anchors_notes") or []),
            title=str(umeta["title_notes"]),
            rubric=str(umeta.get("rubric_notes") or ""),
            body=notes_body,
            footer=f"----\n\n{prov_colophon}" if prov_colophon else "",
        )
        if _write_if_changed(unit_dir / "notes.rst", notes_rendered, write=do_write):
            changed_files.append("notes.rst")

        # Sync calibrated SVGs referenced by this unit and prune superseded .g*.png files
        needed_svgs = _referenced_local_svgs((en_rendered, la_rendered))
        gfx_changes = _sync_unit_svgs_and_prune_pngs(
            unit_dir=unit_dir,
            folios_dir=folios_dir,
            needed_svgs=needed_svgs,
            write=do_write,
        )
        changed_files.extend(gfx_changes)

        for cf in changed_files:
            rel_u = f"{cfg.book_docsrc}/{slug}/{cf}"
            diffs.append(rel_u)
            if do_write:
                written_files.append(rel_u)

        units_out.append(
            {
                "unit": slug,
                "canonical_id": canon_id,
                "folios": fids,
                "pages": str(umeta.get("pages") or ""),
                "svgs": len(needed_svgs),
                "changed_files": changed_files,
            }
        )

    audit_ok = bool(audit.get("ok"))
    return {
        "edition": cfg.edition_slug,
        "book": cfg.book_docsrc,
        "audit": audit,
        "audit_ok": audit_ok,
        "ok": audit_ok and (do_write or not diffs),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "units_count": len(units_out),
        "diffs": [] if do_write else diffs,
        "written": written_files,
    }


def assemble_book(
    book_or_edition: str,
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble one book by either edition slug or ``docsrc`` book folder name."""
    if book_or_edition in EDITIONS:
        return assemble_edition(book_or_edition, repo_root=repo_root, write=write, check=check)
    for slug, cfg in EDITIONS.items():
        if cfg.book_docsrc == book_or_edition:
            return assemble_edition(slug, repo_root=repo_root, write=write, check=check)
    raise ValueError(f"Unknown book or edition {book_or_edition!r}")


def assemble_all(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble every registered edition in ``geometor/fibonacci`` deterministically."""
    editions_out = [
        assemble_edition(slug, repo_root=repo_root, write=write, check=check)
        for slug in sorted(EDITIONS)
    ]
    return {
        "ok": all(bool(item["ok"]) for item in editions_out),
        "audit_ok": all(bool(item["audit_ok"]) for item in editions_out),
        "editions": editions_out,
        "diffs": [d for item in editions_out for d in item["diffs"]],
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.fibonacci.assemble``."""
    parser = argparse.ArgumentParser(
        prog="geometor.fibonacci.assemble",
        description="Assemble docsrc/practica_geometriae/ and docsrc/liber_abbaci/ from archival folios.",
    )
    parser.add_argument(
        "--edition",
        default=None,
        choices=sorted(EDITIONS),
        help="Optional single edition slug to assemble (default: all editions).",
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Path to repository root (default: auto-detected).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and check for diffs without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly report.",
    )
    args = parser.parse_args(argv)
    if args.edition:
        res: dict[str, Any] = assemble_edition(
            args.edition,
            repo_root=args.repo,
            write=not args.check,
            check=args.check,
        )
        editions_list = [res]
    else:
        res = assemble_all(
            repo_root=args.repo,
            write=not args.check,
            check=args.check,
        )
        editions_list = list(res["editions"])

    if args.as_json:
        print(json.dumps(res, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        for item in editions_list:
            audit = item["audit"]
            print(
                f"[{mode}] fibonacci:{item['edition']} -> {item['book']}: "
                f"{audit['content_folios']}/{audit['total_scans']} content folios, "
                f"units={item['units_count']}, diffs={len(item['diffs'])}, audit_ok={item['audit_ok']}"
            )
            for d in item["diffs"][:15]:
                print(f"  ! diff -> {d}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
