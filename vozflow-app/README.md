# VozFlow 🎙️

**Dictado por voz multiplataforma - Alternativa libre a Wispr Flow**

Convierte tu voz en texto usando la API ultrarrápida de Groq Whisper.

![Versión](https://img.shields.io/badge/versión-1.1.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![Plataforma](https://img.shields.io/badge/Windows%20%7C%20macOS-compatible-blue)

## ✨ Características

- 🎨 **Interfaz profesional**: Dashboard moderno, sin terminal negra
- 🎯 **Atajo inteligente**: Doble `Ctrl` (Win) / `Cmd` (Mac) para iniciar
- ⚡ **Transcripción ultrarrápida**: ~3 segundos con Groq Whisper
- 📋 **Solo portapapeles**: El texto se copia, tú decides dónde pegarlo
- 🎤 **Selección de micrófono con prueba**: Elige dispositivo y pruébalo antes de usar
- 🎯 **Modos de precisión**: Rápido, Balanceado o Preciso
- 🌐 **Multilingüe**: 6 idiomas soportados
- 💰 **Económico**: ~$0.03 por hora de audio
- 🖥️ **Universal**: Funciona en Word, Gmail, Slack, WhatsApp, etc.
- ✅ **Multiplataforma**: Windows 10/11 y macOS

## 📦 Instalación

### Windows

#### Opción 1: Desde código fuente
```bash
# 1. Navegar a la carpeta
cd vozflow-app

# 2. Ejecutar instalador
INSTALAR.bat

# 3. Iniciar la aplicación
cd vozflow-app
start.bat
```

### macOS

```bash
# 1. Navegar a la carpeta
cd vozflow-app

# 2. Hacer ejecutable y correr instalador
chmod +x instalar_mac.sh
./instalar_mac.sh

# 3. Iniciar la aplicación
./iniciar_mac.sh
```

Lee [README_MAC.md](README_MAC.md) para instrucciones detalladas de Mac.

## 🚀 Uso

| Acción | Windows | macOS |
|--------|---------|-------|
| **Iniciar grabación** | Doble `Ctrl` | Doble `⌘` Cmd |
| **Detener grabación** | Un `Ctrl` | Un `⌘` Cmd |
| **Pegar texto** | `Ctrl + V` | `⌘ + V` |

### Flujo de trabajo
1. Coloca tu cursor donde quieras pegar el texto
2. Presiona doble `Ctrl`/`Cmd` para iniciar
3. Habla normalmente
4. Presiona una vez `Ctrl`/`Cmd` para detener
5. Espera ~3 segundos (se copia al portapapeles)
6. Pega con `Ctrl+V` o `Cmd+V`

### 💡 Tips
- La app se minimiza a la bandeja del sistema
- Click en el icono para acceder a configuración
- Soporta español, inglés, portugués, francés, alemán e italiano

## ⚙️ Configuración

### Modos de Precisión
- **⚡ Rápido**: ~2-3 segundos | Buena precisión
- **⚖️ Balanceado**: ~3-4 segundos | Mejor precisión (recomendado)
- **🎯 Preciso**: ~4-5 segundos | Máxima precisión

### Configuración de Micrófono
- Ve a Configuración → Micrófono
- Selecciona tu dispositivo de la lista
- Haz clic en "🎙️ Probar Micrófono" para verificar que funcione

## 🛠️ Construir ejecutable

### Windows
```bash
# Instalar PyInstaller
pip install pyinstaller

# Crear .exe (sin consola)
python build.py
```

El ejecutable se creará en `dist/VozFlow.exe`

### macOS (App Bundle)
```bash
pip install py2app
python setup.py py2app
```

## 📁 Estructura del Proyecto

```
vozflow-app/
├── vozflow/              # Código fuente
│   ├── __main__.py       # Punto de entrada (cross-platform)
│   ├── config.py         # Configuración
│   ├── recorder.py       # Grabación de audio
│   ├── transcriber.py    # API de Groq
│   ├── typer.py          # Portapapeles (solo copia)
│   ├── hotkey_manager.py # Atajos de teclado (Ctrl/Cmd)
│   ├── tray.py           # Icono en bandeja
│   └── gui/              # Interfaces gráficas
├── assets/               # Iconos
├── config.json           # Configuración del usuario
├── requirements.txt      # Dependencias
├── instalar_mac.sh       # Instalador Mac
├── iniciar_mac.sh        # Script de inicio Mac
├── INSTALAR.bat          # Instalador Windows
├── start.bat             # Iniciar Windows
├── CHANGELOG.md          # Historial de cambios
├── README.md             # Este archivo
└── README_MAC.md         # Guía específica Mac
```

## 💰 Costos

Groq cobra **$0.03 por hora de audio** transcrita.

| Uso diario | Costo mensual aproximado |
|------------|--------------------------|
| 10 minutos | ~$0.15 |
| 30 minutos | ~$0.45 |
| 1 hora | ~$0.90 |

## 🐛 Solución de Problemas

### "No se copia al portapapeles"
- **Windows**: Asegúrate de que no haya otra app bloqueando el clipboard
- **Mac**: Verifica permisos de Terminal en Seguridad y Privacidad

### "El micrófono no funciona"
**Windows**: Verifica permisos de micrófono en Configuración > Privacidad
**Mac**: Ve a Preferencias del Sistema > Seguridad y Privacidad > Micrófono

### "Error al instalar PyAudio"
**Windows**: El instalador intenta descargar versión precompilada automáticamente
**Mac**: Ejecuta `brew install portaudio` antes de instalar

### "La app no inicia"
- Verifica que tengas Python 3.11+ instalado
- Ejecuta desde terminal para ver errores: `python -m vozflow`

## 🔄 Cambios Recientes (v1.1.0)

### 🍎 Soporte macOS
- Versión completamente compatible con Mac
- Hotkey Cmd en lugar de Ctrl
- Instalador automático para Mac

### 📋 Solo Portapapeles
- Eliminada escritura automática
- Ahora solo copia al portapapeles
- Usuario pega manualmente con Ctrl+V / Cmd+V
- Evita problemas con tildes y caracteres especiales

### 🔧 Técnicos
- Eliminada dependencia `pyautogui`
- Código cross-platform
- Hotkey manager detecta plataforma automáticamente

## 📄 Licencia

MIT License - Libre para usar y modificar.

---

Hecho con ❤️ para Carlos.

## 📝 Changelog

### v1.1.0 - macOS + Solo Portapapeles
- 🍎 Soporte completo para macOS
- 📋 Solo portapapeles (sin escritura automática)
- ⌨️ Hotkey Cmd para Mac, Ctrl para Windows
- 🔧 Código cross-platform

### v1.0.16
- 🔍 Debug detallado para doble envío
- 🐛 Protección reforzada contra procesamiento duplicado

### v1.0.11
- 🔊 Ganancia de micrófono y normalización
- 🤖 Corrección con IA opcional

### v1.0.3
- ✅ Configuración estable reescrita
- 🐛 Correcciones de UI

### v1.0.0
- ✨ Lanzamiento inicial
