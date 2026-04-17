@echo off
echo ==========================================
echo VozFlow - Instalar PyAudio (Alternativa)
echo ==========================================
echo.
echo Python 3.13 a veces tiene problemas con PyAudio.
echo Intentando instalacion alternativa...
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

echo Paso 1: Actualizando pip...
%PYTHON% -m pip install --upgrade pip

echo.
echo Paso 2: Intentando instalar PyAudio con wheel pre-compilado...
%PYTHON% -m pip install pipwin 2>nul
%PYTHON% -m pipwin install pyaudio 2>nul

echo.
echo Paso 3: Si el paso 2 fallo, intentando instalacion normal...
%PYTHON% -m pip install pyaudio

echo.
echo ==========================================
echo Intenta ejecutar VozFlow ahora con start.bat
echo Si sigue sin funcionar, necesitas Python 3.11 o 3.12
echo ==========================================
pause