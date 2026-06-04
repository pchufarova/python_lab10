from handlers import thanks, weather, wind, walk, hello
from voice import voice


COMMANDS = [
    {"id": 0, "text": "погода", "handler": weather},
    {"id": 1, "text": "ветер", "handler": wind},
    {"id": 2, "text": "прогулка", "handler": walk},
    {"id": 3, "text": "спасибо", "handler": thanks},
    {"id": 4, "text": "привет", "handler": hello}
]


class Command:
    def __init__(self, text):
        self.text = text
        self.map()

    def map(self):
        for cmd in COMMANDS:
            if self.text.startswith(cmd["text"]):
                self.run(cmd)
                return True
        voice.text_to_speech("сорян, не знаю такой команды")

    def run(self, cmd):
        handler = cmd["handler"]
        handler()


