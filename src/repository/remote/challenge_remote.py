"""
Cliente para la API del desafío Adereso
"""

import requests
from typing import Dict, Optional
from src.config.config import API_BASE_URL, HEADERS


def start_challenge() -> Optional[Dict]:
    """
    Inicia el desafío y obtiene el primer problema
    """
    try:
        url = f"{API_BASE_URL}/challenge/start"
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[ERROR] Start Challenge: {e}")
        return None


def submit_solution(problem_id: str, answer: float) -> Optional[Dict]:
    """
    Envía la solución y obtiene el siguiente problema
    """
    try:
        url = f"{API_BASE_URL}/challenge/solution"
        payload = {
            "problem_id": problem_id,
            "answer": answer
        }
        response = requests.post(url, json=payload, headers=HEADERS, timeout=10)
        response.raise_for_status()

        result = response.json()
        print(f"[API] Respuesta del servidor: {result}")
        return result
    except Exception as e:
        print(f"[ERROR] Submit Solution: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"[ERROR] Status: {e.response.status_code}")
            print(f"[ERROR] Body: {e.response.text}")
        return None


def get_test_problem() -> Optional[Dict]:
    """
    Obtiene un problema de práctica
    """
    try:
        url = f"{API_BASE_URL}/challenge/test"
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[ERROR] Test Problem: {e}")
        return None