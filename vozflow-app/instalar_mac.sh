#!/bin/bash
# VozFlow Instalador para Mac
# Versión 1.1.0

echo "=============================================="
echo "  VozFlow - Instalador para macOS"
echo "  Versión 1.1.0"
echo "=============================================="
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no encontrado"
    echo ""
    echo "Por favor instala Python 3 desde:"
    echo "  https://www.python.org/downloads/mac-osx/"
    echo ""
    exit 1
fi

echo "✓ Python 3 encontrado: $(python3 --version)"
echo ""

# Instalar Homebrew si no existe (para portaudio)
if ! command -v brew &> /dev/null; then
    echo "⚠️  Homebrew no encontrado"
    echo "PyAudio necesita portaudio. Instalando Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Instalar portaudio (requerido para PyAudio)
echo ""
echo "📦 Instalando dependencias del sistema..."
brew install portaudio

# Crear entorno virtual
echo ""
echo "📁 Creando entorno virtual..."
cd "$(dirname "$0")"
python3 -m venv venv

# Activar entorno virtual
echo "✓ Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias de Python
echo ""
echo "📦 Instalando dependencias de Python..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "⚠️  Falló la instalación normal, intentando método alternativo para PyAudio..."
    pip install groq pynput pyperclip customtkinter pystray Pillow
    pip install pyaudio --global-option="--build-from-source"
fi

echo ""
echo "=============================================="
echo "  ✅ Instalación completada"
echo "=============================================="
echo ""
echo "Para iniciar VozFlow:"
echo "  1. Abre Terminal"
echo "  2. Navega a esta carpeta:"
echo "     cd '$(pwd)'"
echo "  3. Ejecuta:"
echo "     ./iniciar_mac.sh"
echo ""
echo "🎙️  Instrucciones de uso:"
echo "  • Doble Cmd = Iniciar grabación"
echo "  • Un Cmd = Detener grabación"
echo "  • El texto se copia al portapapeles"
echo "  • Usa Cmd+V para pegar donde necesites"
echo ""
echo "⚙️  Configuración:"
echo "  Haz clic en el icono en la barra de menú"
echo "  para abrir la ventana de configuración"
echo ""

# Crear script de inicio
cat > iniciar_mac.sh << 'EOF'
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
python3 -m vozflow
EOF

chmod +x iniciar_mac.sh

echo "🚀 ¿Quieres iniciar VozFlow ahora? (s/n)"
read -r respuesta
if [[ "$respuesta" =~ ^[Ss]$ ]]; then
    echo "Iniciando VozFlow..."
    ./iniciar_mac.sh
fi
