import pyttsx3
from gtts import gTTS
import os

# This is a simple in-memory storage for demonstration purposes
texts = {}

def create_text(text: str) -> int:
    text_id = len(texts) + 1
    texts[text_id] = text
    return text_id

def read_text(text_id: int) -> str:
    if text_id in texts:
        return texts[text_id]
    else:
        raise ValueError("Text not found")

def update_text(text_id: int, new_text: str) -> None:
    if text_id in texts:
        texts[text_id] = new_text
    else:
        raise ValueError("Text not found")

def delete_text(text_id: int) -> None:
    if text_id in texts:
        del texts[text_id]
    else:
        raise ValueError("Text not found")

def speak_text(text: str) -> None:
    """Convert text to speech using pyttsx3."""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# apiMode
def generate_speech(text: str, lang: str = 'ja') -> str:
    """Generate speech from text using gTTS and return the file path."""
    tts = gTTS(text=text, lang=lang)
    file_path = f"output_{text[:10]}.mp3"
    tts.save(file_path)
    return file_path