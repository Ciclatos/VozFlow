# VozFlow v1.1.0 - Versión macOS + Solo Portapapeles

## Cambios en esta versión

### 🍎 Soporte para macOS
- **Versión completamente compatible con Mac** (Intel y Apple Silicon)
- **Hotkey Cmd** en lugar de Ctrl: Doble `⌘` para grabar, un `⌘` para detener
- **Instalador automático para Mac** (`instalar_mac.sh`)
- **README_MAC.md** con instrucciones específicas para macOS

### 📋 Solo Portapapeles
- **Eliminada escritura automática** - Ahora solo copia al portapapeles
- **Evita problemas con tildes** - La escritura automática omitía caracteres especiales
- **Usuario pega manualmente** con Ctrl+V (Windows) o Cmd+V (Mac)
- **Fallback para Mac** usando `pbcopy` si `pyperclip` falla

### 🔧 Cambios Técnicos
- **Eliminada dependencia `pyautogui`** - No es necesaria sin escritura automática
- **`hotkey_manager.py` cross-platform** - Detecta Mac automáticamente
- **`tray.py` actualizado** - Mensajes dinámicos según plataforma
- **`typer.py` simplificado** - Solo portapapeles, código más limpio

### 📝 Uso
```
Doble Ctrl/Cmd → Iniciar grabación
Hablar → Graba tu voz
Un Ctrl/Cmd → Detener
Esperar 3s → Copia al portapapeles
Ctrl+V / Cmd+V → Pegar donde necesites
```

---

# VozFlow v1.0.16 - Debug Extremo Doble Envío

## Cambios en esta versión

### 🔍 Debug Extremo
- **Versión visible**: `VERSION = "1.0.16-FIX-DOUBLE"` al inicio de los logs
- **Logs en typer detallados**: Timestamp de inicio/fin de cada envío
- **Marcas visuales**: `=====` para identificar fácilmente cada envío

### 🎯 Objetivo
Verificar exactamente cuántas veces se llama a `send_text()` y con qué texto.

---

## Cambios en esta versión

### 🔧 Logs Detallados
- Contador global de procesos para verificar si se ejecuta más de una vez
- Logs con formato visual para seguir el flujo paso a paso
- Identificador único por proceso para tracking

### 🐛 Protección Reforzada
- Debounce aumentado a 3 segundos
- Flag `_is_processing` se chequea antes de crear el thread
- Timestamp de inicio pasado al thread para verificar unicidad

### 🎯 Flujo Corregido
1. Stop recording → bloquea nuevas llamadas
2. Transcribe (con corrección IA si está activa) → bloqueante
3. SOLO al final → envía texto una vez

---

## Cambios en esta versión

### 🐛 Fix: Debounce de 2 segundos
- **Agregado `_last_stop_time`**: Timestamp de última vez que se detuvo
- **Debounce de 2 segundos**: Ignora llamadas múltiples al stop en menos de 2 segundos
- Esto previene que el hotkey de "stop" se dispare dos veces por error

### 🐛 Fix anterior: Doble procesamiento  
- Flag `_is_processing` para evitar procesar el mismo audio dos veces

---

## Cambios en esta versión

### 🐛 Fix: Doble Copiado al Portapapeles
- **Agregado flag `_is_processing`**: Evita que se procese el mismo audio dos veces
- El hotkey de "stop" a veces se disparaba dos veces, causando:
  1. Copiado del texto sin corregir (rápido)
  2. Copiado del texto corregido (después de la IA)
- Ahora se ignora la segunda llamada si ya se está procesando

### 🔧 Debug de Corrección IA
- Logging detallado en cada paso del procesamiento
- Más instrucciones específicas en el prompt de corrección

---

## Cambios en esta versión

### 🔧 Debug de Corrección IA
- Agregado logging detallado para ver si la corrección se ejecuta
- Logs en cada paso: inicialización, transcripción, corrección
- Mejorado el prompt de corrección con más instrucciones específicas

---

## Cambios en esta versión

### 🔊 Audio Avanzado
- **Ganancia del micrófono**: Slider de 0.5x a 3x para aumentar volumen de entrada
- **Normalización automática**: Amplifica el audio grabado al nivel óptimo antes de enviar a Whisper
- **Ambos activables desde Configuración** con valores por defecto inteligentes

### 🤖 Corrección con IA (Experimental)
- **Post-procesamiento con LLM** usando Llama 3.1 de Groq
- Corrige errores comunes: "CMO"→"cómo", "q"→"que", "tb"→"también"
- Arregla mayúsculas al inicio de oraciones y acentos faltantes
- Ultra rápido (~100ms extra) y barato
- Opción en Configuración para activar/desactivar

### 🐛 Fixes
- Scripts `.bat` ahora detectan y usan el Python del entorno virtual
- Eliminada referencia residual a `microphone_settings` en `gui/__init__.py`

---

# VozFlow v1.0.10 - Fix Importación

## Cambios en esta versión

### 🐛 Fix
- Eliminada importación de `microphone_settings` que ya no existe
- App ya abre correctamente

---

# VozFlow v1.0.9 - Fix PyAudio + Mensajes Claros

## Cambios en esta versión

### 🔧 Mensajes de Error Claros
- Si falta PyAudio, muestra mensaje específico con instrucciones
- Detecta qué dependencia falta y sugiere cómo instalarla
- Para Python 3.13, sugiere descargar wheel manualmente

### 🛡️ Manejo de Errores
- Try/except alrededor de todas las importaciones
- `recorder.py` maneja PyAudio no disponible
- Muestra ventana de error antes de salir

---

## Cambios en esta versión

### 🔧 Herramienta de Diagnostico
- **Nuevo archivo `DIAGNOSTICO.bat`**: Ejecuta VozFlow y guarda todos los mensajes en `diagnostic_log.txt`
- **Logging detallado**: Ahora muestra paso a paso qué está haciendo al iniciar
- **Más mensajes de error**: Para identificar exactamente dónde falla

### 🐛 Fix: App No Abre  
- Manejo de errores mejorado en inicialización
- Si el micrófono falla, usa el default del sistema
- Mensajes de error más claros

---

# VozFlow v1.0.7 - Configuración Unificada

## Cambios en esta versión

### 🎤 Configuración Unificada
- **Eliminada ventana de micrófono al inicio**: Ya no aparece automáticamente
- **Todo en Configuración**: Micrófono, test, API key, todo en un solo lugar
- **Solo micrófonos activos**: En configuración solo aparecen los que funcionan

### ✅ Test de Micrófono Funcional
- **Botón "Probar" en configuración**: Test en tiempo real con barra de nivel
- **Barra visual**: Verde/Amarillo/Rojo según volumen
- **Feedback inmediato**: Sabes al instante si el micrófono funciona

### 🐛 Sin Ventana Inicial de Micrófono
- Ya no aparece ventana de micrófono al abrir la app
- El usuario configura cuando quiera desde Configuración
- Si no hay micrófono configurado, usa el default del sistema

---

# VozFlow v1.0.6 - Micrófono con Test en Tiempo Real