"""
Extractor de entidades usando IA
"""

import json
import re
from typing import Dict, List, Optional
from src.repository.remote.openai_remote import call_openai_proxy


def extract_entities_with_ai(problem_text: str) -> Optional[List[Dict]]:
    """
    Usa IA para extraer las entidades mencionadas en el problema
    """
    messages = [
        {
            "role": "system",
            "content": """Eres un extractor de entidades. Tu trabajo es identificar TODOS los nombres de personajes, planetas y pokemon mencionados en un problema.

Retorna SOLO un JSON array con este formato:
[
  {"name": "nombre exacto", "type": "character|planet|pokemon"},
  ...
]

Tipos:
- character: Personajes de Star Wars (ej: Luke Skywalker, Boba Fett)
- planet: Planetas de Star Wars (ej: Tatooine, Geonosis)
- pokemon: Pokemon (ej: Pikachu, Vulpix)

IMPORTANTE: Responde SOLO con el JSON, sin explicaciones."""
        },
        {
            "role": "user",
            "content": f"Problema: {problem_text}\n\nExtrae las entidades:"
        }
    ]
    
    response = call_openai_proxy(messages)
    if not response:
        return None
    
    try:
        # Extraer JSON de la respuesta
        json_match = re.search(r'\[.*\]', response, re.DOTALL)
        if json_match:
            entities = json.loads(json_match.group())
            print(f"  [AI] Entidades extraídas: {entities}")
            return entities
        return None
    except Exception as e:
        print(f"  [AI] Error parseando entidades: {e}")
        return None