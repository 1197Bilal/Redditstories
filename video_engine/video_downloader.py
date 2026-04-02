import yt_dlp
import os

AUDIO_DIR = "output/audio"

def download_audio(youtube_url, filename="input_audio"):
    if not os.path.exists(AUDIO_DIR):
        os.makedirs(AUDIO_DIR)
        
    output_path = os.path.join(AUDIO_DIR, f"{filename}.%(ext)s")
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': output_path,
        'quiet': True,
        'no_warnings': True,
    }

    print(f"[...] Descargando audio de YouTube: {youtube_url}")
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
        
    final_path = os.path.join(AUDIO_DIR, f"{filename}.mp3")
    print(f"[OK] Audio descargado en: {final_path}")
    return final_path

if __name__ == "__main__":
    test_url = "https://www.youtube.com/shorts/rYn2ogV4SRc"
    download_audio(test_url, "test_youtube")
