import json
import time
from datetime import datetime


class InventoryAutomationSystem:
    def __init__(self, data_file):
        self.data_file = data_file
        self.load_data()

    def load_data(self):
        with open(self.data_file, "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def calculate_logistics_metrics(self):
        p = self.data["parametry_logistyczne"]
        # Zapas bezpieczeństwa (Safety Stock)
        safety_stock = (
            p["maksymalna_dzienna_sprzedaz"] * p["maksymalny_czas_dostawy_dni"]
        ) - (p["srednia_dzienna_sprzedaz"] * p["sredni_czas_dostawy_dni"])
        # Punkt ponownego zamówienia (ROP)
        rop = (
            p["srednia_dzienna_sprzedaz"] * p["sredni_czas_dostawy_dni"]
        ) + safety_stock
        return safety_stock, rop

    def mock_supplier_api(self, sku, quantity):
        """Symulacja wysłania zamówienia do API dostawcy i zapis dokumentu PO"""
        order_id = f"PO-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        order_document = {
            "order_id": order_id,
            "data_zamowienia": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sku": sku,
            "ilosc": quantity,
            "status": "ZAAKCEPTOWANE_PRZEZ_DOSTAWCE",
        }

        # Zapis wygenerowanego zamówienia do pliku (dowód działania automatu)
        with open(f"{order_id}.json", "w", encoding="utf-8") as f:
            json.dump(order_document, f, indent=4, ensure_ascii=False)

        return order_id

    def check_and_order(self):
        prod = self.data["produkt"]
        params = self.data["parametry_logistyczne"]
        ss, rop = self.calculate_logistics_metrics()

        dostepna_pula = prod["stan_magazynowy"] + prod["towar_w_drodze"]

        print(
            f"   [ANALIZA] Stan: {prod['stan_magazynowy']} szt. | W drodze: {prod['towar_w_drodze']} szt. | Próg ROP: {rop} szt. (w tym zapas bezp.: {ss})"
        )

        if dostepna_pula <= rop:
            qty = params["stala_wielkosc_zamowienia"]
            print(
                f"   >>> [ALERT ROP] Pula ({dostepna_pula}) <= ROP ({rop})! Generuję zamówienie na {qty} szt..."
            )

            order_id = self.mock_supplier_api(prod["sku"], qty)
            prod["towar_w_drodze"] += qty
            prod["dni_do_dostawy"] = params["sredni_czas_dostawy_dni"]

            print(
                f"   >>> [SUKCES API] Wysłano zamówienie {order_id}. Dostawa za {prod['dni_do_dostawy']} dni.\n"
            )
        else:
            print("   >>> [OK] Stan bezpieczny. Brak akcji.\n")

    def run_simulation(self, days=10):
        # Przykładowa dzienna sprzedaż (symulacja ruchu w sklepie)
        daily_sales_mock = [10, 14, 18, 12, 11, 19, 15, 9, 13, 16]

        print("=== START SYMULACJI SYSTEMU AUTOMATYCZNEGO ZAMAWIANIA ===\n")
        for day in range(1, days + 1):
            prod = self.data["produkt"]
            print(f"--- DZIEŃ {day} ---")

            # 1. Obsługa dostaw w drodze
            if prod["towar_w_drodze"] > 0:
                prod["dni_do_dostawy"] -= 1
                if prod["dni_do_dostawy"] <= 0:
                    print(
                        f"   [DOSTAWA] Przyjęto na magazyn +{prod['towar_w_drodze']} szt.!"
                    )
                    prod["stan_magazynowy"] += prod["towar_w_drodze"]
                    prod["towar_w_drodze"] = 0

            # 2. Symulacja dziennej sprzedaży
            sold = daily_sales_mock[(day - 1) % len(daily_sales_mock)]
            if prod["stan_magazynowy"] >= sold:
                prod["stan_magazynowy"] -= sold
                print(f"   [SPRZEDAŻ] Sprzedano {sold} szt.")
            else:
                print(
                    f"   [BŁĄD KRYTYCZNY] Brak towaru! Sprzedano tylko {prod['stan_magazynowy']} z {sold} szt."
                )
                prod["stan_magazynowy"] = 0

            # 3. Uruchomienie bota magazynowego
            self.check_and_order()
            time.sleep(0.8)  # Krótka pauza dla czytelności podczas prezentacji


if __name__ == "__main__":
    bot = InventoryAutomationSystem("dane_magazynu.json")
    bot.run_simulation(days=10)