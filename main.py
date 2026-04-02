import os
import argparse
from video_engine.video_downloader import download_audio
from video_engine.subtitle_gen import generate_subtitles
from video_engine.render_video import create_short

def process_youtube_short(url, output_name="final_short"):
    print(f"\n[PROCESANDO] VIDEO DE YOUTUBE: {url}\n")
    
    # 1. Descargar Audio
    audio_path = download_audio(url, output_name)
    
    # 2. Generar Subtítulos (JSON de Whisper)
    subs_json = generate_subtitles(audio_path, f"{output_name}_subs")
    
    # 3. Renderizar Video
    output_video_path = f"output/{output_name}.mp4"
    create_short(audio_path, subs_json, output_video_path)
    
    print(f"\n[OK] PROCESO COMPLETADO! Video listo en: {output_video_path}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="YouTube Shorts Factory")
    parser.add_argument("url", help="URL del video de YouTube (Short o normal)")
    parser.add_argument("--name", default="video_generado", help="Nombre del archivo de salida")
    
    args = parser.parse_args()
    
    process_youtube_short(args.url, args.name)
