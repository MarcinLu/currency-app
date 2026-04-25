def calculate_stats(data_points):
    min_point = min(data_points, key=lambda p: p.value)
    max_point = max(data_points, key=lambda p: p.value)

    avg = sum(p.value for p in data_points) / len(data_points)

    return {
        "min": min_point.value,
        "min_date": min_point.date,
        "max": max_point.value,
        "max_date": max_point.date,
        "avg": avg
    }