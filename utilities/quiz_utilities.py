from functools import lru_cache
from google import genai
from pathlib import Path
import json
import tempfile
import whisper
import yt_dlp

PROMPT_HEADER = """
Based on the following transcript, generate a quiz in valid JSON format.The quiz must follow this exact structure:
{
  "title": "Create a concise quiz title based on the topic of the transcript.",
  "description": "Summarize the transcript in no more than 150 characters. Do not include any quiz questions or answers.",
  "questions": [
    {
      "question_title": "The question goes here.",
      "question_options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": "The correct answer from the above options"
    },
    ...
    (exactly 10 questions)
  ]
}
Requirements:
- Each question must have exactly 4 distinct answer options.
- Only one correct answer is allowed per question, and it must be present in 'question_options'.
- The output must be valid JSON and parsable as-is (e.g., using Python's json.loads).
- Do not include explanations, comments, or any text outside the JSON.
This is the transcript:

"""


def get_yt_full_url(yt_url):
    """Prepares and returns youtube full url from user url input. Full url refers to url you can usually find in the browsers top bar. This url can differ from urls on share buttons."""
    try:
        video_id = yt_url.split('watch?v=')[1]
    except IndexError:
        video_id = yt_url.split('?')[0][-11:]
    except Exception:
        raise ValueError(f'Invalid Youtube URL: {yt_url}')
    return 'https://www.youtube.com/watch?v=' + video_id


def download_yt_audio(yt_full_url, out_dir):
    """Downloads the sound of a youtube video as audio file and returns the auido files file name."""
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': str(Path(out_dir) / '%(id)s.%(ext)s'),
        'quiet': True,
        'noplaylist': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(yt_full_url, download=True)
        audio_name = ydl.prepare_filename(info)

    return audio_name


@lru_cache(maxsize=1)
def get_whisper_model():
    """Retruns the selected whisper model."""
    return whisper.load_model("base")


def create_script_from_audio(audio_path):
    """Creates a transcript of an audio file."""
    model = get_whisper_model()
    result = model.transcribe(audio_path)
    return result["text"]


def get_quiz_from_gemini(transcript):
    """Sends quiz prompt including transcript to Gemini API and returns the reponse text."""
    client = genai.Client()
    input_text = PROMPT_HEADER + transcript
    interaction = client.interactions.create(
        model="gemini-helium",
        input=input_text
    )
    return interaction.output_text


def generate_quiz(url):
    """Generates a quiz with 10 single choice questions with four answer options regarding a youtube video refferd to by the passed url."""
    full_url = get_yt_full_url(url)
    with tempfile.TemporaryDirectory() as tmp_dir:
        audio = download_yt_audio(full_url, tmp_dir)
        transcript = create_script_from_audio(audio)
    quiz_json = get_quiz_from_gemini(transcript)
    try:
        return json.loads(quiz_json)
    except:
        raise ValueError(
            f'output text has no JSON format: {quiz_json}')
