# Zautomatyzowane odnawianie zapasów magazynowych (MVP)

Projekt realizowany w ramach indywidualnego studium przypadku (Study Case). 
System rozwiązuje problem wyprzedawania zapasów (stockout) w sklepie e-commerce poprzez automatyczne monitorowanie stanów magazynowych i generowanie zamówień do dostawcy w oparciu o model **ROP (Reorder Point)**.

## Główne funkcjonalności
- **Obliczanie progu zamówienia (ROP)** z uwzględnieniem zapasu bezpieczeństwa (Safety Stock).
- **Kontrola towaru w drodze** – zapobiega dublowaniu zamówień podczas oczekiwania na dostawę.
- **Mockup API dostawcy** – automatyczne generowanie i zapis dokumentów zamówienia (`PO-*.json`).
- **Symulator sprzedaży** – testowanie działania algorytmu w cyklu wielodniowym.

## Jak uruchomić lokalnie
1. Pobierz pliki z repozytorium (`dane_magazynu.json` oraz `automat_magazynowy.py`).
2. Upewnij się, że masz zainstalowanego Pythona 3.x.
3. Uruchom w terminalu:
   ```bash
   ---

### Krok 3: Przetestuj kod u siebie na komputerze (przed zajęciami 3 i 4)
Zanim pójdziesz na zajęcia, sprawdź, czy skrypt działa na Twoim komputerze:
1. Pobierz swoje pliki z GitHuba (zielony przycisk **Code -> Download ZIP** i rozpakuj).
2. Otwórz terminal / wiersz poleceń w tym folderze (w Windowsie możesz wpisać `cmd` w pasku adresu folderu i nacisnąć Enter).
3. Wpisz komendę: `python automat_magazynowy.py` (lub `python3 automat_magazynowy.py` na Macu).
4. Zobaczysz w konsoli symulację 10 dni sklepu oraz pojawią się nowe pliki `PO-2026...json` w folderze — to są automatycznie wygenerowane zamówienia do dostawcy.

---

### Krok 4: Zostaw sobie pole do pracy na zajęciach 3 i 4
Prowadzący wspomniał, że **na zajęciach 3 i 4 pracujecie nad MVP** i ocenia pracę na GitHubie. Nie wrzucaj wszystkiego od razu pierwszego dnia — najlepiej na zajęciach zrobić kolejny **commit** (aktualizację kodu), np. dodając prosty interfejs webowy (aplikację w przeglądarce) lub obsługę wielu produktów naraz.
   python automat_magazynowy.py
