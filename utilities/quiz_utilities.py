from pathlib import Path
import whisper
import yt_dlp


def get_yt_full_url(yt_url: str):
    pass


def download_yt_audio(yt_full_url: str):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'tmp_audio.%(ext)s',
        'quiet': True,
        'noplaylist': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(yt_full_url, download=True)
        audio_path = Path(ydl.prepare_filename(info))

    return audio_path.resolve()


def create_script_from_audio(audio_path):
    model = whisper.load_model("turbo")
    result = model.transcribe("audio.mp3")
    print(result["text"])
    pass


def get_quiz_from_gemini(transcript):
    pass
