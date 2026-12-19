web: gunicorn mailboost.wsgi:application --bind 0.0.0.0:$PORT --workers 3 --worker-class sync --timeout 120
release: python manage.py migrate