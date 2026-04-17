# VozFlow - Solucion de Problemas

## "El instalador se cierra al presionar una tecla"

**Causa probable:** El instalador no encuentra la carpeta `vozflow-app`.

**Solucion:**
1. Asegurate de extraer TODO el contenido del ZIP antes de ejecutar `INSTALAR.bat`
2. La estructura debe ser:
   ```
   VozFlow/
   ├── INSTALAR.bat
   └── vozflow-app/
       ├── vozflow/
       ├── assets/
       └── ...
   ```
3. NO ejecutes el instalador desde dentro del ZIP

**Alternativa:** Usa `Instalar_Rapido.bat` que es mas simple.

---

## "Python no se reconoce despues de instalar"

**Solucion:**
1. Cierra TODAS las ventanas de CMD
2. Abre una nueva ventana de CMD
3. Prueba: `python --version`

Si sigue sin funcionar:
1. Reinstala Python manualmente desde python.org
2. Asegurate de marcar "Add Python to PATH"

---

## "Error al instalar PyAudio"

**Solucion rapida:**
1. Descarga Visual C++ Redistributable:
   https://aka.ms/vs/17/release/vc_redist.x64.exe
2. Instalalo
3. Vuelve a ejecutar el instalador de VozFlow

**Solucion alternativa (manual):**
1. Ve a: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
2. Descarga `PyAudio-0.2.14-cp311-cp311-win_amd64.whl`
3. Abre CMD en la carpeta de descargas
4. Ejecuta: `pip install PyAudio-0.2.14-cp311-cp311-win_amd64.whl`

---

## "No se crean los accesos directos"

**Causa:** Windows bloqueo la creacion por seguridad.

**Solucion manual:**
1. Ve a `%USERPROFILE%\VozFlow`
2. Click derecho en `Iniciar VozFlow.bat`
3. "Enviar a" > "Escritorio"

---

## "La app no inicia (ventana negra y se cierra)"

**Para ver el error:**
1. Abre CMD
2. Ejecuta:
   ```cmd
   cd %USERPROFILE%\VozFlow
   venv\Scripts\activate
   python -m vozflow
   ```
3. Copia el mensaje de error

**Errores comunes:**
- "No module named xxx" → Reinstala dependencias: `pip install -r requirements.txt`
- "Invalid API key" → Configura tu API key en la ventana de configuracion
- "No input device" → Conecta un microfono o selecciona uno en configuracion

---

## "Los atajos de teclado no funcionan"

**Prueba:**
1. Cierra VozFlow
2. Ejecuta como administrador: Click derecho > "Ejecutar como administrador"
3. Intenta de nuevo

**Nota:** Algunos programas (juegos, apps de seguridad) bloquean hotkeys globales.

---

## "Inno Setup da error al compilar"

**Solucion:**
El script `.iss` fue simplificado. Usa la version actualizada o:

1. Abre Inno Setup
2. Ve a File > New
3. Usa el wizard para crear un instalador basico
4. En "Application files" selecciona la carpeta `vozflow-app`
5. Completa el wizard

---

## Contacto / Soporte

Si nada funciona:
1. Lee `INSTALACION_MANUAL.md`
2. Sigue los pasos uno por uno
3. Si sigue fallando, el error esta en los logs de instalacion
