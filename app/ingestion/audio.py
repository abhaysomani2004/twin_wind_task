import openai
from .chunker import chunk_text

openai.api_key = None 

def transcribe_audio(file_path):
    with open(file_path, "rb") as audio:
        transcript = openai.audio.transcriptions.create(
            file=audio,
            model="whisper-1"
        )
    return transcript.text
