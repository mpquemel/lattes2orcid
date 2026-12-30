# Lattes2Orcid — Manuale utente

**Versione 1.0.0** · Autore: **Melhym Quemel** — <mpquemel@gmail.com> · [Pagina del progetto](https://github.com/mpquemel/lattes2orcid)

## 1. Descrizione

**Lattes2Orcid** (`lattes2orcid`) converte il file XML di un **Curriculum Lattes** (CNPq, Brasile) in tre file che facilitano l'importazione dei dati del ricercatore in **ORCID**:

1. **BibTeX (`.bib`) con le pubblicazioni** — per l'importazione nella sezione **Works** di ORCID (Works → Add → Add BibTeX). In questo file rientrano solo le produzioni bibliografiche.
2. **XML ORCID 3.0** con la formazione accademica e gli incarichi professionali — per l'uso con ORCID API o come riferimento strutturato.
3. **Guida HTML accessibile** — con i dati di Education ed Employment pronti per essere compilati manualmente in ORCID, in una struttura a intestazioni che NVDA legge con **H**, **K** e i tasti freccia.

L'obiettivo principale è separare le **pubblicazioni** dalle **affiliazioni**, evitando il problema comune delle voci di Lattes che appaiono come "altri lavori" in ORCID.

## 2. Requisiti

- **NVDA 2026.1 o successivo** (Python 3.13, 64-bit).
- **Windows 10 o successivo**.
- L'**esportazione XML del tuo Curriculum Lattes** (scaricata dalla piattaforma Lattes del CNPq).
- Permessi di scrittura nella cartella in cui si trova il file XML (i tre file vengono creati accanto ad esso).
- **Nessuna connessione a Internet richiesta.**

## 3. Installazione

1. Scarica il pacchetto `lattes2orcid-1.0.0.nvda-addon`.
2. Apri direttamente il file, oppure vai in **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Installa da sorgente esterna** e seleziona il file scaricato.
3. Conferma la richiesta di installazione e riavvia NVDA quando richiesto.
4. Premi **NVDA+Shift+Alt+L** per iniziare.

Per rimuoverlo in seguito: **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Componenti aggiuntivi installati → Lattes2Orcid → Rimuovi**.

## 4. Comandi e scorciatoie da tastiera

| Scorciatoia | Categoria | Azione |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Apre il selettore di file per scegliere l'XML di Lattes. |

> **Nota.** Nelle versioni precedenti la scorciatoia era **NVDA+L**, che nel layout di tastiera *Laptop* di NVDA è il comando nativo per leggere la riga corrente. La scorciatoia è stata cambiata in **NVDA+Shift+Alt+L** per evitare questo conflitto. Puoi impostare qualsiasi altro gesto in **Menu NVDA → Preferenze → Gesti di immissione → Lattes2Orcid**.

## 5. Utilizzo passo dopo passo

1. Esporta il file XML del tuo Curriculum Lattes dalla piattaforma Lattes del CNPq e salvalo sul computer (per esempio `4629884576807167.xml`).
2. Premi **NVDA+Shift+Alt+L**. Si apre la finestra di selezione del file.
3. Scegli il file XML e premi **Enter**.
4. Il componente aggiuntivo annuncia `Conversione da Lattes a ORCID in corso...` e lavora in background.
5. Al termine, vengono creati tre file **nella stessa cartella dell'XML**:

| File | Contenuto |
|---|---|
| `<nome>_publicacoes.bib` | BibTeX con le pubblicazioni (da importare in ORCID Works) |
| `<nome>_orcid_afiliacoes.xml` | XML ORCID 3.0 con Education ed Employment |
| `<nome>_guia_orcid.html` | Guida HTML accessibile da compilare manualmente |

6. NVDA annuncia `Completato: N pubblicazioni, M affiliazioni.` e mostra un riepilogo con il numero di voci e il percorso di ciascun file, chiedendo se desideri aprire la cartella. Scegli **Sì** per aprirla in Esplora file di Windows.

### 5.1 Esempio con un curriculum reale

Con il file XML `4629884576807167.xml` (7 pubblicazioni, 6 voci di formazione e 8 voci di impiego), il componente aggiuntivo crea:

- `4629884576807167_publicacoes.bib` — 7 voci BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 voci di formazione e 8 voci di impiego;
- `4629884576807167_guia_orcid.html` — la guida con gli stessi dati.

> **Suggerimento.** Il file `.bib` indica il proprio nome nella guida HTML (per esempio `4629884576807167_publicacoes.bib`), così non c'è alcun dubbio su quale file selezionare in ORCID.

### 5.2 Cosa viene convertito in BibTeX

| Produzione Lattes | Tipo BibTeX |
|---|---|
| Articolo su rivista | `@article` |
| Contributo a convegno (atti) | `@inproceedings` |
| Capitolo di libro | `@incollection` |
| Libro | `@book` |
| Testo su giornale/rivista | `@article` |
| Tesi / dissertazione | `@phdthesis` / `@mastersthesis` |

Ogni voce include titolo, anno, autori (convertiti in `Cognome, Nome`), rivista/booktitle, volume, numero (fascicolo o serie), pagine, ISSN, DOI, URL e nota (ISBN, data o natura, quando presenti).

> **Nota.** Vengono convertite solo le produzioni bibliografiche. Le produzioni tecniche (software, brevetti, prodotti) non sono incluse in questa versione.

### 5.3 Cosa viene inserito nell'XML ORCID e nella guida HTML

- **Education:** laurea triennale, specializzazione, laurea magistrale, dottorato, post-dottorato, master professionale — con istituzione, corso, anno di inizio e di fine (vuoto se in corso).
- **Employment:** istituzione e ruolo (vengono utilizzati in questo ordine i campi di compilazione di Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO`; i valori sentinella di Lattes come `LIVRE` vengono ignorati).

> **Nota.** L'**interfaccia web** di ORCID non accetta l'importazione XML per Education ed Employment. Usa la **guida HTML** per compilarli manualmente — la guida elenca ogni voce con Organization, Department, Degree/Role, Start ed End, pronti per il copia e incolla. L'XML serve per ORCID API e come riferimento strutturato.

## 6. Configurazione

Non esiste un pannello delle impostazioni: il componente aggiuntivo non ha opzioni da configurare. La scorciatoia può essere modificata in **Menu NVDA → Preferenze → Gesti di immissione → Lattes2Orcid**.

## 7. Privacy

Il componente aggiuntivo funziona offline: legge solo il file XML che hai selezionato e scrive i tre file accanto ad esso. Non si connette a Internet e non invia dati da nessuna parte.

## 8. Risoluzione dei problemi

- **"Seleziona il file XML di Lattes"** — la finestra si è aperta vuota; assicurati che il file XML sia salvato su disco.
- **"Nessuna voce trovata nell'XML."** — il file non è un XML di Curriculum Lattes oppure non contiene produzioni bibliografiche/affiliazioni; verifica l'esportazione sulla piattaforma Lattes.
- **"Errore di conversione. Controlla il log."** — il file XML è danneggiato oppure la cartella non ha i permessi di scrittura; consulta i dettagli nel log di NVDA (**Menu NVDA → Strumenti → Visualizza log**).
- **"Impossibile scrivere su disco in questa modalità."** — NVDA è in modalità protetta oppure non può scrivere con la configurazione corrente; ripeti l'operazione nella sessione normale.
- **La scorciatoia non risponde** — verifica il gesto in **Gesti di immissione** e controlla che il componente aggiuntivo sia abilitato.
- **In ORCID le voci appaiono come "altri lavori"** — è proprio il motivo per cui esiste questo componente aggiuntivo: importa il file `.bib` solo in **Works** e compila Education/Employment manualmente usando la guida HTML.

## 9. Cronologia delle versioni

### 1.0.0

- Versione iniziale.
- Converte il file XML di Lattes in BibTeX (pubblicazioni), XML ORCID 3.0 (formazione/impiego) e una guida HTML accessibile.
- Gestione di ISSN e DOI, filtraggio dei valori sentinella di Lattes, supporto per post-dottorato e master professionale.
- Interfaccia e manuale tradotti in 17 lingue.

## 10. Licenza

GPL v2 — la stessa licenza di NVDA.

## 11. Crediti

- Autore: Melhym Quemel — <mpquemel@gmail.com>
