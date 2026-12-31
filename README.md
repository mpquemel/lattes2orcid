# Lattes2Orcid — NVDA Add-on

**Version 1.0.0** · Author: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com)

An NVDA add-on that converts a **Lattes Curriculum XML** (CNPq, Brazil) into three files to import the researcher's data into **ORCID**.

## What it does

- **BibTeX (.bib)** with the publications — for import in ORCID **Works** (Works → Add → Add BibTeX).
- **ORCID 3.0 XML** with academic education and professional employment — for the ORCID API or as a structured reference.
- **Accessible HTML guide** — Education and Employment data ready to fill manually, in a heading structure NVDA reads with H, K and the arrow keys.
- **Publications separated from affiliations** — solves the common problem of Lattes entries appearing as "other works" in ORCID.
- **17 languages** for the interface and the documentation.

## Installation

1. Download `lattes2orcid-1.0.0.nvda-addon` from the [Releases](../../releases) page.
2. Open the file, or use **NVDA menu → Tools → Add-on Store → Install from external source**.
3. Restart NVDA when asked.
4. Press **NVDA+Ctrl+Shift+L** and choose the Lattes XML.

## Documentation

The full user manual is in `doc/en/readme.md` (and `readme.html` at the root), with translations in `doc/<lang>/` for: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.

## License

GPL v2 — same license as NVDA. See [LICENSE](LICENSE).

## Author

Melhym Quemel — mpquemel@gmail.com
