import random
from voice import voice
import requests

API_URL = "https://wttr.in/Saint-Petersburg?format=j1&lang=ru"

directions = {
    "N": "северный",
    "NNE": "северо-северо-восточный",
    "NE": "северо-восточный",
    "ENE": "востоко-северо-восточный",
    "E": "восточный",
    "ESE": "востоко-юго-восточный",
    "SE": "юго-восточный",
    "SSE": "юго-юго-восточный",
    "S": "южный",
    "SSW": "юго-юго-западный",
    "SW": "юго-западный",
    "WSW": "западо-юго-западный",
    "W": "западный",
    "WNW": "западо-северо-западный",
    "NW": "северо-западный",
    "NNW": "северо-северо-западный"
}

def get_weather():
    response = requests.get(API_URL)
    data = response.json()
    return data["current_condition"][0]

def thanks():
    options = [
        "да без бэ, братуха",
        "пожалуйста, бро",
        "да не за что, кент",
        "обращайся, обкашляем ещё вопросы"
    ]

    sel = random.choice(options)
    voice.text_to_speech(sel)


def weather():
    current = get_weather()
    temp = current["temp_C"]
    weather = current["lang_ru"][0]["value"]
    voice.text_to_speech(f"броо, на улице щас {weather}, {temp} градусов")


def wind():
    current = get_weather()
    wind_speed = current["windspeedKmph"]
    wind_dir = current["winddir16Point"]
    dir_ru = directions[wind_dir]
    text = f"кент, ветер {dir_ru}, скорость {wind_speed} километров в час."
    voice.text_to_speech(text)


def walk():
    current = get_weather()
    temp = int(current["temp_C"])
    wind_speed = int(current["windspeedKmph"])
    if temp < 5 and wind_speed > 25:
        text = f"""бро, на улице всего {temp} градусов, да ещё и бешеный ветер
        со скоростью {wind_speed} километров час. я бы тебе рекомендовала остаться
        дома и зачиллиться, посмотреть сериальчик."""
    elif temp < 5:
        text = f"""кент, на улице не очень приятно, всего {temp} градусов.
        ты, конечно, можешь погулять, но внатуре одевайся теплее."""
    elif wind_speed > 30: 
        text = f""""бро, да тебя ветром унесёт, какая прогулка. там скорость
        ветра {wind_speed} километров в час!"""
    else:
        text = f"""кент, реально крутая погода для прогулки. давай собирайся
        и иди подыши воздухом, потрогай траву, не всё же за компом сидеть."""
    voice.text_to_speech(text)


def hello():
    options = [
        "привет ещё раз", 
        "уже здоровались, кент",
        "хелоу май бро"
    ]

    sel = random.choice(options)
    voice.text_to_speech(sel)
    
