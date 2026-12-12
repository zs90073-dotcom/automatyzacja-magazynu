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
   python automat_magazynowy.py
