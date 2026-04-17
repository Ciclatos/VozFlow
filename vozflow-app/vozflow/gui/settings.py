"""
VozFlow - Configuración con Test de Micrófono
"""
import customtkinter as ctk
from tkinter import messagebox
import threading
import time

class SettingsWindow:
    def __init__(self, config, recorder, on_save=None):
        self.config = config
        self.recorder = recorder
        self.on_save = on_save
        
        self.window = ctk.CTkToplevel()
        self.window.title("⚙️ Configuración - VozFlow")
        self.window.geometry("450x600")
        self.window.resizable(True, True)
        
        # Hacer modal y centrada
        self.window.transient()
        self.window.grab_set()
        
        self.mics = []
        self.test_recorder = None
        self.is_testing = False
        self.test_thread = None
        
        try:
            self._build_ui()
            self._load_values()
        except Exception as e:
            print(f"Error construyendo UI: {e}")
            messagebox.showerror("Error", f"Error al cargar configuración:\n{str(e)}")
    
    def _build_ui(self):
        """Construir interfaz"""
        # Frame principal con scroll
        scroll_frame = ctk.CTkScrollableFrame(self.window, width=420, height=520)
        scroll_frame.pack(padx=15, pady=15, fill="both", expand=True)
        
        main_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        main_frame.pack(fill="both", expand=True)
        
        # Título
        ctk.CTkLabel(
            main_frame, 
            text="⚙️ Configuración",
            font=("Helvetica", 20, "bold")
        ).pack(pady=(10, 20))
        
        # === API KEY ===
        api_frame = ctk.CTkFrame(main_frame)
        api_frame.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(
            api_frame, 
            text="🔑 API Key de Groq:", 
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        self.api_entry = ctk.CTkEntry(api_frame, width=380, show="•")
        self.api_entry.pack(padx=10, pady=5)
        
        ctk.CTkLabel(
            api_frame, 
            text="console.groq.com/keys",
            font=("Helvetica", 10),
            text_color="gray"
        ).pack(anchor="w", padx=10, pady=(0, 10))
        
        # === MICRÓFONO ===
        mic_frame = ctk.CTkFrame(main_frame)
        mic_frame.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(
            mic_frame, 
            text="🎤 Micrófono:", 
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        # Cargar micrófonos activos
        try:
            self.mics = self.recorder.get_microphones(only_working=True)
            mic_options = [f"{m['index']}: {m['name'][:35]}" for m in self.mics]
            if not mic_options:
                mic_options = ["No se encontraron micrófonos activos"]
        except Exception as e:
            print(f"Error cargando micrófonos: {e}")
            mic_options = ["Error al cargar micrófonos"]
            self.mics = []
        
        self.mic_var = ctk.StringVar(value=mic_options[0] if mic_options else "")
        self.mic_dropdown = ctk.CTkOptionMenu(
            mic_frame, 
            values=mic_options, 
            variable=self.mic_var, 
            width=380,
            command=self._on_mic_change
        )
        self.mic_dropdown.pack(padx=10, pady=5)
        
        # Botón probar micrófono
        self.test_btn = ctk.CTkButton(
            mic_frame,
            text="🎙️ Probar Micrófono",
            command=self._toggle_mic_test,
            width=200,
            fg_color="#10B981",
            hover_color="#059669",
            state="normal" if self.mics else "disabled"
        )
        self.test_btn.pack(pady=10)
        
        # Barra de nivel
        self.level_frame = ctk.CTkFrame(mic_frame, fg_color="#374151", height=20, corner_radius=5)
        self.level_frame.pack(fill="x", padx=10, pady=5)
        self.level_frame.pack_propagate(False)
        
        self.level_bar = ctk.CTkFrame(self.level_frame, fg_color="#10B981", width=0, height=20, corner_radius=5)
        self.level_bar.place(x=0, y=0)
        
        self.level_label = ctk.CTkLabel(
            mic_frame,
            text="Presiona 'Probar' y habla",
            font=("Helvetica", 10),
            text_color="gray"
        )
        self.level_label.pack(pady=(0, 10))
        
        # === MODO DE PRECISIÓN ===
        prec_frame = ctk.CTkFrame(main_frame)
        prec_frame.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(
            prec_frame, 
            text="🎯 Modo:", 
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        self.precision_var = ctk.StringVar(value="balanced")
        
        modes = [
            ("⚡ Rápido", "fast"),
            ("⚖️ Balanceado", "balanced"),
            ("🎯 Preciso", "precise"),
        ]
        
        for text, value in modes:
            ctk.CTkRadioButton(
                prec_frame,
                text=text,
                variable=self.precision_var,
                value=value,
                font=("Helvetica", 11)
            ).pack(anchor="w", padx=30, pady=2)
        
        # === IDIOMA ===
        lang_frame = ctk.CTkFrame(main_frame)
        lang_frame.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(
            lang_frame, 
            text="🌐 Idioma:", 
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        self.lang_var = ctk.StringVar(value="Español")
        lang_options = ["Español", "English", "Português", "Français", "Deutsch", "Italiano"]
        
        ctk.CTkOptionMenu(
            lang_frame, 
            values=lang_options,
            variable=self.lang_var,
            width=380
        ).pack(padx=10, pady=10)
        
        self.lang_map = {
            "Español": "es", "English": "en", "Português": "pt",
            "Français": "fr", "Deutsch": "de", "Italiano": "it"
        }
        
        # === AUDIO AVANZADO ===
        audio_frame = ctk.CTkFrame(main_frame)
        audio_frame.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(
            audio_frame, 
            text="🔊 Audio Avanzado:", 
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        # Ganancia del micrófono
        gain_frame = ctk.CTkFrame(audio_frame, fg_color="transparent")
        gain_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(
            gain_frame,
            text="Ganancia del micrófono:",
            font=("Helvetica", 11)
        ).pack(side="left")
        
        self.gain_var = ctk.DoubleVar(value=1.0)
        self.gain_slider = ctk.CTkSlider(
            gain_frame,
            from_=0.5,
            to=3.0,
            number_of_steps=25,
            variable=self.gain_var,
            width=200,
            command=self._on_gain_change
        )
        self.gain_slider.pack(side="left", padx=10)
        
        self.gain_label = ctk.CTkLabel(
            gain_frame,
            text="1.0x",
            font=("Helvetica", 11),
            width=40
        )
        self.gain_label.pack(side="left")
        
        # Normalización
        self.norm_var = ctk.BooleanVar(value=True)
        ctk.CTkSwitch(
            audio_frame,
            text="Normalización automática de audio",
            variable=self.norm_var,
            font=("Helvetica", 11)
        ).pack(anchor="w", padx=10, pady=5)
        
        # Corrección IA
        self.ai_var = ctk.BooleanVar(value=False)
        ctk.CTkSwitch(
            audio_frame,
            text="Corrección IA post-transcripción (experimental)",
            variable=self.ai_var,
            font=("Helvetica", 11)
        ).pack(anchor="w", padx=10, pady=5)
        
        ctk.CTkLabel(
            audio_frame,
            text="Corrige errores como 'CMO'→'cómo', 'q'→'que', etc.",
            font=("Helvetica", 9),
            text_color="gray"
        ).pack(anchor="w", padx=10, pady=(0, 10))
        
        # === BOTONES ===
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=20)
        
        ctk.CTkButton(
            btn_frame, 
            text="💾 Guardar", 
            command=self._save,
            width=140,
            fg_color="#3B82F6",
            hover_color="#2563EB"
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            btn_frame, 
            text="❌ Cancelar", 
            command=self._close,
            width=140,
            fg_color="#6B7280",
            hover_color="#4B5563"
        ).pack(side="right", padx=10)
    
    def _on_mic_change(self, value):
        """Al cambiar el micrófono"""
        self._stop_mic_test()
    
    def _on_gain_change(self, value):
        """Al cambiar la ganancia"""
        self.gain_label.configure(text=f"{value:.1f}x")
        # Aplicar en tiempo real si el recorder existe
        if self.recorder:
            self.recorder.set_gain(value)
    
    def _toggle_mic_test(self):
        """Iniciar/detener prueba de micrófono"""
        if self.is_testing:
            self._stop_mic_test()
        else:
            self._start_mic_test()
    
    def _start_mic_test(self):
        """Iniciar prueba"""
        mic_str = self.mic_var.get()
        if not mic_str or ":" not in mic_str:
            return
        
        try:
            mic_index = int(mic_str.split(":")[0])
        except:
            return
        
        self.is_testing = True
        self.test_btn.configure(
            text="⏹️ Detener Prueba",
            fg_color="#EF4444",
            hover_color="#DC2626"
        )
        self.level_label.configure(text="🔴 Escuchando... habla ahora", text_color="orange")
        
        self.test_thread = threading.Thread(target=self._run_mic_test, args=(mic_index,), daemon=True)
        self.test_thread.start()
    
    def _run_mic_test(self, mic_index):
        """Ejecutar prueba en thread"""
        try:
            from vozflow.recorder import AudioRecorder
            self.test_recorder = AudioRecorder(mic_index=mic_index)
            
            if not self.test_recorder.start_recording():
                self.window.after(0, lambda: self._test_error("No se pudo iniciar"))
                return
            
            while self.is_testing:
                level = self.test_recorder.get_audio_level()
                self.window.after(0, lambda l=level: self._update_level(l))
                time.sleep(0.05)
                
        except Exception as e:
            self.window.after(0, lambda: self._test_error(f"Error: {str(e)[:30]}"))
    
    def _update_level(self, level):
        """Actualizar barra de nivel"""
        bar_width = int((level / 100) * 360)
        self.level_bar.configure(width=max(2, bar_width))
        
        if level < 30:
            color = "#10B981"
        elif level < 70:
            color = "#F59E0B"
        else:
            color = "#EF4444"
        self.level_bar.configure(fg_color=color)
        
        if level > 10:
            self.level_label.configure(text=f"Nivel: {level}% ✅", text_color="green")
        else:
            self.level_label.configure(text="Habla más fuerte...", text_color="orange")
    
    def _test_error(self, message):
        """Mostrar error"""
        self.level_label.configure(text=message, text_color="red")
        self._stop_mic_test()
    
    def _stop_mic_test(self):
        """Detener prueba"""
        self.is_testing = False
        if self.test_recorder:
            try:
                self.test_recorder.stop_recording()
            except:
                pass
            self.test_recorder = None
        
        self.test_btn.configure(
            text="🎙️ Probar Micrófono",
            fg_color="#10B981",
            hover_color="#059669"
        )
        self.level_bar.configure(width=0)
        self.level_label.configure(text="Presiona 'Probar' y habla", text_color="gray")
    
    def _load_values(self):
        """Cargar valores actuales"""
        try:
            # API Key
            api_key = self.config.get_api_key()
            if api_key:
                self.api_entry.delete(0, "end")
                self.api_entry.insert(0, api_key)
            
            # Micrófono
            mic_index = self.config.get("microphone_index")
            mic_name = self.config.get("microphone_name")
            
            if self.mics:
                # Buscar por nombre primero, luego por índice
                for m in self.mics:
                    if mic_name and mic_name in m['name']:
                        self.mic_var.set(f"{m['index']}: {m['name'][:35]}")
                        break
                    elif m['index'] == mic_index:
                        self.mic_var.set(f"{m['index']}: {m['name'][:35]}")
                        break
            
            # Precisión
            model = self.config.get("model", "whisper-large-v3-turbo")
            if model == "whisper-large-v3":
                self.precision_var.set("precise")
            else:
                self.precision_var.set("balanced")
            
            # Idioma
            lang = self.config.get("language", "es")
            lang_names = {"es": "Español", "en": "English", "pt": "Português", 
                          "fr": "Français", "de": "Deutsch", "it": "Italiano"}
            self.lang_var.set(lang_names.get(lang, "Español"))
            
            # Audio avanzado
            gain = self.config.get("mic_gain", 1.0)
            self.gain_var.set(gain)
            self.gain_label.configure(text=f"{gain:.1f}x")
            
            norm = self.config.get("audio_normalization", True)
            self.norm_var.set(norm)
            
            ai_corr = self.config.get("ai_correction", False)
            self.ai_var.set(ai_corr)
            
        except Exception as e:
            print(f"Error cargando valores: {e}")
    
    def _save(self):
        """Guardar configuración"""
        try:
            # Detener test si está corriendo
            self._stop_mic_test()
            
            api_key = self.api_entry.get().strip()
            if not api_key:
                messagebox.showwarning("⚠️ Atención", "Ingresa tu API key de Groq")
                return
            
            # Guardar API key
            self.config.set_api_key(api_key)
            
            # Guardar micrófono (nombre e índice)
            mic_str = self.mic_var.get()
            if mic_str and ":" in mic_str and self.mics:
                try:
                    mic_index = int(mic_str.split(":")[0])
                    # Buscar nombre completo
                    mic_name = None
                    for m in self.mics:
                        if m['index'] == mic_index:
                            mic_name = m['name']
                            break
                    
                    self.config.set("microphone_index", mic_index)
                    if mic_name:
                        self.config.set("microphone_name", mic_name)
                    self.recorder.set_microphone(mic_index)
                except Exception as e:
                    print(f"Error guardando micrófono: {e}")
            
            # Guardar precisión
            precision_map = {
                "fast": "whisper-large-v3-turbo",
                "balanced": "whisper-large-v3-turbo",
                "precise": "whisper-large-v3"
            }
            self.config.set("model", precision_map.get(self.precision_var.get(), "whisper-large-v3-turbo"))
            
            # Guardar idioma
            self.config.set("language", self.lang_map.get(self.lang_var.get(), "es"))
            
            # Guardar audio avanzado
            self.config.set("mic_gain", self.gain_var.get())
            self.config.set("audio_normalization", self.norm_var.get())
            self.config.set("ai_correction", self.ai_var.get())
            
            # Aplicar cambios al recorder y transcriber en tiempo real
            self.recorder.set_gain(self.gain_var.get())
            self.recorder.set_normalization(self.norm_var.get())
            
            messagebox.showinfo("✅ Éxito", "Configuración guardada")
            
            if self.on_save:
                self.on_save()
            
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error guardando:\n{str(e)}")
    
    def _close(self):
        """Cerrar ventana"""
        self._stop_mic_test()
        self.window.destroy()
    
    def show(self):
        """Mostrar ventana"""
        try:
            self.window.wait_window()
        except Exception as e:
            print(f"Error en show: {e}")
