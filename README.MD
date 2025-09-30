# Desafío Adereso - AI-Powered Problem Solver

Solución automatizada para el desafío de programación de Adereso, utilizando IA generativa para resolver problemas en lenguaje natural en tiempo real.
Descripción del Proyecto

Sistema que resuelve automáticamente problemas matemáticos expresados en lenguaje natural, extrayendo información de múltiples APIs (Star Wars API, PokéAPI) y calculando resultados en menos de 3 minutos.

# Arquitectura
El proyecto sigue una arquitectura limpia en capas, separando responsabilidades de forma clara:

```
src/
├── config/              # Configuración y logging
│   ├── config.py       # Variables de configuración
│   └── logger.py       # Sistema de logging centralizado
│
├── domain/             # Lógica de negocio
│   ├── entity_extractor.py      # Extracción de entidades con IA
│   ├── expression_generator.py  # Generación de expresiones matemáticas
│   ├── expression_evaluator.py  # Evaluación segura de expresiones
│   └── problem_solver.py        # Orquestador principal
│
├── repository/         # Acceso a datos
│   ├── entity_repository.py     # Repositorio unificado
│   └── remote/                   # Clientes de APIs
│       ├── challenge_remote.py  # API del desafío
│       ├── openai_remote.py     # Proxy GPT-4o-mini
│       ├── swapi_remote.py      # Star Wars API
│       └── pokeapi_remote.py    # Pokémon API
│
└── use_case/           # Casos de uso
    ├── practice_mode.py         # Modo práctica
    └── challenge_mode.py        # Desafío real (3 min)
```

# .ENV

```
ADERESO_TOKEN=xxxxxx-xxxxx-xxxxx-xxxxx-xxxxxx
```