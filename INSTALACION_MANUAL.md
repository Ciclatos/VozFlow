# VozFlow Portable - Instalacion Manual

Si los instaladores automaticos no funcionan, sigue estos pasos:

## Metodo Manual (100% funcional)

### Paso 1: Instalar Python
1. Ve a https://python.org/downloads
2. Descarga Python 3.11 o 3.12
3. Ejecuta el instalador
4. **IMPORTANTE**: Marca la casilla "Add Python to PATH"
5. Click en "Install Now"

### Paso 2: Verificar Python
Abre CMD (símbolo del sistema) y escribe:
```
python --version
```
Debe mostrar la version instalada.

### Paso 3: Crear carpeta de VozFlow
```
cd %USERPROFILE%
mkdir VozFlow
cd VozFlow
```

### Paso 4: Copiar archivos
Copia TODO el contenido de la carpeta `vozflow-app` (que viene en el ZIP) 
dentro de `%USERPROFILE%\VozFlow`

Tu estructura debe quedar asi:
```
C:\Users\TuUsuario\VozFlow\
├── vozflow\
├── assets\
├── config.json
├── requirements.txt
└── ...
```

### Paso 5: Crear entorno virtual e instalar
En CMD, dentro de la carpeta VozFlow:

```cmd
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install pyaudio groq pynput pyautogui pyperclip customtkinter pystray pillow
```

Si `pyaudio` da error, descarga el wheel desde:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

Busca el que coincida con tu version de Python (ej: cp311 para Python 3.11)
Y ejecuta:
```cmd
pip install ruta\al\archivo\PyAudio-xxx.whl
```

### Paso 6: Crear lanzador
Crea un archivo llamado `Iniciar VozFlow.bat` dentro de `%USERPROFILE%\VozFlow`:

```batch
@echo off
cd /d "%USERPROFILE%\VozFlow"
call venv\Scripts\activate.bat
python -m vozflow
pause
```

### Paso 7: Ejecutar
Doble clic en `Iniciar VozFlow.bat`

---

## Crear acceso directo en el escritorio

1. Click derecho en `Iniciar VozFlow.bat`
2. "Enviar a" > "Escritorio (crear acceso directo)"

Listo!

---

## Solucion de problemas comunes

### "python no se reconoce"
- Reinstala Python marcando "Add to PATH"
- O usa la ruta completa: `C:\Users\TuUsuario\AppData\Local\Programs\Python\Python311\python.exe`

### "pip no se reconoce"
- Ejecuta: `python -m pip install ...` (en lugar de solo `pip`)

### "No module named xxx"
- Asegurate de haber activado el entorno virtual: `venv\Scripts\activate`

### Error de PyAudio
- Instala Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe
- O usa el wheel precompilado como se indica arriba
