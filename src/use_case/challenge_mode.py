"""
Modo desafío del reto Adereso
"""

import time
from src.config.config import MAX_TIME_SECONDS
from src.config.logger import logger
from src.repository.remote.challenge_remote import start_challenge, submit_solution
from src.domain.problem_solver import solve_with_ai


def run_challenge():
    """
    Ejecuta el desafío real de 3 minutos
    """
    logger.info("="*60)
    logger.info("DESAFIO REAL - 3 MINUTOS")
    logger.info("="*60)
    
    # Iniciar desafío
    logger.info("Iniciando desafio...")
    current_problem = start_challenge()
    
    if not current_problem:
        logger.error("No se pudo iniciar el desafio")
        return
    
    start_time = time.time()
    problems_solved = 0
    problems_failed = 0
    
    while time.time() - start_time < MAX_TIME_SECONDS:
        elapsed = int(time.time() - start_time)
        remaining = MAX_TIME_SECONDS - elapsed
        
        logger.info("="*60)
        logger.info(f"Tiempo: {elapsed}s / {MAX_TIME_SECONDS}s (quedan {remaining}s)")
        logger.info(f"Resueltos: {problems_solved} | Fallidos: {problems_failed}")
        logger.info("="*60)
        
        problem_id = current_problem.get('id') or current_problem.get('problem_id')
        problem_text = current_problem.get('problem')
        
        if not problem_id or not problem_text:
            logger.warning("Problema sin ID o texto")
            if current_problem.get('message') == 'Time limit exceeded.':
                logger.info("Tiempo agotado según el servidor")
                break
            if current_problem.get('next_problem') is None:
                logger.info("No hay más problemas disponibles")
                break
            problems_failed += 1
            time.sleep(0.5)
            continue
        
        logger.info(f"Problema ID: {problem_id}")
        logger.info(f"Enunciado: {problem_text[:200]}...")
        
        # Resolver
        answer = solve_with_ai(problem_text)
        
        if answer is None:
            logger.warning("No se pudo resolver, enviando 0")
            answer = 0
            problems_failed += 1
        
        # Enviar solución
        logger.info(f"Enviando respuesta: {answer}")
        response = submit_solution(problem_id, answer)
        
        if not response:
            logger.error("Error al enviar solucion - Sin respuesta del servidor")
            problems_failed += 1
            break  # Sin respuesta del servidor = error fatal
        
        logger.info(f"Respuesta servidor: {response}")
        
        if response.get('message') == 'Time limit exceeded.':
            logger.info("Tiempo agotado según el servidor")
            logger.info(f"Correctas: {response.get('correct', 0)}")
            logger.info(f"Incorrectas: {response.get('incorrect', 0)}")
            break
        
        next_problem = response.get('next_problem')
        if next_problem is None:
            logger.info("No hay más problemas (next_problem = None)")
            break
        
        # Actualizar problema actual
        current_problem = next_problem
        problems_solved += 1
        logger.info(f"Problema {problem_id} completado")
    
    total_time = int(time.time() - start_time)
    logger.info("="*60)
    logger.info("DESAFIO COMPLETADO")
    logger.info(f"Tiempo total: {total_time}s")
    logger.info(f"Problemas resueltos: {problems_solved}")
    logger.info(f"Problemas fallidos: {problems_failed}")
    if problems_solved > 0:
        logger.info(f"Promedio por problema: {total_time/problems_solved:.1f}s")
    logger.info("="*60)