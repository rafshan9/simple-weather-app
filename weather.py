import requests
import json

#inserting the api
API_KEY = "c9202930d7e8bedc8064f81f05a518cd"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

#get user input 
city = input("Enter a city name: ")

#create the final url
url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

#fetch the data
try:
    response = requests.get(url)
    #raise an error if the network request fails
    response.raise_for_status

    #convert the JSON text response
    data = response.json()

    #display results
    main_weather = data.get("weather", [{}])[0].get("main")
    description = data.get("weather", [{}])[0].get("description")
    temp = data.get("main", {}).get("temp")
    feels_like = data.get("main", {}).get("feels_like")
    city_name = data.get("name")

    if city_name:
        print(f"\nWeather in {city_name}:")
        print(f"  Main: {main_weather}")
        print(f"  Description: {description}")
        print(f"  Temperature: {temp}°C")
        print(f"  Feels like: {feels_like}°C")
    else:
        print("Sorry, city not found.")
except requests.exceptions.HTTPError as err:
    if "404" in str(err):
        print("Sorry, that city was not found.")
    elif "401" in str(err):
        print("Authentication failed. Check your API key.")
    else:
        print(f"An error occurred: {err}")
except requests.exceptions.RequestException as e:
    print(f"Error connecting to the service: {e}")
except json.JSONDecodeError:
    print("Error: Failed to decode the response from the server.")

