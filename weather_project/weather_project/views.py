import requests
from django.shortcuts import render

# Replace 'YOUR_API_KEY' with your actual OpenWeatherMap API key
API_KEY = "0ce89201adcb0461b7ec17234fba134a"

def index(request):
    weather_data = None
    if request.method == "POST":
        city = request.POST.get('city') # Get the city name from the form
        if city:
            # Construct the API URL
            url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
            
            try:
                response = requests.get(url).json()
                
                # Check for a successful response (OpenWeatherMap uses 'cod': 200)
                if response.get('cod') == 200:
                    weather_data = {
                        'city': response['name'],
                        'temperature': response['main']['temp'],
                        'description': response['weather'][0]['description'].title(),
                        'icon': response['weather'][0]['icon'],
                    }
                else:
                    # Handle city not found or other errors
                    weather_data = {'error': 'City not found or invalid response.'}
            except Exception as e:
                weather_data = {'error': f'An error occurred: {e}'}
                
    context = {'weather': weather_data}
    return render(request, 'index.html', context)