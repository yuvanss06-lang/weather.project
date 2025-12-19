# Django Weather App

Simple Django app that fetches current weather from OpenWeatherMap.

Quick start:

1. Copy `.env.example` to `.env` and set `OPENWEATHER_API_KEY` and `DJANGO_SECRET_KEY`.
2. Create and activate a virtualenv, then install requirements:

   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt

3. Run migrations and start the dev server:

   python manage.py migrate
   python manage.py runserver

4. Optionally run tests: `python manage.py test`

To expose a public URL quickly, run an HTTP tunnel (ngrok) pointing to port 8000.
