"""
VozFlow - Manejador de hotkeys globales
Implementa: doble Ctrl (Windows) o Cmd (Mac) para iniciar, uno para detener
"""
from pynput import keyboard
from threading import Timer
import time
import sys

class HotkeyManager:
    def __init__(self, on_start_recording, on_stop_recording):
        self.on_start = on_start_recording
        self.on_stop = on_stop_recording
        
        self.is_recording = False
        self.last_key_time = 0
        self.double_press_threshold = 0.4  # segundos entre presses
        self.key_pressed_count = 0
        self._reset_timer = None
        
        self.listener = None
        self._key_currently_pressed = False
        
        # Detectar plataforma y configurar tecla apropiada
        self.is_mac = sys.platform == 'darwin'
        if self.is_mac:
            self.trigger_key = keyboard.Key.cmd  # Command en Mac
            self.key_name = "Cmd"
        else:
            self.trigger_key = keyboard.Key.ctrl  # Ctrl en Windows/Linux
            self.key_name = "Ctrl"
        
        print(f"[HOTKEY] Plataforma: {'Mac' if self.is_mac else 'Windows'}, Tecla: {self.key_name}")
    
    def _is_trigger_key(self, key):
        """Verificar si la tecla presionada es la tecla de trigger"""
        if self.is_mac:
            return key == keyboard.Key.cmd or key == keyboard.Key.cmd_r
        else:
            return key in (keyboard.Key.ctrl_l, keyboard.Key.ctrl_r, keyboard.Key.ctrl)
    
    def _on_press(self, key):
        """Callback cuando se presiona una tecla"""
        if not self._is_trigger_key(key):
            return
        
        current_time = time.time()
        
        # Evitar múltiples triggers mientras se mantiene presionado
        if self._key_currently_pressed:
            return
        
        self._key_currently_pressed = True
        
        if not self.is_recording:
            # Modo: iniciar grabación (doble tecla)
            time_since_last = current_time - self.last_key_time
            
            if time_since_last <= self.double_press_threshold:
                # Es un doble press - iniciar grabación
                self.key_pressed_count = 0
                self.last_key_time = 0
                if self._reset_timer:
                    self._reset_timer.cancel()
                self._start_recording()
            else:
                # Primer press - esperar a ver si hay un segundo
                self.last_key_time = current_time
                self.key_pressed_count = 1
                
                # Timer para resetear si no hay segundo press
                if self._reset_timer:
                    self._reset_timer.cancel()
                self._reset_timer = Timer(self.double_press_threshold, self._reset_key_count)
                self._reset_timer.start()
        else:
            # Modo: detener grabación (un solo press)
            self._stop_recording()
    
    def _on_release(self, key):
        """Callback cuando se suelta una tecla"""
        if self._is_trigger_key(key):
            self._key_currently_pressed = False
    
    def _reset_key_count(self):
        """Resetear el contador de teclas"""
        self.key_pressed_count = 0
        self.last_key_time = 0
    
    def _start_recording(self):
        """Iniciar grabación"""
        self.is_recording = True
        print(f"[HOTKEY] Iniciando grabación ({self.key_name} doble)")
        self.on_start()
    
    def _stop_recording(self):
        """Detener grabación"""
        if self.is_recording:
            self.is_recording = False
            print(f"[HOTKEY] Deteniendo grabación ({self.key_name} simple)")
            self.on_stop()
    
    def start_listening(self):
        """Iniciar el listener de teclado"""
        print(f"[HOTKEY] Iniciando listener... Doble {self.key_name} para grabar, un {self.key_name} para detener")
        self.listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release,
            suppress=False  # No bloquear las teclas
        )
        self.listener.start()
    
    def stop_listening(self):
        """Detener el listener"""
        if self.listener:
            self.listener.stop()
            self.listener = None
        if self._reset_timer:
            self._reset_timer.cancel()
    
    def is_listening(self):
        """Verificar si el listener está activo"""
        return self.listener is not None and self.listener.is_alive()
