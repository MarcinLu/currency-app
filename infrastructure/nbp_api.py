import requests
from datetime import datetime
from domain.models import DataPoint

BASE_URL = "https://api.nbp.pl/api"

class NBPClient:

    def fetch_currency(self, code, days=225):
        url = f"{BASE_URL}/exchangerates/rates/a/{code}/last/{days}/?format=json"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()["rates"]

        return [
            DataPoint(
                date=datetime.fromisoformat(d["effectiveDate"]),
                value=d["mid"]
            )
            for d in data
        ]

    def fetch_gold(self, days=225):
        url = f"{BASE_URL}/cenyzlota/last/{days}/?format=json"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        return [
            DataPoint(
                date=datetime.fromisoformat(d["data"]),
                value=d["cena"]
            )
            for d in data
        ]