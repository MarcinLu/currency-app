import matplotlib
matplotlib.use("TkAgg")

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


class ChartFrame:
    def __init__(self, parent):
        self.figure, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        self.lines = []

        # tooltip (hover)
        self.annot = self.ax.annotate(
            "",
            xy=(0, 0),
            xytext=(15, 15),
            textcoords="offset points",
            bbox=dict(boxstyle="round"),
            arrowprops=dict(arrowstyle="->")
        )
        self.annot.set_visible(False)

        self.canvas.mpl_connect("motion_notify_event", self.on_hover)

    def plot(self, dataset):
        self.ax.clear()
        self.lines.clear()

        for asset, content in dataset.items():
            data = content["data"]
            stats = content["stats"]

            dates = [p.date for p in data]
            values = [p.value for p in data]

            line, = self.ax.plot(dates, values, label=asset)
            self.lines.append((line, dates, values, asset))

            # średnia
            self.ax.axhline(stats["avg"], linestyle="--", alpha=0.5)

            # min / max (z datami)
            max_point = max(data, key=lambda p: p.value)
            min_point = min(data, key=lambda p: p.value)

            self.ax.scatter(max_point.date, max_point.value)
            self.ax.scatter(min_point.date, min_point.value)

            self.ax.annotate(
                f"MAX\n{max_point.value:.2f}\n{max_point.date.date()}",
                (max_point.date, max_point.value),
                textcoords="offset points",
                xytext=(0, 10),
                ha="center"
            )

            self.ax.annotate(
                f"MIN\n{min_point.value:.2f}\n{min_point.date.date()}",
                (min_point.date, min_point.value),
                textcoords="offset points",
                xytext=(0, -15),
                ha="center"
            )

        self.ax.set_ylabel("Cena (PLN)")
        self.ax.set_title("Kursy walut / złoto")
        self.ax.legend()

        self.figure.autofmt_xdate()
        self.canvas.draw()

    def on_hover(self, event):
        if not event.inaxes:
            self.annot.set_visible(False)
            self.canvas.draw_idle()
            return

        for line, dates, values, asset in self.lines:
            cont, ind = line.contains(event)
            if cont:
                idx = ind["ind"][0]
                x = dates[idx]
                y = values[idx]

                self.annot.xy = (x, y)
                self.annot.set_text(f"{asset}\n{x.date()}\n{y:.2f} PLN")
                self.annot.set_visible(True)
                self.canvas.draw_idle()
                return

        self.annot.set_visible(False)
        self.canvas.draw_idle()

    def save(self, path="chart.png"):
        self.figure.savefig(path)