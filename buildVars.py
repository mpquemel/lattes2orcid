# -*- coding: UTF-8 -*-
"""Build customizations for the lattes2orcid NVDA add-on (AddonTemplate layout)."""

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries, SpeechDictionaries
from site_scons.site_tools.NVDATool.utils import _

addon_info = AddonInfo(
    addon_name="lattes2orcid",
    addon_summary=_('Lattes2Orcid: Lattes Curriculum to ORCID converter (BibTeX + XML)'),
    addon_description=_("Accessibility utility that converts the Lattes Curriculum XML (CNPq) into three files: (1) BibTeX with publications for import into ORCID Works, (2) ORCID 3.0 XML with academic and professional affiliations, and (3) an accessible HTML guide for manual entry. Solves the problem of Lattes entries appearing as 'other works' in ORCID, separating publications from affiliations."),
    addon_version="1.0.0",
    addon_changelog=_("Initial release.\nConverts Lattes Curriculum XML (CNPq) into BibTeX for ORCID Works, ORCID 3.0 XML for education and employment affiliations, and an accessible HTML guide for manual entry.\nSeparates publications from affiliations to avoid Lattes entries appearing as 'other works' in ORCID.\nInterface and documentation in 17 languages."),
    addon_author="Melhym Quemel <mpquemel@gmail.com>",
    addon_url="https://github.com/mpquemel/lattes2orcid",
    addon_sourceURL="https://github.com/mpquemel/lattes2orcid",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2026.1",
    addon_lastTestedNVDAVersion="2026.3.3",
    addon_updateChannel=None,
    addon_license="GPL 2",
    addon_licenseURL="https://www.gnu.org/licenses/gpl-2.0.html",
)

pythonSources: list[str] = [
    "addon/globalPlugins/lattes2orcid/*.py",
]

i18nSources: list[str] = pythonSources + ["buildVars.py"]

excludedFiles: list[str] = [
    "**/__pycache__/*",
    "**/*.pyc",
    "**/*.pyo",
    "**/*.pot",
    "**/*.tmp",
    "**/.DS_Store",
]

baseLanguage: str = "en"

markdownExtensions: list[str] = [
    "markdown.extensions.tables",
    "markdown.extensions.toc",
    "markdown.extensions.nl2br",
    "markdown.extensions.extra",
]

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}
speechDictionaries: SpeechDictionaries = {}
