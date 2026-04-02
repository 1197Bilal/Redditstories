# YouTube Shorts Pipeline

Automated pipeline to convert YouTube videos into vertical, subtitle-enhanced Shorts.

## 🚀 Features
- **YouTube Downloading**: Powered by `yt-dlp`.
- **AI Transcription**: Word-level timestamps using `openai-whisper`.
- **Vertical Rendering**: Automated 9:16 cropping and background looping via `MoviePy`.
- **Dynamic Subtitles**: Karaoke-style text overlays.
- **Spanish Support**: Optimized for Spanish stories and narrations.

## 🛠️ Installation
1. Install FFmpeg and add it to your system PATH.
2. Install Python dependencies:
   ```bash
   pip install yt-dlp openai-whisper moviepy edge-tts
   ```

## 📖 Usage
Run the main orchestrator with a YouTube URL:
```bash
python main.py "https://youtube.com/shorts/..." --name "my_short"
```

The output will be saved in `output/videos/`.

## 📁 Project Structure
- `main.py`: Orchestrator.
- `video_engine/`: Core logic for downloading, transcribing, and rendering.
- `output/`: Generated assets and final videos.
