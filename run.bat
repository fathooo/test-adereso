@echo off
echo ========================================
echo   DESAFIO ADERESO - Setup
echo ========================================
echo.

REM Verificar si existe el venv
if exist "venv\Scripts\activate.bat" (
    echo [OK] Entorno virtual encontrado
    echo [INFO] Activando entorno virtual...
    call venv\Scripts\activate.bat
    echo.
    echo [OK] Entorno virtual activado
    echo.
    echo ========================================
    echo   Listo para ejecutar el desafio
    echo ========================================
    echo.
    echo Ejecuta: python main.py
    echo.
) else (
    echo [INFO] No se encontro entorno virtual
    echo [INFO] Creando entorno virtual...
    python -m venv venv
    
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual
        echo [INFO] Asegurate de tener Python instalado
        pause
        exit /b 1
    )
    
    echo [OK] Entorno virtual creado
    echo [INFO] Activando entorno virtual...
    call venv\Scripts\activate.bat
    
    echo [INFO] Instalando dependencias...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    
    if errorlevel 1 (
        echo [ERROR] Hubo un problema instalando las dependencias
        pause
        exit /b 1
    )
    
    echo.
    echo ========================================
    echo   Instalacion completada
    echo ========================================
    echo.
    echo [OK] Todo listo para ejecutar el desafio
    echo.
    echo IMPORTANTE: Edita main.py y reemplaza
    echo 'TU_TOKEN_AQUI' con tu token real
    echo.
    echo Luego ejecuta: python main.py
    echo.
)

cmd /k