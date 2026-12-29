# Quizly Backend

Quizly is a backend for a YouTube video quiz generator. The backend downloads a video's audio with yt-dlp, transcribes it with Whisper and requests Gemini Flash to generate 10 single choice questions with four answer options.
Users can register, log in with JSON Web Token cookies and manage their created quizzes via the API.

## Features

- User registration, login and logout using Django's user model.
- Cookie-based JSON Web Token Authentication with access and refresh tokens stored in HttpOnly cookies.
- Quiz generation based on a user-provided YouTube video URL. Video's audio is downloaded applying yt-dlp. Audio is transcribed locally by Whisper and transcription is sent as part of a prompt to Gemini Flash via the API.
- Quiz management by users including listing, updating and deleting of their own quizzes.

## Installation

FFmpeg is required globally for both audio downloading and Whisper's audio transcription.

### 1. Installation of FFmpeg

**Windows (CMD):**

```cmd
winget install --id Gyan.FFmpeg -e --source winget
```

### 2. Installation of remaining dependencies

Clone the repository

```cmd
git clone https://github.com/FelixWagner25/Quizly_backend.git
cd Quizly_backend
```

Create and activate a virtual environment

```cmd
python -m venv .venv
.\.venv\Scripts\activate
```

Install dependencies

```cmd
pip install -r requirements.txt
```

Further a Gemini API key is required to interact with the Gemini Flash API.

### 3. Create and set a Gemini API key

Create an API key at https://aistudio.google.com/api-keys and set it as an environment variable in your current terminal session.

**Windows (CMD):**

```cmd
set "GEMINI_API_KEY=your-key"
```

### 4. Apply database migrations

```cmd
python manage.py migrate
```

### 5. Run the development server

```cmd
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/`.

## License

This project is intended for educational purposes only. You are welcome to view and explore the code, but redistribution and commercial use is not permitted.
