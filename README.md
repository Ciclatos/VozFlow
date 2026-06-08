# VozFlow

Dictado por voz multiplataforma para convertir audio en texto usando Groq Whisper, atajos globales y una interfaz de configuracion pensada para uso diario.

VozFlow nace como una alternativa libre a herramientas de dictado comerciales: el usuario graba con un atajo, la aplicacion transcribe el audio y copia o escribe el texto resultante en la aplicacion activa.

## Enfoque del proyecto

- Automatizacion personal aplicada a escritura, documentacion y productividad.
- Integracion practica con modelos de transcripcion mediante API.
- Interfaz de escritorio con configuracion de microfono, idioma y precision.
- Instaladores y guias para usuarios no tecnicos.

## Caracteristicas

- Atajo global: doble `Ctrl` para iniciar grabacion y un `Ctrl` para detener.
- Transcripcion con Groq Whisper.
- Copia automatica al portapapeles.
- Seleccion y prueba de microfono.
- Modos Rapido, Balanceado y Preciso.
- Soporte multilingue: espanol, ingles, portugues, frances, aleman e italiano.
- Interfaz moderna con bandeja del sistema.
- Instaladores para Windows y guia para macOS.

## Stack

- Python 3.11+
- Groq API
- PyAudio
- pynput
- pyautogui
- pyperclip
- customtkinter
- pystray
- Inno Setup

## Instalacion

### Windows

Opcion recomendada para usuarios finales:

```text
1. Extrae el ZIP completo de VozFlow.
2. Ejecuta INSTALAR.bat.
3. Configura tu API key de Groq desde la aplicacion.
4. Usa doble Ctrl para iniciar el dictado.
```

Opcion desde codigo fuente:

```bash
cd vozflow-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m vozflow
```

### macOS

Consulta [vozflow-app/README_MAC.md](vozflow-app/README_MAC.md) para la instalacion manual y permisos requeridos.

## Configuracion de API

VozFlow requiere una API key de Groq para transcribir audio. La clave se configura localmente por el usuario desde la app o mediante variable de entorno.

Importante:

- No incluyas claves reales en el repositorio.
- No subas archivos de configuracion local.
- Revisa la politica de privacidad y costos de Groq antes de usar la app en produccion.

## Costos estimados

Groq Whisper tiene un costo aproximado de USD 0.03 por hora de audio transcrita. Los costos reales pueden cambiar segun el proveedor.

## Estructura

```text
VozFlow/
├── INSTALAR.bat
├── Instalar_Rapido.bat
├── Desinstalar.bat
├── INSTALACION.md
├── INSTALACION_MANUAL.md
├── AYUDA.md
├── vozflow.iss
├── vozflow-app/
│   ├── vozflow/
│   ├── assets/
│   ├── requirements.txt
│   └── CHANGELOG.md
└── README.md
```

## Documentacion

- [INSTALACION.md](INSTALACION.md)
- [INSTALACION_MANUAL.md](INSTALACION_MANUAL.md)
- [AYUDA.md](AYUDA.md)
- [vozflow-app/CHANGELOG.md](vozflow-app/CHANGELOG.md)

## Autor

Carlos Diaz

- GitHub: [Ciclatos](https://github.com/Ciclatos)
- LinkedIn: [Carlos Diaz](https://www.linkedin.com/in/carlos-diaz-00a014303/)
- Portafolio: [carlos-diaz-portfolio.vercel.app](https://carlos-diaz-portfolio.vercel.app/)

## Licencia

MIT License. Consulta [LICENSE.txt](LICENSE.txt).
