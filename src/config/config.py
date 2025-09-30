"""
Configuración centralizada para el desafío Adereso
"""

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("ADERESO_TOKEN", "TU_TOKEN_AQUI")

API_BASE_URL = "https://recruiting.adere.so"
SWAPI_BASE_URL = "https://swapi.dev/api"
POKEAPI_BASE_URL = "https://pokeapi.co/api/v2"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

MAX_TIME_SECONDS = 300 # [180 = 3 minutos, 300 = 5 minutos, 600 = 10 minutos]