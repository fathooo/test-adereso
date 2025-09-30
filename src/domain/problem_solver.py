"""
Orquestador principal para resolver problemas usando IA
"""

from typing import Optional
import concurrent.futures
from src.domain.entity_extractor import extract_entities_with_ai
from src.domain.expression_generator import generate_expression_with_ai
from src.domain.expression_evaluator import evaluate_expression
from src.repository.entity_repository import get_entity_data


def solve_with_ai(problem_text: str) -> Optional[float]:
    """
    Resuelve un problema usando IA en múltiples pasos
    """
    print(f"\n  [AI SOLVER] Iniciando resolución...")
    
    # Paso 1: Extraer entidades del problema
    entities = extract_entities_with_ai(problem_text)
    if not entities:
        print("  [AI SOLVER] No se pudieron extraer entidades")
        return None
    
    print(f"  [AI SOLVER] Entidades identificadas: {len(entities)}")

    # Paso 2: Obtener datos de cada entidad (paralelizado)
    entities_data = {}

    def fetch_entity_data(entity_info):
        name = entity_info.get('name')
        entity_type = entity_info.get('type')
        data = get_entity_data(name, entity_type)
        return (name, data) if data else None

    # Paralelizar las llamadas a APIs
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(fetch_entity_data, entity) for entity in entities]
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                name, data = result
                entities_data[name] = data

    if not entities_data:
        print("  [AI SOLVER] No se pudieron obtener datos de entidades")
        return None
    
    print(f"  [AI SOLVER] Datos obtenidos: {len(entities_data)} entidades")
    
    # Paso 3: Generar y calcular la expresión
    result = calculate_with_ai(problem_text, entities_data)
    
    return result


def calculate_with_ai(problem_text: str, entities_data: dict) -> Optional[float]:
    """
    Genera la expresión con IA y la evalúa con Python
    """
    # Paso 1: Generar expresión matemática
    expression = generate_expression_with_ai(problem_text, entities_data)
    if not expression:
        print("  [CALC] No se pudo generar expresion")
        return None
    
    # Paso 2: Evaluar expresión con Python
    result = evaluate_expression(expression, entities_data)
    
    return result