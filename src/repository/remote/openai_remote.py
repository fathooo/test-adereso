"""
Cliente para el proxy de OpenAI proporcionado por Adereso
"""

import requests
from typing import Dict, List, Optional
from src.config.config import API_BASE_URL, HEADERS


def call_openai_proxy(messages: List[Dict]) -> Optional[str]:
    """
    Llama al proxy de OpenAI proporcionado por Adereso
    """
    try:
        url = f"{API_BASE_URL}/chat_completion"
        payload = {
            "model": "gpt-4o-mini",
            "messages": messages
        }
        response = requests.post(url, json=payload, headers=HEADERS, timeout=15)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        print(f"[ERROR] OpenAI Proxy: {e}")
        return None