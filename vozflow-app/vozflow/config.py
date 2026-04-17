"""
VozFlow - Configuración del usuario
"""
import json
import os
from pathlib import Path

class Config:
    DEFAULT_CONFIG = {
        "api_key": "",
        "microphone_index": None,
        "microphone_name": None,  # Guardar por nombre para persistencia
        "hotkey_start": "ctrl,ctrl",
        "hotkey_stop": "ctrl",
        "recording_mode": "toggle",
        "language": "es",
        "auto_paste": True,
        "start_with_windows": False,
        "model": "whisper-large-v3-turbo",
        # Nuevas opciones v1.0.11
        "mic_gain": 1.0,  # Ganancia del micrófono (1.0 = 100%)
        "audio_normalization": True,  # Normalización automática de audio
        "ai_correction": False  # Corrección con IA post-transcripción
    }
    
    def __init__(self):
        self.config_dir = Path(__file__).parent.parent
        self.config_file = self.config_dir / "config.json"
        self._config = self.load()
    
    def load(self):
        """Cargar configuración desde archivo"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Asegurar que todas las claves existan
                    for key, value in self.DEFAULT_CONFIG.items():
                        if key not in config:
                            config[key] = value
                    return config
            except Exception as e:
                print(f"Error cargando config: {e}")
                return self.DEFAULT_CONFIG.copy()
        return self.DEFAULT_CONFIG.copy()
    
    def save(self):
        """Guardar configuración a archivo"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error guardando config: {e}")
            return False
    
    def get(self, key, default=None):
        return self._config.get(key, default)
    
    def set(self, key, value):
        self._config[key] = value
        return self.save()
    
    def get_api_key(self):
        # Primero intentar desde variable de entorno
        env_key = os.environ.get('GROQ_API_KEY')
        if env_key:
            return env_key
        return self._config.get('api_key', '')
    
    def set_api_key(self, key):
        self._config['api_key'] = key
        return self.save()
