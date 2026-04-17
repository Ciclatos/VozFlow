# VozFlow - Instaladores

## Opciones de instalación

### Opción 1: Instalación Completa (Recomendada)
**Archivo:** `INSTALAR.bat`

Este instalador hace TODO automáticamente:
- ✅ Verifica si Python está instalado
- ✅ Si no está, lo descarga e instala automáticamente
- ✅ Crea el entorno virtual
- ✅ Instala todas las dependencias
- ✅ Crea accesos directos
- ✅ Listo para usar

**Para usar:**
1. Extrae todo el ZIP de VozFlow
2. Haz doble clic en `INSTALAR.bat`
3. Espera (puede tomar 5-10 minutos la primera vez)
4. Listo

---

### Opción 2: Instalación Rápida
**Archivo:** `Instalar_Rapido.bat`

Este instalador asume que ya tienes Python 3.11+ instalado.

**Para usar:**
1. Asegúrate de tener Python 3.11+ instalado (python.org)
2. Haz doble clic en `Instalar_Rapido.bat`
3. Listo en 2-3 minutos

---

### Opción 3: Instalador Profesional (.exe)
**Archivo:** `VozFlow_Setup.exe` (si está disponible)

Este es un instalador profesional tipo "siguiente, siguiente, listo".

**Para crearlo (desarrolladores):**
1. Instala [Inno Setup](https://jrsoftware.org/isinfo.php)
2. Abre `vozflow.iss`
3. Compila (Build > Compile)
4. El instalador se creará en la carpeta `installer/`

---

## Desinstalación

**Método 1:** Busca "Desinstalar VozFlow" en el menú de inicio

**Método 2:** Ejecuta `Desinstalar.bat`

**Método 3:** Manual
- Elimina la carpeta `%USERPROFILE%\VozFlow`
- Elimina los accesos directos del escritorio y menú de inicio

---

## Solución de problemas

### "Python no encontrado"
Usa `INSTALAR.bat` en lugar de `Instalar_Rapido.bat`

### "Error al instalar PyAudio"
PyAudio a veces requiere compiladores en Windows. El instalador intentará descargar una versión precompilada automáticamente. Si falla:
1. Descarga el wheel apropiado desde: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
2. Ejecuta: `pip install nombre_del_archivo.whl`

### "No se crean los accesos directos"
Algunos antivirus bloquean la creación de accesos directos. Puedes crear uno manualmente apuntando a `VozFlow.bat`.

### La app no inicia
1. Abre `cmd` en la carpeta de instalación
2. Ejecuta: `venv\Scripts\activate`
3. Ejecuta: `python -m vozflow`
4. Copia el error que aparezca
