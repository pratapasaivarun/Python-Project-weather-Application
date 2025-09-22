from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_Key = 'bee71685d357c63fbf584b023f92ac70'

@app.route('/', methods=['GET', 'POST'])
def home():
    weather_data = None
    error = None
    if request.method == 'POST':
        city_name = request.form.get('city')
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_Key}&units=metric'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather_data = {
                'city': city_name,
                'description': data['weather'][0]['description'],
                'temp': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'humidity': data['main']['humidity']
            }
        else:
            error = "Failed to fetch weather data. Please check the city name."
    return render_template('index.html', weather=weather_data, error=error)

if __name__ == '__main__':
    app.run(debug=True)
