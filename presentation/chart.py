import matplotlib.pyplot as plt

def plot_chart(data_points, stats, title):
    dates = [p.date for p in data_points]
    values = [p.value for p in data_points]

    plt.figure(figsize=(10, 5))
    plt.plot(dates, values)

    plt.axhline(stats["avg"], linestyle="--")

    max_idx = values.index(stats["max"])
    min_idx = values.index(stats["min"])

    plt.scatter(dates[max_idx], values[max_idx])
    plt.scatter(dates[min_idx], values[min_idx])

    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()