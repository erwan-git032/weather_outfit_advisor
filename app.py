from flask import Flask, render_template, request
import requests
from config import API_KEY, WEATHER_URL
from utils import recommander_tenue
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_weather', methods = ['POST'])
def get_weather():
    city = request.form['city_name']

    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'fr'
    }

    response = requests.get(WEATHER_URL, params = params)
    if response.status_code == 200:
        weather_data = response.json()

        lon = weather_data['coord']['lon']
        lat = weather_data['coord']['lat']
        description = weather_data['weather'][0]['description'].capitalize()
        icon_code = weather_data['weather'][0]['icon'] 
        temp = weather_data['main']['temp']
        feel = weather_data['main']['feels_like']
        pressure = weather_data['main']['pressure']
        hum = weather_data['main']['humidity']
        sea_level = weather_data['main'].get('sea_level', 'N/A')
        speed = weather_data['wind']['speed']
        deg = weather_data['wind']['deg']
        visi = round(weather_data.get('visibility', 0) / 1000, 1)
        sunrise_ts = weather_data['sys']['sunrise']
        sunset_ts = weather_data['sys']['sunset']
        sunrise = datetime.fromtimestamp(sunrise_ts).strftime("%H:%M")
        sunset = datetime.fromtimestamp(sunset_ts).strftime("%H:%M")
        advice = recommander_tenue(temp, description)
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"

        return render_template(
            'index.html',
            weather_data=True,
            ville_nom=city.capitalize(),
            icon_url=icon_url,
            lon=lon, lat=lat,
            temperature=temp,
            sensation=feel,
            description=description,
            pression=pressure,
            humidite=hum,
            niveau_mer=sea_level,
            vitesse_vent=round(speed * 3.6, 1), # Conversion m/s en km/h
            deg_vent=deg,
            visibilite=visi,
            lever_soleil=sunrise,
            coucher_soleil=sunset,
            conseil_tenue=advice
        )
    
    elif response.status_code == 404:
        return render_template(
            'index.html',
            error_message=f"Ville '{city}' introuvable. Veuillez vérifier l'orthographe."
        )
    else:
        return render_template(
            'index.html',
            error_message=f"Erreur API ({response.status_code}). Problème de connexion ou clé invalide."
        )


if __name__ == '__main__':
    app.run(debug = True) 
 