"""Deterministic source-first assembly & folio-coverage tests for ``geometor-fibonacci``."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from geometor.fibonacci.assemble import (
    EDITIONS,
    VOL1_EDITION,
    VOL2_EDITION,
    _clean_folio_lines,
    assemble_all,
    assemble_book,
    assemble_edition,
    compile_unit_la_body,
    slice_folio_for_unit,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
VOL2_DIR = REPO_ROOT / "resources" / VOL2_EDITION
VOL1_DIR = REPO_ROOT / "resources" / VOL1_EDITION
PG_DOCSRC = REPO_ROOT / "docsrc" / "practica_geometriae"
LA_DOCSRC = REPO_ROOT / "docsrc" / "liber_abbaci"


def _load_smap(ed_dir: Path) -> dict[str, Any]:
    """Load ``structure_map.json`` from ``ed_dir``."""
    return json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))


def test_vol2_structure_map_covers_all_294_scans_and_370_graphics() -> None:
    """Verify Boncompagni Vol. II classifies all 294 scans and registers all 370 diagrams."""
    smap = _load_smap(VOL2_DIR)
    assert smap["edition"] == VOL2_EDITION
    assert smap["total_scans"] == 294
    assert smap["content_folios"] == 235
    assert smap["non_content_folios"] == 59

    folios_dir = VOL2_DIR / "folios"
    disk_scans = {p.stem for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")}
    assert len(disk_scans) == 294
    assert set(smap["folios"].keys()) == disk_scans

    total_graphics = 0
    for fid, info in smap["folios"].items():
        assert (folios_dir / f"{fid}.json").is_file(), f"Missing {fid}.json"
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing {fid}.notes.rst"
        if info["kind"] not in ("blank", "archive_boilerplate", "bound_with"):
            assert (folios_dir / f"{fid}.rst").is_file(), f"Missing content {fid}.rst"
        payload = json.loads((folios_dir / f"{fid}.json").read_text(encoding="utf-8"))
        for gfx in payload.get("graphics", []):
            total_graphics += 1
            assert len(gfx["bbox"]) == 4
            assert all(isinstance(v, int) and v >= 0 for v in gfx["bbox"])
            assert gfx["publish_png"] is False
            assert (folios_dir / gfx["file"]).is_file(), f"Missing crop {gfx['file']}"
            assert (folios_dir / gfx["svg_file"]).is_file(), f"Missing SVG {gfx['svg_file']}"

    assert total_graphics == 370


def test_vol1_structure_map_covers_all_468_scans() -> None:
    """Verify Boncompagni Vol. I classifies all 468 scans cleanly with exact page routing."""
    smap = _load_smap(VOL1_DIR)
    assert smap["edition"] == VOL1_EDITION
    assert smap["total_scans"] == 468
    assert smap["content_folios"] == 11
    assert smap["non_content_folios"] == 457

    folios_dir = VOL1_DIR / "folios"
    disk_scans = {p.stem for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")}
    assert len(disk_scans) == 468
    assert set(smap["folios"].keys()) == disk_scans

    for fid, info in smap["folios"].items():
        assert (folios_dir / f"{fid}.json").is_file(), f"Missing Vol I {fid}.json"
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing Vol I {fid}.notes.rst"
        if info["kind"] not in ("blank", "archive_boilerplate", "bound_with"):
            assert (folios_dir / f"{fid}.rst").is_file(), f"Missing Vol I content {fid}.rst"

    units = {u["slug"]: u for u in smap["units"]}
    assert units["cap_01"]["folios"] == [f"{n:04d}" for n in range(8, 15)]
    assert units["cap_01"]["pages"] == "1–7"
    assert units["cap_12"]["folios"] == ["0289", "0290"]
    assert units["cap_12"]["pages"] == "283–284"


def test_mid_page_unit_breaks_are_lossless() -> None:
    """Verify every shared boundary folio in Vol. II partitions losslessly across unit-break."""
    smap = _load_smap(VOL2_DIR)
    folios_dir = VOL2_DIR / "folios"
    shared_pairs = (
        ("0025", "dist_01", "dist_02"),
        ("0037", "dist_02", "dist_03"),
        ("0117", "dist_03", "dist_04"),
        ("0155", "dist_04", "dist_05"),
        ("0165", "dist_05", "dist_06"),
        ("0209", "dist_06", "dist_07"),
    )
    for fid, u1, u2 in shared_pairs:
        raw_text = (folios_dir / f"{fid}.rst").read_text(encoding="utf-8")
        assert f".. unit-break:: {u2}" in raw_text
        head = slice_folio_for_unit(raw_text, unit_slug=u1, default_unit=u1)
        tail = slice_folio_for_unit(raw_text, unit_slug=u2, default_unit=u1)
        raw_content = [
            ln
            for ln in _clean_folio_lines(raw_text)
            if ln.strip() and not ln.strip().startswith(".. unit-break::")
        ]
        rejoined = [ln for ln in (*head, *tail) if ln.strip()]
        assert rejoined == raw_content, f"Lossy split on shared folio {fid}"
        assert smap["folios"][fid]["unit"] == f"{u1}, {u2}"


def test_cross_folio_hyphenation_and_marginal_diagram_healing() -> None:
    """Verify all cross-folio split words heal cleanly across marginal diagrams and 3-folio spans."""
    smap2 = _load_smap(VOL2_DIR)
    units2 = {u["slug"]: u for u in smap2["units"]}
    smap1 = _load_smap(VOL1_DIR)
    units1 = {u["slug"]: u for u in smap1["units"]}

    cap1 = compile_unit_la_body(units1["cap_01"], VOL1_DIR / "folios", smap1["folios"])
    assert "si ternarij, trecenta" in cap1

    checks = (
        ("dist_03", "Vnde si multiplicauerimus"),
        ("dist_04", "si in comune addatur"),
        ("dist_05", "cuiusuis numeri reperiri"),
        ("dist_05", "et superhabundat"),
        ("dist_05", "et sequentis quaternarij"),
        ("dist_05", "multiplicans .6. per .8."),
        ("dist_05", "ut quando mouetur .ze."),
        ("dist_05", "scire quantitatem totius"),
        ("dist_05", "remanebit solidum, quod fit"),
        ("dist_06", "ita superficies corporis"),
        ("dist_07", "inferioris sagitte sit .bc."),
        ("dist_07", "altitudinem metiendam;"),
    )
    compiled_cache: dict[str, str] = {}
    for slug, expected in checks:
        if slug not in compiled_cache:
            compiled_cache[slug] = compile_unit_la_body(
                units2[slug],
                VOL2_DIR / "folios",
                smap2["folios"],
            )
        assert expected in compiled_cache[slug], f"Expected {expected!r} in {slug}"


def test_cold_rebuild_both_books_matches_committed_docsrc_byte_for_byte(tmp_path: Path) -> None:
    """Verify cold rebuild into tmp_path matches both committed books identically byte-for-byte."""
    tmp_repo = tmp_path / "fibonacci"
    (tmp_repo / "resources").mkdir(parents=True)
    (tmp_repo / "resources" / VOL2_EDITION).symlink_to(VOL2_DIR)
    (tmp_repo / "resources" / VOL1_EDITION).symlink_to(VOL1_DIR)
    (tmp_repo / "docsrc").mkdir()

    res = assemble_all(tmp_repo, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["diffs"] == []
    assert len(res["editions"]) == len(EDITIONS)

    for book_name, committed_root in (
        ("practica_geometriae", PG_DOCSRC),
        ("liber_abbaci", LA_DOCSRC),
    ):
        rebuilt_root = tmp_repo / "docsrc" / book_name
        rebuilt_files = sorted(
            p.relative_to(rebuilt_root).as_posix()
            for p in rebuilt_root.rglob("*")
            if p.is_file()
        )
        committed_files = sorted(
            p.relative_to(committed_root).as_posix()
            for p in committed_root.rglob("*")
            if p.is_file()
        )
        assert rebuilt_files == committed_files, f"File list mismatch for {book_name}"
        for rel in rebuilt_files:
            assert (rebuilt_root / rel).read_bytes() == (committed_root / rel).read_bytes(), (
                f"Byte mismatch on cold rebuild: {book_name}/{rel}"
            )


def test_assemble_check_mode_clean() -> None:
    """Verify check-mode and dry-run assembly report zero diffs and passing audits for both books."""
    res_all = assemble_all(REPO_ROOT, check=True)
    assert res_all["ok"] is True
    assert res_all["audit_ok"] is True
    assert res_all["diffs"] == []

    for ed_slug, cfg in EDITIONS.items():
        r_wf = assemble_edition(ed_slug, REPO_ROOT, write=False)
        assert r_wf["ok"] is True
        assert r_wf["audit_ok"] is True
        assert r_wf["diffs"] == []

        r_book = assemble_book(cfg.book_docsrc, REPO_ROOT, check=True)
        assert r_book["ok"] is True
        assert r_book["diffs"] == []


def test_codex_purity_zero_inline_folios_zero_py_file_zero_superseded_pngs() -> None:
    """Verify both compiled books have root summaries, zero inline folios, zero py_file, and zero .g*.png."""
    assert (PG_DOCSRC / "summary.rst").is_file()
    assert (LA_DOCSRC / "summary.rst").is_file()

    g_png_re = re.compile(r"^\d{4}\.g\d+\.png$")
    svg_count = 0
    for book_root in (PG_DOCSRC, LA_DOCSRC):
        for p in sorted(book_root.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(REPO_ROOT).as_posix()
            assert not g_png_re.match(p.name), f"Superseded diagram PNG in docsrc: {rel}"
            if p.suffix == ".svg":
                svg_count += 1
            elif p.suffix == ".rst":
                txt = p.read_text(encoding="utf-8")
                assert ".. py_file::" not in txt, f"Forbidden .. py_file:: in {rel}"
                assert ".. folio::" not in txt, f"Forbidden inline .. folio:: in {rel}"

    assert svg_count == 370


def _extract_h1(text: str) -> str:
    """Return the first RST H1 title line from ``text``."""
    lines = text.splitlines()
    for i in range(len(lines) - 1):
        line = lines[i].strip()
        nxt = lines[i + 1].strip()
        if line and len(nxt) >= 3 and set(nxt) == {"="}:
            return line
    return ""


def _extract_meta(text: str, key: str) -> str:
    """Return the value of RST metadata field ``:key:``."""
    m = re.search(rf"^:{re.escape(key)}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def test_publication_grade_title_parity_both_books() -> None:
    """Verify authentic, non-ALL-CAPS Latin/English title & breadcrumb parity across all 10 units."""
    book_specs = (
        (PG_DOCSRC, [f"dist_{n:02d}" for n in range(1, 9)], "Distinction ", "Distinctio "),
        (LA_DOCSRC, ["cap_01", "cap_12"], "Chapter ", "Capitulum "),
    )
    forbidden_re = re.compile(
        r"(?:TEXTUS LATINUS|\(1225\)|\(THE RABBIT PROBLEM\)|HERON'S PROOF|CIRCLE BOUNDS|DE COGNITIONE NOVEM)",
        re.I,
    )

    for book_root, slugs, en_prefix, la_prefix in book_specs:
        for slug in slugs:
            unit_dir = book_root / slug
            en_txt = (unit_dir / "index.rst").read_text(encoding="utf-8")
            la_txt = (unit_dir / "la.rst").read_text(encoding="utf-8")
            sum_txt = (unit_dir / "summary.rst").read_text(encoding="utf-8")
            notes_txt = (unit_dir / "notes.rst").read_text(encoding="utf-8")

            en_h1 = _extract_h1(en_txt)
            la_h1 = _extract_h1(la_txt)
            sum_h1 = _extract_h1(sum_txt)
            notes_h1 = _extract_h1(notes_txt)

            assert en_h1.startswith(en_prefix), f"Unexpected EN H1 in {slug}: {en_h1!r}"
            assert la_h1.startswith(la_prefix), f"Unexpected LA H1 in {slug}: {la_h1!r}"
            assert sum_h1 == f"Summary — {en_h1}", f"Unexpected Summary H1 in {slug}: {sum_h1!r}"
            assert notes_h1 == f"Notes — {en_h1}", f"Unexpected Notes H1 in {slug}: {notes_h1!r}"

            for label, heading in (
                ("en", en_h1),
                ("la", la_h1),
                ("summary", sum_h1),
                ("notes", notes_h1),
            ):
                assert heading != heading.upper(), f"ALL-CAPS heading in {slug}/{label}: {heading!r}"
                assert not (label == "en" and forbidden_re.search(heading)), (
                    f"Impure EN heading in {slug}: {heading!r}"
                )
            assert "TEXTUS LATINUS" not in la_h1.upper()
            assert "(1225)" not in la_h1
            assert not la_h1.lower().startswith(en_h1[:18].lower()), (
                f"LA H1 copies EN H1 in {slug}: {la_h1!r}"
            )
            assert _extract_meta(en_txt, "breadcrumb_title").startswith(en_prefix.strip())
            assert _extract_meta(la_txt, "breadcrumb_title").startswith(la_prefix.strip())

