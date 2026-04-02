from moviepy import VideoFileClip, TextClip, CompositeVideoClip, AudioFileClip
import json
import os

# CONFIGURACIÓN DE RUTAS
FFMPEG_PATH = r"C:\Users\bhamiti\Desktop\Cffmpeg\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe"
os.environ["IMAGEIO_FFMPEG_EXE"] = FFMPEG_PATH
os.environ["PATH"] += os.pathsep + os.path.dirname(FFMPEG_PATH)

BACKGROUND_VIDEO = "assets/background.mp4"
AUDIO_PATH = "output/audio/test_story.mp3"
SUBS_JSON = "output/subs/test_story_subs.json"
OUTPUT_VIDEO = "output/final_short.mp4"


def create_short(audio_path, subs_json, output_video, background_video=BACKGROUND_VIDEO):
    print(f"[RENDER] Iniciando montaje del Short: {output_video}...")
    
    if not os.path.exists(background_video):
        print(f"❌ Error: No se encuentra el vídeo de fondo en {background_video}")
        return

    # 1. Cargar Audio y Vídeo
    audio = AudioFileClip(audio_path)
    video = VideoFileClip(background_video).subclipped(0, audio.duration)
    
    # Ajustar vídeo a formato vertical (9:16) si no lo está
    w, h = video.size
    target_ratio = 9/16
    if w/h > target_ratio:
        new_w = h * target_ratio
        video = video.cropped(x1=(w-new_w)/2, x2=(w+new_w)/2)
    
    video = video.with_audio(audio)

    # 2. Cargar Subtítulos (JSON de Whisper)
    with open(subs_json, "r", encoding="utf-8") as f:
        subs_data = json.load(f)

    clips = [video]
    
    # 3. Crear los subtítulos dinámicos (estilo palabra a palabra)
    print("[SUBS] Generando subtítulos dinámicos...")
    for segment in subs_data["segments"]:
        for word in segment["words"]:
            start = word["start"]
            end = word["end"]
            text = word["word"].strip().upper()
            duration = end - start
            
            if duration <= 0: continue

            # Crear clip de texto
            txt_clip = TextClip(
                text=text,
                font_size=70,
                color='yellow',
                duration=duration,
                stroke_color='black',
                stroke_width=2
            ).with_start(start).with_position('center')
            
            clips.append(txt_clip)

    # 4. Componer y Guardar
    result = CompositeVideoClip(clips)
    result.write_videofile(output_video, fps=24, codec="libx264", audio_codec="aac")
    print(f"[OK] VIDEO TERMINADO! Míralo en: {output_video}")

if __name__ == "__main__":
    # Mantener compatibilidad con test anterior si se ejecuta directamente
    if os.path.exists(SUBS_JSON):
        create_short(AUDIO_PATH, SUBS_JSON, OUTPUT_VIDEO)
    else:
        print("❌ Primero debes generar los subtítulos con subtitle_gen.py")
