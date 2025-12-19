import os
import requests
from django.shortcuts import render

from django.conf import settings

OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')


def index(request):
    context = {}
    q = request.GET.get('q')
    if q:
        api_key = OPENWEATHER_API_KEY
        if not api_key:
            context['error'] = 'OpenWeather API key not set. Copy .env.example to .env and set OPENWEATHER_API_KEY.'
        else:
            params = {
                'q': q,
                'appid': api_key,
                'units': 'metric',
            }
            try:
                resp = requests.get('https://api.openweathermap.org/data/2.5/weather', params=params, timeout=10)
                resp.raise_for_status()
                data = resp.json()
                context['weather'] = {
                    'city': data.get('name'),
                    'temp': data['main']['temp'],
                    'description': data['weather'][0]['description'].title(),
                    'icon': data['weather'][0]['icon'],
                }
            except requests.exceptions.RequestException as e:
                context['error'] = f'Error fetching weather: {e}'
    return render(request, 'weather/index.html', context)
