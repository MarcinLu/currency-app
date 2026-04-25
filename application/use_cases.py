from datetime import datetime, timedelta
from domain.services import calculate_stats

class GetChartDataUseCase:

    def __init__(self, api_client):
        self.api_client = api_client

    def execute(self, assets: list[str], days: int):
        result = {}

        cutoff = datetime.now() - timedelta(days=days)

        for asset in assets:
            if asset == "GOLD":
                data = self.api_client.fetch_gold()
            else:
                data = self.api_client.fetch_currency(asset.lower())

            filtered = [p for p in data if p.date >= cutoff]

            if not filtered:
                continue

            stats = calculate_stats(filtered)

            result[asset] = {
                "data": filtered,
                "stats": stats
            }

        return result