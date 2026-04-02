# This file is in charge of making requests to the API server

import requests
from joke import Joke

class JokeClient:
    def __init__(self):
        self.url = "https://icanhazdadjoke.com/"
        self.headers = {
            "Accept": "application/json",
            "User-Agent": "My Joke Collector App (for school)"
        }

    def get_joke(self):
        try:
        # TODO:
        # 1. Make GET request with headers
            response = requests.get(self.url, headers=self.headers, timeout=8)
        # 2. Check if request was successful
            response.raise_for_status()

        # 3. Convert response to JSON
            json_response = response.json()

        # 4. Create Joke object using from_json
            joke_object = Joke.from_json(json_response)

        # 5. Return the Joke
            return joke_object

        # Step 1
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            raise RuntimeError("Can't reach the joke server right now. Check internet?")
        except requests.exceptions.HTTPError:
            raise RuntimeError("The joke server is having a bad day. Try again later!")
        except requests.RequestException as e:
            raise RuntimeError(f"API request failed: {e}")


    def search_jokes(self, term, limit=5):
        # TODO:
        # https://icanhazdadjoke.com/search?term=WORD&limit=10
        # 1. Build the search URL with ?term=...&limit=...
        # search_url = self.url + "/search?term=" + term + "&limit=" + str(limit)
        search_url = f"{self.url}/search?term={term}&limit={str(limit)}"

        # 2. Make GET request with self.headers
        response = requests.get(search_url, headers=self.headers, timeout=8)

        # 3. Get JSON response
        results = response.json()

        # 4. Loop through results["results"] and create Joke objects for each
        jokes = []
        for result in results['results']:
            joke_object = Joke.from_json(result)
            jokes.append(joke_object)

        # 5. Return a list of Joke objects
        return jokes

if __name__ == "__main__":
    bob = JokeClient()
    joke = bob.get_joke()
    print(joke.summary())
    word = bob.search_jokes("cat")
