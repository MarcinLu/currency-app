import tkinter as tk
from tkinter import ttk
from datetime import datetime

from infrastructure.nbp_api import NBPClient
from application.use_cases import GetChartDataUseCase
from presentation.chart import ChartFrame


CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "CNY",
    "CAD", "AUD", "CHF", "NOK", "SEK",
    "CZK", "HUF", "GOLD"
]


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Charts")
        self.root.geometry("1000x500")

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.api = NBPClient()
        self.use_case = GetChartDataUseCase(self.api)

        self.range = tk.IntVar(value=30)
        self.currency_vars = {}

        self.build_ui()

    def build_ui(self):
        # ====== GRID KONFIGURACJA ======
        self.root.columnconfigure(0, weight=0)  # panel sterowania
        self.root.columnconfigure(1, weight=1)  # wykres
        self.root.rowconfigure(0, weight=1)

        # ====== LEWY PANEL ======
        left_frame = ttk.Frame(self.root, padding=10)
        left_frame.grid(row=0, column=0, sticky="ns")

        # checkboxy
        ttk.Label(left_frame, text="Waluty").pack(anchor="w")

        checkbox_frame = ttk.Frame(left_frame)
        checkbox_frame.pack(fill="x", pady=5)

        for currency in CURRENCIES:
            var = tk.BooleanVar(value=False)
            chk = ttk.Checkbutton(
                checkbox_frame,
                text=currency,
                variable=var
            )
            chk.pack(anchor="w")

            self.currency_vars[currency] = var

        # zakres
        ttk.Label(left_frame, text="Zakres dni").pack(anchor="w", pady=(10, 0))

        ttk.Combobox(
            left_frame,
            textvariable=self.range,
            values=[30, 90, 180],
            state="readonly"
        ).pack(fill="x", pady=5)

        # przyciski
        ttk.Button(
            left_frame,
            text="Pokaż wykres",
            command=self.show_chart
        ).pack(fill="x", pady=5)

        ttk.Button(
            left_frame,
            text="Zapisz PNG",
            command=self.save_chart
        ).pack(fill="x", pady=5)

        # statystyki
        self.stats_label = ttk.Label(
            left_frame,
            text="",
            justify="left"
        )
        self.stats_label.pack(fill="x", pady=10)

        # ====== PRAWA STRONA (WYKRES) ======
        chart_container = ttk.Frame(self.root)
        chart_container.grid(row=0, column=1, sticky="nsew")

        chart_container.rowconfigure(0, weight=1)
        chart_container.columnconfigure(0, weight=1)

        self.chart = ChartFrame(chart_container)

    def get_selected_assets(self):
        return [
            currency
            for currency, var in self.currency_vars.items()
            if var.get()
        ]

    def show_chart(self):
        assets = self.get_selected_assets()

        if not assets:
            self.stats_label.config(text="Wybierz co najmniej jedną walutę.")
            return

        try:
            data = self.use_case.execute(assets, self.range.get())
        except Exception as e:
            self.stats_label.config(text=f"Błąd: {e}")
            return

        self.chart.plot(data)

        text = ""
        for asset, content in data.items():
            s = content["stats"]
            text += (
                f"{asset}\n"
                f"  MIN: {s['min']:.2f} PLN ({s['min_date'].date()})\n"
                f"  MAX: {s['max']:.2f} PLN ({s['max_date'].date()})\n"
                f"  AVG: {s['avg']:.2f} PLN\n\n"
            )

        self.stats_label.config(text=text)

    def save_chart(self):
        try:
            filename = datetime.now().strftime("chart_%Y%m%d_%H%M%S.png")
            self.chart.save(filename)

            self.stats_label.config(text=f"Zapisano: {filename}")
        except Exception as e:
            self.stats_label.config(text=f"Błąd zapisu: {e}")

    def on_close(self):
        try:
            self.chart.figure.clear()
        except:
            pass

        self.root.destroy()