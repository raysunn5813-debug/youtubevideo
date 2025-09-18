import pyttsx3
import tempfile

def generate_tts(text: str) -> str:
    """
    Generate TTS audio from text and return file path.
    """
    tts_file = tempfile.mktemp(suffix=".mp3")
    engine = pyttsx3.init()
    engine.save_to_file(text, tts_file)
    engine.runAndWait()
    return tts_file
