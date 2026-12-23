# Lattes2Orcid — Benutzerhandbuch

**Version 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektseite](https://github.com/mpquemel/lattes2orcid)

## 1. Beschreibung

**Lattes2Orcid** (`lattes2orcid`) konvertiert die XML-Datei eines **Lattes Curriculum** (CNPq, Brasilien) in drei Dateien, die beim Importieren der Forschungsdaten in **ORCID** helfen:

1. **BibTeX (`.bib`) mit den Publikationen** — zum Import in ORCID **Works** (Works → Add → Add BibTeX). Nur bibliografische Veröffentlichungen werden in diese Datei aufgenommen.
2. **ORCID 3.0 XML** mit akademischer Ausbildung und beruflicher Tätigkeit — zur Verwendung mit der ORCID API oder als strukturierte Referenz.
3. **Barrierefreier HTML-Leitfaden** — mit den Daten zu Education und Employment, bereit zum manuellen Eintragen in ORCID, in einer Überschriftenstruktur, die NVDA mit **H**, **K** und den Pfeiltasten vorliest.

Das Hauptziel besteht darin, **Publikationen** von **Zugehörigkeiten** zu trennen und so das häufige Problem zu vermeiden, dass Lattes-Einträge in ORCID als „andere Werke“ erscheinen.

## 2. Voraussetzungen

- **NVDA 2026.1 oder neuer** (Python 3.13, 64-bit).
- **Windows 10 oder neuer**.
- Der **XML-Export Ihres Lattes Curriculum** (heruntergeladen von der CNPq-Lattes-Plattform).
- Schreibberechtigung in dem Ordner, in dem sich die XML-Datei befindet (die drei Dateien werden direkt daneben erstellt).
- **Keine Internetverbindung erforderlich.**

## 3. Installation

1. Laden Sie das Paket `lattes2orcid-1.0.0.nvda-addon` herunter.
2. Öffnen Sie die Datei direkt oder gehen Sie zu **NVDA-Menü → Extras → Add-on-Store → Aus externer Quelle installieren** und wählen Sie die heruntergeladene Datei aus.
3. Bestätigen Sie die Installationsabfrage und starten Sie NVDA neu, wenn Sie dazu aufgefordert werden.
4. Drücken Sie **NVDA+Shift+Alt+L**, um zu starten.

Um das Add-on später zu entfernen: **NVDA-Menü → Extras → Add-on-Store → Installierte Add-ons → Lattes2Orcid → Entfernen**.

## 4. Befehle und Tastenkombinationen

| Tastenkombination | Kategorie | Aktion |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Öffnet die Dateiauswahl zur Auswahl der Lattes-XML-Datei. |

> **Hinweis.** In älteren Versionen war die Tastenkombination **NVDA+L**, die im NVDA-Tastaturlayout *Laptop* der native Befehl zum Vorlesen der aktuellen Zeile ist. Die Tastenkombination wurde auf **NVDA+Shift+Alt+L** geändert, um diesen Konflikt zu vermeiden. Sie können einen beliebigen anderen Befehl unter **NVDA-Menü → Einstellungen → Tastenbefehle → Lattes2Orcid** festlegen.

## 5. Schritt-für-Schritt-Anleitung

1. Exportieren Sie die XML-Datei Ihres Lattes Curriculum von der CNPq-Lattes-Plattform und speichern Sie sie auf Ihrem Computer (zum Beispiel `4629884576807167.xml`).
2. Drücken Sie **NVDA+Shift+Alt+L**. Der Dateiauswahldialog öffnet sich.
3. Wählen Sie die XML-Datei aus und drücken Sie **Enter**.
4. Das Add-on meldet `Lattes wird in ORCID konvertiert...` und arbeitet im Hintergrund.
5. Nach Abschluss werden drei Dateien **im selben Ordner wie die XML-Datei** erstellt:

| Datei | Inhalt |
|---|---|
| `<Name>_publicacoes.bib` | BibTeX mit den Publikationen (Import in ORCID Works) |
| `<Name>_orcid_afiliacoes.xml` | ORCID 3.0 XML mit Education und Employment |
| `<Name>_guia_orcid.html` | Barrierefreier HTML-Leitfaden zum manuellen Ausfüllen |

6. NVDA meldet `Abgeschlossen: N Publikationen, M Zugehörigkeiten.` und zeigt einen Bericht mit der Anzahl der Einträge sowie dem Pfad jeder Datei an und fragt, ob Sie den Ordner öffnen möchten. Wählen Sie **Ja**, um ihn im Windows-Explorer zu öffnen.

### 5.1 Beispiel mit einem echten Lebenslauf

Mit der XML-Datei `4629884576807167.xml` (7 Publikationen, 6 Ausbildungseinträge und 8 Beschäftigungseinträge) erstellt das Add-on:

- `4629884576807167_publicacoes.bib` — 7 BibTeX-Einträge (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 Ausbildungseinträge und 8 Beschäftigungseinträge;
- `4629884576807167_guia_orcid.html` — den Leitfaden mit denselben Daten.

> **Tipp.** Der Name der `.bib`-Datei wird im HTML-Leitfaden genannt (zum Beispiel `4629884576807167_publicacoes.bib`), sodass kein Zweifel besteht, welche Datei in ORCID ausgewählt werden muss.

### 5.2 Was in BibTeX konvertiert wird

| Lattes-Veröffentlichung | BibTeX-Typ |
|---|---|
| Artikel in Fachzeitschrift | `@article` |
| Konferenzbeitrag (Tagungsband) | `@inproceedings` |
| Buchkapitel | `@incollection` |
| Buch | `@book` |
| Text in Zeitung/Zeitschrift | `@article` |
| Dissertation / Masterarbeit | `@phdthesis` / `@mastersthesis` |

Jeder Eintrag enthält Titel, Jahr, Autoren (konvertiert in `Nachname, Vorname`), Zeitschrift/Buchtitel, Band, Nummer (Heft oder Reihe), Seiten, ISSN, DOI, URL und Hinweis (ISBN, Datum oder Art, sofern vorhanden).

> **Hinweis.** Nur bibliografische Veröffentlichungen werden konvertiert. Technische Produktionen (Software, Patente, Produkte) sind in dieser Version nicht enthalten.

### 5.3 Was in das ORCID-XML und den HTML-Leitfaden aufgenommen wird

- **Education:** Grundstudium, Spezialisierung, Master, Promotion, Postdoktorat, berufsbegleitender Master — mit Institution, Studiengang, Anfangs- und Endjahr (leer, wenn noch laufend).
- **Employment:** Institution und Position (die Lattes-Eingabefelder `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` werden in dieser Reihenfolge verwendet; Lattes-Platzhalterwerte wie `LIVRE` werden ignoriert).

> **Hinweis.** Die **Weboberfläche** von ORCID akzeptiert keinen XML-Import für Education und Employment. Verwenden Sie den **HTML-Leitfaden**, um sie manuell einzutragen — der Leitfaden listet jeden Eintrag mit Organization, Department, Degree/Role, Start und End auf, bereit zum Kopieren und Einfügen. Die XML-Datei dient der ORCID API und als strukturierte Referenz.

## 6. Konfiguration

Es gibt kein Einstellungsfenster: Das Add-on hat keine konfigurierbaren Optionen. Die Tastenkombination kann unter **NVDA-Menü → Einstellungen → Tastenbefehle → Lattes2Orcid** geändert werden.

## 7. Datenschutz

Das Add-on arbeitet offline: Es liest nur die von Ihnen ausgewählte XML-Datei und schreibt die drei Dateien direkt daneben. Es stellt keine Internetverbindung her und sendet keinerlei Daten.

## 8. Fehlerbehebung

- **„Wählen Sie die Lattes-XML-Datei aus“** — der Dialog wurde leer geöffnet; stellen Sie sicher, dass die XML-Datei auf der Festplatte gespeichert ist.
- **„Keine Einträge in der XML-Datei gefunden.“** — die Datei ist keine Lattes Curriculum XML-Datei oder enthält keine bibliografischen Veröffentlichungen/Zugehörigkeiten; prüfen Sie den Export auf der Lattes-Plattform.
- **„Konvertierungsfehler. Prüfen Sie das Protokoll.“** — die XML-Datei ist beschädigt oder der Ordner hat keine Schreibberechtigung; Einzelheiten finden Sie im NVDA-Protokoll (**NVDA-Menü → Extras → Protokoll anzeigen**).
- **„In diesem Modus kann nicht auf die Festplatte geschrieben werden.“** — NVDA befindet sich im abgesicherten Modus oder kann mit der aktuellen Konfiguration nicht schreiben; führen Sie den Vorgang in einer normalen Sitzung aus.
- **Die Tastenkombination reagiert nicht** — prüfen Sie den Befehl unter **Tastenbefehle** und stellen Sie sicher, dass das Add-on aktiviert ist.
- **In ORCID erscheinen die Einträge als „andere Werke“** — genau dafür ist das Add-on gedacht: Importieren Sie die `.bib`-Datei nur unter **Works** und tragen Sie Education/Employment manuell mit dem HTML-Leitfaden ein.

## 9. Versionsverlauf

### 1.0.0

- Erste Veröffentlichung.
- Konvertiert die Lattes-XML-Datei in BibTeX (Publikationen), ORCID 3.0 XML (Education/Employment) und einen barrierefreien HTML-Leitfaden.
- Verarbeitung von ISSN und DOI, Filterung von Lattes-Platzhalterwerten sowie Unterstützung für Postdoktorat und berufsbegleitenden Master.
- Benutzeroberfläche und Handbuch in 17 Sprachen übersetzt.

## 10. Lizenz

GPL v2 — dieselbe Lizenz wie NVDA.

## 11. Mitwirkende

- Autor: Melhym Quemel — <mpquemel@gmail.com>
