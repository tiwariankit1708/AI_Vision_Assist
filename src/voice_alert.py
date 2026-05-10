import pyttsx3
import threading

from utils.config import VOICE_RATE, VOICE_VOLUME


import pythoncom

class VoiceAlert:

    def __init__(self):
        self._lock = threading.Lock()

    def speak(self, message):
        def run():
            with self._lock:
                try:
                    pythoncom.CoInitialize()
                    engine = pyttsx3.init()
                    engine.setProperty("rate", VOICE_RATE)
                    engine.setProperty("volume", VOICE_VOLUME)
                    engine.say(message)
                    engine.runAndWait()
                finally:
                    pythoncom.CoUninitialize()
        threading.Thread(target=run, daemon=True).start()