@echo off
echo ==========================================
echo    Instalador de VozFlow
echo ==========================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado. Por favor instala Python 3.11+ desde python.org
    pause
    exit /b 1
)

echo [OK] Python detectado

REM Crear entorno virtual
echo.
echo Creando entorno virtual...
python -m venv venv

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Instalar dependencias
echo.
echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo ==========================================
echo    Instalacion completada!
echo ==========================================
echo.
echo Para ejecutar VozFlow:
echo   1. Activa el entorno: venv\Scripts\activate.bat
echo   2. Ejecuta: python -m vozflow
echo.
echo O simplemente ejecuta: start.bat
echo.
pause
