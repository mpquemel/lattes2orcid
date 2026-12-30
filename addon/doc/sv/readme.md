# Lattes2Orcid — Användarhandbok

**Version 1.0.0** · Författare: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektsida](https://github.com/mpquemel/lattes2orcid)

## 1. Beskrivning

**Lattes2Orcid** (`lattes2orcid`) konverterar XML-filen från ett **Lattes Curriculum** (CNPq, Brasilien) till tre filer som hjälper till att importera forskarens uppgifter till **ORCID**:

1. **BibTeX (`.bib`) med publikationerna** — för import till ORCID **Works** (Works → Add → Add BibTeX). Endast bibliografiska produktioner ingår i denna fil.
2. **ORCID 3.0 XML** med akademisk utbildning och yrkesanställningar — för användning med ORCID API eller som strukturerad referens.
3. **Tillgänglig HTML-guide** — med uppgifterna för Education och Employment klara att fyllas i manuellt i ORCID, i en rubrikstruktur som NVDA läser med **H**, **K** och piltangenterna.

Huvudsyftet är att skilja **publikationer** från **anknytningar**, så att man undviker det vanliga problemet att Lattes-poster visas som "övriga verk" i ORCID.

## 2. Krav

- **NVDA 2026.1 eller senare** (Python 3.13, 64-bit).
- **Windows 10 eller senare**.
- **XML-exporten av ditt Lattes Curriculum** (hämtad från CNPq:s Lattes-plattform).
- Skrivbehörighet i mappen där XML-filen ligger (de tre filerna skapas bredvid den).
- **Ingen internetanslutning krävs.**

## 3. Installation

1. Ladda ner paketet `lattes2orcid-1.0.0.nvda-addon`.
2. Öppna filen direkt, eller gå till **NVDA-menyn → Verktyg → Tilläggsbutik → Installera från extern källa** och välj den nedladdade filen.
3. Bekräfta installationsdialogen och starta om NVDA när du uppmanas till det.
4. Tryck **NVDA+Shift+Alt+L** för att starta.

För att ta bort tillägget senare: **NVDA-menyn → Verktyg → Tilläggsbutik → Installerade tillägg → Lattes2Orcid → Ta bort**.

## 4. Kommandon och kortkommandon

| Kortkommando | Kategori | Åtgärd |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Öppnar filväljaren för att välja XML-filen från Lattes. |

> **Obs.** I äldre versioner var kortkommandot **NVDA+L**, som i NVDA:s tangentbordslayout *Laptop* är det inbyggda kommandot för att läsa aktuell rad. Kortkommandot ändrades till **NVDA+Shift+Alt+L** för att undvika denna konflikt. Du kan ange en annan gest under **NVDA-menyn → Inställningar → Inmatningsgester → Lattes2Orcid**.

## 5. Steg-för-steg-användning

1. Exportera XML-filen för ditt Lattes Curriculum från CNPq:s Lattes-plattform och spara den på datorn (till exempel `4629884576807167.xml`).
2. Tryck **NVDA+Shift+Alt+L**. Filväljardialogen öppnas.
3. Välj XML-filen och tryck **Enter**.
4. Tillägget läser upp `Konverterar Lattes till ORCID...` och arbetar i bakgrunden.
5. När konverteringen är klar skapas tre filer **i samma mapp som XML-filen**:

| Fil | Innehåll |
|---|---|
| `<namn>_publicacoes.bib` | BibTeX med publikationerna (importera i ORCID Works) |
| `<namn>_orcid_afiliacoes.xml` | ORCID 3.0 XML med Education och Employment |
| `<namn>_guia_orcid.html` | Tillgänglig HTML-guide för manuell ifyllning |

6. NVDA läser upp `Slutfört: N publikationer, M anknytningar.` och visar en rapport med antalet poster och sökvägen till varje fil samt frågar om du vill öppna mappen. Välj **Ja** för att öppna den i Utforskaren.

### 5.1 Exempel med ett verkligt CV

Med XML-filen `4629884576807167.xml` (7 publikationer, 6 utbildningsposter och 8 anställningsposter) skapar tillägget:

- `4629884576807167_publicacoes.bib` — 7 BibTeX-poster (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 utbildningsposter och 8 anställningsposter;
- `4629884576807167_guia_orcid.html` — guiden med samma uppgifter.

> **Tips.** `.bib`-filens eget namn anges i HTML-guiden (till exempel `4629884576807167_publicacoes.bib`), så det råder ingen tvekan om vilken fil som ska väljas i ORCID.

### 5.2 Vad som konverteras till BibTeX

| Lattes-produktion | BibTeX-typ |
|---|---|
| Artikel i tidskrift | `@article` |
| Konferensbidrag (proceedings) | `@inproceedings` |
| Bokkapitel | `@incollection` |
| Bok | `@book` |
| Text i dagstidning/tidskrift | `@article` |
| Doktorsavhandling / masteruppsats | `@phdthesis` / `@mastersthesis` |

Varje post innehåller titel, år, författare (konverterade till `Efternamn, Förnamn`), tidskrift/boktitel, volym, nummer (häfte eller serie), sidor, ISSN, DOI, URL och anmärkning (ISBN, datum eller art, när uppgifterna finns).

> **Obs.** Endast bibliografiska produktioner konverteras. Tekniska produktioner (programvara, patent, produkter) ingår inte i denna version.

### 5.3 Vad som ingår i ORCID XML och HTML-guiden

- **Education:** grundutbildning, specialisering, masterutbildning, doktorsexamen, postdoktor, yrkesmaster — med lärosäte, utbildning, start- och slutår (tomt när utbildningen pågår).
- **Employment:** organisation och befattning (Lattes-fälten `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` används i denna ordning; platshållarvärden i Lattes såsom `LIVRE` ignoreras).

> **Obs.** ORCID:s **webbgränssnitt** tar inte emot XML-import för Education och Employment. Använd **HTML-guiden** för att fylla i dem manuellt — guiden listar varje post med Organization, Department, Degree/Role, Start och End, klara att kopiera och klistra in. XML-filen är avsedd för ORCID API och som strukturerad referens.

## 6. Inställningar

Det finns ingen inställningspanel: tillägget har inga alternativ att konfigurera. Kortkommandot kan ändras under **NVDA-menyn → Inställningar → Inmatningsgester → Lattes2Orcid**.

## 7. Integritet

Tillägget fungerar helt offline: det läser endast den XML-fil du valt och sparar de tre filerna bredvid den. Det ansluter inte till internet och skickar inga data någonstans.

## 8. Felsökning

- **"Välj XML-filen från Lattes"** — dialogen öppnades tom; kontrollera att XML-filen är sparad på disken.
- **"Inga poster hittades i XML-filen."** — filen är inte en XML-fil för ett Lattes Curriculum eller saknar bibliografiska produktioner/anknytningar; kontrollera exporten på Lattes-plattformen.
- **"Konverteringsfel. Kontrollera loggen."** — XML-filen är skadad eller mappen saknar skrivbehörighet; se detaljerna i NVDA-loggen (**NVDA-menyn → Verktyg → Visa logg**).
- **"Kan inte skriva till disk i det här läget."** — NVDA körs i säkert läge eller kan inte skriva med den aktuella konfigurationen; utför åtgärden i en vanlig session.
- **Kortkommandot svarar inte** — kontrollera gesten under **Inmatningsgester** och att tillägget är aktiverat.
- **I ORCID visas posterna som "övriga verk"** — det är just anledningen till att tillägget finns: importera `.bib`-filen endast under **Works** och fyll i Education/Employment manuellt med HTML-guiden.

## 9. Versionshistorik

### 1.0.0

- Första utgåvan.
- Konverterar Lattes XML till BibTeX (publikationer), ORCID 3.0 XML (utbildning/anställning) och en tillgänglig HTML-guide.
- Hantering av ISSN och DOI, filtrering av platshållarvärden från Lattes samt stöd för postdoktor och yrkesmaster.
- Gränssnitt och handbok översatta till 17 språk.

## 10. Licens

GPL v2 — samma licens som NVDA.

## 11. Medverkande

- Författare: Melhym Quemel — <mpquemel@gmail.com>
