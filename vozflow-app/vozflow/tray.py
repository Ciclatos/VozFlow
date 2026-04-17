"""
VozFlow - Icono en bandeja del sistema (Cross-platform)
Compatible con Windows y macOS
"""
import pystray
from PIL import Image, ImageDraw
import threading
import sys

class TrayManager:
    def __init__(self, on_show_settings=None, on_exit=None):
        self.on_show_settings = on_show_settings
        self.on_show_main = on_show_settings
        self.on_exit = on_exit
        self.icon = None
        self._thread = None
        
        # Detectar plataforma
        self.is_mac = sys.platform == 'darwin'
        self.key_name = "Cmd" if self.is_mac else "Ctrl"
        
        print(f"[TRAY] Inicializado en {'Mac' if self.is_mac else 'Windows'}")
    
    def _create_icon_image(self):
        """Crear imagen de icono (micrófono azul)"""
        width = 64
        height = 64
        image = Image.new('RGB', (width, height), color='white')
        dc = ImageDraw.Draw(image)
        
        # Dibujar un círculo azul
        dc.ellipse([8, 8, 56, 56], fill='#3B82F6', outline='#1D4ED8', width=2)
        
        # Dibujar micrófono (rectángulo blanco)
        dc.rounded_rectangle([24, 16, 40, 36], radius=4, fill='white')
        # Base del micrófono
        dc.arc([20, 30, 44, 48], start=0, end=180, fill='white', width=3)
        
        return image
    
    def _create_recording_icon(self):
        """Crear icono rojo para grabando"""
        width = 64
        height = 64
        image = Image.new('RGB', (width, height), color='white')
        dc = ImageDraw.Draw(image)
        
        # Círculo rojo
        dc.ellipse([8, 8, 56, 56], fill='#EF4444', outline='#B91C1C', width=2)
        
        # Cuadrado blanco (representando grabación)
        dc.rounded_rectangle([22, 20, 42, 44], radius=2, fill='white')
        
        return image
    
    def _setup_menu(self):
        """Configurar menú de la bandeja"""
        return pystray.Menu(
            pystray.MenuItem("⚙️ Configuración", self.on_show_settings),
            pystray.MenuItem(f"📝 Grabar (Doble {self.key_name})", lambda: None),
            pystray.MenuItem("❌ Salir", self.on_exit)
        )
    
    def start(self):
        """Iniciar icono en bandeja"""
        title = f"VozFlow - Doble {self.key_name} para grabar"
        
        self.icon = pystray.Icon(
            "vozflow",
            self._create_icon_image(),
            title,
            self._setup_menu()
        )
        
        # Ejecutar en thread separado
        self._thread = threading.Thread(target=self.icon.run, daemon=True)
        self._thread.start()
        
        print(f"[TRAY] Icono iniciado: {title}")
    
    def set_recording_state(self, is_recording):
        """Cambiar el icono según estado"""
        if self.icon:
            if is_recording:
                self.icon.icon = self._create_recording_icon()
                self.icon.title = f"🔴 VozFlow - Grabando... ({self.key_name} para detener)"
            else:
                self.icon.icon = self._create_icon_image()
                self.icon.title = f"VozFlow - Doble {self.key_name} para grabar"
    
    def notify(self, title, message):
        """Mostrar notificación"""
        if self.icon:
            try:
                self.icon.notify(message, title)
            except Exception as e:
                print(f"[TRAY] Error en notificación: {e}")
    
    def stop(self):
        """Detener icono"""
        if self.icon:
            try:
                self.icon.stop()
            except Exception as e:
                print(f"[TRAY] Error deteniendo: {e}")
