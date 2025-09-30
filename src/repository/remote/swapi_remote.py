"""
Cliente para la Star Wars API (SWAPI)
"""

import requests
from typing import Dict, Optional
from src.config.config import SWAPI_BASE_URL


def fetch_swapi_character(name: str) -> Optional[Dict]:
    """
    Obtiene un personaje de Star Wars desde SWAPI
    """
    try:
        url = f"{SWAPI_BASE_URL}/people/?search={name}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        results = response.json().get('results', [])
        return results[0] if results else None
    except Exception as e:
        print(f"[ERROR] SWAPI Character '{name}': {e}")
        return None


def fetch_swapi_planet(name: str) -> Optional[Dict]:
    """
    Obtiene un planeta de Star Wars desde SWAPI
    """
    try:
        url = f"{SWAPI_BASE_URL}/planets/?search={name}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        results = response.json().get('results', [])
        return results[0] if results else None
    except Exception as e:
        print(f"[ERROR] SWAPI Planet '{name}': {e}")
        return None