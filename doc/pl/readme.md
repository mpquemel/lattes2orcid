# Lattes2Orcid — Podręcznik użytkownika

**Wersja 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Strona projektu](https://github.com/mpquemel/lattes2orcid)

## 1. Opis

**Lattes2Orcid** (`lattes2orcid`) konwertuje plik XML życiorysu **Lattes Curriculum** (CNPq, Brazylia) na trzy pliki, które ułatwiają import danych badacza do serwisu **ORCID**:

1. **BibTeX (`.bib`) z publikacjami** — do zaimportowania w sekcji ORCID **Works** (Works → Add → Add BibTeX). Do tego pliku trafiają wyłącznie publikacje bibliograficzne.
2. **XML ORCID 3.0** z wykształceniem akademickim i zatrudnieniem zawodowym — do wykorzystania z ORCID API lub jako ustrukturyzowany materiał referencyjny.
3. **Dostępny przewodnik HTML** — z danymi dla sekcji Education i Employment gotowymi do ręcznego wpisania w ORCID, ułożonymi w strukturze nagłówków, którą NVDA odczytuje klawiszami **H**, **K** oraz strzałkami.

Głównym celem dodatku jest oddzielenie **publikacji** od **afiliacji**, co pozwala uniknąć częstego problemu pojawiania się wpisów z Lattes jako „inne prace” w ORCID.

## 2. Wymagania

- **NVDA 2026.1 lub nowsza** (Python 3.13, 64-bit).
- **Windows 10 lub nowszy**.
- **Eksport XML Twojego Lattes Curriculum** (pobrany z platformy Lattes CNPq).
- Uprawnienia do zapisu w folderze z plikiem XML (trzy wygenerowane pliki są tworzone obok niego).
- **Połączenie z internetem nie jest wymagane.**

## 3. Instalacja

1. Pobierz pakiet `lattes2orcid-1.0.0.nvda-addon`.
2. Otwórz plik bezpośrednio lub przejdź do **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstaluj z zewnętrznego źródła** i wybierz pobrany plik.
3. Potwierdź komunikat instalacji i uruchom ponownie NVDA, gdy pojawi się takie pytanie.
4. Naciśnij **NVDA+Shift+Alt+L**, aby rozpocząć.

Aby usunąć dodatek później: **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstalowane dodatki → Lattes2Orcid → Usuń**.

## 4. Polecenia i skróty klawiszowe

| Skrót | Kategoria | Działanie |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Otwiera okno wyboru pliku XML Lattes. |

> **Uwaga.** W starszych wersjach skrótem było **NVDA+L**, co w układzie klawiatury NVDA *Laptop* jest wbudowanym poleceniem odczytu bieżącej linii. Skrót zmieniono na **NVDA+Shift+Alt+L**, aby uniknąć tego konfliktu. Możesz przypisać dowolny inny gest w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Lattes2Orcid**.

## 5. Instrukcja użycia krok po kroku

1. Wyeksportuj plik XML swojego Lattes Curriculum z platformy Lattes CNPq i zapisz go na komputerze (na przykład `4629884576807167.xml`).
2. Naciśnij **NVDA+Shift+Alt+L**. Otworzy się okno wyboru pliku.
3. Wybierz plik XML i naciśnij **Enter**.
4. Dodatek oznajmia `Konwertowanie Lattes do ORCID...` i pracuje w tle.
5. Po zakończeniu tworzone są trzy pliki **w tym samym folderze co plik XML**:

| Plik | Zawartość |
|---|---|
| `<nazwa>_publicacoes.bib` | BibTeX z publikacjami (do importu w ORCID Works) |
| `<nazwa>_orcid_afiliacoes.xml` | XML ORCID 3.0 z sekcjami Education i Employment |
| `<nazwa>_guia_orcid.html` | Dostępny przewodnik HTML do ręcznego wypełnienia |

6. NVDA oznajmia `Zakończono: N publikacji, M afiliacji.` i wyświetla raport z liczbą wpisów oraz ścieżką każdego pliku, pytając, czy chcesz otworzyć folder. Wybierz **Tak**, aby otworzyć go w Eksploratorze Windows.

### 5.1 Przykład na rzeczywistym życiorysie

Dla pliku XML `4629884576807167.xml` (7 publikacji, 6 wpisów wykształcenia i 8 wpisów zatrudnienia) dodatek tworzy:

- `4629884576807167_publicacoes.bib` — 7 wpisów BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 wpisów wykształcenia i 8 wpisów zatrudnienia;
- `4629884576807167_guia_orcid.html` — przewodnik z tymi samymi danymi.

> **Wskazówka.** Przewodnik HTML podaje dokładną nazwę pliku `.bib` (na przykład `4629884576807167_publicacoes.bib`), więc nie ma wątpliwości, który plik wybrać w ORCID.

### 5.2 Co jest konwertowane do BibTeX

| Publikacja Lattes | Typ BibTeX |
|---|---|
| Artykuł w czasopiśmie | `@article` |
| Referat konferencyjny (materiały pokonferencyjne) | `@inproceedings` |
| Rozdział w książce | `@incollection` |
| Książka | `@book` |
| Tekst w gazecie/czasopiśmie | `@article` |
| Praca doktorska / magisterska | `@phdthesis` / `@mastersthesis` |

Każdy wpis zawiera tytuł, rok, autorów (przekonwertowanych do formatu `Nazwisko, Imię`), czasopismo/tytuł książki, tom, numer (zeszyt lub serię), strony, ISSN, DOI, URL oraz notatkę (ISBN, datę lub charakter pracy, jeśli są dostępne).

> **Uwaga.** Konwertowane są wyłącznie publikacje bibliograficzne. Dorobek techniczny (oprogramowanie, patenty, produkty) nie jest uwzględniany w tej wersji.

### 5.3 Co trafia do pliku XML ORCID i przewodnika HTML

- **Education:** studia licencjackie/inżynierskie, studia podyplomowe/specjalizacja, studia magisterskie, doktorat, staż podoktorski, studia magisterskie zawodowe — z instytucją, kierunkiem oraz rokiem rozpoczęcia i zakończenia (puste pole, jeśli w trakcie).
- **Employment:** instytucja i stanowisko (pola Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` są używane w tej kolejności; wartości zastępcze Lattes, takie jak `LIVRE`, są pomijane).

> **Uwaga.** **Interfejs przeglądarkowy** ORCID nie obsługuje importu plików XML dla sekcji Education i Employment. Użyj **przewodnika HTML**, aby wpisać je ręcznie — przewodnik zawiera każdy wpis z polami Organization, Department, Degree/Role, Start i End, gotowymi do skopiowania i wklejenia. Plik XML służy do pracy z ORCID API oraz jako ustrukturyzowany materiał referencyjny.

## 6. Konfiguracja

Dodatek nie ma panelu ustawień ani opcji do konfiguracji. Skrót klawiszowy można zmienić w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Lattes2Orcid**.

## 7. Prywatność

Dodatek działa w trybie offline: odczytuje wyłącznie wskazany plik XML i zapisuje trzy pliki obok niego. Nie łączy się z internetem i nigdzie nie wysyła żadnych danych.

## 8. Rozwiązywanie problemów

- **"Wybierz plik XML Lattes"** — okno dialogowe otworzyło się puste; upewnij się, że plik XML jest zapisany na dysku.
- **"Nie znaleziono wpisów w pliku XML."** — plik nie jest plikiem XML Lattes Curriculum lub nie zawiera publikacji bibliograficznych ani afiliacji; sprawdź eksport na platformie Lattes.
- **"Błąd konwersji. Sprawdź log."** — plik XML jest uszkodzony lub folder nie ma uprawnień do zapisu; sprawdź szczegóły w logu NVDA (**Menu NVDA → Narzędzia → Podgląd logu**).
- **"Nie można zapisać na dysku w tym trybie."** — NVDA działa w trybie bezpiecznym lub nie może zapisywać przy bieżącej konfiguracji; wykonaj tę operację w zwykłej sesji.
- **Skrót klawiszowy nie reaguje** — sprawdź gest w oknie **Zdarzenia wejścia** i upewnij się, że dodatek jest włączony.
- **W ORCID wpisy pojawiają się jako „inne prace”** — właśnie dlatego powstał ten dodatek: importuj plik `.bib` wyłącznie w sekcji **Works**, a sekcje Education/Employment uzupełnij ręcznie za pomocą przewodnika HTML.

## 9. Historia wersji

### 1.0.0

- Pierwsze wydanie.
- Konwertuje plik XML Lattes na BibTeX (publikacje), XML ORCID 3.0 (Education/Employment) oraz dostępny przewodnik HTML.
- Obsługa ISSN i DOI, filtrowanie wartości zastępczych Lattes, wsparcie dla staży podoktorskich i studiów magisterskich zawodowych.
- Interfejs i podręcznik przetłumaczone na 17 języków.

## 10. Licencja

GPL v2 — taka sama licencja jak w przypadku NVDA.

## 11. Autorzy

- Autor: Melhym Quemel — <mpquemel@gmail.com>
