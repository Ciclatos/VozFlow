"""
VozFlow - Punto de entrada principal (Versión Cross-Platform)
Compatible con Windows y macOS
"""
import sys
import os
import threading
import time
import platform

# Ocultar consola en Windows (solo Windows)
if sys.platform == 'win32':
    try:
        import ctypes
        ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
    except:
        pass

try:
    from vozflow.config import Config
    from vozflow.recorder import AudioRecorder, PYAUDIO_AVAILABLE
    from vozflow.transcriber import Transcriber
    from vozflow.typer import TextTyper
    from vozflow.hotkey_manager import HotkeyManager
    from vozflow.tray import TrayManager
    from vozflow.gui.main_window import VozFlowMainWindow
except ImportError as e:
    # Mostrar error en consola si falla la importación
    print(f"[ERROR CRÍTICO] Error importando módulos: {e}")
    print("\n" + "="*60)
    print("ERROR: Falta alguna dependencia")
    print("="*60)
    print("\nEjecuta este comando para instalar todo:")
    print("  python3 -m pip install -r requirements.txt")
    print("\nO específicamente:")
    if "pyaudio" in str(e).lower():
        print("  python3 -m pip install pyaudio")
        if sys.platform == 'darwin':
            print("\nEn Mac, si hay problemas con PyAudio:")
            print("  brew install portaudio")
            print("  python3 -m pip install pyaudio --global-option='--build-from-source'")
    elif "groq" in str(e).lower():
        print("  python3 -m pip install groq")
    elif "customtkinter" in str(e).lower():
        print("  python3 -m pip install customtkinter")
    elif "pynput" in str(e).lower():
        print("  python3 -m pip install pynput")
    else:
        print(f"  python3 -m pip install {str(e).split(chr(39))[1] if chr(39) in str(e) else 'dependencia_faltante'}")
    print("="*60)
    input("\nPresiona Enter para salir...")
    sys.exit(1)

class VozFlowApp:
    VERSION = "1.1.0-MAC"
    
    def __init__(self):
        print(f"\n{'='*60}")
        print(f"[INIT] VozFlow {self.VERSION}")
        print(f"[INIT] Plataforma: {platform.system()} {platform.release()}")
        print(f"{'='*60}")
        print("[INIT] === Iniciando VozFlow ===")
        try:
            print("[INIT] Paso 1/8: Cargando Config...")
            self.config = Config()
            print("[INIT] Paso 2/8: Obteniendo microfono...")
            mic_index = self._get_microphone_index()
            print(f"[INIT] Paso 3/8: Microfono seleccionado: {mic_index}")
            print("[INIT] Paso 4/8: Creando AudioRecorder...")
            mic_gain = self.config.get("mic_gain", 1.0)
            audio_norm = self.config.get("audio_normalization", True)
            self.recorder = AudioRecorder(mic_index=mic_index, gain=mic_gain, normalization=audio_norm)
            print(f"[INIT]   Ganancia: {mic_gain}x, Normalización: {audio_norm}")
            print("[INIT] Paso 5/8: Creando TextTyper...")
            # Siempre en modo solo portapapeles
            self.typer = TextTyper(copy_to_clipboard=True)
            self.is_recording = False
            self.current_audio_file = None
            self.settings_window = None
            self.mic_window = None
            self.transcriber = None
            self._is_processing = False
            self._last_stop_time = 0
            self._process_count = 0
            print("[INIT] Paso 6/8: Inicializando transcriber...")
            self._init_transcriber()
            print("[INIT] Paso 7/8: Creando HotkeyManager...")
            self.hotkey_manager = HotkeyManager(
                on_start_recording=self.start_recording,
                on_stop_recording=self.stop_recording
            )
            print("[INIT] Paso 8/8: Creando TrayManager...")
            self.tray = TrayManager(
                on_show_settings=self.show_settings,
                on_exit=self.exit
            )
            self.main_window = None
            print("[INIT] === VozFlow inicializado OK ===")
        except RuntimeError as e:
            print(f"[ERROR] {e}")
            try:
                import tkinter as tk
                from tkinter import messagebox
                root = tk.Tk()
                root.withdraw()
                messagebox.showerror("Error de VozFlow", str(e))
                root.destroy()
            except:
                print(f"\nERROR: {e}")
                input("Presiona Enter para salir...")
            raise SystemExit(1)
        except Exception as e:
            print(f"[ERROR CRITICO] {e}")
            import traceback
            traceback.print_exc()
            try:
                import tkinter.messagebox as msg
                msg.showerror("Error de Inicio", f"No se pudo iniciar VozFlow:\n\n{str(e)}")
            except:
                pass
            raise
    
    def _get_microphone_index(self):
        """Obtener índice del micrófono configurado"""
        try:
            mic_name = self.config.get("microphone_name")
            if mic_name:
                try:
                    temp_recorder = AudioRecorder()
                    index = temp_recorder.find_microphone_by_name(mic_name)
                    if index is not None:
                        print(f"[INIT] Micrófono encontrado por nombre: {mic_name} (índice {index})")
                        return index
                    print(f"[INIT] Micrófono '{mic_name}' no encontrado")
                except Exception as e:
                    print(f"[INIT] Error buscando por nombre: {e}")
            
            mic_index = self.config.get("microphone_index")
            if mic_index is not None:
                print(f"[INIT] Usando índice guardado: {mic_index}")
                return mic_index
            
            print("[INIT] Usando micrófono por defecto del sistema")
            return None
            
        except Exception as e:
            print(f"[INIT] Error en _get_microphone_index: {e}")
            return None
    
    def _init_transcriber(self):
        """Inicializar el transcriptor"""
        api_key = self.config.get_api_key()
        if api_key:
            try:
                ai_correction = self.config.get("ai_correction", False)
                print(f"[INIT] Creando transcriber con ai_correction={ai_correction}")
                self.transcriber = Transcriber(
                    api_key=api_key,
                    model=self.config.get("model", "whisper-large-v3-turbo"),
                    language=self.config.get("language", "es"),
                    ai_correction=ai_correction
                )
                print(f"[INIT] Transcriber creado correctamente")
                return True
            except Exception as e:
                print(f"[INIT] Error creando transcriber: {e}")
                import traceback
                traceback.print_exc()
        else:
            print("[INIT] No hay API key, transcriber no creado")
        return False
    
    def start_recording(self):
        """Iniciar grabación"""
        print(f"[RECORD] start_recording llamado, is_recording={self.is_recording}, is_processing={self._is_processing}")
        
        if self._is_processing:
            print("[RECORD] Liberando flag de procesamiento atascado")
            self._is_processing = False
        
        if not self.transcriber:
            print("[RECORD] No hay transcriber, inicializando...")
            if not self._init_transcriber():
                self.tray.notify("⚠️ VozFlow", "Configura API key primero")
                return
        
        if self.is_recording:
            print("[RECORD] Ya está grabando, ignorando")
            return
        
        self.is_recording = True
        print("[RECORD] Iniciando grabación...")
        
        if self.main_window:
            self.main_window.set_recording_state(True)
        self.tray.set_recording_state(True)
        
        if self.recorder.start_recording():
            print("[RECORD] Grabación iniciada correctamente")
            if sys.platform == 'darwin':
                self.tray.notify("🔴 Grabando...", "Habla ahora. Presiona Cmd para detener.")
            else:
                self.tray.notify("🔴 Grabando...", "Habla ahora. Presiona Ctrl para detener.")
        else:
            print("[RECORD] Error al iniciar grabación")
            self.is_recording = False
            if self.main_window:
                self.main_window.set_recording_state(False)
                self.main_window.set_error_state("No se pudo iniciar")
            self.tray.set_recording_state(False)
    
    def stop_recording(self):
        """Detener grabación"""
        import time
        current_time = time.time()
        
        print(f"[RECORD] stop_recording llamado, is_recording={self.is_recording}, is_processing={self._is_processing}")
        
        if current_time - self._last_stop_time < 3.0:
            print(f"[RECORD] IGNORADO: último stop hace {current_time - self._last_stop_time:.2f}s")
            return
        
        if not self.is_recording:
            print("[RECORD] IGNORADO: no está grabando")
            return
        
        if self._is_processing:
            print("[RECORD] IGNORADO: ya se está procesando")
            return
        
        self._last_stop_time = current_time
        self.is_recording = False
        self._is_processing = True
        
        print("[RECORD] === DETENIENDO GRABACIÓN ===")
        
        if self.main_window:
            self.main_window.set_recording_state(False)
            self.main_window.set_transcribing_state()
        self.tray.set_recording_state(False)
        
        self.tray.notify("⏹️ Grabación detenida", "Procesando transcripción...")
        
        audio_file = self.recorder.stop_recording()
        print(f"[RECORD] Audio guardado: {audio_file}")
        
        if not audio_file:
            print("[RECORD] ERROR: no hay archivo de audio")
            self._is_processing = False
            if self.main_window:
                self.main_window.set_error_state("No se grabó audio")
            self.tray.notify("⚠️ VozFlow", "No se grabó audio")
            return
        
        print("[RECORD] Iniciando thread de procesamiento...")
        thread = threading.Thread(
            target=self._process_transcription,
            args=(audio_file, current_time),
            daemon=True
        )
        thread.start()
        print(f"[RECORD] Thread iniciado: {thread.ident}")
    
    def _process_transcription(self, audio_file, start_time):
        """Procesar transcripción"""
        import time
        import uuid
        
        self._process_count += 1
        count = self._process_count
        process_id = str(uuid.uuid4())[:8]
        
        print(f"\n[PROCESS:{process_id}] ╔══════════════════════════════════════╗")
        print(f"[PROCESS:{process_id}] ║ PROCESO #{count} INICIADO               ║")
        print(f"[PROCESS:{process_id}] ╚══════════════════════════════════════╝")
        
        try:
            print(f"[PROCESS:{process_id}] → Paso 1/3: Transcribiendo...")
            text = self.transcriber.transcribe(audio_file)
            print(f"[PROCESS:{process_id}] ✓ Transcripción completada")
            
            self.recorder.cleanup_file(audio_file)
            
            if not text:
                print(f"[PROCESS:{process_id}] ✗ ERROR: no se recibió texto")
                if self.main_window:
                    self.main_window.set_error_state("No se pudo transcribir")
                self.tray.notify("⚠️ VozFlow", "No se pudo transcribir")
                return
            
            print(f"[PROCESS:{process_id}] Texto listo ({len(text)} chars)")
            
            print(f"[PROCESS:{process_id}] → Paso 2/3: Esperando 0.3s...")
            time.sleep(0.3)
            
            print(f"[PROCESS:{process_id}] → Paso 3/3: COPIANDO AL PORTAPAPELES...")
            success = self.typer.send_text(text)
            print(f"[PROCESS:{process_id}] ✓ Copiado: success={success}")
            
            if self.main_window:
                if success:
                    self.main_window.set_success_state(text)
                else:
                    self.main_window.set_error_state("No se pudo copiar")
            
            if success:
                if sys.platform == 'darwin':
                    self.tray.notify("✅ VozFlow", f"¡Listo! Usa Cmd+V para pegar: {text[:30]}...")
                else:
                    self.tray.notify("✅ VozFlow", f"¡Listo! Usa Ctrl+V para pegar: {text[:30]}...")
            
            elapsed = time.time() - start_time
            print(f"[PROCESS:{process_id}] ╔══════════════════════════════════════╗")
            print(f"[PROCESS:{process_id}] ║ PROCESO #{count} COMPLETADO en {elapsed:.2f}s   ║")
            print(f"[PROCESS:{process_id}] ╚══════════════════════════════════════╝\n")
            
        except Exception as e:
            print(f"[PROCESS:{process_id}] ✗ ERROR: {e}")
            import traceback
            traceback.print_exc()
            self.recorder.cleanup_file(audio_file)
            if self.main_window:
                self.main_window.set_error_state(str(e)[:50])
            self.tray.notify("❌ Error", str(e)[:50])
        finally:
            print(f"[PROCESS:{process_id}] Liberando flag _is_processing")
            self._is_processing = False
    
    def show_settings(self):
        """Mostrar configuración"""
        try:
            if self.settings_window is not None:
                try:
                    self.settings_window.window.lift()
                    self.settings_window.window.focus_force()
                    return
                except:
                    self.settings_window = None
            
            from vozflow.gui.settings import SettingsWindow
            
            def on_save():
                self._init_transcriber()
            
            self.settings_window = SettingsWindow(self.config, self.recorder, on_save=on_save)
            self.settings_window.show()
            self.settings_window = None
            
        except Exception as e:
            print(f"Error mostrando configuración: {e}")
            import tkinter.messagebox as msg
            msg.showerror("Error", f"No se pudo abrir configuración:\n{str(e)}")
    
    def show_microphone_settings(self):
        """Configuración de micrófono"""
        self.show_settings()
    
    def show_tray_notification(self, title, message):
        """Mostrar notificación"""
        self.tray.notify(title, message)
    
    def exit(self):
        """Salir"""
        self.hotkey_manager.stop_listening()
        self.tray.stop()
        os._exit(0)
    
    def run(self):
        """Ejecutar aplicación"""
        if not self.config.get_api_key():
            self.show_settings()
        
        self.hotkey_manager.start_listening()
        self.tray.start()
        
        self.main_window = VozFlowMainWindow(self)
        self.tray.on_show_settings = self.main_window.show_window
        
        self.main_window.run()

def main():
    app = VozFlowApp()
    app.run()

if __name__ == "__main__":
    main()
