# 🎙️ VozFlow para macOS

VozFlow es una aplicación de dictado por voz que transcribe tu voz a texto usando la API de Groq (Whisper).

## ✨ Características

- 🎤 **Dictado ultrarrápido** (~3 segundos de latencia)
- 📋 **Solo portapapeles** - El texto se copia automáticamente, tú decides dónde pegarlo
- ⌨️ **Hotkeys globales** - Doble `Cmd` para iniciar, un `Cmd` para detener
- 🌍 **Multilenguaje** - Español, Inglés, Portugués, Francés, Alemán, Italiano
- ⚙️ **Corrección con IA** opcional para mejorar la transcripción
- 🎚️ **Ganancia de micrófono** y normalización automática

## 🚀 Instalación

### Paso 1: Descargar
Descarga el archivo ZIP de VozFlow y descomprímelo en tu Mac.

### Paso 2: Instalar
Abre Terminal y navega a la carpeta de VozFlow:

```bash
cd ~/Downloads/vozflow-app
chmod +x instalar_mac.sh
./instalar_mac.sh
```

El instalador hará lo siguiente:
- ✅ Verificar Python 3
- ✅ Instalar Homebrew (si no lo tienes)
- ✅ Instalar portaudio (requerido para PyAudio)
- ✅ Crear entorno virtual de Python
- ✅ Instalar todas las dependencias

### Paso 3: Iniciar
```bash
./iniciar_mac.sh
```

O manualmente:
```bash
cd ~/Downloads/vozflow-app
source venv/bin/activate
python3 -m vozflow
```

## 🎮 Uso

### Atajos de teclado

| Acción | Tecla |
|--------|-------|
| Iniciar grabación | Doble `Cmd` (⌘) |
| Detener grabación | Un `Cmd` (⌘) |
| Pegar texto | `Cmd + V` |

### Flujo de trabajo

1. **Coloca tu cursor** donde quieras pegar el texto
2. **Presiona Cmd dos veces** rápidamente para iniciar
3. **Habla** - el micrófono está grabando
4. **Presiona Cmd una vez** para detener
5. **Espera ~3 segundos** - el texto se copia automáticamente
6. **Pega con Cmd+V** donde lo necesites

## ⚙️ Configuración

Haz clic en el icono de VozFlow en la barra de menú para abrir la configuración.

### Requerido
- **API Key de Groq** - Obtén una gratuita en [console.groq.com](https://console.groq.com)

### Opcional
- **Idioma** - Idioma de transcripción
- **Modo de precisión** - Fast / Balanced / Precise
- **Ganancia de micrófono** - 0.5x a 3.0x
- **Normalización de audio** - Activa por defecto
- **Corrección con IA** - Mejora automática del texto

## 🔧 Solución de problemas

### "PyAudio no está instalado"
```bash
brew install portaudio
source venv/bin/activate
pip install pyaudio --global-option="--build-from-source"
```

### "No se detecta el micrófono"
- Verifica que macOS tenga permisos de micrófono para Terminal/VS Code
- Ve a **Preferencias del Sistema > Seguridad y Privacidad > Micrófono**
- Activa el permiso para la app que uses (Terminal, VS Code, etc.)

### "No se copia al portapapeles"
```bash
# Verificar que pbcopy funcione
echo "test" | pbcopy
pbpaste
```

### Hotkeys no funcionan
- Asegúrate de dar permisos de **Accesibilidad** a Terminal/VS Code
- Ve a **Preferencias del Sistema > Seguridad y Privacidad > Accesibilidad**
- Agrega tu aplicación de terminal

## 💰 Costos

- **Groq API**: ~$0.03 por hora de audio
- Uso personal típico: menos de $1 al mes

## 🔄 Cambios respecto a la versión Windows

- ✅ **Solo portapapeles** - Sin escritura automática (evita problemas con tildes)
- ✅ **Tecla Cmd** en lugar de Ctrl
- ✅ **pyautogui eliminado** - No compatible con Mac
- ✅ **pystray actualizado** - Soporte nativo para macOS

## 📁 Estructura de archivos

```
vozflow-app/
├── vozflow/              # Código fuente
│   ├── __main__.py       # Punto de entrada
│   ├── hotkey_manager.py # Gestión de teclas
│   ├── recorder.py       # Grabación de audio
│   ├── transcriber.py    # API de Groq
│   ├── typer.py          # Portapapeles
│   └── gui/              # Interfaces gráficas
├── venv/                 # Entorno virtual (creado por instalador)
├── instalar_mac.sh       # Script de instalación
├── iniciar_mac.sh        # Script de inicio
└── requirements.txt      # Dependencias
```

## 📝 Notas

- La primera vez puede tardar unos minutos en instalar todo
- El icono aparecerá en la barra de menú de macOS (arriba a la derecha)
- Para cerrar: haz clic derecho en el icono y selecciona "Salir"

## 🆘 Soporte

Si encuentras problemas:
1. Revisa los logs en Terminal
2. Verifica que tengas Python 3.9 o superior
3. Asegúrate de tener permisos de micrófono y accesibilidad

---

**Versión:** 1.1.0-MAC  
**Compatible con:** macOS 10.14+ (Mojave, Catalina, Big Sur, Monterey, Ventura, Sonoma)
