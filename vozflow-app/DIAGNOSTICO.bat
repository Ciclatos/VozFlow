@echo off
echo ==========================================
echo VozFlow - Diagnostico de Inicio
echo ==========================================
echo.

REM Detectar Python del venv o usar el del sistema
if exist "venv\Scripts\python.exe" (
    set PYTHON=venv\Scripts\python.exe
    echo [INFO] Usando Python del entorno virtual
) else (
    set PYTHON=python
    echo [INFO] Usando Python del sistema
)
echo.

echo Paso 1: Verificando Python...
%PYTHON% --version 2>&1
echo.

echo Paso 2: Verificando que existe vozflow...
if exist "vozflow\__main__.py" (
    echo [OK] vozflow\__main__.py existe
) else (
    echo [ERROR] vozflow\__main__.py NO existe
    echo Directorio actual: %CD%
    echo Contenido:
    dir /b
    pause
    exit /b
)
echo.

echo Paso 3: Intentando ejecutar VozFlow...
echo ========================================== >> diagnostic_log.txt
echo Inicio: %date% %time% >> diagnostic_log.txt
echo ========================================== >> diagnostic_log.txt
echo. >> diagnostic_log.txt

echo [Ejecutando %PYTHON% -u -m vozflow] >> diagnostic_log.txt
%PYTHON% -u -m vozflow 2>&1 >> diagnostic_log.txt

echo. >> diagnostic_log.txt
echo [EXIT CODE: %ERRORLEVEL%] >> diagnostic_log.txt
echo Fin: %date% %time% >> diagnostic_log.txt

echo.
echo ==========================================
if %ERRORLEVEL% == 0 (
    echo VozFlow termino normalmente
) else (
    echo VozFlow fallo con codigo: %ERRORLEVEL%
)
echo.
echo Revisa diagnostic_log.txt
echo Presiona cualquier tecla para salir...
pause > nul
