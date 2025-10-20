import requests

def get_weather(city, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ja"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        print(f"{city}の天気: {weather}, 気温: {temp}℃")
    else:
        print("天気情報の取得に失敗しました")

# 使用例
api_key = "あなたのAPIキー"
get_weather("Tokyo", api_key)
