"""
Desafío Adereso - Punto de entrada principal
Arquitectura modular refactorizada para mejor mantenibilidad
"""

from src.config.config import TOKEN
from src.use_case.practice_mode import test_practice_mode
from src.use_case.challenge_mode import run_challenge


def main():
    """
    Punto de entrada principal
    """
    print("="*60)
    print("DESAFIO ADERESO - AI Solver")
    print("="*60)
    
    if TOKEN == "TU_TOKEN_AQUI":
        print("\nERROR: Debes configurar tu TOKEN")
        print("   Edita la línea: TOKEN = 'TU_TOKEN_AQUI'")
        return
    
    while True:
        print("\n¿Qué deseas hacer?")
        print("1. Probar en modo practica")
        print("2. Ejecutar desafio real")
        print("3. Salir")
        
        choice = input("\nElige una opción (1/2/3): ").strip()
        
        if choice == "1":
            test_practice_mode()
        elif choice == "2":
            confirm = input("\nIniciar desafio real? Solo cuenta el ultimo intento (s/n): ").strip().lower()
            if confirm == 's':
                run_challenge()
            else:
                print("Cancelado.")
        elif choice == "3":
            print("\nHasta luego!")
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()