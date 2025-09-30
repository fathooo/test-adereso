"""
Sistema de logging centralizado para el desafío Adereso
"""

import logging
import os
from datetime import datetime


def setup_logger():
    """
    Configura el sistema de logging con formato personalizado
    """
    # Crear directorio logs si no existe
    logs_dir = "logs"
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)

    # Nombre del archivo con timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(logs_dir, f"challenge_{timestamp}.log")

    # Configurar formato
    log_format = "%(asctime)s | %(levelname)-8s | %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    # Configurar logging
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()  # También imprime en consola
        ]
    )

    logger = logging.getLogger("adereso_challenge")
    logger.info(f"Log iniciado: {log_file}")

    return logger


# Logger global
logger = setup_logger()