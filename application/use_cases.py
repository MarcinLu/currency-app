from datetime import datetime, timedelta
from domain.services import calculate_stats

class GetChartDataUseCase:

    def __init__(self, api_client):
        self.api_client = api_client

    def execute(self, asset: str, days: int):
        if asset == "GOLD":
            data = self.api_client.fetch_gold()
        else:
            data = self.api_client.fetch_currency(asset.lower())

        cutoff = datetime.now() - timedelta(days=days)

        filtered = [p for p in data if p.date >= cutoff]

        stats = calculate_stats(filtered)

        return filtered, stats