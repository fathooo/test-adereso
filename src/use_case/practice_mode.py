"""
Modo de práctica del desafío
"""

from src.config.logger import logger
from src.repository.remote.challenge_remote import get_test_problem
from src.domain.problem_solver import solve_with_ai


def test_practice_mode():
    """
    Modo de práctica: prueba con un problema de ejemplo
    """
    logger.info("="*60)
    logger.info("MODO PRACTICA")
    logger.info("="*60)

    # Obtener problema de prueba
    test_data = get_test_problem()
    if not test_data:
        logger.error("No se pudo obtener el problema de prueba")
        return

    logger.info(f"Problema ID: {test_data.get('id')}")
    logger.info(f"Enunciado: {test_data.get('problem')}")
    logger.info(f"Solucion esperada: {test_data.get('solution')}")

    # Resolver
    answer = solve_with_ai(test_data.get('problem'))

    if answer is not None:
        expected = test_data.get('solution')
        is_correct = abs(answer - expected) < 0.0000000001

        logger.info("="*60)
        logger.info(f"Tu respuesta:       {answer}")
        logger.info(f"Respuesta esperada: {expected}")
        logger.info(f"Diferencia:         {abs(answer - expected)}")
        logger.info(f"Correcto?: {'SI' if is_correct else 'NO'}")
        logger.info("="*60)
    else:
        logger.error("No se pudo resolver el problema")