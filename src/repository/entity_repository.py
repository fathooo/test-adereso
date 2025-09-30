"""
Repositorio unificado para entidades (personajes, planetas, pokemon)
"""

from typing import Dict, Optional
from src.repository.remote.swapi_remote import fetch_swapi_character, fetch_swapi_planet
from src.repository.remote.pokeapi_remote import fetch_pokemon


def get_entity_data(entity_name: str, entity_type: str = None) -> Optional[Dict]:
    """
    Obtiene datos de una entidad (personaje, planeta o pokemon)
    Intenta en todos los tipos si no se especifica
    """
    entity_name = entity_name.strip()
    
    print(f"  [TOOL] Buscando: '{entity_name}' (tipo: {entity_type or 'auto'})")
    
    # Si se especifica el tipo, buscar solo ahí
    if entity_type == "character":
        data = fetch_swapi_character(entity_name)
        if data:
            return normalize_character(data)
    
    elif entity_type == "planet":
        data = fetch_swapi_planet(entity_name)
        if data:
            return normalize_planet(data)
    
    elif entity_type == "pokemon":
        data = fetch_pokemon(entity_name)
        if data:
            return normalize_pokemon(data)
    
    # Si no se especifica, intentar en todos
    else:
        # Intentar como personaje
        data = fetch_swapi_character(entity_name)
        if data:
            print(f"  [TOOL] Encontrado como personaje SW")
            return normalize_character(data)
        
        # Intentar como planeta
        data = fetch_swapi_planet(entity_name)
        if data:
            print(f"  [TOOL] Encontrado como planeta SW")
            return normalize_planet(data)
        
        # Intentar como pokemon
        data = fetch_pokemon(entity_name)
        if data:
            print(f"  [TOOL] Encontrado como Pokemon")
            return normalize_pokemon(data)
    
    print(f"  [TOOL] No encontrado: '{entity_name}'")
    return None


def normalize_character(data: Dict) -> Dict:
    """Normaliza datos de personaje SW"""
    return {
        "type": "character",
        "name": data.get('name'),
        "height": safe_float(data.get('height')),
        "mass": safe_float(data.get('mass', '0').replace(',', '')),
        "homeworld": data.get('homeworld')
    }


def normalize_planet(data: Dict) -> Dict:
    """Normaliza datos de planeta SW"""
    return {
        "type": "planet",
        "name": data.get('name'),
        "rotation_period": safe_float(data.get('rotation_period')),
        "orbital_period": safe_float(data.get('orbital_period')),
        "diameter": safe_float(data.get('diameter')),
        "surface_water": safe_float(data.get('surface_water')),
        "population": safe_float(data.get('population'))
    }


def normalize_pokemon(data: Dict) -> Dict:
    """Normaliza datos de Pokemon"""
    return {
        "type": "pokemon",
        "name": data.get('name'),
        "base_experience": safe_float(data.get('base_experience')),
        "height": safe_float(data.get('height')),
        "weight": safe_float(data.get('weight'))
    }


def safe_float(value) -> float:
    """Convierte un valor a float de forma segura"""
    if value is None or value == 'unknown' or value == 'n/a':
        return 0.0
    try:
        return float(value)
    except:
        return 0.0