@echo off
echo ==========================================
echo VozFlow - Instalar Dependencias Faltantes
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

echo Instalando pyaudio y otras dependencias...
echo.

%PYTHON% -m pip install pyaudio

echo.
echo ==========================================
echo Instalacion completada.
echo.
echo Intenta ejecutar VozFlow ahora con start.bat
echo.
pause