import whisper
import tempfile
import os

model = whisper.load_model("base")

def transcribe_audio(audio_file):
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            temp_path = tmp.name
            audio_file.seek(0)
            tmp.write(audio_file.read())

        result = model.transcribe(temp_path)
        return result["text"]

    except Exception:
        return ""

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
