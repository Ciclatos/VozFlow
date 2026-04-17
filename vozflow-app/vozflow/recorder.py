"""
VozFlow - Grabador de audio
"""
try:
    import pyaudio
    PYAUDIO_AVAILABLE = True
except ImportError:
    PYAUDIO_AVAILABLE = False
    pyaudio = None

import wave
import threading
import time
import os
import tempfile
from pathlib import Path

class AudioRecorder:
    FORMAT = None  # Se define en __init__ si pyaudio está disponible
    CHANNELS = 1
    RATE = 16000  # 16kHz es lo que recomienda Groq
    CHUNK = 1024
    
    def __init__(self, mic_index=None, gain=1.0, normalization=True):
        if not PYAUDIO_AVAILABLE:
            raise RuntimeError(
                "PyAudio no está instalado.\n\n"
                "Ejecuta: python -m pip install pyaudio\n\n"
                "Si usas Python 3.13, puede que necesites instalar:\n"
                "https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio"
            )
        
        self.FORMAT = pyaudio.paInt16
        self.audio = pyaudio.PyAudio()
        self.mic_index = mic_index
        self.gain = gain  # Ganancia del micrófono
        self.normalization = normalization  # Normalizar audio al guardar
        self.is_recording = False
        self.frames = []
        self.stream = None
        self._recording_thread = None
        
    def get_microphones(self, only_working=False):
        """Obtener lista de micrófonos disponibles
        
        Args:
            only_working: Si es True, solo devuelve micrófonos que se pueden abrir
        """
        if not PYAUDIO_AVAILABLE:
            return []
            
        devices = []
        try:
            for i in range(self.audio.get_device_count()):
                try:
                    info = self.audio.get_device_info_by_index(i)
                    if info['maxInputChannels'] > 0:
                        # Verificar si realmente funciona (solo si only_working=True)
                        if only_working:
                            try:
                                # Intentar abrir stream de prueba
                                test_stream = self.audio.open(
                                    format=self.FORMAT,
                                    channels=self.CHANNELS,
                                    rate=self.RATE,
                                    input=True,
                                    input_device_index=i,
                                    frames_per_buffer=self.CHUNK,
                                    start=False  # No iniciar, solo verificar que se puede abrir
                                )
                                test_stream.close()
                                devices.append({
                                    'index': i,
                                    'name': info['name'],
                                    'channels': info['maxInputChannels']
                                })
                            except:
                                # No se pudo abrir, ignorar este dispositivo
                                pass
                        else:
                            devices.append({
                                'index': i,
                                'name': info['name'],
                                'channels': info['maxInputChannels']
                            })
                except:
                    # Ignorar dispositivos con error
                    pass
        except Exception as e:
            print(f"Error obteniendo micrófonos: {e}")
        return devices
    
    def start_recording(self):
        """Iniciar grabación"""
        if not PYAUDIO_AVAILABLE:
            return False
            
        if self.is_recording:
            return False
            
        try:
            self.frames = []
            self.is_recording = True
            
            self.stream = self.audio.open(
                format=self.FORMAT,
                channels=self.CHANNELS,
                rate=self.RATE,
                input=True,
                input_device_index=self.mic_index,
                frames_per_buffer=self.CHUNK
            )
            
            self._recording_thread = threading.Thread(target=self._record)
            self._recording_thread.start()
            return True
            
        except Exception as e:
            print(f"Error iniciando grabación: {e}")
            self.is_recording = False
            return False
    
    def _record(self):
        """Loop de grabación en thread separado con ganancia aplicada"""
        import math
        while self.is_recording:
            try:
                data = self.stream.read(self.CHUNK, exception_on_overflow=False)
                
                # Aplicar ganancia si es diferente de 1.0
                if self.gain != 1.0:
                    # Convertir bytes a enteros de 16-bit
                    samples = []
                    for i in range(0, len(data), 2):
                        sample = int.from_bytes(data[i:i+2], 'little', signed=True)
                        # Aplicar ganancia y clamp a rango 16-bit
                        boosted = int(sample * self.gain)
                        boosted = max(-32768, min(32767, boosted))
                        samples.append(boosted)
                    
                    # Convertir de vuelta a bytes
                    data = b''.join(s.to_bytes(2, 'little', signed=True) for s in samples)
                
                self.frames.append(data)
            except Exception as e:
                print(f"Error grabando: {e}")
                break
    
    def stop_recording(self):
        """Detener grabación y guardar archivo (con normalización opcional)"""
        if not self.is_recording:
            return None
            
        self.is_recording = False
        
        if self._recording_thread:
            self._recording_thread.join(timeout=1)
        
        try:
            if self.stream:
                self.stream.stop_stream()
                self.stream.close()
                self.stream = None
        except:
            pass
        
        if not self.frames:
            return None
        
        # Concatenar todos los frames
        audio_data = b''.join(self.frames)
        
        # Aplicar normalización si está activada
        if self.normalization:
            audio_data = self._normalize_audio(audio_data)
        
        # Guardar archivo temporal
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        temp_path = temp_file.name
        temp_file.close()
        
        try:
            with wave.open(temp_path, 'wb') as wf:
                wf.setnchannels(self.CHANNELS)
                wf.setsampwidth(self.audio.get_sample_size(self.FORMAT))
                wf.setframerate(self.RATE)
                wf.writeframes(audio_data)
            
            return temp_path
        except Exception as e:
            print(f"Error guardando audio: {e}")
            if os.path.exists(temp_path):
                os.unlink(temp_path)
            return None
    
    def _normalize_audio(self, audio_data):
        """Normalizar audio al máximo volumen sin distorsión"""
        import math
        # Convertir bytes a enteros de 16-bit
        samples = []
        for i in range(0, len(audio_data), 2):
            sample = int.from_bytes(audio_data[i:i+2], 'little', signed=True)
            samples.append(sample)
        
        if not samples:
            return audio_data
        
        # Encontrar el valor máximo absoluto
        max_val = max(abs(s) for s in samples)
        if max_val == 0:
            return audio_data
        
        # Calcular factor de normalización (dejar un poco de headroom, 95% del máximo)
        target_max = 32767 * 0.95
        factor = target_max / max_val
        
        # Si el audio ya está cerca del máximo, no normalizar
        if factor >= 1.0:
            return audio_data
        
        # Aplicar normalización
        normalized = [int(s * factor) for s in samples]
        
        # Convertir de vuelta a bytes
        return b''.join(s.to_bytes(2, 'little', signed=True) for s in normalized)
    
    def cleanup_file(self, filepath):
        """Eliminar archivo temporal"""
        try:
            if filepath and os.path.exists(filepath):
                os.unlink(filepath)
        except:
            pass
    
    def set_microphone(self, index):
        """Cambiar micrófono"""
        self.mic_index = index
    
    def set_gain(self, gain):
        """Cambiar ganancia del micrófono (1.0 = 100%, 2.0 = 200%, etc.)"""
        self.gain = max(0.5, min(5.0, gain))  # Limitar entre 0.5x y 5x
    
    def set_normalization(self, enabled):
        """Activar/desactivar normalización de audio"""
        self.normalization = enabled
    
    def find_microphone_by_name(self, name):
        """Buscar micrófono por nombre (para persistencia)"""
        if not PYAUDIO_AVAILABLE or not name:
            return None
        try:
            for i in range(self.audio.get_device_count()):
                info = self.audio.get_device_info_by_index(i)
                if info['maxInputChannels'] > 0 and name in info['name']:
                    return i
        except:
            pass
        return None
    
    def get_audio_level(self):
        """Obtener nivel de audio actual (0-100) para visualización"""
        if not PYAUDIO_AVAILABLE or not self.is_recording or not self.stream:
            return 0
        try:
            data = self.stream.read(self.CHUNK, exception_on_overflow=False)
            # Calcular RMS manualmente (sin audioop para compatibilidad con Python 3.13+)
            import math
            # Convertir bytes a enteros de 16-bit
            samples = []
            for i in range(0, len(data), 2):
                sample = int.from_bytes(data[i:i+2], 'little', signed=True)
                samples.append(sample)
            
            if not samples:
                return 0
            
            # Calcular RMS
            rms = math.sqrt(sum(s**2 for s in samples) / len(samples))
            # Normalizar a 0-100 (RMS máximo para 16-bit es ~32768)
            level = min(100, int((rms / 32768) * 100 * 3))  # Multiplicar por 3 para sensibilidad
            return level
        except:
            return 0
