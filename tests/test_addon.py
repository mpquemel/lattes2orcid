"""Headless tests for the lattes2orcid NVDA add-on."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
sys.path.insert(0, str(ADDON_DIR / "globalPlugins"))


def test_import_addon():
    import lattes2orcid  # noqa: F401

    assert hasattr(lattes2orcid, "GlobalPlugin")


def test_plugin_instantiates():
    from lattes2orcid import GlobalPlugin

    gp = GlobalPlugin()
    assert gp is not None
    gp.terminate()


def test_bibtex_writer_writes_entries(tmp_path: Path):
    from lattes2orcid import BibtexWriter, Publication

    pub = Publication(bib_type="article", title="Um artigo de teste", year="2026",
                      authors=["Quemel, Melhym"], journal="Revista de Teste")
    out = tmp_path / "out.bib"
    count = BibtexWriter.write(str(out), [pub])
    assert count == 1
    text = out.read_text(encoding="utf-8")
    assert "Um artigo de teste" in text
    assert "Quemel" in text


def test_lattes_parser_handles_missing_file(tmp_path: Path):
    from lattes2orcid import LattesParser

    missing = tmp_path / "nao_existe.xml"
    parser = LattesParser(str(missing))
    with pytest.raises(FileNotFoundError):
        parser.parse()


def test_lattes_parser_reads_minimal_xml(tmp_path: Path):
    from lattes2orcid import LattesParser

    xml = tmp_path / "lattes.xml"
    xml.write_text(
        "<?xml version=\"1.0\" encoding=\"ISO-8859-1\"?>"
        "<CURRICULO-VITAE><DADOS-GERAIS NOME-COMPLETO=\"Teste da Silva\"/>"
        "</CURRICULO-VITAE>",
        encoding="latin-1",
    )
    result = LattesParser(str(xml)).parse()
    assert result is not None
    assert hasattr(result, "publications")


def test_docs_exist_for_all_locales():
    doc_dir = ADDON_DIR / "doc"
    langs = [d.name for d in doc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        assert (doc_dir / lang / "readme.md").is_file(), lang
        assert (doc_dir / lang / "readme.html").is_file(), lang


def test_locales_have_po_mo_and_manifest():
    loc_dir = ADDON_DIR / "locale"
    langs = [d.name for d in loc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        base = loc_dir / lang
        assert (base / "LC_MESSAGES" / "nvda.po").is_file(), lang
        assert (base / "LC_MESSAGES" / "nvda.mo").is_file(), lang
        assert (base / "manifest.ini").is_file(), lang
