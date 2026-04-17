# VozFlow 🎙️

**Dictado por voz para Windows - Alternativa libre a Wispr Flow**

Convierte tu voz en texto en cualquier aplicación usando la API ultrarrápida de Groq Whisper.

![Versión](https://img.shields.io/badge/versión-1.0.2-blue)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![Plataforma](https://img.shields.io/badge/Windows-10%2F11-blue)

## ✨ Características

- 🎨 **Interfaz profesional**: Dashboard moderno, sin terminal negra
- 🎯 **Atajo inteligente**: Doble `Ctrl` para iniciar, un `Ctrl` para detener
- ⚡ **Transcripción ultrarrápida**: ~3 segundos con Groq Whisper
- 📋 **Portapapeles automático**: El texto siempre se copia al clipboard
- 🎤 **Selección de micrófono con prueba**: Elige dispositivo y pruébalo antes de usar
- 🎯 **Modos de precisión**: Rápido, Balanceado o Preciso
- 🌐 **Multilingüe**: 6 idiomas soportados
- 💰 **Económico**: ~$0.03 por hora de audio
- 🖥️ **Universal**: Funciona en Word, Gmail, Slack, WhatsApp, etc.

## 📦 Instalación (Elige una opción)

### Opción 1: Instalación Completa (Recomendada) ⭐
Este instalador hace TODO automáticamente, incluyendo instalar Python si no lo tienes.

```
1. Extrae el ZIP de VozFlow
2. Haz doble clic en ➡️ INSTALAR.bat ⬅️
3. Espera (5-10 minutos la primera vez)
4. ¡Listo!
```

### Opción 2: Instalación Rápida
Si ya tienes Python 3.11+ instalado:

```
1. Haz doble clic en ➡️ Instalar_Rapido.bat ⬅️
2. Listo en 2-3 minutos
```

### Opción 3: Desde código fuente
Para desarrolladores:

```bash
cd vozflow-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m vozflow
```

---

## 🚀 Uso

| Acción | Tecla |
|--------|-------|
| **Iniciar grabación** | Doble `Ctrl` (presiona dos veces rápido) |
| **Detener grabación** | Un `Ctrl` |

El texto se escribe donde esté tu cursor **Y** se copia automáticamente al portapapeles.

### 💡 Tips
- La app se minimiza a la bandeja del sistema (icono de micrófono azul)
- Click derecho en el icono para acceder a configuración
- Soporta español, inglés, portugués, francés, alemán e italiano

---

## ⚙️ Configuración

### Modos de Precisión
En la configuración puedes elegir:

| Modo | Velocidad | Precisión | Uso recomendado |
|------|-----------|-----------|-----------------|
| ⚡ **Rápido** | ~2-3 seg | Buena | Notas rápidas |
| ⚖️ **Balanceado** | ~3-4 seg | Mejor | Uso general (recomendado) |
| 🎯 **Preciso** | ~4-5 seg | Máxima | Textos importantes |

### Configuración de Micrófono
- Ve a Configuración → Micrófono
- Selecciona tu dispositivo de la lista
- **Haz clic en "Probar Micrófono"** para verificar que funcione
- Si no aparece tu audífono, asegúrate de que esté conectado antes de abrir la ventana

---

## 📁 Estructura del Proyecto

```
VozFlow/
├── 📄 INSTALAR.bat              ⭐ Instalador completo (recomendado)
├── 📄 Instalar_Rapido.bat       Instalación rápida (requiere Python)
├── 📄 Desinstalar.bat           Desinstalador
├── 📄 INSTALACION.md            Guía detallada de instalación
├── 📄 vozflow.iss               Script para Inno Setup
├── 📄 LICENSE.txt               Licencia MIT
│
├── 📁 vozflow-app/              La aplicación
│   ├── 📁 vozflow/              Código fuente Python
│   ├── 📁 assets/               Iconos
│   ├── 📄 config.json           Configuración
│   ├── 📄 requirements.txt      Dependencias
│   └── 📄 CHANGELOG.md          Historial de cambios
│
└── 📄 README.md                 Este archivo
```

---

## 💰 Costos

Groq cobra **$0.03 por hora de audio** transcrita.

| Uso diario | Costo mensual aproximado |
|------------|--------------------------|
| 10 minutos | ~$0.15 |
| 30 minutos | ~$0.45 |
| 1 hora | ~$0.90 |

---

## 🐛 Solución de Problemas

### "El instalador se cierra al presionar una tecla"
**IMPORTANTE:** Extrae TODO el ZIP antes de ejecutar el instalador.
No ejecutes desde dentro del ZIP.

### "El micrófono de mis audífonos no aparece"
1. Conecta los audífonos ANTES de abrir la ventana de configuración
2. Haz clic en "🔄 Buscar" para refrescar la lista
3. Si aún no aparece, Windows puede estar usando el micrófono de la laptop por defecto

### "Python no encontrado"
Usa `INSTALAR.bat` (no `Instalar_Rapido.bat`). Este instalador descarga e instala Python automáticamente.

### "Error al instalar PyAudio"
El instalador intentará solucionarlo automáticamente. Si persiste:
1. Instala [Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)
2. O sigue `INSTALACION_MANUAL.md` paso a paso

### Los atajos no funcionan
- Asegúrate de que no haya otra app usando `Ctrl`
- Presiona `Ctrl` más rápido para el doble

### La app no transcribe
- Verifica tu conexión a internet
- Revisa que la API key sea válida en [console.groq.com](https://console.groq.com)
- Prueba el micrófono primero en la configuración

---

## 📚 Documentación Adicional

- `INSTALACION.md` - Guía detallada de instalación
- `INSTALACION_MANUAL.md` - Instalación paso a paso manual
- `AYUDA.md` - Solución de problemas comunes
- `CHANGELOG.md` - Historial de versiones

---

## 🧹 Desinstalación

1. Ejecuta `Desinstalar.bat`, o
2. Busca "Desinstalar VozFlow" en el menú de inicio, o
3. Elimina manualmente la carpeta `%USERPROFILE%\VozFlow`

---

## 📄 Licencia

MIT License - Libre para usar y modificar.

---

Hecho con ❤️ para Carlos.

## 📝 Changelog

### v1.0.2
- 🎤 Prueba de micrófono antes de usar
- 🎯 Selector de modo: Rápido/Balanceado/Preciso
- 🐛 Correcciones en selección de micrófono

### v1.0.1
- 🎨 Nueva interfaz sin terminal
- 🎤 Ventana dedicada para micrófono

### v1.0.0
- ✨ Lanzamiento inicial
