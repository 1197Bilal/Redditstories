import whisper
import json
import os

# CONFIGURACIÓN DE RUTA DE FFMPEG
FFMPEG_PATH = r"C:\Users\bhamiti\Desktop\Cffmpeg\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe"
os.environ["PATH"] += os.pathsep + os.path.dirname(FFMPEG_PATH)

# CARGAR AUDIO Y GENERAR SUBTÍTULOS
SUBS_DIR = "output/subs"

def generate_subtitles(audio_path, output_filename):
    if not os.path.exists(SUBS_DIR):
        os.makedirs(SUBS_DIR)
        
    print(f"[...] Cargando modelo de IA (Whisper) para subtítulos...")

    model = whisper.load_model("base") # Usamos el modelo base por velocidad
    
    print(f"[...] Modelo cargado. Multilingüe: {model.is_multilingual}")
    print(f"[...] Transcribiendo audio: {audio_path}...")

    # Forzamos idioma español para evitar el error de detect_language con el tokenizer
    # Si falla, intentamos sin especificar idioma
    try:
        result = model.transcribe(audio_path, verbose=False, word_timestamps=True, language="es", fp16=False)
    except KeyError:
        print("[!] Error con el idioma 'es', intentando autodetección...")
        result = model.transcribe(audio_path, verbose=False, word_timestamps=True, fp16=False)
    
    output_path = os.path.join(SUBS_DIR, f"{output_filename}.json")
    
    # Guardamos los timestamps de cada palabra para los subtítulos dinámicos
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)
        
    print(f"[OK] Subtítulos con timestamps generados en: {output_path}")

    return output_path

if __name__ == "__main__":
    AUDIO_PATH = "output/audio/test_story.mp3"
    if os.path.exists(AUDIO_PATH):
        generate_subtitles(AUDIO_PATH, "test_story_subs")
    else:
        print(f"❌ No se encontró el audio en {AUDIO_PATH}. Ejecuta primero voice_gen.py")
