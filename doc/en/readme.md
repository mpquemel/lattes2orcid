# Lattes2Orcid — User Manual

**Version 1.0.0** · Author: **Melhym Quemel** — <mpquemel@gmail.com> · [Project page](https://github.com/mpquemel/lattes2orcid)

## 1. Description

**Lattes2Orcid** (`lattes2orcid`) converts the XML of a **Lattes Curriculum** (CNPq, Brazil) into three files that help importing the researcher's data into **ORCID**:

1. **BibTeX (`.bib`) with the publications** — for import into ORCID **Works** (Works → Add → Add BibTeX). Only the bibliographic productions go in this file.
2. **ORCID 3.0 XML** with academic education and professional employment — for use with the ORCID API or as a structured reference.
3. **Accessible HTML guide** — with the Education and Employment data ready to be filled manually in ORCID, in a heading structure that NVDA reads with **H**, **K** and the arrow keys.

The main goal is to separate **publications** from **affiliations**, avoiding the common problem of Lattes entries appearing as "other works" in ORCID.

## 2. Requirements

- **NVDA 2026.1 or later** (Python 3.13, 64-bit).
- **Windows 10 or later**.
- The **XML export of your Lattes Curriculum** (downloaded from the CNPq Lattes platform).
- Write permission in the folder where the XML is (the three files are created next to it).
- **No internet connection required.**

## 3. Installation

1. Download the `lattes2orcid-1.0.0.nvda-addon` package.
2. Open the file directly, or go to **NVDA menu → Tools → Add-on Store → Install from external source** and select the downloaded file.
3. Confirm the installation prompt and restart NVDA when asked.
4. Press **NVDA+Shift+Alt+L** to start.

To remove it later: **NVDA menu → Tools → Add-on Store → Installed add-ons → Lattes2Orcid → Remove**.

## 4. Commands and Keyboard Shortcuts

| Shortcut | Category | Action |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Opens the file selector to choose the Lattes XML. |

> **Note.** In older versions the shortcut was **NVDA+L**, which on the NVDA *Laptop* keyboard layout is the native command to read the current line. The shortcut was changed to **NVDA+Shift+Alt+L** to avoid this conflict. You can set any other gesture in **NVDA menu → Preferences → Input Gestures → Lattes2Orcid**.

## 5. Step-by-step usage

1. Export the XML of your Lattes Curriculum from the CNPq Lattes platform and save it on your computer (for example `4629884576807167.xml`).
2. Press **NVDA+Shift+Alt+L**. The file selection dialog opens.
3. Choose the XML file and press **Enter**.
4. The add-on announces `Converting Lattes to ORCID...` and works in the background.
5. When it finishes, three files are created **in the same folder as the XML**:

| File | Content |
|---|---|
| `<name>_publicacoes.bib` | BibTeX with the publications (import in ORCID Works) |
| `<name>_orcid_afiliacoes.xml` | ORCID 3.0 XML with Education and Employment |
| `<name>_guia_orcid.html` | Accessible HTML guide to fill manually |

6. NVDA announces `Completed: N publications, M affiliations.` and shows a report with the number of entries and the path of each file, asking whether you want to open the folder. Choose **Yes** to open it in Windows Explorer.

### 5.1 Example with a real curriculum

With the XML `4629884576807167.xml` (7 publications, 6 education entries and 8 employment entries), the add-on creates:

- `4629884576807167_publicacoes.bib` — 7 BibTeX entries (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 education entries and 8 employment entries;
- `4629884576807167_guia_orcid.html` — the guide with the same data.

> **Tip.** The `.bib` file mentions its own name in the HTML guide (for example `4629884576807167_publicacoes.bib`), so there is no doubt about which file to select in ORCID.

### 5.2 What is converted to BibTeX

| Lattes production | BibTeX type |
|---|---|
| Article in journal | `@article` |
| Paper in event (proceedings) | `@inproceedings` |
| Book chapter | `@incollection` |
| Book | `@book` |
| Text in newspaper/journal | `@article` |
| Thesis / dissertation | `@phdthesis` / `@mastersthesis` |

Each entry carries title, year, authors (converted to `Last, First`), journal/booktitle, volume, number (fascicle or series), pages, ISSN, DOI, URL and note (ISBN, date or nature, when present).

> **Note.** Only bibliographic productions are converted. Technical productions (software, patents, products) are not included in this version.

### 5.3 What goes into the ORCID XML and the HTML guide

- **Education:** undergraduate, specialization, master, doctorate, postdoctoral, professional master — with institution, course, start and end year (empty when in progress).
- **Employment:** institution and role (the Lattes fill-in fields `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` are used in this order; Lattes sentinel values such as `LIVRE` are ignored).

> **Note.** The ORCID **web interface** does not accept XML import for Education and Employment. Use the **HTML guide** to fill them in manually — the guide lists each entry with Organization, Department, Degree/Role, Start and End, ready to copy and paste. The XML serves the ORCID API and as a structured reference.

## 6. Configuration

There is no settings panel: the add-on has no options to configure. The shortcut can be changed in **NVDA menu → Preferences → Input Gestures → Lattes2Orcid**.

## 7. Privacy

The add-on works offline: it reads only the XML you selected and writes the three files next to it. It does not connect to the internet and does not send data anywhere.

## 8. Troubleshooting

- **"Select the Lattes XML file"** — the dialog opened empty; make sure the XML file is saved on disk.
- **"No entries found in the XML."** — the file is not a Lattes Curriculum XML or has no bibliographic productions/affiliations; confirm the export on the Lattes platform.
- **"Conversion error. Check the log."** — the XML is corrupt or the folder has no write permission; see the details in the NVDA log (**NVDA menu → Tools → View log**).
- **"Cannot write to disk in this mode."** — NVDA is in secure mode or cannot write with the current configuration; do it in the normal session.
- **The shortcut does not respond** — confirm the gesture in **Input Gestures** and that the add-on is enabled.
- **In ORCID the entries appear as "other works"** — that is the reason for the add-on: import the `.bib` only in **Works** and fill Education/Employment manually with the HTML guide.

## 9. Version History

### 1.0.0

- Initial release.
- Converts the Lattes XML into BibTeX (publications), ORCID 3.0 XML (education/employment) and an accessible HTML guide.
- ISSN and DOI handling, Lattes sentinel filtering, postdoctoral and professional master support.
- Interface and manual translated into 17 languages.

## 10. License

GPL v2 — same license as NVDA.

## 11. Credits

- Author: Melhym Quemel — <mpquemel@gmail.com>
