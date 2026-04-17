"""
VozFlow - Portapapeles (solo copia, no escribe)
Versión simplificada: solo copia al portapapeles, sin inyección de texto
"""
import pyperclip
import time
import subprocess
import sys

class TextTyper:
    def __init__(self, copy_to_clipboard=True):
        self.copy_to_clipboard = copy_to_clipboard
    
    def copy_to_clip(self, text):
        """Copiar texto al portapapeles"""
        if not text:
            return False
        
        try:
            pyperclip.copy(text)
            return True
        except Exception as e:
            print(f"Error copiando al portapapeles: {e}")
            # Fallback para Mac si pyperclip falla
            if sys.platform == 'darwin':
                return self._copy_mac_fallback(text)
            return False
    
    def _copy_mac_fallback(self, text):
        """Fallback para Mac usando pbcopy"""
        try:
            process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
            process.communicate(text.encode('utf-8'))
            return True
        except Exception as e:
            print(f"Error en fallback Mac: {e}")
            return False
    
    def send_text(self, text):
        """Enviar texto: solo copiar al portapapeles (Ctrl+V manual)"""
        if not text:
            print("[TYPER] Texto vacío, no se envía nada")
            return False
        
        timestamp = time.time()
        print(f"\n[TYPER] {'='*50}")
        print(f"[TYPER] INICIO ENVÍO - Timestamp: {timestamp}")
        print(f"[TYPER] Texto ({len(text)} chars): '{text[:60]}...' " if len(text) > 60 else f"[TYPER] Texto: '{text}'")
        print("[TYPER] MODO: Solo portapapeles (Ctrl+V manual)")
        
        # Solo copiar al portapapeles
        print("[TYPER] → Copiando al portapapeles...")
        success = self.copy_to_clip(text)
        
        if success:
            print("[TYPER] ✓ Texto copiado al portapapeles")
            print("[TYPER] ℹ️  Usa Ctrl+V (o Cmd+V en Mac) para pegar")
        else:
            print("[TYPER] ✗ Error al copiar")
        
        elapsed = time.time() - timestamp
        print(f"[TYPER] FIN ENVÍO - Tiempo: {elapsed:.3f}s, Resultado: {success}")
        print(f"[TYPER] {'='*50}\n")
        return success
