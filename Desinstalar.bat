@echo off
:: Desinstalador de VozFlow

title Desinstalar VozFlow
color 0C
cls

echo.
echo    ============================================
echo         Desinstalador de VozFlow
echo    ============================================
echo.
echo    Esto eliminara completamente VozFlow de tu sistema.
echo.
echo    Se eliminara:
echo    - La carpeta de instalacion
    - Accesos directos del escritorio
echo    - Accesos directos del menu de inicio
echo.
echo    Presiona cualquier tecla para continuar...
echo    (O cierra esta ventana para cancelar)
echo.
pause >nul

set "INSTALL_DIR=%USERPROFILE%\VozFlow"

echo.
echo [1/3] Eliminando archivos...
if exist "%INSTALL_DIR%" (
    rmdir /S /Q "%INSTALL_DIR%"
    echo    [OK] Archivos eliminados
) else (
    echo    [INFO] Carpeta no encontrada (ya fue eliminada?)
)

echo.
echo [2/3] Eliminando accesos directos...
del "%USERPROFILE%\Desktop\VozFlow.lnk" 2>nul
del "%USERPROFILE%\Desktop\VozFlow.lnk" 2>nul
rmdir /S /Q "%APPDATA%\Microsoft\Windows\Start Menu\Programs\VozFlow" 2>nul
echo    [OK] Accesos directos eliminados

echo.
echo [3/3] Limpiando...
echo    [OK] Limpieza completada

echo.
echo    ============================================
echo         VozFlow ha sido desinstalado
echo    ============================================
echo.
pause
