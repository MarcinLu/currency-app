import tkinter as tk
from tkinter import ttk

from infrastructure.nbp_api import NBPClient
from application.use_cases import GetChartDataUseCase
from presentation.chart import plot_chart


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Charts")

        self.api = NBPClient()
        self.use_case = GetChartDataUseCase(self.api)

        self.asset = tk.StringVar(value="USD")
        self.range = tk.IntVar(value=30)

        self.build_ui()

    def build_ui(self):
        ttk.Label(self.root, text="Asset").pack()

        ttk.Combobox(
            self.root,
            textvariable=self.asset,
            values=["USD", "EUR", "GBP", "GOLD"]
        ).pack()

        ttk.Label(self.root, text="Range (days)").pack()

        ttk.Combobox(
            self.root,
            textvariable=self.range,
            values=[30, 90, 180]
        ).pack()

        ttk.Button(
            self.root,
            text="Show chart",
            command=self.show_chart
        ).pack(pady=10)

    def show_chart(self):
        try:
            data, stats = self.use_case.execute(
                self.asset.get(),
                self.range.get()
            )

            plot_chart(
                data,
                stats,
                f"{self.asset.get()} - last {self.range.get()} days"
            )

        except Exception as e:
            print("Error:", e)