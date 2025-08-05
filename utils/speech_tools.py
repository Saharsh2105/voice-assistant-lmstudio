import speech_recognition as sr
from gtts import gTTS
import os
import tempfile
import platform

def transcribe_audio():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("❌ Couldn’t understand your speech.")
        return ""
    except sr.RequestError as e:
        print(f"⚠️ API request error: {e}")
        return ""
def speak_text(text):
    tts = gTTS(text=text, lang='en')
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        tts.save(fp.name)
        if platform.system() == "Darwin":
            os.system(f"afplay {fp.name}")
        else:
            os.system(f"start {fp.name}")
