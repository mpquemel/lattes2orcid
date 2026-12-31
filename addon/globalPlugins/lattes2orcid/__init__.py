# -*- coding: utf-8 -*-
# Copyright (C) 2025-2026 Melhym Quemel
# Lattes2Orcid - Conversor de Currículo Lattes para ORCID
# Gera BibTeX (publicações) + XML ORCID 3.0 (education/employment) + guia HTML

import os
import threading
import wx
import ui
import gui
import addonHandler
import scriptHandler
import globalPluginHandler
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import List, Optional
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
import html as html_module
import re

from logHandler import log

try:
    import languageHandler
except Exception:
    languageHandler = None

try:
    from NVDAState import shouldWriteToDisk
except Exception:  # em versões bem antigas do NVDA
    def shouldWriteToDisk():
        return True

addonHandler.initTranslation()


def _format_br_date(value):
    """Formata DDMMYYYY (Lattes) como DD/MM/YYYY; devolve como veio se não casar."""
    digits = (value or "").strip()
    if len(digits) == 8 and digits.isdigit():
        return f"{digits[0:2]}/{digits[2:4]}/{digits[4:]}"
    return digits


def _is_secure_desktop():
    try:
        from utils.security import isRunningOnSecureDesktop
        return bool(isRunningOnSecureDesktop())
    except Exception:
        return False


def _html_lang():
    """Language tag for the HTML guide, based on the active NVDA language."""
    try:
        lang = languageHandler.getLanguage() if languageHandler else None
        if lang:
            return lang.replace("_", "-")
    except Exception:
        pass
    return "en"


# =============================================================================
# 1. HELPERS
# =============================================================================

class TextHelper:
    """Limpeza e normalização de texto para BibTeX, XML e HTML."""

    # Caracteres reservados LaTeX que precisam escape
    LATEX_SPECIAL = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "\\": r"\textbackslash{}",
    }

    @staticmethod
    def clean(text: Optional[str]) -> str:
        """Limpa texto: remove colchetes residuais do Lattes, normaliza espaços."""
        if not text:
            return ""
        # Colchetes residuais do Lattes só aparecem como [https://...][doi:...];
        # preserva colchetes legítimos ([S.l.], [et al.], [recurso eletrônico]).
        text = re.sub(r'\[?(https?://[^\]\s]+)\]?', r'\1', text)
        text = re.sub(r'\s*\[do[iI]:\s*10\.\S+\]', ' ', text, flags=re.IGNORECASE)
        text = " ".join(text.split())
        return text

    @staticmethod
    def clean_url(url: Optional[str]) -> str:
        """Sanitiza URL: remove colchetes do Lattes e corta DOI colado."""
        if not url:
            return ""
        # Corta o DOI colado ANTES de remover os colchetes (ex.: [https://...][doi:10.xxx])
        for sep in ("][doi:", "][DOI:", "][doi.org/", "][https://doi.org/"):
            if sep in url:
                url = url.split(sep)[0]
                break
        url = url.replace("[", "").replace("]", "").strip()
        return url

    @staticmethod
    def extract_doi(text: Optional[str]) -> str:
        """Extrai DOI válido de strings compostas do Lattes; vazio se não houver DOI."""
        if not text:
            return ""
        match = re.search(r'doi:\s*(10\.\d{4,9}/[^\s\]"\'<>]+)', text, re.IGNORECASE)
        if not match:
            match = re.search(r'(10\.\d{4,9}/[^\s\]"\'<>]+)', text)
        if match:
            doi = match.group(1).rstrip(".,;")
            return doi
        return ""

    @staticmethod
    def latex_escape(text: Optional[str]) -> str:
        """Escapa caracteres reservados LaTeX."""
        if not text:
            return ""
        text = TextHelper.clean(text)
        result = []
        for char in text:
            result.append(TextHelper.LATEX_SPECIAL.get(char, char))
        return "".join(result)

    @staticmethod
    def html_escape(text: Optional[str]) -> str:
        """Escapa HTML."""
        if not text:
            return ""
        return html_module.escape(TextHelper.clean(text))

    @staticmethod
    def xml_escape(text: Optional[str]) -> str:
        """Escapa XML."""
        if not text:
            return ""
        return xml_escape(TextHelper.clean(text))

    @staticmethod
    def format_author_bibtex(name: str) -> str:
        """Converte nome para formato BibTeX: Sobrenome, Nome."""
        if not name:
            return "Unknown"
        name = TextHelper.clean(name)
        if "," in name:
            return name
        parts = name.split()
        if len(parts) <= 1:
            return name
        return f"{parts[-1]}, {' '.join(parts[:-1])}"

    @staticmethod
    def format_author_orcid(name: str) -> str:
        """Converte nome para formato ORCID credit-name (nome completo)."""
        if not name:
            return ""
        return TextHelper.clean(name)

    @staticmethod
    def country_to_iso(country: Optional[str]) -> str:
        """Converte nome de país para ISO 3166-1 alpha-2."""
        if not country:
            return "BR"
        mapping = {
            "brasil": "BR",
            "br": "BR",
            "estados unidos": "US",
            "eua": "US",
            "united states": "US",
            "portugal": "PT",
            "espanha": "ES",
            "argentina": "AR",
            "franca": "FR",
            "alemanha": "DE",
            "italia": "IT",
            "inglaterra": "GB",
            "reino unido": "GB",
        }
        return mapping.get(country.strip().lower(), "BR")

    @staticmethod
    def month_to_number(month: Optional[str]) -> Optional[str]:
        """Converte mês numérico string para 2 dígitos."""
        if not month or not month.strip():
            return None
        try:
            m = int(month)
            return f"{m:02d}"
        except (ValueError, TypeError):
            return None


# =============================================================================
# 2. DATA MODELS
# =============================================================================

@dataclass
class Publication:
    """Representa uma publicação bibliográfica."""
    bib_type: str          # article, book, incollection, inproceedings, etc.
    title: str
    year: str
    authors: List[str] = field(default_factory=list)
    journal: str = ""
    booktitle: str = ""
    publisher: str = ""
    school: str = ""
    city: str = ""
    url: str = ""
    doi: str = ""
    issn: str = ""
    volume: str = ""
    number: str = ""
    pages: str = ""
    note: str = ""
    lattes_type: str = ""  # tipo original no Lattes

    def to_bibtex(self, idx: int) -> str:
        """Serializa para BibTeX."""
        cite_key = f"{self.bib_type}{idx}"
        lines = [f"@{self.bib_type}{{{cite_key},"]
        lines.append(f"  title = {{{TextHelper.latex_escape(self.title)}}},")

        if self.year:
            lines.append(f"  year = {{{self.year}}},")

        if self.authors:
            auth_str = " and ".join(
                TextHelper.latex_escape(TextHelper.format_author_bibtex(a)) for a in self.authors
            )
            lines.append(f"  author = {{{auth_str}}},")

        if self.journal:
            lines.append(f"  journal = {{{TextHelper.latex_escape(self.journal)}}},")
        if self.booktitle:
            lines.append(f"  booktitle = {{{TextHelper.latex_escape(self.booktitle)}}},")

        if self.bib_type in ("phdthesis", "mastersthesis"):
            if self.school:
                lines.append(f"  school = {{{TextHelper.latex_escape(self.school)}}},")
        elif self.bib_type in ("book", "incollection"):
            if self.publisher:
                lines.append(f"  publisher = {{{TextHelper.latex_escape(self.publisher)}}},")

        if self.city:
            lines.append(f"  address = {{{TextHelper.latex_escape(self.city)}}},")
        if self.volume:
            lines.append(f"  volume = {{{self.volume}}},")
        if self.number:
            lines.append(f"  number = {{{self.number}}},")
        if self.pages:
            lines.append(f"  pages = {{{self.pages}}},")
        if self.issn:
            lines.append(f"  issn = {{{self.issn}}},")
        if self.doi:
            lines.append(f"  doi = {{{self.doi}}},")
        if self.url:
            lines.append(f"  url = {{{self.url}}},")
        if self.note:
            lines.append(f"  note = {{{TextHelper.latex_escape(self.note)}}},")

        lines.append("}")
        return "\n".join(lines)


@dataclass
class Education:
    """Representa uma entrada de educação/qualificação para ORCID."""
    org_name: str
    city: str = ""
    country: str = "BR"
    department: str = ""
    role_title: str = ""
    start_year: str = ""
    end_year: str = ""
    url: str = ""

    def to_orcid_xml(self) -> str:
        """Gera XML ORCID 3.0 para education."""
        lines = ['    <education:education>']
        if self.start_year:
            lines.append('      <common:start-date>')
            lines.append(f'        <common:year>{TextHelper.xml_escape(self.start_year)}</common:year>')
            if self.month_to_number_val:
                lines.append(f'        <common:month>{self.month_to_number_val}</common:month>')
            lines.append('      </common:start-date>')
        if self.end_year:
            lines.append('      <common:end-date>')
            lines.append(f'        <common:year>{TextHelper.xml_escape(self.end_year)}</common:year>')
            lines.append('      </common:end-date>')
        if self.department:
            lines.append(f'      <education:department-name>{TextHelper.xml_escape(self.department)}</education:department-name>')
        if self.role_title:
            lines.append(f'      <education:role-title>{TextHelper.xml_escape(self.role_title)}</education:role-title>')
        if self.url:
            lines.append(f'      <common:url>{TextHelper.xml_escape(self.url)}</common:url>')
        lines.append('      <common:organization>')
        lines.append(f'        <common:name>{TextHelper.xml_escape(self.org_name)}</common:name>')
        lines.append('        <common:address>')
        if self.city:
            lines.append(f'          <common:city>{TextHelper.xml_escape(self.city)}</common:city>')
        lines.append(f'          <common:country>{TextHelper.xml_escape(self.country)}</common:country>')
        lines.append('        </common:address>')
        lines.append('      </common:organization>')
        lines.append('    </education:education>')
        return "\n".join(lines)

    month_to_number_val: Optional[str] = None


@dataclass
class Employment:
    """Representa uma entrada de employment para ORCID."""
    org_name: str
    city: str = ""
    country: str = "BR"
    department: str = ""
    role_title: str = ""
    start_year: str = ""
    end_year: str = ""
    url: str = ""

    def to_orcid_xml(self) -> str:
        """Gera XML ORCID 3.0 para employment."""
        lines = ['    <employment:employment>']
        if self.start_year:
            lines.append('      <common:start-date>')
            lines.append(f'        <common:year>{TextHelper.xml_escape(self.start_year)}</common:year>')
            lines.append('      </common:start-date>')
        if self.end_year:
            lines.append('      <common:end-date>')
            lines.append(f'        <common:year>{TextHelper.xml_escape(self.end_year)}</common:year>')
            lines.append('      </common:end-date>')
        if self.department:
            lines.append(f'      <employment:department-name>{TextHelper.xml_escape(self.department)}</employment:department-name>')
        if self.role_title:
            lines.append(f'      <employment:role-title>{TextHelper.xml_escape(self.role_title)}</employment:role-title>')
        lines.append('      <common:organization>')
        lines.append(f'        <common:name>{TextHelper.xml_escape(self.org_name)}</common:name>')
        lines.append('        <common:address>')
        if self.city:
            lines.append(f'          <common:city>{TextHelper.xml_escape(self.city)}</common:city>')
        lines.append(f'          <common:country>{TextHelper.xml_escape(self.country)}</common:country>')
        lines.append('        </common:address>')
        lines.append('      </common:organization>')
        lines.append('    </employment:employment>')
        return "\n".join(lines)


@dataclass
class ConversionResult:
    """Resultado consolidado da conversão."""
    publications: List[Publication] = field(default_factory=list)
    educations: List[Education] = field(default_factory=list)
    employments: List[Employment] = field(default_factory=list)
    orcid_id: str = ""
    researcher_name: str = ""
    errors: List[str] = field(default_factory=list)


# =============================================================================
# 3. CORE PARSER
# =============================================================================

class LattesParser:
    """Parser do XML Lattes com mapeamento correto para ORCID."""

    def __init__(self, xml_path: str):
        self.xml_path = xml_path
        self.result = ConversionResult()
        self._pub_counter = 0

    def _next_pub_id(self) -> int:
        self._pub_counter += 1
        return self._pub_counter

    def parse(self) -> ConversionResult:
        """Ponto de entrada: parseia o XML e retorna ConversionResult."""
        try:
            # Lattes usa ISO-8859-1; ET lida com encoding declarado no header
            tree = ET.parse(self.xml_path)
            root = tree.getroot()

            self._extract_researcher_info(root)
            self._extract_education(root)
            self._extract_employment(root)
            self._extract_publications(root)

            return self.result

        except ET.ParseError as e:
            self.result.errors.append(_("XML error: {error}").format(error=e))
            # Tenta reler forçando encoding
            try:
                with open(self.xml_path, "r", encoding="latin-1") as f:
                    content = f.read()
                # Substitui declaração de encoding para UTF-8 e reparse
                content = content.replace('ISO-8859-1', 'UTF-8', 1)
                root = ET.fromstring(content.encode("utf-8"))
                self._extract_researcher_info(root)
                self._extract_education(root)
                self._extract_employment(root)
                self._extract_publications(root)
                return self.result
            except Exception as e2:
                self.result.errors.append(_("Encoding fallback error: {error}").format(error=e2))
                raise

    def _extract_researcher_info(self, root: ET.Element):
        """Extrai ORCID ID e nome do pesquisador."""
        dg = root.find(".//DADOS-GERAIS")
        if dg is not None:
            self.result.researcher_name = dg.get("NOME-COMPLETO", "")
            orcid = dg.get("ORCID-ID", "")
            if orcid:
                # Normaliza: https://orcid.org/0000-xxxx-xxxx-xxxx, http://orcid.org/... ou www.orcid.org/
                self.result.orcid_id = re.sub(
                    r'^https?://(?:www\.)?orcid\.org/', '', orcid.strip()
                ).strip('/')

    def _extract_authors(self, node: ET.Element) -> List[str]:
        """Extrai lista de autores (nomes completos)."""
        authors = []
        for auth in node.findall("AUTORES"):
            name = auth.get("NOME-COMPLETO-DO-AUTOR", "")
            if name:
                authors.append(TextHelper.clean(name))
        return authors

    # ---- EDUCATION ----

    def _extract_education(self, root: ET.Element):
        """Extrai formação acadêmica para ORCID Education section."""
        fat = root.find(".//FORMACAO-ACADEMICA-TITULACAO")
        if fat is None:
            return

        # Mapeamento Lattes -> ORCID role-title
        for grad in fat.findall("GRADUACAO"):
            self._add_education_from_grad(grad, _("Undergraduate"))

        for esp in fat.findall("ESPECIALIZACAO"):
            self._add_education_from_esp(esp, _("Specialization"))

        for mest in fat.findall("MESTRADO"):
            self._add_education_from_grad(mest, _("Master"))

        for dout in fat.findall("DOUTORADO"):
            self._add_education_from_grad(dout, _("Doctorate"))

        for pd in fat.findall("POS-DOUTORADO"):
            self._add_education_from_grad(pd, _("Postdoctoral"))

        for mp in fat.findall("MESTRADO-PROFISSIONALIZANTE"):
            self._add_education_from_grad(mp, _("Professional Master"))

    def _add_education_from_grad(self, node: ET.Element, level: str):
        """Converte entrada de graduação/mestrado/doutorado em Education."""
        course = TextHelper.clean(node.get("NOME-CURSO", ""))
        inst = TextHelper.clean(node.get("NOME-INSTITUICAO", ""))
        start = node.get("ANO-DE-INICIO", "")
        end = node.get("ANO-DE-CONCLUSAO", "")
        status = node.get("STATUS-DO-CURSO", "")

        # role-title: "Mestrado em Direito" etc.
        role = f"{level}"
        if course:
            role = _("{level} in {course}").format(level=level, course=course)

        # Se em andamento, sem end_year
        if status and "ANDAMENTO" in status.upper():
            end = ""

        self.result.educations.append(Education(
            org_name=inst or _("Institution not informed"),
            country="BR",
            department=course,
            role_title=role,
            start_year=start,
            end_year=end,
        ))

    def _add_education_from_esp(self, node: ET.Element, level: str):
        """Converte entrada de especialização em Education."""
        course = TextHelper.clean(node.get("NOME-CURSO", ""))
        inst = TextHelper.clean(node.get("NOME-INSTITUICAO", ""))
        start = node.get("ANO-DE-INICIO", "")
        end = node.get("ANO-DE-CONCLUSAO", "")
        monograph = TextHelper.clean(node.get("TITULO-DA-MONOGRAFIA", ""))
        status = node.get("STATUS-DO-CURSO", "")
        if status and "ANDAMENTO" in status.upper():
            end = ""

        role = _("Specialization in {course}").format(course=course) if course else _("Specialization")

        self.result.educations.append(Education(
            org_name=inst or _("Institution not informed"),
            country="BR",
            department=course,
            role_title=role,
            start_year=start,
            end_year=end,
        ))

    # ---- EMPLOYMENT ----

    def _extract_employment(self, root: ET.Element):
        """Extrai atuação profissional para ORCID Employment section."""
        for atp in root.findall(".//ATUACAO-PROFISSIONAL"):
            inst = TextHelper.clean(atp.get("NOME-INSTITUICAO", ""))

            for vinc in atp.findall("VINCULOS"):
                job_type = TextHelper.clean(vinc.get("TIPO-DE-VINCULO", ""))
                functional = TextHelper.clean(vinc.get("ENQUADRAMENTO-FUNCIONAL", ""))
                other_func = TextHelper.clean(vinc.get("OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO", ""))
                other_vinc = TextHelper.clean(vinc.get("OUTRO-VINCULO-INFORMADO", ""))
                start = vinc.get("ANO-INICIO", "")
                end = vinc.get("ANO-FIM", "")
                other_info = TextHelper.clean(vinc.get("OUTRAS-INFORMACOES", ""))

                # Determina role-title: prioriza other_func > functional > other_vinc > job_type.
                # "LIVRE" (e similares) são sentinelas do Lattes indicando "preenchido em OUTRO-*".
                def _valid(s):
                    return s if s and s.upper() not in ("LIVRE", "OUTRO", "OUTROS") else ""
                job_type = _valid(job_type)
                functional = _valid(functional)
                other_vinc = _valid(other_vinc)
                role = _valid(other_func) or functional or other_vinc or job_type or _("Institutional affiliation")

                self.result.employments.append(Employment(
                    org_name=inst or _("Institution not informed"),
                    country="BR",
                    role_title=role,
                    start_year=start,
                    end_year=end,
                ))

    # ---- PUBLICATIONS ----

    def _extract_publications(self, root: ET.Element):
        """Extrai produções bibliográficas — apenas publicações reais."""
        pb = root.find(".//PRODUCAO-BIBLIOGRAFICA")
        if pb is None:
            return

        self._extract_articles(pb)
        self._extract_event_papers(pb)
        self._extract_book_chapters(pb)
        self._extract_books(pb)
        self._extract_journal_texts(pb)
        self._extract_other_biblio(pb)

    def _extract_articles(self, pb: ET.Element):
        """Artigos publicados -> @article."""
        for art in pb.findall(".//ARTIGO-PUBLICADO"):
            basic = art.find("DADOS-BASICOS-DO-ARTIGO")
            detail = art.find("DETALHAMENTO-DO-ARTIGO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO-DO-ARTIGO", ""))
            year = basic.get("ANO-DO-ARTIGO", "")
            doi = TextHelper.extract_doi(basic.get("DOI", ""))
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(art)

            journal = ""
            issn = ""
            volume = ""
            pages = ""
            fasc = ""
            if detail is not None:
                journal = TextHelper.clean(detail.get("TITULO-DO-PERIODICO-OU-REVISTA", ""))
                issn = detail.get("ISSN", "")
                volume = detail.get("VOLUME", "")
                fasc = detail.get("FASCICULO", "") or detail.get("SERIE", "")
                p_ini = detail.get("PAGINA-INICIAL", "")
                p_fim = detail.get("PAGINA-FINAL", "")
                if p_ini and p_fim:
                    pages = f"{p_ini}--{p_fim}"
                elif p_ini:
                    pages = p_ini

            self.result.publications.append(Publication(
                bib_type="article",
                title=title or _("No title"),
                year=year,
                authors=authors,
                journal=journal,
                doi=doi,
                url=url,
                issn=issn,
                volume=volume,
                number=fasc,
                pages=pages,
                lattes_type="ARTIGO-PUBLICADO",
            ))

    def _extract_event_papers(self, pb: ET.Element):
        """Trabalhos em eventos -> @inproceedings."""
        for trab in pb.findall(".//TRABALHO-EM-EVENTOS"):
            basic = trab.find("DADOS-BASICOS-DO-TRABALHO")
            detail = trab.find("DETALHAMENTO-DO-TRABALHO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO-DO-TRABALHO", ""))
            year = basic.get("ANO-DO-TRABALHO", "")
            doi = TextHelper.extract_doi(basic.get("DOI", ""))
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(trab)

            booktitle = ""
            city = ""
            if detail is not None:
                booktitle = TextHelper.clean(
                    detail.get("TITULO-DOS-ANAIS-OU-PROCEEDINGS", "")
                    or detail.get("NOME-DO-EVENTO", "")
                )
                city = TextHelper.clean(detail.get("CIDADE-DO-EVENTO", ""))

            self.result.publications.append(Publication(
                bib_type="inproceedings",
                title=title or _("No title"),
                year=year,
                authors=authors,
                booktitle=booktitle,
                city=city,
                doi=doi,
                url=url,
                lattes_type="TRABALHO-EM-EVENTOS",
            ))

    def _extract_book_chapters(self, pb: ET.Element):
        """Capítulos de livros -> @incollection."""
        for cap in pb.findall(".//CAPITULO-DE-LIVRO-PUBLICADO"):
            basic = cap.find("DADOS-BASICOS-DO-CAPITULO")
            detail = cap.find("DETALHAMENTO-DO-CAPITULO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO-DO-CAPITULO-DO-LIVRO", ""))
            year = basic.get("ANO", "")
            doi = TextHelper.extract_doi(basic.get("DOI", ""))
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(cap)

            book_title = ""
            publisher = ""
            pages = ""
            city = ""
            if detail is not None:
                book_title = TextHelper.clean(detail.get("TITULO-DO-LIVRO", ""))
                publisher = TextHelper.clean(detail.get("NOME-DA-EDITORA", ""))
                p_ini = detail.get("PAGINA-INICIAL", "")
                p_fim = detail.get("PAGINA-FINAL", "")
                if p_ini and p_fim:
                    pages = f"{p_ini}--{p_fim}"
                elif p_ini:
                    pages = p_ini
                city = TextHelper.clean(detail.get("CIDADE-DA-EDITORA", ""))

            self.result.publications.append(Publication(
                bib_type="incollection",
                title=title or _("No title"),
                year=year,
                authors=authors,
                booktitle=book_title,
                publisher=publisher,
                city=city,
                pages=pages,
                doi=doi,
                url=url,
                lattes_type="CAPITULO-DE-LIVRO",
            ))

    def _extract_books(self, pb: ET.Element):
        """Livros publicados -> @book."""
        for livro in pb.findall(".//LIVRO-PUBLICADO-OU-ORGANIZADO"):
            basic = livro.find("DADOS-BASICOS-DO-LIVRO")
            detail = livro.find("DETALHAMENTO-DO-LIVRO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO-DO-LIVRO", ""))
            year = basic.get("ANO", "")
            doi = TextHelper.extract_doi(basic.get("DOI", ""))
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(livro)

            publisher = ""
            city = ""
            isbn = ""
            if detail is not None:
                publisher = TextHelper.clean(detail.get("NOME-DA-EDITORA", ""))
                city = TextHelper.clean(detail.get("CIDADE-DA-EDITORA", ""))
                isbn = detail.get("ISBN", "")

            self.result.publications.append(Publication(
                bib_type="book",
                title=title or _("No title"),
                year=year,
                authors=authors,
                publisher=publisher,
                city=city,
                doi=doi,
                url=url,
                note=_("ISBN: {isbn}").format(isbn=isbn) if isbn else "",
                lattes_type="LIVRO",
            ))

    def _extract_journal_texts(self, pb: ET.Element):
        """Textos em jornais/revistas -> @article."""
        for tex in pb.findall(".//TEXTO-EM-JORNAL-OU-REVISTA"):
            basic = tex.find("DADOS-BASICOS-DO-TEXTO")
            detail = tex.find("DETALHAMENTO-DO-TEXTO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO-DO-TEXTO", ""))
            year = basic.get("ANO-DO-TEXTO", "")
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(tex)

            journal = ""
            date_pub = ""
            if detail is not None:
                journal = TextHelper.clean(
                    detail.get("TITULO-DO-JORNAL-OU-REVISTA", "")
                    or detail.get("TITULO-DO-PERIODICO-OU-REVISTA", "")
                )
                date_pub = detail.get("DATA-DE-PUBLICACAO", "")

            self.result.publications.append(Publication(
                bib_type="article",
                title=title or _("No title"),
                year=year,
                authors=authors,
                journal=journal,
                url=url,
                note=_("Date: {date}").format(date=_format_br_date(date_pub)) if date_pub else "",
                lattes_type="TEXTO-JORNAL-REVISTA",
            ))

    def _extract_other_biblio(self, pb: ET.Element):
        """Outra produção bibliográfica (dissertações/teses) -> @mastersthesis/@phdthesis."""
        for out in pb.findall(".//OUTRA-PRODUCAO-BIBLIOGRAFICA"):
            basic = out.find("DADOS-BASICOS-DE-OUTRA-PRODUCAO")
            detail = out.find("DETALHAMENTO-DE-OUTRA-PRODUCAO")
            if basic is None:
                continue

            title = TextHelper.clean(basic.get("TITULO", ""))
            year = basic.get("ANO", "")
            nature = basic.get("NATUREZA", "")
            url = TextHelper.clean_url(basic.get("HOME-PAGE-DO-TRABALHO", ""))
            authors = self._extract_authors(out)

            city = ""
            publisher = ""
            if detail is not None:
                publisher = TextHelper.clean(
                    detail.get("EDITORA", "") or detail.get("NOME-DA-EDITORA", "")
                )
                city = TextHelper.clean(detail.get("CIDADE-DA-EDITORA", ""))

            # Mapeia natureza -> tipo BibTeX
            bib_type = "misc"
            if nature:
                nat = nature.upper()
                if "DISSERT" in nat:
                    bib_type = "mastersthesis"
                elif "TESE" in nat or "Tese" in nature:
                    bib_type = "phdthesis"

            self.result.publications.append(Publication(
                bib_type=bib_type,
                title=title or _("No title"),
                year=year,
                authors=authors,
                school=publisher,
                city=city,
                url=url,
                note=_("Nature: {nature}").format(nature=nature) if nature else "",
                lattes_type="OUTRA-PRODUCAO-BIBLIOGRAFICA",
            ))


# =============================================================================
# 4. OUTPUT WRITERS
# =============================================================================

class BibtexWriter:
    """Escreve arquivo BibTeX apenas com publicações."""

    @staticmethod
    def write(path: str, pubs: List[Publication]) -> int:
        """Escreve arquivo .bib. Retorna número de entradas."""
        with open(path, "w", encoding="utf-8") as f:
            f.write("% Generated by Lattes2Orcid (NVDA Add-on) 1.0.0\n")
            f.write("% Compatible with ORCID BibTeX import\n")
            f.write("% Publications ONLY - education and employment do NOT go here\n\n")
            for i, pub in enumerate(pubs, 1):
                f.write(pub.to_bibtex(i))
                f.write("\n\n")
        return len(pubs)


class OrcidXmlWriter:
    """Escreve XML ORCID 3.0 para education e employment."""

    @staticmethod
    def write(path: str, educations: List[Education], employments: List[Employment],
              orcid_id: str = "", researcher_name: str = "") -> int:
        """Escreve arquivo XML. Retorna número de afiliações."""
        lines = []
        lines.append('<?xml version="1.0" encoding="UTF-8"?>')
        lines.append('<record:record xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')
        lines.append('  xmlns:common="http://www.orcid.org/ns/common"')
        lines.append('  xmlns:education="http://www.orcid.org/ns/education"')
        lines.append('  xmlns:employment="http://www.orcid.org/ns/employment"')
        lines.append('  xmlns:record="http://www.orcid.org/ns/record"')
        lines.append('  xsi:schemaLocation="http://www.orcid.org/ns/record https://raw.githubusercontent.com/ORCID/orcid-model/master/src/main/resources/record_3.0/record-3.0.xsd">')
        lines.append('')

        if orcid_id:
            lines.append('  <common:orcid-identifier>')
            safe_orcid = TextHelper.xml_escape(orcid_id)
            lines.append(f'    <common:uri>https://orcid.org/{safe_orcid}</common:uri>')
            lines.append(f'    <common:path>{safe_orcid}</common:path>')
            lines.append('    <common:host>orcid.org</common:host>')
            lines.append('  </common:orcid-identifier>')
            lines.append('')

        # Education section
        if educations:
            lines.append('  <activities:activities-summary xmlns:activities="http://www.orcid.org/ns/activities">')
            lines.append('    <activities:educations>')
            for edu in educations:
                lines.append(edu.to_orcid_xml())
            lines.append('    </activities:educations>')
            lines.append('')

        # Employment section
        if employments:
            if not educations:
                lines.append('  <activities:activities-summary xmlns:activities="http://www.orcid.org/ns/activities">')
            lines.append('    <activities:employments>')
            for emp in employments:
                lines.append(emp.to_orcid_xml())
            lines.append('    </activities:employments>')
            lines.append('')

        if educations or employments:
            lines.append('  </activities:activities-summary>')
            lines.append('')

        lines.append('</record:record>')

        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        return len(educations) + len(employments)


class HtmlReportWriter:
    """Escreve guia HTML acessível para entrada manual no ORCID."""

    @staticmethod
    def write(path: str, result: ConversionResult, bib_filename: str = "publicacoes.bib") -> None:
        """Escreve guia HTML para NVDA."""
        esc = TextHelper.html_escape
        safe_bib = esc(bib_filename)
        lines = []
        lines.append("<!DOCTYPE html>")
        lines.append(f'<html lang="{_html_lang()}">')
        lines.append("<head>")
        lines.append('<meta charset="UTF-8">')
        lines.append("<title>" + _("ORCID guide - Lattes data") + "</title>")
        lines.append("<style>")
        lines.append("body { font-family: Segoe UI, Verdana, sans-serif; margin: 2em; max-width: 900px; }")
        lines.append("h1 { font-size: 1.4em; }")
        lines.append("h2 { font-size: 1.2em; margin-top: 2em; }")
        lines.append("h3 { font-size: 1.05em; margin-top: 1.5em; }")
        lines.append(".entry { border-left: 3px solid #0066cc; padding-left: 1em; margin: 1em 0; }")
        lines.append(".label { font-weight: bold; }")
        lines.append(".value { }")
        lines.append(".instruction { background: #eef5ff; padding: 1em; border-radius: 5px; margin: 1em 0; }")
        lines.append("</style>")
        lines.append("</head>")
        lines.append("<body>")

        lines.append(f"<h1>{_('ORCID guide - Lattes data')}</h1>")
        if result.researcher_name:
            lines.append(f"<p><span class='label'>{_('Researcher:')}</span> {esc(result.researcher_name)}</p>")
        if result.orcid_id:
            lines.append(f"<p><span class='label'>{_('ORCID:')}</span> {esc(result.orcid_id)}</p>")

        # Instruções gerais
        lines.append("<div class='instruction'>")
        lines.append(f"<h2>{_('Instructions')}</h2>")
        lines.append(f"<p>{_('This guide contains the education and employment data extracted from Lattes.')}</p>")
        lines.append(f"<p>{_('Use this data to manually fill the Education and Employment sections in ORCID.')}</p>")
        lines.append(f"<p>{_('The file {bib} contains only publications for BibTeX import.').format(bib='<strong>' + safe_bib + '</strong>')}</p>")
        lines.append(f"<p>{_('In ORCID: Works -> Add -> Add BibTeX -> select {bib}').format(bib=safe_bib)}</p>")
        lines.append("</div>")

        # Education
        if result.educations:
            lines.append(f"<h2>{_('Education and Qualifications')}</h2>")
            lines.append(f"<p>{_('For each entry below, go to ORCID -> Education -> Add manually.')}</p>")
            for i, edu in enumerate(result.educations, 1):
                lines.append("<div class='entry'>")
                lines.append(f"<h3>{_('Entry {n}: {title}').format(n=i, title=esc(edu.role_title))}</h3>")
                if edu.org_name:
                    lines.append(f"<p><span class='label'>{_('Organization:')}</span> {esc(edu.org_name)}</p>")
                if edu.department:
                    lines.append(f"<p><span class='label'>{_('Department:')}</span> {esc(edu.department)}</p>")
                if edu.role_title:
                    lines.append(f"<p><span class='label'>{_('Degree/Role:')}</span> {esc(edu.role_title)}</p>")
                if edu.start_year:
                    lines.append(f"<p><span class='label'>{_('Start:')}</span> {esc(edu.start_year)}</p>")
                if edu.end_year:
                    lines.append(f"<p><span class='label'>{_('End:')}</span> {esc(edu.end_year)}</p>")
                else:
                    lines.append(f"<p><span class='label'>{_('End:')}</span> {_('(in progress)')}</p>")
                lines.append("</div>")

        # Employment
        if result.employments:
            lines.append(f"<h2>{_('Employment')}</h2>")
            lines.append(f"<p>{_('For each entry below, go to ORCID -> Employment -> Add manually.')}</p>")
            for i, emp in enumerate(result.employments, 1):
                lines.append("<div class='entry'>")
                lines.append(f"<h3>{_('Entry {n}: {title}').format(n=i, title=esc(emp.role_title))}</h3>")
                if emp.org_name:
                    lines.append(f"<p><span class='label'>{_('Organization:')}</span> {esc(emp.org_name)}</p>")
                if emp.role_title:
                    lines.append(f"<p><span class='label'>{_('Role:')}</span> {esc(emp.role_title)}</p>")
                if emp.start_year:
                    lines.append(f"<p><span class='label'>{_('Start:')}</span> {esc(emp.start_year)}</p>")
                if emp.end_year:
                    lines.append(f"<p><span class='label'>{_('End:')}</span> {esc(emp.end_year)}</p>")
                else:
                    lines.append(f"<p><span class='label'>{_('End:')}</span> {_('(current)')}</p>")
                lines.append("</div>")

        # Publications summary
        if result.publications:
            lines.append(f"<h2>{_('Publications (import via BibTeX)')}</h2>")
            lines.append(f"<p>{_('Total: {n} publications.').format(n=len(result.publications))}</p>")
            lines.append(f"<p>{_('Import the file {bib} in ORCID via Works -> Add BibTeX.').format(bib='<strong>' + safe_bib + '</strong>')}</p>")
            for i, pub in enumerate(result.publications, 1):
                lines.append("<div class='entry'>")
                lines.append(f"<h3>{i}. {esc(pub.title)}</h3>")
                lines.append(f"<p><span class='label'>{_('Type:')}</span> {pub.bib_type} ({pub.lattes_type})</p>")
                if pub.year:
                    lines.append(f"<p><span class='label'>{_('Year:')}</span> {esc(pub.year)}</p>")
                if pub.journal:
                    lines.append(f"<p><span class='label'>{_('Journal:')}</span> {esc(pub.journal)}</p>")
                if pub.doi:
                    lines.append(f"<p><span class='label'>{_('DOI:')}</span> {esc(pub.doi)}</p>")
                if pub.authors:
                    lines.append(f"<p><span class='label'>{_('Authors:')}</span> {esc(', '.join(pub.authors))}</p>")
                lines.append("</div>")

        # Errors
        if result.errors:
            lines.append(f"<h2>{_('Warnings')}</h2>")
            for err in result.errors:
                lines.append(f"<p>{esc(err)}</p>")

        lines.append("</body>")
        lines.append("</html>")

        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))


# =============================================================================
# 5. NVDA PLUGIN INTERFACE
# =============================================================================

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    """Integracao Lattes2Orcid com NVDA 2026+."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def terminate(self):
        super().terminate()

    @scriptHandler.script(
        description=_("Converts a Lattes XML curriculum into ORCID files (BibTeX, XML and HTML guide)."),
        category=_("Lattes2Orcid"),
        gestures=["kb:nvda+ctrl+shift+l"],
        speakOnDemand=True,
    )
    def script_openLattesConverter(self, gesture):
        wx.CallAfter(self._launch_file_dialog)

    def _launch_file_dialog(self):
        if _is_secure_desktop():
            return
        if not shouldWriteToDisk():
            wx.CallAfter(ui.message, _("Cannot write to disk in this mode."))
            return
        pre = False
        try:
            gui.mainFrame.prePopup()
            pre = True
            with wx.FileDialog(
                gui.mainFrame,
                _("Select the Lattes XML file"),
                wildcard=_("Lattes XML (*.xml)|*.xml"),
                style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
            ) as fd:
                if fd.ShowModal() == wx.ID_OK:
                    path = fd.GetPath()
                    threading.Thread(target=self._process_lattes, args=(path,), daemon=True).start()
        finally:
            if pre:
                gui.mainFrame.postPopup()

    def _process_lattes(self, xml_path: str):
        if not shouldWriteToDisk():
            wx.CallAfter(ui.message, _("Cannot write to disk in this mode."))
            return
        wx.CallAfter(ui.message, _("Converting Lattes to ORCID..."))

        try:
            parser = LattesParser(xml_path)
            result = parser.parse()

            if not result.publications and not result.educations and not result.employments:
                wx.CallAfter(ui.message, _("No entries found in the XML."))
                return

            # Gera os tres arquivos no mesmo diretorio do XML
            base = Path(xml_path).with_suffix("")
            bib_path = str(base) + "_publicacoes.bib"
            xml_out = str(base) + "_orcid_afiliacoes.xml"
            html_path = str(base) + "_guia_orcid.html"

            n_pubs = BibtexWriter.write(bib_path, result.publications)
            n_affil = OrcidXmlWriter.write(
                xml_out, result.educations, result.employments,
                result.orcid_id, result.researcher_name
            )
            HtmlReportWriter.write(html_path, result, Path(bib_path).name)

            wx.CallAfter(self._show_result_dialog, xml_path, result, n_pubs, n_affil, bib_path, xml_out, html_path)

        except Exception:
            log.exception("Lattes2Orcid: erro durante a conversao")
            wx.CallAfter(ui.message, _("Conversion error. Check the log."))

    def _show_result_dialog(self, xml_path, result, n_pubs, n_affil, bib_path, xml_out, html_path):
        base = Path(xml_path).with_suffix("")
        msg = _(
            "Lattes2Orcid completed successfully!\n\n"
            "Publications (BibTeX): {n_pubs} entries\n"
            "  File: {bib_path}\n"
            "  Import in ORCID: Works -> Add -> Add BibTeX\n\n"
            "Affiliations (ORCID XML): {n_affil} entries\n"
            "  Educations: {edu}\n"
            "  Employments: {emp}\n"
            "  File: {xml_out}\n\n"
            "HTML guide: {html_path}\n\n"
            "Do you want to open the folder with the files?"
        ).format(
            n_pubs=n_pubs, bib_path=bib_path, n_affil=n_affil,
            edu=len(result.educations), emp=len(result.employments),
            xml_out=xml_out, html_path=html_path,
        )
        open_folder = False
        pre = False
        try:
            gui.mainFrame.prePopup()
            pre = True
            try:
                from gui.message import MessageDialog, DefaultButtonSet, ReturnCode
                with MessageDialog(
                    gui.mainFrame, msg, _("Lattes2Orcid - Report"),
                    buttons=DefaultButtonSet.YES_NO,
                ) as dlg:
                    open_folder = dlg.ShowModal() == ReturnCode.YES
            except Exception:
                open_folder = wx.MessageBox(
                    msg, _("Lattes2Orcid - Report"),
                    wx.YES_NO | wx.ICON_INFORMATION | wx.CENTRE, gui.mainFrame
                ) == wx.YES
        finally:
            if pre:
                gui.mainFrame.postPopup()

        if open_folder:
            self._open_folder(str(base.parent))

        ui.message(_("Completed: {n_pubs} publications, {n_affil} affiliations.").format(
            n_pubs=n_pubs, n_affil=n_affil))

    def _open_folder(self, folder: str):
        """Abre a pasta no explorador do Windows."""
        try:
            if os.path.isdir(folder):
                os.startfile(folder)
        except Exception:
            log.exception("Lattes2Orcid: nao foi possivel abrir a pasta: %s", folder)
