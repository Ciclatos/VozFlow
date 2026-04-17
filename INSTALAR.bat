@echo off
setlocal EnableDelayedExpansion

title Instalador de VozFlow
color 0B
cls

:: Verificar que estamos en el directorio correcto
if not exist "%~dp0vozflow-app" (
    echo.
    echo    [ERROR] No se encuentra la carpeta vozflow-app
    echo    Asegurate de extraer TODO el contenido del ZIP
    echo    antes de ejecutar este instalador.
    echo.
    echo    Ubicacion actual: %~dp0
    echo.
    pause
    exit /b 1
)

echo.
echo    ============================================
echo        VozFlow - Instalador Automatico
echo    ============================================
echo.
echo    Este instalador configurara todo por ti.
echo    Solo sigue las instrucciones.
echo.
echo    Ubicacion: %~dp0
pause
cls

:: ============================================
:: 1. VERIFICAR PYTHON
:: ============================================
echo [1/5] Verificando Python...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo    Python no encontrado. Descargando e instalando...
    echo.
    
    :: Descargar Python 3.11
    echo    Descargando Python 3.11...
    powershell -Command "& {$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe' -OutFile '%TEMP%\python_installer.exe'}"
    
    if not exist "%TEMP%\python_installer.exe" (
        echo    [ERROR] No se pudo descargar Python.
        echo    Por favor instala Python manualmente desde python.org
        pause
        exit /b 1
    )
    
    echo    Instalando Python (esto puede tomar unos minutos)...
    echo    No cierres esta ventana...
    echo.
    
    :: Instalar Python silenciosamente, agregar al PATH
    "%TEMP%\python_installer.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_test=0
    
    :: Esperar instalacion
    timeout /t 30 /nobreak >nul
    
    :: Verificar de nuevo
    python --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo    [ERROR] Python no se instalo correctamente.
        echo    Intenta instalarlo manualmente desde python.org
        pause
        exit /b 1
    )
    
    echo    [OK] Python instalado correctamente!
    del "%TEMP%\python_installer.exe" 2>nul
) else (
    for /f "tokens=*" %%a in ('python --version') do echo    [OK] %%a encontrado
)

echo.

:: ============================================
:: 2. CREAR CARPETA DE INSTALACION
:: ============================================
echo [2/5] Preparando instalacion...

set "INSTALL_DIR=%USERPROFILE%\VozFlow"
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"

echo    Instalando en: %INSTALL_DIR%
echo    [OK] Carpeta creada
echo.

:: ============================================
:: 3. COPIAR ARCHIVOS
:: ============================================
echo [3/5] Copiando archivos...

:: Copiar todo el contenido de vozflow-app
echo    Copiando desde: %~dp0vozflow-app
echo    Hacia: %INSTALL_DIR%
xcopy /E /I /Y /Q "%~dp0vozflow-app" "%INSTALL_DIR%" >nul 2>&1

if %errorlevel% neq 0 (
    echo    [ERROR] No se pudieron copiar los archivos
    echo    Error code: %errorlevel%
    pause
    exit /b 1
)

:: Crear carpeta para el ejecutable
if not exist "%INSTALL_DIR%\dist" mkdir "%INSTALL_DIR%\dist"

echo    [OK] Archivos copiados
echo.

:: ============================================
:: 4. CREAR ENTORNO VIRTUAL E INSTALAR
:: ============================================
echo [4/5] Instalando dependencias...
echo    Esto puede tomar varios minutos...
echo    No cierres esta ventana.
echo.

cd /d "%INSTALL_DIR%"

:: Crear entorno virtual
echo    - Creando entorno virtual...
python -m venv venv >nul 2>&1
if %errorlevel% neq 0 (
    echo    [ERROR] No se pudo crear el entorno virtual
    pause
    exit /b 1
)

:: Activar e instalar dependencias
echo    - Instalando librerias necesarias...
call venv\Scripts\activate.bat

:: Actualizar pip primero
echo    - Actualizando pip...
python -m pip install --upgrade pip >nul 2>&1

:: Instalar dependencias
echo    - Instalando dependencias (esto toma tiempo)...
venv\Scripts\pip install groq pynput pyautogui pyperclip customtkinter pystray pillow >nul 2>&1

:: Intentar instalar pyaudio
echo    - Instalando PyAudio...
venv\Scripts\pip install pyaudio >nul 2>&1
if %errorlevel% neq 0 (
    echo      [ADVERTENCIA] PyAudio requiere instalacion manual.
    echo      Intentando descargar version precompilada...
    
    powershell -Command "& {$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -Uri 'https://files.pythonhosted.org/packages/70/00/2c8a6b59ed4475abeda99c7a431581f05c2eba12f8f45d0e0724c770a711/PyAudio-0.2.14-cp311-cp311-win_amd64.whl' -OutFile '%TEMP%\pyaudio.whl'}" 2>nul
    
    if exist "%TEMP%\pyaudio.whl" (
        venv\Scripts\pip install "%TEMP%\pyaudio.whl" >nul 2>&1
        del "%TEMP%\pyaudio.whl" 2>nul
        echo      [OK] PyAudio instalado desde wheel
    ) else (
        echo      [ADVERTENCIA] No se pudo instalar PyAudio automaticamente
        echo      La app puede no funcionar correctamente.
    )
)

echo    [OK] Dependencias instaladas
echo.

:: ============================================
:: 5. CREAR ACCESOS DIRECTOS
:: ============================================
echo [5/5] Creando accesos directos...

:: Crear script de inicio mejorado
echo @echo off > "%INSTALL_DIR%\Iniciar VozFlow.bat"
echo cd /d "%INSTALL_DIR%" >> "%INSTALL_DIR%\Iniciar VozFlow.bat"
echo call venv\Scripts\activate.bat >> "%INSTALL_DIR%\Iniciar VozFlow.bat"
echo python -m vozflow >> "%INSTALL_DIR%\Iniciar VozFlow.bat"
echo if errorlevel 1 pause >> "%INSTALL_DIR%\Iniciar VozFlow.bat"

:: Crear script para desinstalar
echo @echo off > "%INSTALL_DIR%\Desinstalar.bat"
echo echo Desinstalando VozFlow... >> "%INSTALL_DIR%\Desinstalar.bat"
echo rmdir /S /Q "%INSTALL_DIR%" >> "%INSTALL_DIR%\Desinstalar.bat"
echo echo VozFlow ha sido desinstalado. >> "%INSTALL_DIR%\Desinstalar.bat"
echo pause >> "%INSTALL_DIR%\Desinstalar.bat"

:: Crear acceso directo en el escritorio usando PowerShell
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\VozFlow.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\Iniciar VozFlow.bat'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.IconLocation = '%INSTALL_DIR%\assets\icon.ico'; $Shortcut.Save()" 2>nul

:: Crear acceso directo en el menu de inicio
if not exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow" mkdir "%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow" 2>nul
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow\VozFlow.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\Iniciar VozFlow.bat'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.IconLocation = '%INSTALL_DIR%\assets\icon.ico'; $Shortcut.Save()" 2>nul

:: Acceso directo para desinstalar
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow\Desinstalar VozFlow.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\Desinstalar.bat'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Save()" 2>nul

echo    [OK] Accesos directos creados
echo.

:: ============================================
:: FINALIZAR
:: ============================================
cls
echo.
echo    ============================================
echo         INSTALACION COMPLETADA!
echo    ============================================
echo.
echo    VozFlow ha sido instalado en:
echo    %INSTALL_DIR%
echo.
echo    Se han creado accesos directos en:
echo    - Escritorio
echo    - Menu de Inicio ^> VozFlow
echo.
echo    Para usar VozFlow:
echo    1. Haz doble clic en el icono de VozFlow
echo    2. Configura tu API key de Groq (si no esta configurada)
echo    3. Doble Ctrl para grabar, un Ctrl para detener
echo.
echo    Para desinstalar:
echo    - Usa el acceso directo "Desinstalar VozFlow"
echo      en el menu de inicio
echo.
echo    ============================================
echo.

:: Preguntar si quiere iniciar ahora
echo.
echo    Deseas iniciar VozFlow ahora? (S/N)
set /p INICIAR="    Respuesta: "

if /I "%INICIAR%"=="S" (
    echo.
    echo    Iniciando VozFlow...
    timeout /t 2 /nobreak >nul
    start "" "%INSTALL_DIR%\Iniciar VozFlow.bat"
    exit /b 0
)

echo.
echo    Presiona cualquier tecla para salir...
pause >nul
