# Lattes2Orcid — Gebruikershandleiding

**Versie 1.0.0** · Auteur: **Melhym Quemel** — <mpquemel@gmail.com> · [Projectpagina](https://github.com/mpquemel/lattes2orcid)

## 1. Beschrijving

**Lattes2Orcid** (`lattes2orcid`) converteert het XML-bestand van een **Lattes Curriculum** (CNPq, Brazilië) naar drie bestanden die helpen bij het importeren van de gegevens van de onderzoeker in **ORCID**:

1. **BibTeX (`.bib`) met de publicaties** — voor import in ORCID **Works** (Works → Add → Add BibTeX). Alleen de bibliografische producties worden in dit bestand opgenomen.
2. **ORCID 3.0 XML** met academische opleiding en professionele dienstverbanden — voor gebruik met de ORCID API of als gestructureerde referentie.
3. **Toegankelijke HTML-gids** — met de gegevens voor Education en Employment klaar om handmatig in ORCID in te vullen, in een koppenstructuur die NVDA leest met **H**, **K** en de pijltoetsen.

Het hoofddoel is om **publicaties** te scheiden van **affiliaties**, waarmee het veelvoorkomende probleem wordt voorkomen dat Lattes-vermeldingen als "andere werken" in ORCID verschijnen.

## 2. Vereisten

- **NVDA 2026.1 of nieuwer** (Python 3.13, 64-bit).
- **Windows 10 of nieuwer**.
- De **XML-export van uw Lattes Curriculum** (gedownload van het CNPq Lattes-platform).
- Schrijfrechten in de map waarin het XML-bestand staat (de drie bestanden worden ernaast aangemaakt).
- **Geen internetverbinding vereist.**

## 3. Installatie

1. Download het pakket `lattes2orcid-1.0.0.nvda-addon`.
2. Open het bestand rechtstreeks of ga naar **NVDA-menu → Extra → Add-on Store → Installeren vanaf externe bron** en selecteer het gedownloade bestand.
3. Bevestig de installatievraag en herstart NVDA wanneer daarom wordt gevraagd.
4. Druk op **NVDA+Shift+Alt+L** om te starten.

Om de add-on later te verwijderen: **NVDA-menu → Extra → Add-on Store → Geïnstalleerde add-ons → Lattes2Orcid → Verwijderen**.

## 4. Opdrachten en sneltoetsen

| Sneltoets | Categorie | Actie |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Opent de bestandsselectie om het Lattes XML-bestand te kiezen. |

> **Opmerking.** In oudere versies was de sneltoets **NVDA+L**, wat bij de *Laptop*-toetsenbordindeling van NVDA de standaardopdracht is om de huidige regel voor te lezen. De sneltoets is gewijzigd naar **NVDA+Shift+Alt+L** om dit conflict te vermijden. U kunt elke andere invoerhandeling instellen via **NVDA-menu → Opties → Invoerhandelingen → Lattes2Orcid**.

## 5. Stapsgewijs gebruik

1. Exporteer de XML van uw Lattes Curriculum vanaf het CNPq Lattes-platform en sla deze op uw computer op (bijvoorbeeld `4629884576807167.xml`).
2. Druk op **NVDA+Shift+Alt+L**. Het dialoogvenster voor bestandsselectie wordt geopend.
3. Kies het XML-bestand en druk op **Enter**.
4. De add-on meldt `Lattes wordt geconverteerd naar ORCID...` en werkt op de achtergrond.
5. Wanneer de conversie klaar is, worden er drie bestanden aangemaakt **in dezelfde map als het XML-bestand**:

| Bestand | Inhoud |
|---|---|
| `<naam>_publicacoes.bib` | BibTeX met de publicaties (importeren in ORCID Works) |
| `<naam>_orcid_afiliacoes.xml` | ORCID 3.0 XML met Education en Employment |
| `<naam>_guia_orcid.html` | Toegankelijke HTML-gids om handmatig in te vullen |

6. NVDA meldt `Voltooid: N publicaties, M affiliaties.` en toont een rapport met het aantal vermeldingen en het pad van elk bestand, met de vraag of u de map wilt openen. Kies **Ja** om deze in Windows Verkenner te openen.

### 5.1 Voorbeeld met een echt curriculum

Met het XML-bestand `4629884576807167.xml` (7 publicaties, 6 opleidingsvermeldingen en 8 dienstverbanden) maakt de add-on het volgende aan:

- `4629884576807167_publicacoes.bib` — 7 BibTeX-vermeldingen (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 opleidingsvermeldingen en 8 dienstverbanden;
- `4629884576807167_guia_orcid.html` — de gids met dezelfde gegevens.

> **Tip.** Het `.bib`-bestand vermeldt zijn eigen naam in de HTML-gids (bijvoorbeeld `4629884576807167_publicacoes.bib`), zodat er geen twijfel bestaat over welk bestand u in ORCID moet selecteren.

### 5.2 Wat wordt geconverteerd naar BibTeX

| Lattes-productie | BibTeX-type |
|---|---|
| Tijdschriftartikel | `@article` |
| Bijdrage op een evenement (proceedings) | `@inproceedings` |
| Boekhoofdstuk | `@incollection` |
| Boek | `@book` |
| Tekst in krant/tijdschrift | `@article` |
| Proefschrift / scriptie | `@phdthesis` / `@mastersthesis` |

Elke vermelding bevat titel, jaar, auteurs (geconverteerd naar `Achternaam, Voornaam`), tijdschrift/booktitle, volume, nummer (aflevering of reeks), pagina's, ISSN, DOI, URL en notitie (ISBN, datum of aard, indien aanwezig).

> **Opmerking.** Alleen bibliografische producties worden geconverteerd. Technische producties (software, octrooien, producten) zijn niet inbegrepen in deze versie.

### 5.3 Wat wordt opgenomen in de ORCID XML en de HTML-gids

- **Education:** bachelor, specialisatie, master, doctoraat, postdoctoraal, professionele master — met instelling, opleiding, begin- en eindjaar (leeg indien nog lopend).
- **Employment:** instelling en functie (de Lattes-invulvelden `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` worden in deze volgorde gebruikt; Lattes-markeerwaarden zoals `LIVRE` worden genegeerd).

> **Opmerking.** De **webinterface** van ORCID accepteert geen XML-import voor Education en Employment. Gebruik de **HTML-gids** om deze handmatig in te vullen — de gids vermeldt elke invoer met Organization, Department, Degree/Role, Start en End, klaar om te kopiëren en te plakken. De XML is bedoeld voor de ORCID API en als gestructureerde referentie.

## 6. Configuratie

Er is geen instellingenpaneel: de add-on heeft geen opties om te configureren. De sneltoets kan worden gewijzigd via **NVDA-menu → Opties → Invoerhandelingen → Lattes2Orcid**.

## 7. Privacy

De add-on werkt offline: hij leest alleen het XML-bestand dat u hebt geselecteerd en schrijft de drie bestanden ernaast. Hij maakt geen verbinding met het internet en verstuurt nergens gegevens naartoe.

## 8. Probleemoplossing

- **"Selecteer het Lattes XML-bestand"** — het dialoogvenster opende leeg; controleer of het XML-bestand op schijf is opgeslagen.
- **"Geen vermeldingen gevonden in het XML-bestand."** — het bestand is geen Lattes Curriculum XML of bevat geen bibliografische producties/affiliaties; controleer de export op het Lattes-platform.
- **"Conversiefout. Controleer het logboek."** — het XML-bestand is beschadigd of de map heeft geen schrijfrechten; bekijk de details in het NVDA-logboek (**NVDA-menu → Extra → Logboek weergeven**).
- **"Kan in deze modus niet naar schijf schrijven."** — NVDA staat in de beveiligde modus of kan met de huidige configuratie niet schrijven; voer dit uit in een normale sessie.
- **De sneltoets reageert niet** — controleer de invoerhandeling in **Invoerhandelingen** en ga na of de add-on is ingeschakeld.
- **In ORCID verschijnen de vermeldingen als "andere werken"** — dat is precies de reden voor deze add-on: importeer het `.bib`-bestand alleen in **Works** en vul Education/Employment handmatig in met behulp van de HTML-gids.

## 9. Versiegeschiedenis

### 1.0.0

- Eerste uitgave.
- Converteert de Lattes XML naar BibTeX (publicaties), ORCID 3.0 XML (opleiding/dienstverbanden) en een toegankelijke HTML-gids.
- Verwerking van ISSN en DOI, filtering van Lattes-markeerwaarden, ondersteuning voor postdoctoraal en professionele master.
- Interface en handleiding vertaald in 17 talen.

## 10. Licentie

GPL v2 — dezelfde licentie als NVDA.

## 11. Credits

- Auteur: Melhym Quemel — <mpquemel@gmail.com>
