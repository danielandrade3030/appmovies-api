import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OMDB_API_KEY = os.getenv("OMDB_API_KEY")
    OMDB_BASE_URL = os.getenv("OMDB_BASE_URL")

settings = Settings()
