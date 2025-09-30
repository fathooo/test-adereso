"""
Cliente para la Pokemon API
"""

import requests
from typing import Dict, Optional
from src.config.config import POKEAPI_BASE_URL


def fetch_pokemon(name: str) -> Optional[Dict]:
    """
    Obtiene un Pokemon desde PokeAPI
    """
    try:
        url = f"{POKEAPI_BASE_URL}/pokemon/{name.lower()}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[ERROR] PokéAPI '{name}': {e}")
        return None