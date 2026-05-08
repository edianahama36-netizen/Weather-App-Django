from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):

    exception_occurred = False

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Indore'

    # Weather API
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=YOUR_WEATHER_API_KEY&units=metric'

    # Google Image API
    API_KEY = 'YOUR_GOOGLE_API_KEY'
    SEARCH_ENGINE_ID = 'YOUR_SEARCH_ENGINE_ID'

    query = city + " 1920x1080"
    page = 1
    start = (page - 1) * 10 + 1
    searchType = 'image'

    city_url = (
        f"https://www.googleapis.com/customsearch/v1?"
        f"q={query}&cx={SEARCH_ENGINE_ID}"
        f"&key={API_KEY}&searchType={searchType}&start={start}"
    )

    try:
        # Weather data
        data = requests.get(url).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        # Image data
        search_items = requests.get(city_url).json()

        image_url = search_items['items'][0]['link']

        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'image_url': image_url,
            'exception_occurred': exception_occurred
        })

    except Exception as e:

        exception_occurred = True

        messages.error(request, 'Entered city is not available')

        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'Indore',
            'image_url': 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600',
            'exception_occurred': exception_occurred
        })