@echo off
echo ==========================================
echo VozFlow - Diagnostico SIMPLE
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

echo [1] Verificando Python...
%PYTHON% --version 2>&1 || echo "PYTHON NO ENCONTRADO"
echo.

echo [2] Directorio actual: %CD%
echo.

echo [3] Archivos en este directorio:
dir /b
echo.

echo [4] Contenido de vozflow\:
if exist "vozflow" (
    dir /b vozflow\
) else (
    echo [ERROR] Carpeta vozflow NO EXISTE
)
echo.

echo [5] Intentando importar vozflow...
%PYTHON% -c "import vozflow; print('OK: vozflow importado')" 2>&1 || echo "ERROR al importar"
echo.

echo [6] Intentando ejecutar vozflow...
%PYTHON% -m vozflow 2>&1 || echo "ERROR al ejecutar"
echo.

echo ==========================================
echo Presiona cualquier tecla para salir...
pause > nul