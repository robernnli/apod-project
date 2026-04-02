# apod.py
# it is in charge of getting the information and
#   handling the information properly
from http.client import responses

import requests
from config import API_KEY

URL = "https://api.nasa.gov/planetary/apod"

# function that helps getting the apod
def get_apod(date=None):
    params = {"api_key": API_KEY}
    if date: # only if date is not None, we will add it to the params
        params['date'] = date
    response = requests.get(URL, params=params)
    data = response.json() # converting the response information to a json
    return data

# function in charge of saving the picture into your computer
def download_image(url, filename):
    response = requests.get(url)

    # wb -> writing binary
    with open(filename, "wb") as file:
        file.write(response.content)

# function for getting random images
def get_random(count=1):
    params = {
        "api_key": API_KEY,
        "count": count
    }
    response = requests.get(URL, params=params)
    return response.json()
