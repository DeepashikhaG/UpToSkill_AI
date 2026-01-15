from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from gemini_api import generate_text
from tts import text_to_speech
from wave2lip import generate_video
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("outputs/video", exist_ok=True)
os.makedirs("outputs/audio", exist_ok=True)
os.makedirs("outputs/subtitles", exist_ok=True)

app.mount("/video", StaticFiles(directory="outputs/video"), name="video")
app.mount("/subtitles", StaticFiles(directory="outputs/subtitles"), name="subtitles")

class LessonRequest(BaseModel):
    course: str
    topic: str
    celebrity: str

@app.post("/generate")
def generate(data: LessonRequest):
    script = generate_text(data.topic)

    if not script:
        return {"error": "Gemini API failed or quota exceeded"}

    audio_file = f"outputs/audio/{data.topic}.wav"
    text_to_speech(script, audio_file)

    video_file = f"outputs/video/{data.topic}.mp4"
    generate_video("assets/celebrities/sample.jpg", audio_file, video_file)

    vtt_file = f"outputs/subtitles/{data.topic}.vtt"
    with open(vtt_file, "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        start = 0
        for i, line in enumerate(script.split(". ")):
            end = start + 4
            f.write(
                f"{i+1}\n"
                f"00:00:{start:02d}.000 --> 00:00:{end:02d}.000\n"
                f"{line.strip()}.\n\n"
            )
            start = end

    return {
        "video": f"/video/{data.topic}.mp4",
        "subtitles": f"/subtitles/{data.topic}.vtt"
    }
