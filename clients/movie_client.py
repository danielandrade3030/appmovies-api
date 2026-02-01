import requests
from config.settings import settings

class MovieClient:

    @staticmethod
    def search_movies(title: str):
        params = {
            "s": title,
            "apikey": settings.OMDB_API_KEY
        }

        response = requests.get(settings.OMDB_BASE_URL, params=params)

        print("STATUS CODE:", response.status_code)
        print("RESPONSE TEXT:", response.text)

        if response.status_code != 200:
            raise Exception("Error al conectar con OMDb")

        data = response.json()

        if data.get("Response") == "False":
            raise Exception(data.get("Error", "Error de OMDb"))

        return data
