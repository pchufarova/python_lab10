import pyttsx3
import time
import subprocess


class Voice:

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty('rate', 150)

        voices = self.engine.getProperty('voices')

        self.engine.setProperty(
            'voice',
            voices[0].id
        )

    def text_to_speech(self, text):
        time.sleep(0.2)
        print(f"[Ассистент]: {text}")
        cmd = (
            "Add-Type -AssemblyName System.Speech; "
              #загружает библиотеку .NET для синтеза речи
            "(New-Object System.Speech.Synthesis.SpeechSynthesizer)"
            f'.Speak("{text}")'
            #создаёт объект и вызывает метод Speak с нашим текстом
          
        )
        subprocess.run(["powershell", "-Command", cmd], capture_output=True)
        time.sleep(0.4)

voice = Voice()