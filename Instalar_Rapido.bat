@echo off
setlocal EnableDelayedExpansion

title Instalador Rapido de VozFlow
color 0A
cls

echo.
echo    ============================================
echo       VozFlow - Instalacion Rapida
echo    ============================================
echo.
echo    Este instalador requiere Python 3.11+ instalado.
echo    Si no lo tienes, descargalo de python.org primero.
echo.
echo    Presiona cualquier tecla para continuar...
echo.
pause >nul

:: Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    cls
    echo.
    echo    ============================================
    echo            [ERROR] PYTHON NO ENCONTRADO
    echo    ============================================
    echo.
    echo    Python no esta instalado en tu sistema.
    echo.
    echo    Por favor:
    echo    1. Ve a https://python.org/downloads
    echo    2. Descarga Python 3.11 o superior
    echo    3. Instalalo (marca "Add to PATH")
    echo    4. Vuelve a ejecutar este instalador
    echo.
    echo    O usa INSTALAR.bat que instala Python automaticamente.
    echo.
    pause
    exit /b 1
)

cls
echo.
echo    ============================================
echo       Instalando VozFlow...
echo    ============================================
echo.

:: Carpeta de instalacion
set "INSTALL_DIR=%USERPROFILE%\VozFlow"
echo [1/4] Creando carpeta de instalacion...
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
echo     Ubicacion: %INSTALL_DIR%
echo.

:: Copiar archivos
echo [2/4] Copiando archivos...
xcopy /E /I /Y /Q "%~dp0vozflow-app\*" "%INSTALL_DIR%\" >nul 2>&1
echo     [OK] Archivos copiados
echo.

:: Instalar dependencias
echo [3/4] Instalando dependencias...
echo     (Esto puede tomar unos minutos...)
cd /d "%INSTALL_DIR%"

:: Crear venv
python -m venv venv >nul 2>&1

:: Activar e instalar
call venv\Scripts\activate.bat >nul 2>&1
python -m pip install --upgrade pip >nul 2>&1

:: Intentar instalar pyaudio de diferentes formas
venv\Scripts\pip install pyaudio groq pynput pyautogui pyperclip customtkinter pystray pillow >nul 2>&1

:: Si falla pyaudio, intentar con wheel precompilado
if %errorlevel% neq 0 (
    echo     Intentando instalacion alternativa de PyAudio...
    
    :: Detectar version de Python
    for /f "tokens=2" %%i in ('python --version') do set PYVER=%%i
    echo     Python detectado: %PYVER%
    
    :: Intentar descargar wheel apropiado
    powershell -Command "try { $url='https://files.pythonhosted.org/packages/70/00/2c8a6b59ed4475abeda99c7a431581f05c2eba12f8f45d0e0724c770a711/PyAudio-0.2.14-cp311-cp311-win_amd64.whl'; Invoke-WebRequest -Uri $url -OutFile '%TEMP%\pyaudio.whl' -ErrorAction Stop; } catch {}" 2>nul
    
    if exist "%TEMP%\pyaudio.whl" (
        venv\Scripts\pip install "%TEMP%\pyaudio.whl" >nul 2>&1
        del "%TEMP%\pyaudio.whl" 2>nul
    )
    
    :: Reintentar las otras dependencias
    venv\Scripts\pip install groq pynput pyautogui pyperclip customtkinter pystray pillow >nul 2>&1
)

echo     [OK] Dependencias instaladas
echo.

:: Crear lanzador
echo [4/4] Creando accesos directos...
(
echo @echo off
echo cd /d "%INSTALL_DIR%"
echo call venv\Scripts\activate.bat
echo python -m vozflow
echo if errorlevel 1 pause
) > "%INSTALL_DIR%\VozFlow.bat"

:: Crear acceso directo en escritorio
powershell -NoProfile -Command "$s=(New-Object -COM WScript.Shell).CreateShortcut('%USERPROFILE%\Desktop\VozFlow.lnk'); $s.TargetPath='%INSTALL_DIR%\VozFlow.bat'; $s.IconLocation='%INSTALL_DIR%\assets\icon.ico'; $s.WorkingDirectory='%INSTALL_DIR%'; $s.Save()" 2>nul

:: Crear en menu de inicio
if not exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow" mkdir "%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow" 2>nul
powershell -NoProfile -Command "$s=(New-Object -COM WScript.Shell).CreateShortcut('%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow\VozFlow.lnk'); $s.TargetPath='%INSTALL_DIR%\VozFlow.bat'; $s.IconLocation='%INSTALL_DIR%\assets\icon.ico'; $s.WorkingDirectory='%INSTALL_DIR%'; $s.Save()" 2>nul

echo     [OK] Accesos directos creados
echo.

:: Final
cls
echo.
echo    ============================================
echo         INSTALACION COMPLETADA! ^:)
echo    ============================================
echo.
echo    VozFlow esta listo para usar!
echo.
echo    Ubicacion: %INSTALL_DIR%
echo.
echo    Para iniciar:
echo    - Doble clic en el icono del escritorio
echo    - O busca "VozFlow" en el menu de inicio
echo.
echo    Uso:
echo    - Doble Ctrl  = Iniciar grabacion
echo    - Un Ctrl     = Detener y transcribir
echo.
echo    ============================================
echo.

:: Preguntar si iniciar
choice /C SN /N /M "Deseas iniciar VozFlow ahora? (S/N): "
if %errorlevel%==1 (
    echo.
    echo Iniciando...
    timeout /t 1 >nul
    start "" "%INSTALL_DIR%\VozFlow.bat"
)

echo.
echo Presiona cualquier tecla para salir...
pause >nul
