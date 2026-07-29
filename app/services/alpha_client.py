from app.core.config import settings
import requests


BASE_URL = "https://www.alphavantage.co/query"

#Ya no se utiliza para obtener fundamentales
class AlphaClient:
    def __init__(self):
        self.api_key = settings.ALPHA_VANTAGE_API_KEY
        if not self.api_key:
            raise ValueError("ALPHA_VANTAGE_API_KEY no está definido en .env")

    def get_overview(self, symbol: str) -> dict:
        """
        Obtiene los fundamentales del endpoint OVERVIEW de Alpha Vantage.
        Devuelve {} si no hay datos.
        """
        params = {
            "function": "OVERVIEW",
            "symbol": symbol,
            "apikey": self.api_key,
        }

        response = requests.get(BASE_URL, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()

        # Alpha Vantage devuelve {} cuando no encuentra nada
        if not data or "Symbol" not in data:
            return {}

        return data
