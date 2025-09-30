"""
Evaluador de expresiones matemáticas
"""

import re
from typing import Dict, Optional


def normalize_name_for_variable(name: str) -> str:
    """
    Normaliza un nombre para usarlo como variable Python
    Convierte a snake_case y maneja caracteres especiales
    """
    # Reemplazar guiones y espacios por underscore
    normalized = name.replace("-", "_").replace(" ", "_")
    # Remover caracteres especiales excepto underscore
    normalized = re.sub(r'[^\w]', '_', normalized)
    # Convertir a lowercase para consistencia
    normalized = normalized.lower()
    return normalized


def evaluate_expression(expression: str, entities_data: Dict) -> Optional[float]:
    """
    Evalúa la expresión matemática con los datos reales
    """
    try:
        # Mostrar los valores que vamos a usar
        print(f"  [EVAL] Valores obtenidos:")
        for name, data in entities_data.items():
            relevant_attrs = {k: v for k, v in data.items() if k not in ['type', 'name', 'homeworld']}
            print(f"    - {name}: {relevant_attrs}")
        
        # Crear un diccionario con los datos de cada entidad
        eval_context = {}
        name_mapping = {}  # Para debug
        
        for name, data in entities_data.items():
            # Generar todas las variaciones posibles del nombre
            normalized = normalize_name_for_variable(name)
            
            # Agregar al contexto con todas las variaciones
            eval_context[normalized] = data
            eval_context[name] = data
            eval_context[name.replace(" ", "_")] = data
            eval_context[name.replace("-", "_")] = data
            
            name_mapping[name] = normalized
        
        print(f"  [EVAL] Mapeo de nombres: {name_mapping}")
        
        # Normalizar la expresión para que use los nombres correctos
        normalized_expression = expression
        for original_name in entities_data.keys():
            normalized = normalize_name_for_variable(original_name)
            # Reemplazar variaciones del nombre en la expresión
            patterns = [
                original_name,
                original_name.replace(" ", "_"),
                original_name.replace("-", "_"),
                original_name.replace(" ", "_").replace("-", "_")
            ]
            for pattern in patterns:
                # Reemplazar con case-insensitive
                normalized_expression = re.sub(
                    rf'\b{re.escape(pattern)}\b',
                    normalized,
                    normalized_expression,
                    flags=re.IGNORECASE
                )
        
        print(f"  [EVAL] Expresion original: {expression}")
        print(f"  [EVAL] Expresion normalizada: {normalized_expression}")
        
        # Evaluar la expresión
        result = eval(normalized_expression, {"__builtins__": {}}, eval_context)
        result = round(float(result), 10)
        
        print(f"  [EVAL] Resultado: {result}")
        return result
        
    except Exception as e:
        print(f"  [EVAL] Error evaluando expresion: {e}")
        print(f"  [EVAL] Expresion normalizada: {normalized_expression}")
        print(f"  [EVAL] Contexto disponible: {list(eval_context.keys())}")
        return None