import statistics

def calculate_stats(data_points):
    values = [p.value for p in data_points]

    return {
        "min": min(values),
        "max": max(values),
        "avg": statistics.mean(values)
    }