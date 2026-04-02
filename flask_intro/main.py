from pyexpat.errors import messages

from flask import Flask, render_template, request
from joke import Joke # from filename import ClassName
from joke_client import JokeClient
import json
from apod import get_apod, get_random, download_image
app = Flask(__name__) # __name__ is used to let flask know that this is our main app
joke_client = JokeClient()

# landing page route
@app.route("/") # this is the tag for our landing page
def index():
    return render_template("index.html")

@app.route("/us")
def us_page():
    return render_template("us.html")

@app.route("/jokes")
def jokes_page():
    # request a random joke from the joke_client
    joke = joke_client.get_joke()
    favorites = get_jokes_from_file()

    return render_template("jokes.html", current_joke=joke.summary(), favorites=favorites)

@app.route("/save-joke", methods=['POST'])
def save_joke():
    joke_text = request.form.get("joke_text")
    new_joke = Joke(joke_text)
    favorites = get_jokes_from_file()

    if not any(joke.equals(new_joke) for joke in favorites):
        favorites.append(new_joke)
        store_jokes_to_file(favorites)
        message = "Joke saved to favorites!"
    else:
        message = "This joke is already in your favorites!"

    try:
        new_current = joke_client.get_joke()
        return render_template("jokes.html", current_joke=new_current.summary(),
                               favorites=favorites,
                               message=message)
    except:
        return render_template("jokes.html", current_joke=joke_text,
                               favorites=favorites,
                               message=message)

def get_jokes_from_file():
    try:
        with open("favorites.json", "r") as file:
            jokes = json.load(file)  # loading the file content into jokes
            return [Joke(j) for j in jokes]  # returning a list of joke objects

    except FileNotFoundError:
        return []  # return empty list if file is not found

def store_jokes_to_file(favorites):
    try:
        with open("favorites.json", "w") as file:
            json.dump([joke.summary() for joke in favorites], file)
    except FileNotFoundError:
        print("File not found.")

@app.route("/search", methods=['POST'])
def search_jokes():
    search_word = request.form.get("search_word", "")
    try:
        found_jokes = joke_client.search_jokes(search_word)
        favorites = get_jokes_from_file()
        current_joke = joke_client.get_joke()
        return render_template("jokes.html",
                               search_word=search_word,
                               search_result=found_jokes,
                               current_joke=current_joke.summary(),
                               favorites=favorites
                               )
    except:
        return render_template('jokes.html',
                               search_word=search_word,
                               search_result=[],
                               current_joke="",
                               favorites=[]
                               )

@app.route("/apod")
def apod_page():
    apod_data = get_apod()

    return render_template("apod.html", apod_data=apod_data)

if __name__ == "__main__":
    airplanes = ["potato", "missile shooter", "strawberry dropper"]
    for a in range(len(airplanes)):
        print(f"{a + 1}. {airplanes[a]}")



    app.run(debug=True)