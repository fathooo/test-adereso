"""
Generador de expresiones matemáticas usando IA
"""

import re
from typing import Dict, Optional
from src.repository.remote.openai_remote import call_openai_proxy


def generate_expression_with_ai(problem_text: str, entities_data: Dict) -> Optional[str]:
    """
    Usa IA para generar la expresión matemática (sin calcularla)
    """
    # Formatear información de entidades disponibles
    entities_info = []
    for name, data in entities_data.items():
        attrs = [k for k in data.keys() if k != 'type' and k != 'name']
        entities_info.append(f"- {name} ({data['type']}): {', '.join(attrs)}")
    
    entities_str = "\n".join(entities_info)
    
    messages = [
        {
            "role": "system",
            "content": """Eres un experto en traducir problemas matemáticos a expresiones Python.

Tu trabajo es:
1. Leer el problema en lenguaje natural
2. Identificar la operación matemática descrita
3. Generar una expresión Python válida usando los datos disponibles

Formato de la expresión:
- Usa el formato: entidad["atributo"]
- Ejemplo: vulpter["population"] - champala["rotation_period"] * mace_windu["height"]

Operaciones matemáticas comunes en español:
- "multiplica/multiplicado por" = *
- "divide/dividido por" = /
- "suma/sumado/más" = +
- "resta/restado/menos" = -
- "elevado a/potencia" = **
- "entre" (contexto división) = /

IMPORTANTE:
- Responde SOLO con la expresión Python, sin explicaciones
- Usa nombres exactos de las entidades (case-sensitive)
- NO calcules, solo genera la expresión
- Usa paréntesis para orden de operaciones cuando sea necesario"""
        },
        {
            "role": "user",
            "content": f"""Problema:
{problem_text}

Entidades disponibles:
{entities_str}

Genera la expresión Python:"""
        }
    ]
    
    response = call_openai_proxy(messages)
    if not response:
        return None
    
    # Limpiar la respuesta
    expression = response.strip()
    # Remover markdown code blocks si existen
    expression = re.sub(r'```python\s*|\s*```', '', expression)
    expression = expression.strip()
    
    print(f"  [AI] Expresión generada: {expression}")
    return expression