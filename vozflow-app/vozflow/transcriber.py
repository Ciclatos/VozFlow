"""
VozFlow - Cliente de transcripción Groq
"""
from groq import Groq
from pathlib import Path

class Transcriber:
    CORRECTION_PROMPT = """Corrige este texto transcrito por voz. INSTRUCCIONES:

1. Corrige errores de transcripción de voz a texto
2. Arregla mayúsculas/minúsculas al inicio de oraciones
3. Agrega acentos donde faltan
4. Expande abreviaturas comunes:
   - "q" → "que"
   - "x" → "por"
   - "tb" → "también"
   - "qro" → "quiero"
   - "xq" → "porque"
   - "cmo" → "cómo"
   - "don" → "donde"
   - "pa" → "para"
5. NO cambies el significado ni agregues información nueva
6. Mantén el tono y estilo informal
7. Solo devuelve el texto corregido, sin explicaciones, sin comillas, sin formato markdown

Texto original:
{text}

Texto corregido:"""

    def __init__(self, api_key, model="whisper-large-v3-turbo", language="es", ai_correction=False):
        self.client = Groq(api_key=api_key)
        self.model = model
        self.language = language
        self.ai_correction = ai_correction
    
    def transcribe(self, audio_path):
        """Transcribir archivo de audio (con corrección opcional)"""
        try:
            print(f"[TRANSCRIBE] Iniciando transcripción...")
            print(f"[TRANSCRIBE] Corrección IA activada: {self.ai_correction}")
            
            with open(audio_path, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    file=audio_file,
                    model=self.model,
                    language=self.language,
                    response_format="text"
                )
            text = str(transcription).strip()
            print(f"[TRANSCRIBE] Texto original: '{text[:50]}...' " if len(text) > 50 else f"[TRANSCRIBE] Texto original: '{text}'")
            
            # Aplicar corrección con IA si está activada
            if self.ai_correction and text:
                print("[TRANSCRIBE] Aplicando corrección IA...")
                text = self._correct_with_ai(text)
                print(f"[TRANSCRIBE] Texto corregido: '{text[:50]}...' " if len(text) > 50 else f"[TRANSCRIBE] Texto corregido: '{text}'")
            else:
                print("[TRANSCRIBE] Corrección IA omitida")
            
            return text
        except Exception as e:
            print(f"[TRANSCRIBE] Error en transcripción: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _correct_with_ai(self, text):
        """Corregir texto usando LLM"""
        print(f"[CORRECTION] Iniciando corrección IA...")
        print(f"[CORRECTION] Texto a corregir: '{text[:100]}...' " if len(text) > 100 else f"[CORRECTION] Texto a corregir: '{text}'")
        
        try:
            prompt = self.CORRECTION_PROMPT.format(text=text)
            print(f"[CORRECTION] Enviando a Groq LLM...")
            
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "Eres un corrector de texto preciso y rápido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=1024
            )
            
            corrected = response.choices[0].message.content.strip()
            print(f"[CORRECTION] Respuesta recibida: '{corrected[:100]}...' " if len(corrected) > 100 else f"[CORRECTION] Respuesta recibida: '{corrected}'")
            
            # Si la respuesta está vacía o es muy diferente, usar original
            if not corrected or len(corrected) < len(text) * 0.5:
                print("[CORRECTION] Respuesta vacía o muy corta, usando original")
                return text
                
            return corrected if corrected else text
            
        except Exception as e:
            print(f"[CORRECTION] Error en corrección IA: {e}")
            import traceback
            traceback.print_exc()
            return text  # Si falla, devolver texto original
    
    def set_model(self, model):
        self.model = model
    
    def set_language(self, language):
        self.language = language
    
    def set_ai_correction(self, enabled):
        self.ai_correction = enabled
