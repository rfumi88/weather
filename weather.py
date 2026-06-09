import requests
import sys

API_KEY = "459f5a4f1689a8b252111669ae18f514"

def get_weather(q="Moscow", language="ru"):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": q,
        "appid": API_KEY,
        "lang": language,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=5)

        if response.status_code == 401:
            print("Ошибка 401: неверный API ключ")
            return None

        if response.status_code == 404:
            print("Ошибка 404: город не найден")
            return None

        response.raise_for_status()

        data = response.json()
        return data

    except requests.exceptions.RequestException as e:
        print(f"Ошибка http {e}")
        return None


def main():

    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = input("Введите город для поиска погоды: ").strip()

        if not query:
            query = "Moscow"

    print(f"Ищем погоду для города {query}")

    weather = get_weather(q=query, language="ru")

    if not weather:
        print("Погода не найдена или произошла ошибка")
        return

    city = weather.get("name", "Неизвестно")
    temperature = weather.get("main", {}).get("temp", "Нет данных")
    humidity = weather.get("main", {}).get("humidity", "Нет данных")
    wind = weather.get("wind", {}).get("speed", "Нет данных")

    weather_desc = weather.get("weather", [{}])[0].get(
        "description",
        "Описание отсутствует"
    )

    print(f"\nГород: {city}")
    print(f"Температура: {temperature} °C")
    print(f"Описание погоды: {weather_desc}")
    print(f"Влажность: {humidity}%")
    print(f"Ветер: {wind} м/с")


main()