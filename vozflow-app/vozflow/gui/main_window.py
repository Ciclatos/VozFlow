"""
VozFlow - Interfaz Principal Mejorada
"""
import customtkinter as ctk
from tkinter import messagebox, StringVar
import threading
import time
import sys
import os

# Configurar tema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class VozFlowMainWindow:
    def __init__(self, app_controller):
        self.app = app_controller
        
        # Ventana principal
        self.window = ctk.CTk()
        self.window.title("VozFlow 🎙️")
        self.window.geometry("500x400")
        self.window.resizable(False, False)
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)
        
        # Estado
        self.is_recording = False
        self.status_text = StringVar(value="Listo para grabar")
        
        self._build_ui()
        self._update_status()
    
    def _build_ui(self):
        """Construir interfaz principal"""
        # Frame principal
        main_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        title_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(
            title_frame,
            text="🎙️ VozFlow",
            font=("Helvetica", 32, "bold"),
            text_color="#3B82F6"
        ).pack()
        
        ctk.CTkLabel(
            title_frame,
            text="Dictado por voz para Windows",
            font=("Helvetica", 12),
            text_color="gray"
        ).pack()
        
        # Botón principal de grabación
        self.record_button = ctk.CTkButton(
            main_frame,
            text="●  GRABAR",
            font=("Helvetica", 20, "bold"),
            width=200,
            height=60,
            fg_color="#EF4444",
            hover_color="#DC2626",
            command=self._toggle_recording
        )
        self.record_button.pack(pady=20)
        
        # Indicador de estado
        self.status_label = ctk.CTkLabel(
            main_frame,
            textvariable=self.status_text,
            font=("Helvetica", 14),
            text_color="gray"
        )
        self.status_label.pack(pady=10)
        
        # Instrucciones
        instructions_frame = ctk.CTkFrame(main_frame, fg_color="#1F2937", corner_radius=10)
        instructions_frame.pack(fill="x", pady=20, padx=10)
        
        ctk.CTkLabel(
            instructions_frame,
            text="Atajos de teclado:",
            font=("Helvetica", 12, "bold"),
            text_color="#3B82F6"
        ).pack(pady=(10, 5))
        
        ctk.CTkLabel(
            instructions_frame,
            text="🎤 Doble Ctrl = Iniciar grabación\n⏹️ Un Ctrl = Detener",
            font=("Helvetica", 11),
            justify="center"
        ).pack(pady=(0, 10))
        
        # Botones inferiores
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(20, 0))
        
        ctk.CTkButton(
            btn_frame,
            text="⚙️ Configuración",
            command=self._open_settings,
            width=140,
            fg_color="#4B5563",
            hover_color="#374151"
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            btn_frame,
            text="🎤 Micrófono",
            command=self._open_settings,  # Ahora abre configuración general
            width=140,
            fg_color="#4B5563",
            hover_color="#374151"
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            btn_frame,
            text="❌ Salir",
            command=self._exit_app,
            width=100,
            fg_color="#6B7280",
            hover_color="#4B5563"
        ).pack(side="right", padx=5)
        
        # Barra de estado inferior
        self.bottom_status = ctk.CTkLabel(
            main_frame,
            text="✓ VozFlow está activo en segundo plano",
            font=("Helvetica", 10),
            text_color="green"
        )
        self.bottom_status.pack(pady=(20, 0))
    
    def _toggle_recording(self):
        """Alternar grabación desde el botón"""
        if not self.is_recording:
            self.app.start_recording()
        else:
            self.app.stop_recording()
    
    def set_recording_state(self, is_recording):
        """Actualizar estado visual"""
        self.is_recording = is_recording
        
        if is_recording:
            self.record_button.configure(
                text="⏹️  DETENER",
                fg_color="#DC2626",
                hover_color="#B91C1C"
            )
            self.status_text.set("🔴 Grabando... Habla ahora")
            self.window.configure(fg_color="#1F2937")
        else:
            self.record_button.configure(
                text="●  GRABAR",
                fg_color="#EF4444",
                hover_color="#DC2626"
            )
            self.status_text.set("Listo para grabar")
            self.window.configure(fg_color="#2B2B2B")
    
    def set_transcribing_state(self):
        """Mostrar estado de transcripción"""
        self.status_text.set("📝 Transcribiendo...")
    
    def set_success_state(self, text_preview):
        """Mostrar éxito con preview"""
        preview = text_preview[:40] + "..." if len(text_preview) > 40 else text_preview
        self.status_text.set(f"✓ Enviado: {preview}")
    
    def set_error_state(self, error_msg):
        """Mostrar error"""
        self.status_text.set(f"✗ Error: {error_msg[:30]}")
    
    def _open_settings(self):
        """Abrir configuración"""
        # Usar after para evitar bloqueo
        self.window.after(100, self.app.show_settings)
    
    def _open_microphone_settings(self):
        """Ahora redirige a configuración general"""
        self._open_settings()
    
    def _on_close(self):
        """Al cerrar la ventana, minimizar a bandeja en lugar de salir"""
        self.window.withdraw()
        self.app.show_tray_notification("VozFlow sigue activo", "Haz clic en el icono de la bandeja para restaurar.")
    
    def show_window(self):
        """Mostrar ventana"""
        self.window.deiconify()
        self.window.lift()
        self.window.focus_force()
    
    def _exit_app(self):
        """Salir completamente"""
        if messagebox.askyesno("Salir", "¿Cerrar VozFlow completamente?"):
            self.app.exit()
    
    def _update_status(self):
        """Actualizar estado periódicamente"""
        # Aquí podríamos actualizar indicadores visuales
        self.window.after(1000, self._update_status)
    
    def run(self):
        """Iniciar loop principal"""
        self.window.mainloop()
